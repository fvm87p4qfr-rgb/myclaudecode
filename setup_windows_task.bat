@echo off
chcp 65001 > nul
echo ============================================================
echo 네이버 뉴스 스크래퍼 - Windows 작업 스케줄러 설정
echo ============================================================
echo.
echo 이 스크립트는 매일 오전 8시에 뉴스 스크래핑을 실행하도록
echo Windows 작업 스케줄러에 등록합니다.
echo.

:: 관리자 권한 확인
net session >nul 2>&1
if %errorLevel% neq 0 (
    echo [!] 이 스크립트는 관리자 권한으로 실행해야 합니다.
    echo [!] 마우스 우클릭 후 "관리자 권한으로 실행"을 선택하세요.
    echo.
    pause
    exit /b 1
)

echo [✓] 관리자 권한 확인 완료
echo.

:: 현재 디렉토리
set "CURRENT_DIR=%~dp0"
set "EXE_PATH=%CURRENT_DIR%dist\NewsScraperScheduler.exe"

:: EXE 파일 존재 확인
if not exist "%EXE_PATH%" (
    echo [!] EXE 파일을 찾을 수 없습니다: %EXE_PATH%
    echo [!] 먼저 build_exe.bat를 실행하여 EXE 파일을 빌드하세요.
    echo.

    set /p build="지금 빌드하시겠습니까? (Y/N): "
    if /i "%build%"=="Y" (
        call "%CURRENT_DIR%build_exe.bat"
        if errorlevel 1 (
            echo [!] 빌드에 실패했습니다.
            pause
            exit /b 1
        )
    ) else (
        pause
        exit /b 1
    )
)

echo [✓] EXE 파일 확인: %EXE_PATH%
echo.

:: .env 파일 확인
if not exist "%CURRENT_DIR%.env" (
    echo [!] .env 파일이 없습니다.
    echo [!] .env.example을 참고하여 .env 파일을 생성하세요.
    echo.

    set /p create="지금 .env.example을 .env로 복사하시겠습니까? (Y/N): "
    if /i "%create%"=="Y" (
        copy "%CURRENT_DIR%.env.example" "%CURRENT_DIR%.env"
        echo.
        echo [✓] .env 파일이 생성되었습니다.
        echo [!] 에디터로 .env 파일을 열어서 이메일 설정을 입력하세요.
        echo.
        pause
    )
)

:: 기존 작업 삭제
echo 기존 작업 확인 중...
schtasks /Query /TN "NaverNewsScraper" >nul 2>&1
if %errorLevel% equ 0 (
    echo [!] 기존 작업이 존재합니다. 삭제 중...
    schtasks /Delete /TN "NaverNewsScraper" /F >nul 2>&1
    echo [✓] 기존 작업 삭제 완료
)

echo.
echo 작업 스케줄러 등록 중...
echo.

:: 작업 등록
schtasks /Create ^
    /TN "NaverNewsScraper" ^
    /TR "\"%EXE_PATH%\" --now" ^
    /SC DAILY ^
    /ST 08:00 ^
    /RL HIGHEST ^
    /F

if errorlevel 1 (
    echo.
    echo [✗] 작업 스케줄러 등록에 실패했습니다.
    pause
    exit /b 1
)

echo.
echo ============================================================
echo [✓] 작업 스케줄러 등록 완료!
echo ============================================================
echo.
echo 작업 이름: NaverNewsScraper
echo 실행 시간: 매일 오전 8:00
echo 실행 파일: %EXE_PATH%
echo.
echo 등록된 작업 확인:
echo ----------------------------------------
schtasks /Query /TN "NaverNewsScraper" /FO LIST /V
echo.
echo 작업 관리:
echo - 작업 확인: schtasks /Query /TN "NaverNewsScraper"
echo - 작업 실행: schtasks /Run /TN "NaverNewsScraper"
echo - 작업 삭제: schtasks /Delete /TN "NaverNewsScraper" /F
echo.
echo 또는 "작업 스케줄러" 앱에서 직접 관리할 수 있습니다.
echo (시작 메뉴에서 "작업 스케줄러" 검색)
echo.
pause
