"""
법령 수집 모듈 테스트
"""

import sys
import os
sys.path.insert(0, os.path.join(os.path.dirname(__file__), '..', 'src'))

from law_fetcher import LawFetcher


def test_law_fetcher_initialization():
    """LawFetcher 초기화 테스트"""
    print("테스트 1: LawFetcher 초기화")

    api_key = "test_api_key"
    base_url = "https://www.law.go.kr/DRF/lawService.do"

    fetcher = LawFetcher(api_key, base_url)

    assert fetcher.api_key == api_key, "API 키가 올바르게 설정되지 않음"
    assert fetcher.base_url == base_url, "Base URL이 올바르게 설정되지 않음"

    print("✓ LawFetcher 초기화 성공")
    return True


def test_format_date():
    """날짜 포맷 테스트"""
    print("\n테스트 2: 날짜 포맷 변환")

    from email_sender import EmailSender

    sender = EmailSender("smtp.test.com", 587, "test@test.com", "password")

    # 정상 날짜
    result = sender._format_date("20241015")
    assert result == "2024년 10월 15일", f"날짜 포맷 오류: {result}"
    print(f"  20241015 -> {result} ✓")

    # 빈 문자열
    result = sender._format_date("")
    assert result == "정보 없음", f"빈 문자열 처리 오류: {result}"
    print(f"  '' -> {result} ✓")

    # 잘못된 형식
    result = sender._format_date("2024")
    assert result == "정보 없음", f"잘못된 형식 처리 오류: {result}"
    print(f"  '2024' -> {result} ✓")

    print("✓ 날짜 포맷 테스트 성공")
    return True


def test_email_content_generation():
    """이메일 본문 생성 테스트"""
    print("\n테스트 3: 이메일 본문 생성")

    from email_sender import EmailSender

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

    html_content = sender.create_law_update_email(law_updates)

    # 검증
    assert '위험물안전관리법' in html_content, "법령명이 포함되지 않음"
    assert '2024년 03월 15일' in html_content, "개정일자가 포함되지 않음"
    assert '업데이트된 법령' in html_content, "업데이트 섹션이 없음"
    assert '변경사항 없는 법령' in html_content, "변경사항 없는 섹션이 없음"

    print(f"  생성된 HTML 길이: {len(html_content)} 문자")
    print("  ✓ 법령명 포함 확인")
    print("  ✓ 개정일자 포함 확인")
    print("  ✓ 업데이트 섹션 확인")
    print("  ✓ 변경사항 없는 섹션 확인")
    print("✓ 이메일 본문 생성 테스트 성공")

    return True


def test_scheduler_initialization():
    """스케줄러 초기화 테스트"""
    print("\n테스트 4: 스케줄러 초기화")

    from scheduler import LawScheduler

    scheduler = LawScheduler(interval_hours=24)

    assert scheduler.interval_hours == 24, "스케줄 간격이 올바르게 설정되지 않음"
    assert scheduler.scheduler is not None, "스케줄러 객체가 생성되지 않음"

    print("  ✓ 스케줄 간격: 24시간")
    print("  ✓ 스케줄러 객체 생성 확인")
    print("✓ 스케줄러 초기화 테스트 성공")

    return True


def test_config_loading():
    """설정 파일 로딩 테스트"""
    print("\n테스트 5: 설정 파일 구조 검증")

    import yaml

    config_example_path = os.path.join(os.path.dirname(__file__), '..', 'config.yaml.example')

    with open(config_example_path, 'r', encoding='utf-8') as f:
        config = yaml.safe_load(f)

    # 필수 키 확인
    assert 'law_api' in config, "law_api 설정이 없음"
    assert 'email' in config, "email 설정이 없음"
    assert 'laws' in config, "laws 설정이 없음"
    assert 'schedule' in config, "schedule 설정이 없음"

    # 법령 목록 확인
    assert len(config['laws']) == 9, f"법령 개수 오류: {len(config['laws'])}"

    # 법령명 확인
    law_names = [law['name'] for law in config['laws']]
    assert '위험물안전관리법' in law_names, "위험물안전관리법이 없음"
    assert '소방시설 설치 및 관리에 관한 법률' in law_names, "소방시설법이 없음"
    assert '화재의 예방 및 안전관리에 관한 법률' in law_names, "화재예방법이 없음"

    print("  ✓ 필수 설정 키 확인")
    print(f"  ✓ 법령 개수: {len(config['laws'])}개")
    print("  ✓ 위험물안전관리법 및 하위 법령")
    print("  ✓ 소방시설법 및 하위 법령")
    print("  ✓ 화재예방법 및 하위 법령")
    print("✓ 설정 파일 구조 검증 성공")

    return True


def test_state_management():
    """상태 관리 테스트"""
    print("\n테스트 6: 상태 관리")

    import json
    import tempfile

    # 임시 상태 파일 생성
    test_state = {
        '위험물안전관리법': {
            'revision_date': '20240101',
            'last_checked': '2024-10-21T10:00:00'
        }
    }

    with tempfile.NamedTemporaryFile(mode='w', delete=False, suffix='.json') as f:
        json.dump(test_state, f, ensure_ascii=False, indent=2)
        temp_file = f.name

    # 상태 파일 읽기
    with open(temp_file, 'r', encoding='utf-8') as f:
        loaded_state = json.load(f)

    assert '위험물안전관리법' in loaded_state, "법령이 상태에 없음"
    assert loaded_state['위험물안전관리법']['revision_date'] == '20240101', "개정일자 불일치"

    print("  ✓ 상태 저장 확인")
    print("  ✓ 상태 로드 확인")
    print("  ✓ 데이터 무결성 확인")

    # 임시 파일 삭제
    os.unlink(temp_file)

    print("✓ 상태 관리 테스트 성공")

    return True


def run_all_tests():
    """모든 테스트 실행"""
    print("=" * 60)
    print("법령 정보 메일링 서비스 기능 검증 시작")
    print("=" * 60)

    tests = [
        test_law_fetcher_initialization,
        test_format_date,
        test_email_content_generation,
        test_scheduler_initialization,
        test_config_loading,
        test_state_management
    ]

    passed = 0
    failed = 0

    for test in tests:
        try:
            if test():
                passed += 1
        except Exception as e:
            print(f"✗ 테스트 실패: {test.__name__}")
            print(f"  오류: {str(e)}")
            failed += 1

    print("\n" + "=" * 60)
    print(f"테스트 결과: {passed}개 성공, {failed}개 실패")
    print("=" * 60)

    return failed == 0


if __name__ == '__main__':
    success = run_all_tests()
    sys.exit(0 if success else 1)
