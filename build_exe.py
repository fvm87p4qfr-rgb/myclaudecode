#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
PyInstaller를 사용하여 exe 파일을 빌드하는 스크립트
Windows에서 실행하세요.
"""

import os
import sys
import subprocess

def main():
    print("="*60)
    print("네이버 뉴스 스크래퍼 EXE 빌드 스크립트")
    print("="*60)
    print()

    # PyInstaller 설치 확인
    try:
        import PyInstaller
        print("✓ PyInstaller가 설치되어 있습니다.")
    except ImportError:
        print("✗ PyInstaller가 설치되어 있지 않습니다.")
        print()
        response = input("PyInstaller를 설치하시겠습니까? (y/n): ")
        if response.lower() == 'y':
            print("PyInstaller 설치 중...")
            subprocess.run([sys.executable, "-m", "pip", "install", "pyinstaller"])
        else:
            print("PyInstaller가 필요합니다. 종료합니다.")
            return

    print()
    print("EXE 파일을 빌드합니다...")
    print()

    # PyInstaller 명령어 실행
    cmd = [
        sys.executable,
        "-m", "PyInstaller",
        "--onefile",                    # 단일 exe 파일로 생성
        "--name=NewsScraperScheduler",  # exe 파일 이름
        "--icon=NONE",                  # 아이콘 (필요시 .ico 파일 경로 지정)
        "--add-data=.env.example;.",    # .env.example 포함
        "--hidden-import=requests",
        "--hidden-import=beautifulsoup4",
        "--hidden-import=schedule",
        "--hidden-import=dotenv",
        "--hidden-import=lxml",
        "--hidden-import=email.mime.multipart",
        "--hidden-import=email.mime.text",
        "--noconsole",                  # 콘솔 창 숨기기 (원하면 제거)
        "main.py"
    ]

    # Windows에서는 add-data 구분자가 ; 대신 :을 사용
    if sys.platform != 'win32':
        print("경고: 이 스크립트는 Windows에서 실행해야 합니다.")
        print("Linux/Mac에서는 exe 파일을 생성할 수 없습니다.")
        print()
        response = input("계속하시겠습니까? (y/n): ")
        if response.lower() != 'y':
            return

    try:
        subprocess.run(cmd, check=True)
        print()
        print("="*60)
        print("✓ EXE 파일 빌드 완료!")
        print("="*60)
        print()
        print("생성된 파일 위치: dist/NewsScraperScheduler.exe")
        print()
        print("다음 단계:")
        print("1. dist/NewsScraperScheduler.exe를 원하는 위치로 복사")
        print("2. 같은 폴더에 .env 파일 생성 (.env.example 참고)")
        print("3. setup_windows_task.bat 실행하여 스케줄 등록")
        print()
    except subprocess.CalledProcessError as e:
        print()
        print("✗ 빌드 중 오류가 발생했습니다.")
        print(f"오류: {e}")
        print()
        print("문제 해결:")
        print("- PyInstaller가 제대로 설치되었는지 확인")
        print("- 모든 의존성 패키지가 설치되었는지 확인")
        print("- requirements.txt의 모든 패키지 설치: pip install -r requirements.txt")

if __name__ == "__main__":
    main()
