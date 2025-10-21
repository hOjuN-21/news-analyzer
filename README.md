# 법령 정보 메일링 서비스

국가법령정보센터 오픈API를 활용하여 특정 법령의 최신 개정 정보를 확인하고 이메일로 알림을 받는 서비스입니다.

## 🎬 데모 (미리보기)

API 키나 이메일 설정 없이 프로그램이 어떻게 동작하는지 미리 볼 수 있습니다!

```bash
# 인터랙티브 데모 실행
python demo.py

# 또는 이메일 미리보기만 빠르게 생성
python generate_preview.py
```

생성된 `email_preview.html` 파일을 브라우저에서 열어보세요.

## 주요 기능

- 국가법령정보센터 오픈API를 통한 법령 정보 수집
- 다음 법령 및 하위 법령 모니터링:
  - 위험물안전관리법 및 하위 법령
  - 소방시설법 및 하위 법령
  - 화재예방법 및 하위 법령
- 주기적인 법령 변경사항 확인
- 이메일 알림 발송

## 설치 방법

```bash
pip install -r requirements.txt
```

## 설정

1. `config.yaml.example` 파일을 `config.yaml`로 복사
2. 국가법령정보센터 오픈API 키 발급 (https://open.law.go.kr)
3. `config.yaml`에 API 키와 이메일 설정 입력

```yaml
law_api:
  api_key: "YOUR_API_KEY_HERE"
  base_url: "https://www.law.go.kr/DRF/lawService.do"

email:
  smtp_server: "smtp.gmail.com"
  smtp_port: 587
  sender_email: "your-email@gmail.com"
  sender_password: "your-app-password"
  recipient_emails:
    - "recipient1@example.com"
    - "recipient2@example.com"

laws:
  - name: "위험물안전관리법"
  - name: "위험물안전관리법 시행령"
  - name: "위험물안전관리법 시행규칙"
  - name: "소방시설 설치 및 관리에 관한 법률"
  - name: "소방시설 설치 및 관리에 관한 법률 시행령"
  - name: "소방시설 설치 및 관리에 관한 법률 시행규칙"
  - name: "화재의 예방 및 안전관리에 관한 법률"
  - name: "화재의 예방 및 안전관리에 관한 법률 시행령"
  - name: "화재의 예방 및 안전관리에 관한 법률 시행규칙"

schedule:
  check_interval_hours: 24  # 24시간마다 확인
```

## 사용 방법

```bash
# 한 번 실행
python src/main.py --once

# 스케줄러로 주기적 실행
python src/main.py --schedule

# 특정 법령만 확인
python src/main.py --law "위험물안전관리법"
```

## API 키 발급 방법

1. https://open.law.go.kr 접속
2. 회원가입 및 로그인
3. 오픈API 신청
4. 승인 후 발급받은 API 키를 config.yaml에 입력

## 주의사항

- Gmail을 사용할 경우 앱 비밀번호를 생성하여 사용해야 합니다
- API 호출 제한이 있을 수 있으니 과도한 호출은 피해주세요
