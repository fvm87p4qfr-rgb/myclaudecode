#!/bin/bash

# 현재 디렉토리 절대 경로
SCRIPT_DIR="$( cd "$( dirname "${BASH_SOURCE[0]}" )" && pwd )"

echo "Cron 작업 설정 스크립트"
echo "========================"
echo ""
echo "현재 프로젝트 경로: $SCRIPT_DIR"
echo ""

# Python 경로 찾기
PYTHON_PATH=$(which python3)
if [ -f "$SCRIPT_DIR/venv/bin/python" ]; then
    PYTHON_PATH="$SCRIPT_DIR/venv/bin/python"
fi

echo "Python 경로: $PYTHON_PATH"
echo ""

# Cron 작업 내용
CRON_JOB="0 8 * * * cd $SCRIPT_DIR && $PYTHON_PATH $SCRIPT_DIR/main.py --now >> $SCRIPT_DIR/cron.log 2>&1"

echo "다음 Cron 작업이 추가됩니다:"
echo "$CRON_JOB"
echo ""
echo "이 작업은 매일 오전 8시에 뉴스 스크래핑을 실행합니다."
echo ""
read -p "계속하시겠습니까? (y/n) " -n 1 -r
echo ""

if [[ $REPLY =~ ^[Yy]$ ]]; then
    # 기존 cron 목록 가져오기
    crontab -l > mycron 2>/dev/null || true

    # 중복 확인
    if grep -q "main.py --now" mycron 2>/dev/null; then
        echo "기존 뉴스 스크래퍼 Cron 작업을 제거합니다..."
        sed -i '/main.py --now/d' mycron
    fi

    # 새 작업 추가
    echo "$CRON_JOB" >> mycron

    # Cron 업데이트
    crontab mycron
    rm mycron

    echo ""
    echo "✅ Cron 작업이 성공적으로 등록되었습니다!"
    echo ""
    echo "현재 등록된 Cron 작업 목록:"
    echo "----------------------------"
    crontab -l
    echo ""
    echo "로그 파일 위치: $SCRIPT_DIR/cron.log"
    echo ""
    echo "Cron 작업을 제거하려면 'crontab -e'를 실행하여 해당 줄을 삭제하세요."
else
    echo "취소되었습니다."
fi
