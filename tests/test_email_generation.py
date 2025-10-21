"""
이메일 생성 디버그 테스트
"""

import sys
import os
sys.path.insert(0, os.path.join(os.path.dirname(__file__), '..', 'src'))

from email_sender import EmailSender


def test_email_generation():
    """이메일 HTML 생성 테스트"""
    print("이메일 본문 생성 디버그 테스트\n")

    sender = EmailSender("smtp.test.com", 587, "test@test.com", "password")

    # 테스트 데이터
    law_updates = [
        {
            'updated': True,
            'law_name': '위험물안전관리법',
            'law_info': {
                'name': '위험물안전관리법',
                'law_id': '001234',
                'revision_date': '20240315',
                'enforcement_date': '20240915',
                'law_no': '제19876호'
            }
        },
        {
            'updated': False,
            'law_name': '소방시설법',
            'law_info': {
                'name': '소방시설 설치 및 관리에 관한 법률',
                'law_id': '005678',
                'revision_date': '20230101',
                'enforcement_date': '20230701',
                'law_no': '제18000호'
            }
        }
    ]

    try:
        html_content = sender.create_law_update_email(law_updates)
        print("✓ HTML 생성 성공")
        print(f"  HTML 길이: {len(html_content)} 문자")

        # 주요 내용 확인
        checks = [
            ('위험물안전관리법', '법령명'),
            ('2024년 03월 15일', '개정일자'),
            ('업데이트된 법령', '업데이트 섹션'),
            ('변경사항 없는 법령', '변경사항 없는 섹션'),
            ('<html>', 'HTML 태그'),
            ('font-family', 'CSS 스타일')
        ]

        print("\n내용 검증:")
        all_passed = True
        for content, desc in checks:
            if content in html_content:
                print(f"  ✓ {desc} 포함 확인")
            else:
                print(f"  ✗ {desc} 누락!")
                all_passed = False

        # HTML 일부 출력
        print("\nHTML 샘플 (처음 500자):")
        print("-" * 60)
        print(html_content[:500])
        print("-" * 60)

        if all_passed:
            print("\n✓ 모든 검증 통과!")
            return True
        else:
            print("\n✗ 일부 검증 실패")
            return False

    except Exception as e:
        print(f"✗ 오류 발생: {type(e).__name__}: {str(e)}")
        import traceback
        traceback.print_exc()
        return False


if __name__ == '__main__':
    success = test_email_generation()
    sys.exit(0 if success else 1)
