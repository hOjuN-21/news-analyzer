"""
이메일 발송 모듈
"""

import smtplib
from email.mime.text import MIMEText
from email.mime.multipart import MIMEMultipart
from typing import List, Dict
from datetime import datetime
import logging

logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)


class EmailSender:
    """이메일 발송 클래스"""

    def __init__(self, smtp_server: str, smtp_port: int, sender_email: str, sender_password: str):
        """
        Args:
            smtp_server: SMTP 서버 주소
            smtp_port: SMTP 포트
            sender_email: 발신자 이메일
            sender_password: 발신자 비밀번호
        """
        self.smtp_server = smtp_server
        self.smtp_port = smtp_port
        self.sender_email = sender_email
        self.sender_password = sender_password

    def create_law_update_email(self, law_updates: List[Dict]) -> str:
        """
        법령 업데이트 정보를 HTML 이메일 본문으로 생성

        Args:
            law_updates: 법령 업데이트 정보 리스트

        Returns:
            HTML 형식의 이메일 본문
        """
        html_content = """
        <html>
        <head>
            <style>
                body { font-family: Arial, sans-serif; line-height: 1.6; color: #333; }
                h1 { color: #2c3e50; border-bottom: 3px solid #3498db; padding-bottom: 10px; }
                h2 { color: #34495e; margin-top: 30px; }
                .law-item {
                    background-color: #f8f9fa;
                    padding: 15px;
                    margin: 15px 0;
                    border-left: 4px solid #3498db;
                    border-radius: 4px;
                }
                .law-name { font-size: 18px; font-weight: bold; color: #2c3e50; }
                .law-info { margin: 8px 0; }
                .label { font-weight: bold; color: #555; }
                .value { color: #2c3e50; }
                .updated { color: #e74c3c; font-weight: bold; }
                .no-update { color: #27ae60; }
                .footer {
                    margin-top: 40px;
                    padding-top: 20px;
                    border-top: 1px solid #ddd;
                    color: #7f8c8d;
                    font-size: 12px;
                }
            </style>
        </head>
        <body>
            <h1>📋 법령 정보 업데이트 알림</h1>
            <p>국가법령정보센터에서 확인한 법령 정보입니다.</p>
            <p><strong>확인 일시:</strong> {check_date}</p>
        """.format(check_date=datetime.now().strftime('%Y년 %m월 %d일 %H:%M:%S'))

        # 업데이트된 법령과 업데이트 없는 법령 분리
        updated_laws = [law for law in law_updates if law.get('updated', False)]
        no_update_laws = [law for law in law_updates if not law.get('updated', False)]

        # 업데이트된 법령이 있는 경우
        if updated_laws:
            html_content += """
            <h2>🔔 업데이트된 법령 ({count}건)</h2>
            """.format(count=len(updated_laws))

            for law in updated_laws:
                law_info = law.get('law_info', {})
                html_content += """
                <div class="law-item">
                    <div class="law-name">{name}</div>
                    <div class="law-info">
                        <span class="label">개정일자:</span>
                        <span class="value updated">{revision_date}</span>
                    </div>
                    <div class="law-info">
                        <span class="label">시행일자:</span>
                        <span class="value">{enforcement_date}</span>
                    </div>
                    <div class="law-info">
                        <span class="label">공포번호:</span>
                        <span class="value">{law_no}</span>
                    </div>
                    <div class="law-info">
                        <span class="label">법령ID:</span>
                        <span class="value">{law_id}</span>
                    </div>
                </div>
                """.format(
                    name=law_info.get('name', '정보 없음'),
                    revision_date=self._format_date(law_info.get('revision_date', '')),
                    enforcement_date=self._format_date(law_info.get('enforcement_date', '')),
                    law_no=law_info.get('law_no', '정보 없음'),
                    law_id=law_info.get('law_id', '정보 없음')
                )

        # 업데이트 없는 법령
        if no_update_laws:
            html_content += """
            <h2>✅ 변경사항 없는 법령 ({count}건)</h2>
            """.format(count=len(no_update_laws))

            for law in no_update_laws:
                law_info = law.get('law_info', {})
                html_content += """
                <div class="law-item">
                    <div class="law-name">{name}</div>
                    <div class="law-info">
                        <span class="label">최종 개정일자:</span>
                        <span class="value no-update">{revision_date}</span>
                    </div>
                </div>
                """.format(
                    name=law_info.get('name', '정보 없음'),
                    revision_date=self._format_date(law_info.get('revision_date', ''))
                )

        html_content += """
            <div class="footer">
                <p>본 이메일은 법령 정보 자동 알림 서비스입니다.</p>
                <p>법령 정보 출처: 국가법령정보센터 (https://www.law.go.kr)</p>
            </div>
        </body>
        </html>
        """

        return html_content

    def _format_date(self, date_str: str) -> str:
        """
        날짜 문자열을 읽기 쉬운 형식으로 변환

        Args:
            date_str: YYYYMMDD 형식의 날짜 문자열

        Returns:
            YYYY년 MM월 DD일 형식의 문자열
        """
        if not date_str or len(date_str) != 8:
            return '정보 없음'

        try:
            year = date_str[:4]
            month = date_str[4:6]
            day = date_str[6:8]
            return f"{year}년 {month}월 {day}일"
        except:
            return date_str

    def send_email(self, recipient_emails: List[str], subject: str, html_content: str) -> bool:
        """
        이메일 발송

        Args:
            recipient_emails: 수신자 이메일 리스트
            subject: 이메일 제목
            html_content: HTML 형식의 이메일 본문

        Returns:
            발송 성공 여부
        """
        try:
            # 이메일 메시지 생성
            message = MIMEMultipart('alternative')
            message['Subject'] = subject
            message['From'] = self.sender_email
            message['To'] = ', '.join(recipient_emails)

            # HTML 본문 추가
            html_part = MIMEText(html_content, 'html', 'utf-8')
            message.attach(html_part)

            # SMTP 서버 연결 및 발송
            logger.info(f"SMTP 서버 연결 중: {self.smtp_server}:{self.smtp_port}")
            with smtplib.SMTP(self.smtp_server, self.smtp_port) as server:
                server.starttls()
                server.login(self.sender_email, self.sender_password)
                server.send_message(message)

            logger.info(f"이메일 발송 완료: {len(recipient_emails)}명")
            return True

        except smtplib.SMTPAuthenticationError:
            logger.error("SMTP 인증 실패: 이메일 또는 비밀번호를 확인하세요")
            return False
        except smtplib.SMTPException as e:
            logger.error(f"SMTP 오류: {str(e)}")
            return False
        except Exception as e:
            logger.error(f"이메일 발송 실패: {str(e)}")
            return False

    def send_law_updates(self, recipient_emails: List[str], law_updates: List[Dict]) -> bool:
        """
        법령 업데이트 정보를 이메일로 발송

        Args:
            recipient_emails: 수신자 이메일 리스트
            law_updates: 법령 업데이트 정보 리스트

        Returns:
            발송 성공 여부
        """
        # 업데이트된 법령 수 확인
        updated_count = sum(1 for law in law_updates if law.get('updated', False))

        # 이메일 제목 생성
        if updated_count > 0:
            subject = f"[법령 업데이트] {updated_count}건의 법령이 개정되었습니다 - {datetime.now().strftime('%Y.%m.%d')}"
        else:
            subject = f"[법령 정보] 변경사항 없음 - {datetime.now().strftime('%Y.%m.%d')}"

        # HTML 본문 생성
        html_content = self.create_law_update_email(law_updates)

        # 이메일 발송
        return self.send_email(recipient_emails, subject, html_content)
