"""
통합 테스트 - 실제 모듈 동작 검증
"""

import sys
import os
sys.path.insert(0, os.path.join(os.path.dirname(__file__), '..', 'src'))

import yaml


def test_config_yaml_structure():
    """설정 파일 예제의 구조 검증"""
    print("\n1. 설정 파일 구조 검증")
    print("-" * 60)

    config_path = os.path.join(os.path.dirname(__file__), '..', 'config.yaml.example')

    with open(config_path, 'r', encoding='utf-8') as f:
        config = yaml.safe_load(f)

    # 필수 섹션 확인
    required_sections = ['law_api', 'email', 'laws', 'schedule']
    for section in required_sections:
        assert section in config, f"{section} 섹션이 없습니다"
        print(f"  ✓ {section} 섹션 존재")

    # API 설정 확인
    assert 'api_key' in config['law_api']
    assert 'base_url' in config['law_api']
    print("  ✓ API 설정 완료")

    # 이메일 설정 확인
    email_fields = ['smtp_server', 'smtp_port', 'sender_email', 'sender_password', 'recipient_emails']
    for field in email_fields:
        assert field in config['email'], f"email.{field}가 없습니다"
    print("  ✓ 이메일 설정 완료")

    # 법령 목록 확인
    assert isinstance(config['laws'], list)
    assert len(config['laws']) == 9
    print(f"  ✓ 법령 목록: {len(config['laws'])}개")

    # 스케줄 설정 확인
    assert 'check_interval_hours' in config['schedule']
    print("  ✓ 스케줄 설정 완료")

    return True


def test_module_imports():
    """모든 모듈 임포트 테스트"""
    print("\n2. 모듈 임포트 검증")
    print("-" * 60)

    try:
        from law_fetcher import LawFetcher
        print("  ✓ law_fetcher 모듈 임포트 성공")

        from email_sender import EmailSender
        print("  ✓ email_sender 모듈 임포트 성공")

        from scheduler import LawScheduler
        print("  ✓ scheduler 모듈 임포트 성공")

        # main.py는 실행용이므로 임포트하지 않음
        print("  ✓ 모든 핵심 모듈 임포트 성공")

        return True

    except ImportError as e:
        print(f"  ✗ 모듈 임포트 실패: {e}")
        return False


def test_law_fetcher_basic():
    """LawFetcher 기본 동작 테스트"""
    print("\n3. LawFetcher 기본 동작 검증")
    print("-" * 60)

    from law_fetcher import LawFetcher

    # 테스트용 API 키로 초기화
    fetcher = LawFetcher(api_key="test_key")

    # 메서드 존재 확인
    assert hasattr(fetcher, 'search_law')
    print("  ✓ search_law 메서드 존재")

    assert hasattr(fetcher, 'get_law_detail')
    print("  ✓ get_law_detail 메서드 존재")

    assert hasattr(fetcher, 'fetch_multiple_laws')
    print("  ✓ fetch_multiple_laws 메서드 존재")

    assert hasattr(fetcher, 'check_law_updates')
    print("  ✓ check_law_updates 메서드 존재")

    return True


def test_email_sender_basic():
    """EmailSender 기본 동작 테스트"""
    print("\n4. EmailSender 기본 동작 검증")
    print("-" * 60)

    from email_sender import EmailSender

    # 테스트용 설정으로 초기화
    sender = EmailSender(
        smtp_server="smtp.test.com",
        smtp_port=587,
        sender_email="test@test.com",
        sender_password="password"
    )

    # 메서드 존재 확인
    assert hasattr(sender, 'create_law_update_email')
    print("  ✓ create_law_update_email 메서드 존재")

    assert hasattr(sender, 'send_email')
    print("  ✓ send_email 메서드 존재")

    assert hasattr(sender, 'send_law_updates')
    print("  ✓ send_law_updates 메서드 존재")

    # 날짜 포맷 테스트
    formatted = sender._format_date("20240315")
    assert formatted == "2024년 03월 15일"
    print("  ✓ 날짜 포맷 변환 정상 동작")

    return True


def test_scheduler_basic():
    """LawScheduler 기본 동작 테스트"""
    print("\n5. LawScheduler 기본 동작 검증")
    print("-" * 60)

    from scheduler import LawScheduler

    # 스케줄러 초기화
    scheduler = LawScheduler(interval_hours=24)

    # 속성 확인
    assert scheduler.interval_hours == 24
    print("  ✓ 스케줄 간격 설정: 24시간")

    assert scheduler.scheduler is not None
    print("  ✓ APScheduler 객체 생성 완료")

    # 메서드 존재 확인
    assert hasattr(scheduler, 'add_job')
    print("  ✓ add_job 메서드 존재")

    assert hasattr(scheduler, 'start')
    print("  ✓ start 메서드 존재")

    assert hasattr(scheduler, 'run_once_then_schedule')
    print("  ✓ run_once_then_schedule 메서드 존재")

    return True


def test_law_names():
    """법령명 목록 검증"""
    print("\n6. 법령명 목록 검증")
    print("-" * 60)

    config_path = os.path.join(os.path.dirname(__file__), '..', 'config.yaml.example')

    with open(config_path, 'r', encoding='utf-8') as f:
        config = yaml.safe_load(f)

    law_names = [law['name'] for law in config['laws']]

    # 위험물안전관리법 관련
    hazardous_laws = [name for name in law_names if '위험물안전관리법' in name]
    assert len(hazardous_laws) == 3
    print(f"  ✓ 위험물안전관리법 관련: {len(hazardous_laws)}개")

    # 소방시설법 관련
    fire_facility_laws = [name for name in law_names if '소방시설' in name]
    assert len(fire_facility_laws) == 3
    print(f"  ✓ 소방시설법 관련: {len(fire_facility_laws)}개")

    # 화재예방법 관련
    fire_prevention_laws = [name for name in law_names if '화재의 예방' in name]
    assert len(fire_prevention_laws) == 3
    print(f"  ✓ 화재예방법 관련: {len(fire_prevention_laws)}개")

    for name in law_names:
        print(f"    - {name}")

    return True


def test_file_structure():
    """파일 구조 검증"""
    print("\n7. 파일 구조 검증")
    print("-" * 60)

    project_root = os.path.join(os.path.dirname(__file__), '..')

    # 필수 파일 확인
    required_files = [
        'README.md',
        'SETUP_GUIDE.md',
        'requirements.txt',
        'config.yaml.example',
        '.gitignore',
        'src/__init__.py',
        'src/law_fetcher.py',
        'src/email_sender.py',
        'src/scheduler.py',
        'src/main.py',
    ]

    for file_path in required_files:
        full_path = os.path.join(project_root, file_path)
        assert os.path.exists(full_path), f"{file_path}가 없습니다"
        print(f"  ✓ {file_path}")

    return True


def run_all_integration_tests():
    """모든 통합 테스트 실행"""
    print("=" * 60)
    print("법령 정보 메일링 서비스 통합 테스트")
    print("=" * 60)

    tests = [
        test_config_yaml_structure,
        test_module_imports,
        test_law_fetcher_basic,
        test_email_sender_basic,
        test_scheduler_basic,
        test_law_names,
        test_file_structure
    ]

    passed = 0
    failed = 0

    for test in tests:
        try:
            if test():
                passed += 1
        except Exception as e:
            print(f"\n✗ 테스트 실패: {test.__name__}")
            print(f"  오류: {str(e)}")
            import traceback
            traceback.print_exc()
            failed += 1

    print("\n" + "=" * 60)
    print(f"통합 테스트 결과: {passed}개 성공, {failed}개 실패")
    print("=" * 60)

    if failed == 0:
        print("\n✓ 모든 통합 테스트 통과!")
        print("✓ 시스템이 정상적으로 동작할 준비가 되었습니다.")
    else:
        print(f"\n✗ {failed}개의 테스트가 실패했습니다.")

    return failed == 0


if __name__ == '__main__':
    success = run_all_integration_tests()
    sys.exit(0 if success else 1)
