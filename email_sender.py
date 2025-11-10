import smtplib
from email.mime.multipart import MIMEMultipart
from email.mime.text import MIMEText
from typing import List
from datetime import datetime


class EmailSender:
    """이메일 발송 클래스"""

    def __init__(self, smtp_server: str, smtp_port: int, sender_email: str, sender_password: str):
        """
        Args:
            smtp_server: SMTP 서버 주소
            smtp_port: SMTP 포트 (일반적으로 587)
            sender_email: 발신자 이메일
            sender_password: 발신자 이메일 비밀번호 (앱 비밀번호)
        """
        self.smtp_server = smtp_server
        self.smtp_port = smtp_port
        self.sender_email = sender_email
        self.sender_password = sender_password

    def send_email(self, recipient_email: str, subject: str, html_content: str) -> bool:
        """
        HTML 이메일 발송

        Args:
            recipient_email: 수신자 이메일
            subject: 이메일 제목
            html_content: HTML 형식의 이메일 본문

        Returns:
            성공 여부
        """
        try:
            # 이메일 메시지 생성
            message = MIMEMultipart('alternative')
            message['From'] = self.sender_email
            message['To'] = recipient_email
            message['Subject'] = subject

            # HTML 본문 추가
            html_part = MIMEText(html_content, 'html', 'utf-8')
            message.attach(html_part)

            # SMTP 서버 연결 및 이메일 발송
            with smtplib.SMTP(self.smtp_server, self.smtp_port) as server:
                server.starttls()  # TLS 암호화 시작
                server.login(self.sender_email, self.sender_password)
                server.send_message(message)

            print(f"이메일 발송 성공: {recipient_email}")
            return True

        except smtplib.SMTPAuthenticationError:
            print("SMTP 인증 실패: 이메일 주소 또는 비밀번호를 확인하세요.")
            print("Gmail 사용 시 '앱 비밀번호'를 사용해야 합니다.")
            return False

        except smtplib.SMTPException as e:
            print(f"SMTP 오류 발생: {e}")
            return False

        except Exception as e:
            print(f"이메일 발송 중 오류 발생: {e}")
            return False

    def send_news_report(self, recipient_email: str, html_content: str, keywords: List[str]) -> bool:
        """
        뉴스 리포트 이메일 발송

        Args:
            recipient_email: 수신자 이메일
            html_content: HTML 형식의 뉴스 내용
            keywords: 검색 키워드 리스트

        Returns:
            성공 여부
        """
        today = datetime.now().strftime('%Y-%m-%d')
        subject = f"[네이버 뉴스] 일일 뉴스 리포트 - {today}"

        return self.send_email(recipient_email, subject, html_content)


if __name__ == "__main__":
    # 테스트 코드
    import os
    from dotenv import load_dotenv

    load_dotenv()

    sender = EmailSender(
        smtp_server=os.getenv('SMTP_SERVER', 'smtp.gmail.com'),
        smtp_port=int(os.getenv('SMTP_PORT', '587')),
        sender_email=os.getenv('SENDER_EMAIL', ''),
        sender_password=os.getenv('SENDER_PASSWORD', '')
    )

    test_html = """
    <html>
    <body>
        <h1>테스트 이메일</h1>
        <p>이것은 테스트 이메일입니다.</p>
    </body>
    </html>
    """

    recipient = os.getenv('RECIPIENT_EMAIL', '')
    if recipient:
        sender.send_email(recipient, "테스트 이메일", test_html)
    else:
        print("RECIPIENT_EMAIL 환경 변수를 설정하세요.")
