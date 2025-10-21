"""
이메일 미리보기 HTML 생성 (자동 실행용)
"""

import sys
import os
sys.path.insert(0, os.path.join(os.path.dirname(__file__), 'src'))

from email_sender import EmailSender
from datetime import datetime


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
            'law_info': {
                'name': '위험물안전관리법 시행령',
                'law_id': '002345',
                'revision_date': '20230615',
                'enforcement_date': '20230915',
                'law_no': '제789호'
            }
        },
        {
            'updated': False,
            'law_name': '위험물안전관리법 시행규칙',
            'law_info': {
                'name': '위험물안전관리법 시행규칙',
                'law_id': '003456',
                'revision_date': '20230520',
                'enforcement_date': '20230820',
                'law_no': '제321호'
            }
        },
        {
            'updated': False,
            'law_name': '소방시설 설치 및 관리에 관한 법률',
            'law_info': {
                'name': '소방시설 설치 및 관리에 관한 법률',
                'law_id': '004567',
                'revision_date': '20230101',
                'enforcement_date': '20230701',
                'law_no': '제18000호'
            }
        },
        {
            'updated': False,
            'law_name': '소방시설 설치 및 관리에 관한 법률 시행령',
            'law_info': {
                'name': '소방시설 설치 및 관리에 관한 법률 시행령',
                'law_id': '005679',
                'revision_date': '20230215',
                'enforcement_date': '20230715',
                'law_no': '제555호'
            }
        },
        {
            'updated': False,
            'law_name': '화재의 예방 및 안전관리에 관한 법률',
            'law_info': {
                'name': '화재의 예방 및 안전관리에 관한 법률',
                'law_id': '006789',
                'revision_date': '20221201',
                'enforcement_date': '20230601',
                'law_no': '제19000호'
            }
        },
        {
            'updated': False,
            'law_name': '화재의 예방 및 안전관리에 관한 법률 시행령',
            'law_info': {
                'name': '화재의 예방 및 안전관리에 관한 법률 시행령',
                'law_id': '007890',
                'revision_date': '20230110',
                'enforcement_date': '20230610',
                'law_no': '제666호'
            }
        },
        {
            'updated': False,
            'law_name': '화재의 예방 및 안전관리에 관한 법률 시행규칙',
            'law_info': {
                'name': '화재의 예방 및 안전관리에 관한 법률 시행규칙',
                'law_id': '008901',
                'revision_date': '20230305',
                'enforcement_date': '20230705',
                'law_no': '제777호'
            }
        }
    ]


def main():
    """미리보기 HTML 생성"""
    print("이메일 미리보기 HTML 생성 중...")

    # EmailSender 초기화
    sender = EmailSender(
        smtp_server="smtp.demo.com",
        smtp_port=587,
        sender_email="demo@example.com",
        sender_password="demo_password"
    )

    # 목 데이터 생성
    law_updates = create_mock_law_data()

    # HTML 생성
    html_content = sender.create_law_update_email(law_updates)

    # 파일 저장
    output_file = os.path.join(os.path.dirname(__file__), 'email_preview.html')
    with open(output_file, 'w', encoding='utf-8') as f:
        f.write(html_content)

    print(f"✓ 미리보기 파일 생성 완료: {output_file}")
    print(f"  - HTML 길이: {len(html_content):,}자")
    print(f"  - 업데이트된 법령: {sum(1 for law in law_updates if law.get('updated', False))}개")
    print(f"  - 전체 법령: {len(law_updates)}개")

    return output_file


if __name__ == '__main__':
    try:
        output_file = main()
        print(f"\n브라우저에서 {output_file}을 열어보세요!")
    except Exception as e:
        print(f"오류 발생: {str(e)}")
        import traceback
        traceback.print_exc()
        sys.exit(1)
