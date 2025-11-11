@echo off
chcp 65001 > nul
echo ============================================================
echo 네이버 뉴스 스크래퍼 EXE 빌드 스크립트 (Windows)
echo ============================================================
echo.

:: PyInstaller 설치 확인
python -c "import PyInstaller" 2>nul
if errorlevel 1 (
    echo [!] PyInstaller가 설치되어 있지 않습니다.
    echo.
    set /p install="PyInstaller를 설치하시겠습니까? (Y/N): "
    if /i "%install%"=="Y" (
        echo PyInstaller 설치 중...
        pip install pyinstaller
    ) else (
        echo 빌드를 위해서는 PyInstaller가 필요합니다.
        pause
        exit /b 1
    )
)

echo [✓] PyInstaller 확인 완료
echo.
echo EXE 파일 빌드 중...
echo.

:: PyInstaller로 빌드
pyinstaller --onefile ^
    --name=NewsScraperScheduler ^
    --hidden-import=requests ^
    --hidden-import=beautifulsoup4 ^
    --hidden-import=schedule ^
    --hidden-import=dotenv ^
    --hidden-import=lxml ^
    --hidden-import=email.mime.multipart ^
    --hidden-import=email.mime.text ^
    --add-data=".env.example;." ^
    main.py

if errorlevel 1 (
    echo.
    echo [✗] 빌드 중 오류가 발생했습니다.
    pause
    exit /b 1
)

echo.
echo ============================================================
echo [✓] EXE 파일 빌드 완료!
echo ============================================================
echo.
echo 생성된 파일: dist\NewsScraperScheduler.exe
echo.
echo 다음 단계:
echo 1. dist\NewsScraperScheduler.exe를 원하는 위치로 복사
echo 2. 같은 폴더에 .env 파일 생성 (.env.example 참고)
echo 3. setup_windows_task.bat 실행하여 자동 실행 등록
echo.
pause
