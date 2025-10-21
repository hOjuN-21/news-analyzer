"""
법령 정보 메일링 서비스 데모
API 키나 이메일 설정 없이 프로그램 동작을 미리 볼 수 있습니다.
"""

import sys
import os
sys.path.insert(0, os.path.join(os.path.dirname(__file__), 'src'))

from email_sender import EmailSender
from datetime import datetime
import webbrowser


def print_header(title):
    """헤더 출력"""
    print("\n" + "=" * 70)
    print(f"  {title}")
    print("=" * 70)


def print_step(step_num, description):
    """단계별 진행 상황 출력"""
    print(f"\n[단계 {step_num}] {description}")
    print("-" * 70)


def create_mock_law_data():
    """목(mock) 법령 데이터 생성"""
    return [
        {
            'updated': True,
            'law_name': '위험물안전관리법',
            'current_revision_date': '20241015',
            'last_revision_date': '20230801',
            'law_info': {
                'name': '위험물안전관리법',
                'law_id': '001234',
                'law_type': '법률',
                'enact_date': '19950801',
                'revision_date': '20241015',
                'enforcement_date': '20250415',
                'law_no': '제20123호',
                'responsible_dept': '소방청',
                'search_date': datetime.now().isoformat()
            }
        },
        {
            'updated': True,
            'law_name': '소방시설 설치 및 관리에 관한 법률 시행규칙',
            'current_revision_date': '20240820',
            'last_revision_date': '20231210',
            'law_info': {
                'name': '소방시설 설치 및 관리에 관한 법률 시행규칙',
                'law_id': '005678',
                'law_type': '시행규칙',
                'enact_date': '20120801',
                'revision_date': '20240820',
                'enforcement_date': '20241120',
                'law_no': '제456호',
                'responsible_dept': '소방청',
                'search_date': datetime.now().isoformat()
            }
        },
        {
            'updated': False,
            'law_name': '위험물안전관리법 시행령',
            'current_revision_date': '20230615',
            'last_revision_date': '20230615',
            'law_info': {
                'name': '위험물안전관리법 시행령',
                'law_id': '002345',
                'law_type': '시행령',
                'enact_date': '19960101',
                'revision_date': '20230615',
                'enforcement_date': '20230915',
                'law_no': '제789호',
                'responsible_dept': '소방청',
                'search_date': datetime.now().isoformat()
            }
        },
        {
            'updated': False,
            'law_name': '위험물안전관리법 시행규칙',
            'current_revision_date': '20230520',
            'last_revision_date': '20230520',
            'law_info': {
                'name': '위험물안전관리법 시행규칙',
                'law_id': '003456',
                'law_type': '시행규칙',
                'enact_date': '19960201',
                'revision_date': '20230520',
                'enforcement_date': '20230820',
                'law_no': '제321호',
                'responsible_dept': '소방청',
                'search_date': datetime.now().isoformat()
            }
        },
        {
            'updated': False,
            'law_name': '소방시설 설치 및 관리에 관한 법률',
            'current_revision_date': '20230101',
            'last_revision_date': '20230101',
            'law_info': {
                'name': '소방시설 설치 및 관리에 관한 법률',
                'law_id': '004567',
                'law_type': '법률',
                'enact_date': '20110101',
                'revision_date': '20230101',
                'enforcement_date': '20230701',
                'law_no': '제18000호',
                'responsible_dept': '소방청',
                'search_date': datetime.now().isoformat()
            }
        },
        {
            'updated': False,
            'law_name': '소방시설 설치 및 관리에 관한 법률 시행령',
            'current_revision_date': '20230215',
            'last_revision_date': '20230215',
            'law_info': {
                'name': '소방시설 설치 및 관리에 관한 법률 시행령',
                'law_id': '005679',
                'law_type': '시행령',
                'enact_date': '20110401',
                'revision_date': '20230215',
                'enforcement_date': '20230715',
                'law_no': '제555호',
                'responsible_dept': '소방청',
                'search_date': datetime.now().isoformat()
            }
        },
        {
            'updated': False,
            'law_name': '화재의 예방 및 안전관리에 관한 법률',
            'current_revision_date': '20221201',
            'last_revision_date': '20221201',
            'law_info': {
                'name': '화재의 예방 및 안전관리에 관한 법률',
                'law_id': '006789',
                'law_type': '법률',
                'enact_date': '20021201',
                'revision_date': '20221201',
                'enforcement_date': '20230601',
                'law_no': '제19000호',
                'responsible_dept': '소방청',
                'search_date': datetime.now().isoformat()
            }
        },
        {
            'updated': False,
            'law_name': '화재의 예방 및 안전관리에 관한 법률 시행령',
            'current_revision_date': '20230110',
            'last_revision_date': '20230110',
            'law_info': {
                'name': '화재의 예방 및 안전관리에 관한 법률 시행령',
                'law_id': '007890',
                'law_type': '시행령',
                'enact_date': '20030301',
                'revision_date': '20230110',
                'enforcement_date': '20230610',
                'law_no': '제666호',
                'responsible_dept': '소방청',
                'search_date': datetime.now().isoformat()
            }
        },
        {
            'updated': False,
            'law_name': '화재의 예방 및 안전관리에 관한 법률 시행규칙',
            'current_revision_date': '20230305',
            'last_revision_date': '20230305',
            'law_info': {
                'name': '화재의 예방 및 안전관리에 관한 법률 시행규칙',
                'law_id': '008901',
                'law_type': '시행규칙',
                'enact_date': '20030401',
                'revision_date': '20230305',
                'enforcement_date': '20230705',
                'law_no': '제777호',
                'responsible_dept': '소방청',
                'search_date': datetime.now().isoformat()
            }
        }
    ]


def demo_main():
    """데모 메인 함수"""
    print_header("🔍 법령 정보 메일링 서비스 데모")

    print("\n이 데모는 실제 API 키나 이메일 설정 없이")
    print("프로그램의 동작을 미리 보여드립니다.\n")

    input("Enter 키를 눌러 시작하세요...")

    # 단계 1: 법령 정보 수집 시뮬레이션
    print_step(1, "법령 정보 수집 (시뮬레이션)")

    law_updates = create_mock_law_data()

    print(f"✓ 총 {len(law_updates)}개 법령 확인")

    # 업데이트 통계
    updated_count = sum(1 for law in law_updates if law.get('updated', False))
    no_update_count = len(law_updates) - updated_count

    print(f"  - 업데이트된 법령: {updated_count}개")
    print(f"  - 변경사항 없는 법령: {no_update_count}개")

    # 업데이트된 법령 상세 정보
    if updated_count > 0:
        print("\n📢 업데이트된 법령:")
        for law in law_updates:
            if law.get('updated', False):
                law_info = law.get('law_info', {})
                print(f"  • {law_info.get('name', 'N/A')}")
                print(f"    개정일자: {law.get('current_revision_date', 'N/A')}")
                print(f"    시행일자: {law_info.get('enforcement_date', 'N/A')}")

    input("\n\nEnter 키를 눌러 다음 단계로...")

    # 단계 2: 이메일 본문 생성
    print_step(2, "이메일 본문 생성")

    sender = EmailSender(
        smtp_server="smtp.demo.com",
        smtp_port=587,
        sender_email="demo@example.com",
        sender_password="demo_password"
    )

    html_content = sender.create_law_update_email(law_updates)

    print(f"✓ HTML 이메일 본문 생성 완료")
    print(f"  - 총 길이: {len(html_content):,}자")
    print(f"  - 형식: HTML (CSS 포함)")

    # HTML 미리보기 파일 저장
    preview_file = os.path.join(os.path.dirname(__file__), 'email_preview.html')
    with open(preview_file, 'w', encoding='utf-8') as f:
        f.write(html_content)

    print(f"  - 미리보기 파일: {preview_file}")

    input("\n\nEnter 키를 눌러 다음 단계로...")

    # 단계 3: 이메일 미리보기
    print_step(3, "이메일 미리보기")

    print("생성된 이메일 HTML을 브라우저에서 열겠습니다...\n")

    try:
        # 브라우저에서 HTML 파일 열기
        webbrowser.open('file://' + os.path.abspath(preview_file))
        print("✓ 브라우저에서 이메일 미리보기가 열렸습니다!")
    except Exception as e:
        print(f"⚠ 브라우저 자동 열기 실패: {str(e)}")
        print(f"수동으로 파일을 여세요: {preview_file}")

    input("\n\nEnter 키를 눌러 다음 단계로...")

    # 단계 4: 실제 사용 방법 안내
    print_step(4, "실제 사용 방법")

    print("""
실제로 사용하려면 다음 단계를 따라주세요:

1️⃣  국가법령정보센터 오픈API 키 발급
   - https://open.law.go.kr 접속
   - 회원가입 및 로그인
   - 오픈API 신청
   - 1-2일 후 승인 및 API 키 발급

2️⃣  설정 파일 작성
   $ cp config.yaml.example config.yaml
   $ nano config.yaml  # 또는 다른 텍스트 에디터

   다음 정보 입력:
   - API 키
   - 이메일 SMTP 설정
   - 수신자 이메일 주소

3️⃣  Gmail 사용 시 앱 비밀번호 생성
   - Google 계정 설정
   - 2단계 인증 활성화
   - 앱 비밀번호 생성

4️⃣  테스트 실행
   $ python src/main.py --once --no-email

5️⃣  실제 실행
   $ python src/main.py --once

6️⃣  자동 스케줄링
   $ python src/main.py --schedule

자세한 내용은 SETUP_GUIDE.md를 참조하세요.
""")

    print_header("데모 완료")
    print(f"""
✓ 데모를 완료했습니다!

생성된 파일:
- email_preview.html (이메일 미리보기)

다음 단계:
1. SETUP_GUIDE.md 읽기
2. API 키 발급
3. config.yaml 설정
4. 실제 프로그램 실행

문의사항이나 문제가 있으면 이슈를 등록해주세요.
""")


if __name__ == '__main__':
    try:
        demo_main()
    except KeyboardInterrupt:
        print("\n\n데모가 중단되었습니다.")
        sys.exit(0)
    except Exception as e:
        print(f"\n\n오류 발생: {str(e)}")
        import traceback
        traceback.print_exc()
        sys.exit(1)
