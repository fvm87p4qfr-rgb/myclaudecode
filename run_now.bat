@echo off
chcp 65001 > nul
echo ============================================================
echo 네이버 뉴스 스크래퍼 - 즉시 실행
echo ============================================================
echo.

set "CURRENT_DIR=%~dp0"
set "EXE_PATH=%CURRENT_DIR%dist\NewsScraperScheduler.exe"

:: EXE 파일 확인
if exist "%EXE_PATH%" (
    echo [실행 모드: EXE]
    echo [파일: %EXE_PATH%]
    echo.
    "%EXE_PATH%" --now
) else (
    echo [실행 모드: Python]
    echo [파일: %CURRENT_DIR%main.py]
    echo.
    python "%CURRENT_DIR%main.py" --now
)

echo.
echo ============================================================
echo 실행 완료
echo ============================================================
pause
