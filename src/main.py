"""
법령 정보 메일링 서비스 메인 실행 파일
"""

import argparse
import yaml
import json
import os
from pathlib import Path
import logging
from typing import Dict, List
from law_fetcher import LawFetcher
from email_sender import EmailSender
from scheduler import LawScheduler

logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s - %(name)s - %(levelname)s - %(message)s'
)
logger = logging.getLogger(__name__)

# 프로젝트 루트 디렉토리
PROJECT_ROOT = Path(__file__).parent.parent
CONFIG_FILE = PROJECT_ROOT / 'config.yaml'
STATE_FILE = PROJECT_ROOT / 'law_state.json'


class LawMonitoringService:
    """법령 모니터링 서비스 메인 클래스"""

    def __init__(self, config_path: str = str(CONFIG_FILE)):
        """
        Args:
            config_path: 설정 파일 경로
        """
        self.config = self._load_config(config_path)
        self.law_fetcher = LawFetcher(
            api_key=self.config['law_api']['api_key'],
            base_url=self.config['law_api']['base_url']
        )
        self.email_sender = EmailSender(
            smtp_server=self.config['email']['smtp_server'],
            smtp_port=self.config['email']['smtp_port'],
            sender_email=self.config['email']['sender_email'],
            sender_password=self.config['email']['sender_password']
        )
        self.state = self._load_state()

    def _load_config(self, config_path: str) -> Dict:
        """설정 파일 로드"""
        try:
            with open(config_path, 'r', encoding='utf-8') as f:
                config = yaml.safe_load(f)
            logger.info(f"설정 파일 로드 완료: {config_path}")
            return config
        except FileNotFoundError:
            logger.error(f"설정 파일을 찾을 수 없습니다: {config_path}")
            logger.error("config.yaml.example을 참고하여 config.yaml 파일을 생성하세요.")
            raise
        except yaml.YAMLError as e:
            logger.error(f"설정 파일 파싱 오류: {str(e)}")
            raise

    def _load_state(self) -> Dict:
        """이전 상태 로드"""
        if STATE_FILE.exists():
            try:
                with open(STATE_FILE, 'r', encoding='utf-8') as f:
                    state = json.load(f)
                logger.info("이전 상태 로드 완료")
                return state
            except json.JSONDecodeError as e:
                logger.warning(f"상태 파일 로드 실패: {str(e)}")
                return {}
        return {}

    def _save_state(self, law_updates: List[Dict]):
        """현재 상태 저장"""
        state = {}
        for update in law_updates:
            law_info = update.get('law_info', {})
            law_name = law_info.get('name', '')
            if law_name:
                state[law_name] = {
                    'revision_date': law_info.get('revision_date', ''),
                    'last_checked': law_info.get('search_date', '')
                }

        try:
            with open(STATE_FILE, 'w', encoding='utf-8') as f:
                json.dump(state, f, ensure_ascii=False, indent=2)
            logger.info("상태 저장 완료")
        except Exception as e:
            logger.error(f"상태 저장 실패: {str(e)}")

    def check_laws(self) -> List[Dict]:
        """모든 법령 확인"""
        law_names = [law['name'] for law in self.config['laws']]
        logger.info(f"총 {len(law_names)}개 법령 확인 시작")

        law_updates = []
        for law_name in law_names:
            # 이전 상태에서 마지막 개정일자 가져오기
            last_revision_date = self.state.get(law_name, {}).get('revision_date', None)

            # 법령 업데이트 확인
            update_info = self.law_fetcher.check_law_updates(law_name, last_revision_date)
            law_updates.append(update_info)

        return law_updates

    def run_once(self, send_email: bool = True):
        """한 번만 실행"""
        logger.info("=" * 60)
        logger.info("법령 정보 확인 시작")
        logger.info("=" * 60)

        # 법령 확인
        law_updates = self.check_laws()

        # 결과 출력
        updated_count = sum(1 for law in law_updates if law.get('updated', False))
        logger.info(f"확인 완료: 총 {len(law_updates)}개 법령 중 {updated_count}개 업데이트")

        # 이메일 발송
        if send_email:
            recipient_emails = self.config['email']['recipient_emails']
            success = self.email_sender.send_law_updates(recipient_emails, law_updates)
            if success:
                logger.info("이메일 발송 완료")
            else:
                logger.error("이메일 발송 실패")

        # 상태 저장
        self._save_state(law_updates)

        logger.info("=" * 60)
        logger.info("작업 완료")
        logger.info("=" * 60)

    def run_with_schedule(self):
        """스케줄러로 주기적 실행"""
        interval_hours = self.config['schedule']['check_interval_hours']
        scheduler = LawScheduler(interval_hours=interval_hours)

        # 즉시 한 번 실행 후 스케줄링
        scheduler.run_once_then_schedule(lambda: self.run_once())


def main():
    """메인 함수"""
    parser = argparse.ArgumentParser(description='법령 정보 메일링 서비스')
    parser.add_argument(
        '--once',
        action='store_true',
        help='한 번만 실행'
    )
    parser.add_argument(
        '--schedule',
        action='store_true',
        help='스케줄러로 주기적 실행'
    )
    parser.add_argument(
        '--law',
        type=str,
        help='특정 법령만 확인 (법령명)'
    )
    parser.add_argument(
        '--no-email',
        action='store_true',
        help='이메일 발송 안 함'
    )
    parser.add_argument(
        '--config',
        type=str,
        default=str(CONFIG_FILE),
        help='설정 파일 경로'
    )

    args = parser.parse_args()

    # 설정 파일 확인
    if not os.path.exists(args.config):
        logger.error(f"설정 파일을 찾을 수 없습니다: {args.config}")
        logger.error("config.yaml.example을 참고하여 config.yaml 파일을 생성하세요.")
        return

    try:
        service = LawMonitoringService(config_path=args.config)

        # 특정 법령만 확인
        if args.law:
            logger.info(f"법령 확인: {args.law}")
            update_info = service.law_fetcher.check_law_updates(args.law)
            law_info = update_info.get('law_info', {})

            if law_info:
                print(f"\n법령명: {law_info.get('name', 'N/A')}")
                print(f"법령ID: {law_info.get('law_id', 'N/A')}")
                print(f"개정일자: {law_info.get('revision_date', 'N/A')}")
                print(f"시행일자: {law_info.get('enforcement_date', 'N/A')}")
                print(f"공포번호: {law_info.get('law_no', 'N/A')}")
            else:
                print("법령 정보를 찾을 수 없습니다.")
            return

        # 한 번만 실행
        if args.once:
            service.run_once(send_email=not args.no_email)

        # 스케줄러로 실행
        elif args.schedule:
            service.run_with_schedule()

        # 기본: 한 번만 실행
        else:
            service.run_once(send_email=not args.no_email)

    except KeyboardInterrupt:
        logger.info("\n사용자에 의해 중단되었습니다.")
    except Exception as e:
        logger.error(f"오류 발생: {str(e)}", exc_info=True)


if __name__ == '__main__':
    main()
