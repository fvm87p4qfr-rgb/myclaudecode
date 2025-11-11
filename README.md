# 네이버 뉴스 스크래퍼

매일 지정된 시간에 네이버 뉴스를 자동으로 스크래핑하여 이메일로 전송하는 프로그램입니다.

## 주요 기능

- 다중 키워드 기반 네이버 뉴스 검색
- HTML 형식의 깔끔한 뉴스 리포트 생성
- 이메일 자동 발송
- 스케줄러를 통한 자동 실행 (기본: 매일 오전 8시)
- 쉬운 설정 및 커스터마이징

## 검색 키워드

기본 설정된 키워드:
- ai
- 지급결제
- 금융결제원
- 금융인증서

## 설치 방법

### 1. 저장소 클론
```bash
git clone <repository-url>
cd myclaudecode
```

### 2. Python 가상환경 생성 (권장)
```bash
python3 -m venv venv
source venv/bin/activate  # Linux/Mac
# 또는
venv\Scripts\activate  # Windows
```

### 3. 필요한 패키지 설치
```bash
pip install -r requirements.txt
```

### 4. 환경 변수 설정
`.env.example` 파일을 `.env`로 복사하고 내용을 수정하세요.

```bash
cp .env.example .env
```

`.env` 파일 예시:
```env
# 검색 키워드 (쉼표로 구분)
KEYWORDS=ai,지급결제,금융결제원,금융인증서

# 키워드당 가져올 기사 수
ARTICLES_PER_KEYWORD=10

# 이메일 설정 - 수신자
RECIPIENT_EMAIL=your-email@example.com

# 이메일 설정 - 발신자 (Gmail)
SENDER_EMAIL=your-gmail@gmail.com
SENDER_PASSWORD=your-app-password

# SMTP 서버 설정
SMTP_SERVER=smtp.gmail.com
SMTP_PORT=587

# 스케줄 시간 (24시간 형식)
SCHEDULE_TIME=08:00

# 즉시 실행 여부
RUN_IMMEDIATELY=false
```

## Gmail 앱 비밀번호 설정

Gmail을 사용하는 경우, 2단계 인증을 활성화하고 앱 비밀번호를 생성해야 합니다.

1. Google 계정 관리 페이지 접속 (https://myaccount.google.com/)
2. 보안 > 2단계 인증 활성화
3. 보안 > 앱 비밀번호 생성
4. 생성된 16자리 비밀번호를 `.env` 파일의 `SENDER_PASSWORD`에 입력

## Windows EXE 버전 (Python 없이 실행)

Python을 설치하지 않고도 Windows에서 실행할 수 있는 exe 파일을 만들 수 있습니다.

### EXE 파일 빌드 (Windows에서 실행)

1. **필요한 패키지 설치** (처음 한 번만)
```bash
pip install -r requirements.txt
pip install pyinstaller
```

2. **EXE 빌드**
```bash
# 방법 1: 배치 파일 사용 (추천)
build_exe.bat

# 방법 2: Python 스크립트 사용
python build_exe.py
```

3. **생성된 파일**
- `dist/NewsScraperScheduler.exe` - 실행 파일
- 이 파일을 원하는 위치에 복사

### EXE 사용 방법

1. **환경 설정**
- exe 파일과 같은 폴더에 `.env` 파일 생성
- `.env.example`을 참고하여 이메일 설정 입력

2. **즉시 실행 (테스트)**
```bash
# 방법 1: 직접 실행
NewsScraperScheduler.exe --now

# 방법 2: 배치 파일 사용
run_now.bat
```

3. **매일 오전 8시 자동 실행 설정**
```bash
# 관리자 권한으로 실행
setup_windows_task.bat
```

이 스크립트는 Windows 작업 스케줄러에 자동으로 등록합니다.

### Windows 작업 스케줄러 수동 설정

1. 시작 메뉴에서 "작업 스케줄러" 검색 및 실행
2. "작업 만들기" 클릭
3. **일반 탭**:
   - 이름: 네이버 뉴스 스크래퍼
   - 가장 높은 수준의 권한으로 실행 체크
4. **트리거 탭**:
   - 새로 만들기 클릭
   - 매일, 오전 8:00 설정
5. **동작 탭**:
   - 새로 만들기 클릭
   - 프로그램 시작 선택
   - 프로그램: `NewsScraperScheduler.exe` 경로 입력
   - 인수 추가: `--now`
6. 확인 클릭

## 사용 방법

### 즉시 실행 (테스트용)
```bash
python main.py --now
```

### 매일 오전 8시 자동 실행 설정

#### 방법 1: Cron 사용 (가장 간단, 추천)

자동 설정 스크립트 실행:
```bash
./setup_cron.sh
```

또는 수동으로 설정:
```bash
# Cron 편집기 열기
crontab -e

# 다음 줄 추가 (프로젝트 경로를 실제 경로로 변경)
0 8 * * * cd /home/user/myclaudecode && python3 /home/user/myclaudecode/main.py --now >> /home/user/myclaudecode/cron.log 2>&1
```

Cron 작업 확인:
```bash
crontab -l
```

로그 확인:
```bash
tail -f /home/user/myclaudecode/cron.log
```

#### 방법 2: 스케줄러 모드 (24시간 실행)

프로그램을 계속 실행하면서 매일 8시에 자동 실행:
```bash
python main.py
```

백그라운드 실행 (nohup):
```bash
nohup python main.py > scraper.log 2>&1 &
```

#### 방법 3: systemd 서비스 (서버 환경 권장)

`/etc/systemd/system/news-scraper.service` 파일 생성:

```ini
[Unit]
Description=Naver News Scraper
After=network.target

[Service]
Type=simple
User=youruser
WorkingDirectory=/path/to/myclaudecode
ExecStart=/path/to/venv/bin/python /path/to/myclaudecode/main.py
Restart=always
RestartSec=10

[Install]
WantedBy=multi-user.target
```

서비스 활성화:
```bash
sudo systemctl daemon-reload
sudo systemctl enable news-scraper
sudo systemctl start news-scraper
sudo systemctl status news-scraper
```

### 권장 방법

- **개인 PC/Mac**: Cron 사용 (방법 1)
- **서버 환경**: systemd 서비스 (방법 3)
- **테스트**: 즉시 실행

## 프로젝트 구조

```
myclaudecode/
├── main.py              # 메인 실행 파일 (스케줄러)
├── scraper.py           # 네이버 뉴스 스크래핑 모듈
├── email_sender.py      # 이메일 발송 모듈
├── requirements.txt     # Python 패키지 의존성
├── .env                 # 환경 변수 설정 (git에 포함 안됨)
├── .env.example         # 환경 변수 예시 파일
├── .gitignore          # Git 제외 파일 목록
└── README.md           # 프로젝트 설명서
```

## 커스터마이징

### 키워드 변경
`.env` 파일에서 `KEYWORDS` 값을 수정하세요.
```env
KEYWORDS=원하는키워드1,원하는키워드2,원하는키워드3
```

### 스케줄 시간 변경
`.env` 파일에서 `SCHEDULE_TIME` 값을 수정하세요.
```env
SCHEDULE_TIME=18:00  # 오후 6시
```

### 키워드당 기사 수 변경
`.env` 파일에서 `ARTICLES_PER_KEYWORD` 값을 수정하세요.
```env
ARTICLES_PER_KEYWORD=20  # 키워드당 20개 기사
```

## 문제 해결

### SMTP 인증 오류
- Gmail 2단계 인증이 활성화되어 있는지 확인
- 앱 비밀번호를 올바르게 생성하고 입력했는지 확인
- 일반 비밀번호가 아닌 앱 비밀번호를 사용해야 함

### 스크래핑 오류
- 인터넷 연결 확인
- 네이버 웹사이트 구조 변경 가능성 (scraper.py 업데이트 필요)
- requests 라이브러리가 제대로 설치되었는지 확인

### 이메일이 도착하지 않음
- 스팸 메일함 확인
- 발신자/수신자 이메일 주소 확인
- SMTP 서버 및 포트 번호 확인

## 라이센스

MIT License

## 기여

버그 리포트, 기능 제안, Pull Request를 환영합니다!

## 주의사항

- 이 프로그램은 개인적인 용도로만 사용하세요.
- 과도한 스크래핑은 서버에 부담을 줄 수 있으니 적절한 간격을 유지하세요.
- 네이버의 이용 약관을 준수하세요.
