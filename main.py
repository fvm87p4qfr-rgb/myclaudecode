#!/usr/bin/env python3
# -*- coding: utf-8 -*-

import os
import schedule
import time
from datetime import datetime
from dotenv import load_dotenv

from scraper import NaverNewsScraper
from email_sender import EmailSender


def send_daily_news_report():
    """매일 뉴스 리포트 발송"""
    print(f"\n{'='*60}")
    print(f"뉴스 스크래핑 시작: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}")
    print(f"{'='*60}")

    # 환경 변수 로드
    load_dotenv()

    # 설정값 가져오기
    keywords = os.getenv('KEYWORDS', 'ai,지급결제,금융결제원,금융인증서').split(',')
    keywords = [k.strip() for k in keywords]  # 공백 제거

    recipient_email = os.getenv('RECIPIENT_EMAIL')
    articles_per_keyword = int(os.getenv('ARTICLES_PER_KEYWORD', '10'))

    # 이메일 설정 확인
    smtp_server = os.getenv('SMTP_SERVER', 'smtp.gmail.com')
    smtp_port = int(os.getenv('SMTP_PORT', '587'))
    sender_email = os.getenv('SENDER_EMAIL')
    sender_password = os.getenv('SENDER_PASSWORD')

    # 필수 설정값 확인
    if not all([recipient_email, sender_email, sender_password]):
        print("❌ 오류: 필수 환경 변수가 설정되지 않았습니다.")
        print("   .env 파일에서 다음 항목을 확인하세요:")
        print("   - RECIPIENT_EMAIL (수신자 이메일)")
        print("   - SENDER_EMAIL (발신자 이메일)")
        print("   - SENDER_PASSWORD (발신자 비밀번호/앱 비밀번호)")
        return

    try:
        # 1. 뉴스 스크래핑
        print(f"\n📰 키워드: {', '.join(keywords)}")
        print(f"📊 키워드당 기사 수: {articles_per_keyword}개")

        scraper = NaverNewsScraper(keywords)
        results = scraper.scrape_all(articles_per_keyword=articles_per_keyword)

        # 2. HTML 포맷팅
        html_content = scraper.format_results_as_html(results)

        # 3. 이메일 발송
        print(f"\n📧 이메일 발송 중... ({recipient_email})")
        email_sender = EmailSender(
            smtp_server=smtp_server,
            smtp_port=smtp_port,
            sender_email=sender_email,
            sender_password=sender_password
        )

        success = email_sender.send_news_report(
            recipient_email=recipient_email,
            html_content=html_content,
            keywords=keywords
        )

        if success:
            print("✅ 뉴스 리포트 발송 완료!")
        else:
            print("❌ 이메일 발송 실패")

    except Exception as e:
        print(f"❌ 오류 발생: {e}")
        import traceback
        traceback.print_exc()

    print(f"\n{'='*60}")
    print(f"작업 완료: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}")
    print(f"{'='*60}\n")


def run_scheduler():
    """스케줄러 실행"""
    print("\n" + "="*60)
    print("네이버 뉴스 스크래퍼 시작")
    print("="*60)

    # 환경 변수 로드
    load_dotenv()

    # 스케줄 시간 설정 (기본: 오전 8시)
    schedule_time = os.getenv('SCHEDULE_TIME', '08:00')
    print(f"⏰ 예약 시간: 매일 {schedule_time}")

    # 즉시 실행 여부
    run_immediately = os.getenv('RUN_IMMEDIATELY', 'false').lower() == 'true'

    if run_immediately:
        print("🚀 즉시 실행 모드 활성화")
        send_daily_news_report()

    # 매일 지정된 시간에 실행
    schedule.every().day.at(schedule_time).do(send_daily_news_report)

    print(f"⏳ 다음 실행 예정 시간: {schedule.next_run()}")
    print("프로그램을 중지하려면 Ctrl+C를 누르세요.\n")

    # 스케줄러 루프 실행
    try:
        while True:
            schedule.run_pending()
            time.sleep(60)  # 1분마다 체크
    except KeyboardInterrupt:
        print("\n\n프로그램을 종료합니다.")


def main():
    """메인 함수"""
    import sys

    if len(sys.argv) > 1 and sys.argv[1] == '--now':
        # 즉시 실행 모드
        print("즉시 실행 모드")
        send_daily_news_report()
    else:
        # 스케줄러 모드
        run_scheduler()


if __name__ == "__main__":
    main()
