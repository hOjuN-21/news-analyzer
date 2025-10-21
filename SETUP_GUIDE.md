# 법령 정보 메일링 서비스 설정 가이드

## 1. 국가법령정보센터 오픈API 키 발급

### 1.1 회원가입 및 로그인
1. https://open.law.go.kr 접속
2. 회원가입 (기존 회원인 경우 로그인)

### 1.2 오픈API 신청
1. 로그인 후 "오픈API" 메뉴 클릭
2. "오픈API 신청" 클릭
3. 신청서 작성
   - 활용 목적: 법령 정보 모니터링 및 알림 서비스
   - 활용 분야: 개인/기업 법령 준수 관리
4. 신청서 제출

### 1.3 승인 및 API 키 확인
- 보통 1-2일 내 승인
- 승인 후 "마이페이지" > "오픈API 관리"에서 API 키 확인
- API 키는 `OC` 파라미터로 사용됩니다

## 2. Gmail 앱 비밀번호 생성 (Gmail 사용 시)

### 2.1 2단계 인증 활성화
1. Google 계정 설정 (https://myaccount.google.com)
2. "보안" 메뉴
3. "2단계 인증" 설정

### 2.2 앱 비밀번호 생성
1. Google 계정 보안 설정
2. "앱 비밀번호" 검색
3. 앱 선택: "메일"
4. 기기 선택: "기타 (맞춤 이름)"
   - 이름: "법령정보서비스" 등
5. 생성된 16자리 비밀번호 복사
6. config.yaml의 `sender_password`에 입력

## 3. 설정 파일 구성

### 3.1 config.yaml 파일 생성
```bash
cp config.yaml.example config.yaml
```

### 3.2 설정 값 입력

#### API 설정
```yaml
law_api:
  api_key: "YOUR_API_KEY_HERE"  # 발급받은 API 키
  base_url: "https://www.law.go.kr/DRF/lawService.do"
```

#### 이메일 설정
```yaml
email:
  smtp_server: "smtp.gmail.com"
  smtp_port: 587
  sender_email: "your-email@gmail.com"  # 발신자 이메일
  sender_password: "abcd efgh ijkl mnop"  # Gmail 앱 비밀번호
  recipient_emails:
    - "recipient1@example.com"  # 수신자 이메일들
    - "recipient2@example.com"
```

#### 법령 목록 (필요에 따라 추가/삭제)
```yaml
laws:
  - name: "위험물안전관리법"
  - name: "위험물안전관리법 시행령"
  - name: "위험물안전관리법 시행규칙"
  # ... 추가 법령
```

#### 스케줄 설정
```yaml
schedule:
  check_interval_hours: 24  # 확인 주기 (시간)
```

## 4. 의존성 설치

```bash
pip install -r requirements.txt
```

## 5. 테스트 실행

### 5.1 특정 법령 조회 테스트
```bash
python src/main.py --law "위험물안전관리법" --no-email
```

### 5.2 이메일 발송 없이 전체 확인
```bash
python src/main.py --once --no-email
```

### 5.3 이메일 발송 테스트
```bash
python src/main.py --once
```

## 6. 실행 방법

### 6.1 일회성 실행
```bash
python src/main.py --once
```

### 6.2 스케줄러로 주기적 실행
```bash
python src/main.py --schedule
```

이 명령어는 즉시 한 번 실행한 후, 설정된 주기(기본 24시간)마다 자동으로 실행됩니다.
종료하려면 `Ctrl+C`를 누르세요.

## 7. 백그라운드 실행 (Linux/Mac)

### 7.1 nohup 사용
```bash
nohup python src/main.py --schedule > law_monitor.log 2>&1 &
```

### 7.2 systemd 서비스 등록 (권장)

`/etc/systemd/system/law-monitor.service` 파일 생성:

```ini
[Unit]
Description=Law Information Monitoring Service
After=network.target

[Service]
Type=simple
User=your-username
WorkingDirectory=/path/to/news-analyzer
ExecStart=/usr/bin/python3 /path/to/news-analyzer/src/main.py --schedule
Restart=always
RestartSec=10

[Install]
WantedBy=multi-user.target
```

서비스 실행:
```bash
sudo systemctl daemon-reload
sudo systemctl enable law-monitor.service
sudo systemctl start law-monitor.service
sudo systemctl status law-monitor.service
```

## 8. 문제 해결

### 8.1 API 키 오류
- API 키가 올바른지 확인
- 오픈API 신청이 승인되었는지 확인

### 8.2 이메일 발송 실패
- Gmail 앱 비밀번호가 올바른지 확인
- 2단계 인증이 활성화되어 있는지 확인
- SMTP 서버와 포트 확인

### 8.3 법령 검색 실패
- 법령명이 정확한지 확인
- 네트워크 연결 확인
- API 호출 제한 확인

## 9. 주의사항

- config.yaml 파일에는 민감한 정보가 포함되어 있으므로 Git에 커밋하지 마세요
- API 호출 제한이 있을 수 있으니 너무 자주 호출하지 마세요
- 법령명은 정확히 입력해야 합니다 (공백, 띄어쓰기 주의)
