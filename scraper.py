import requests
from bs4 import BeautifulSoup
from datetime import datetime
from typing import List, Dict
import time


class NaverNewsScraper:
    """네이버 뉴스 스크래퍼"""

    def __init__(self, keywords: List[str]):
        self.keywords = keywords
        self.base_url = "https://search.naver.com/search.naver"
        self.headers = {
            'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/91.0.4472.124 Safari/537.36'
        }

    def search_news(self, keyword: str, display: int = 10) -> List[Dict]:
        """
        특정 키워드로 네이버 뉴스 검색

        Args:
            keyword: 검색 키워드
            display: 가져올 뉴스 개수 (기본 10개)

        Returns:
            뉴스 기사 리스트
        """
        params = {
            'where': 'news',
            'query': keyword,
            'sm': 'tab_opt',
            'sort': '1',  # 최신순
            'photo': '0',
            'field': '0',
            'pd': '0',
            'ds': '',
            'de': '',
            'docid': '',
            'related': '0',
            'mynews': '0',
            'office_type': '0',
            'office_section_code': '0',
            'news_office_checked': '',
            'nso': 'so:dd,p:all,a:all',
            'start': '1'
        }

        try:
            response = requests.get(
                self.base_url,
                params=params,
                headers=self.headers,
                timeout=10
            )
            response.raise_for_status()

            soup = BeautifulSoup(response.text, 'html.parser')
            news_items = []

            # 뉴스 아이템 파싱
            articles = soup.select('div.news_area')[:display]

            for article in articles:
                try:
                    # 제목과 링크
                    title_elem = article.select_one('a.news_tit')
                    if not title_elem:
                        continue

                    title = title_elem.get('title', '').strip()
                    link = title_elem.get('href', '')

                    # 언론사
                    press_elem = article.select_one('a.info.press')
                    press = press_elem.get_text(strip=True) if press_elem else '미상'

                    # 날짜
                    date_elem = article.select_one('span.info')
                    date_str = date_elem.get_text(strip=True) if date_elem else ''

                    # 요약
                    summary_elem = article.select_one('div.news_dsc')
                    summary = summary_elem.get_text(strip=True) if summary_elem else ''

                    news_items.append({
                        'keyword': keyword,
                        'title': title,
                        'link': link,
                        'press': press,
                        'date': date_str,
                        'summary': summary
                    })

                except Exception as e:
                    print(f"기사 파싱 중 오류: {e}")
                    continue

            return news_items

        except Exception as e:
            print(f"뉴스 검색 중 오류 발생 ({keyword}): {e}")
            return []

    def scrape_all(self, articles_per_keyword: int = 10) -> Dict[str, List[Dict]]:
        """
        모든 키워드에 대해 뉴스 스크래핑

        Args:
            articles_per_keyword: 키워드당 가져올 기사 수

        Returns:
            키워드별 뉴스 기사 딕셔너리
        """
        results = {}

        for keyword in self.keywords:
            print(f"'{keyword}' 키워드 검색 중...")
            news_list = self.search_news(keyword, display=articles_per_keyword)
            results[keyword] = news_list
            print(f"  -> {len(news_list)}개 기사 수집 완료")

            # 서버 부하 방지를 위한 딜레이
            time.sleep(1)

        return results

    def format_results_as_html(self, results: Dict[str, List[Dict]]) -> str:
        """
        스크래핑 결과를 HTML 형식으로 포맷팅

        Args:
            results: 키워드별 뉴스 기사 딕셔너리

        Returns:
            HTML 형식의 문자열
        """
        today = datetime.now().strftime('%Y년 %m월 %d일')

        html = f"""
        <html>
        <head>
            <meta charset="utf-8">
            <style>
                body {{
                    font-family: 'Malgun Gothic', sans-serif;
                    max-width: 1000px;
                    margin: 0 auto;
                    padding: 20px;
                    background-color: #f5f5f5;
                }}
                h1 {{
                    color: #03C75A;
                    border-bottom: 3px solid #03C75A;
                    padding-bottom: 10px;
                }}
                h2 {{
                    color: #333;
                    background-color: #e8f5e9;
                    padding: 10px;
                    border-left: 5px solid #03C75A;
                    margin-top: 30px;
                }}
                .article {{
                    background-color: white;
                    padding: 15px;
                    margin: 10px 0;
                    border-radius: 5px;
                    box-shadow: 0 2px 4px rgba(0,0,0,0.1);
                }}
                .article-title {{
                    font-size: 18px;
                    font-weight: bold;
                    color: #1a0dab;
                    margin-bottom: 8px;
                }}
                .article-title a {{
                    color: #1a0dab;
                    text-decoration: none;
                }}
                .article-title a:hover {{
                    text-decoration: underline;
                }}
                .article-info {{
                    color: #666;
                    font-size: 13px;
                    margin-bottom: 8px;
                }}
                .article-summary {{
                    color: #333;
                    line-height: 1.6;
                }}
                .no-results {{
                    color: #999;
                    font-style: italic;
                    padding: 20px;
                }}
                .footer {{
                    margin-top: 40px;
                    padding-top: 20px;
                    border-top: 1px solid #ddd;
                    text-align: center;
                    color: #999;
                    font-size: 12px;
                }}
            </style>
        </head>
        <body>
            <h1>📰 네이버 뉴스 스크래핑 리포트</h1>
            <p><strong>날짜:</strong> {today}</p>
            <p><strong>검색 키워드:</strong> {', '.join(self.keywords)}</p>
        """

        total_articles = 0
        for keyword, articles in results.items():
            html += f"\n            <h2>🔍 키워드: {keyword}</h2>\n"

            if articles:
                total_articles += len(articles)
                for idx, article in enumerate(articles, 1):
                    html += f"""
            <div class="article">
                <div class="article-title">
                    {idx}. <a href="{article['link']}" target="_blank">{article['title']}</a>
                </div>
                <div class="article-info">
                    {article['press']} | {article['date']}
                </div>
                <div class="article-summary">
                    {article['summary']}
                </div>
            </div>
"""
            else:
                html += '            <div class="no-results">검색 결과가 없습니다.</div>\n'

        html += f"""
            <div class="footer">
                <p>총 {total_articles}개의 기사가 수집되었습니다.</p>
                <p>이 이메일은 자동으로 발송되었습니다.</p>
            </div>
        </body>
        </html>
        """

        return html


if __name__ == "__main__":
    # 테스트 코드
    keywords = ["ai", "지급결제", "금융결제원", "금융인증서"]
    scraper = NaverNewsScraper(keywords)
    results = scraper.scrape_all(articles_per_keyword=5)

    # 결과 출력
    for keyword, articles in results.items():
        print(f"\n=== {keyword} ===")
        for article in articles:
            print(f"- {article['title']}")
