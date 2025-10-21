"""
법령 정보 확인 스케줄러 모듈
"""

from apscheduler.schedulers.blocking import BlockingScheduler
from apscheduler.triggers.interval import IntervalTrigger
import logging
from typing import Callable

logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)


class LawScheduler:
    """법령 정보를 주기적으로 확인하는 스케줄러 클래스"""

    def __init__(self, interval_hours: int = 24):
        """
        Args:
            interval_hours: 확인 주기 (시간 단위)
        """
        self.interval_hours = interval_hours
        self.scheduler = BlockingScheduler()

    def add_job(self, job_func: Callable, job_id: str = "law_check_job"):
        """
        스케줄러에 작업 추가

        Args:
            job_func: 실행할 함수
            job_id: 작업 ID
        """
        try:
            # 기존 작업이 있으면 제거
            if self.scheduler.get_job(job_id):
                self.scheduler.remove_job(job_id)

            # 새 작업 추가
            self.scheduler.add_job(
                job_func,
                trigger=IntervalTrigger(hours=self.interval_hours),
                id=job_id,
                name=f"법령 정보 확인 (매 {self.interval_hours}시간)",
                replace_existing=True
            )

            logger.info(f"스케줄러 작업 추가: {job_id} (주기: {self.interval_hours}시간)")

        except Exception as e:
            logger.error(f"스케줄러 작업 추가 실패: {str(e)}")
            raise

    def start(self):
        """스케줄러 시작"""
        try:
            logger.info("스케줄러 시작")
            logger.info(f"법령 정보를 매 {self.interval_hours}시간마다 확인합니다.")
            logger.info("종료하려면 Ctrl+C를 누르세요.")
            self.scheduler.start()
        except (KeyboardInterrupt, SystemExit):
            logger.info("스케줄러 종료")
            self.scheduler.shutdown()
        except Exception as e:
            logger.error(f"스케줄러 실행 오류: {str(e)}")
            raise

    def run_once_then_schedule(self, job_func: Callable):
        """
        즉시 한 번 실행한 후 스케줄링

        Args:
            job_func: 실행할 함수
        """
        logger.info("작업 즉시 실행")
        try:
            job_func()
        except Exception as e:
            logger.error(f"작업 실행 중 오류 발생: {str(e)}")

        # 스케줄링
        self.add_job(job_func)
        self.start()
