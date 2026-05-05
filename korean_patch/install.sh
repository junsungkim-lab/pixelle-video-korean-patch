#!/bin/bash
# ============================================================
#  Pixelle-Video 한국어 패치 설치 스크립트
#  Korean Language Patch Installer
# ============================================================

set -e

SCRIPT_DIR="$(cd "$(dirname "$0")" && pwd)"
TARGET_DIR="${1:-$(pwd)}"

RED='\033[0;31m'
GREEN='\033[0;32m'
YELLOW='\033[1;33m'
BLUE='\033[0;34m'
NC='\033[0m'

echo ""
echo -e "${BLUE}================================================${NC}"
echo -e "${BLUE}   Pixelle-Video 한국어 패치 설치 중...${NC}"
echo -e "${BLUE}================================================${NC}"
echo ""

# Pixelle-Video 루트 디렉토리 확인
if [ ! -f "$TARGET_DIR/pyproject.toml" ] || ! grep -q "pixelle-video" "$TARGET_DIR/pyproject.toml" 2>/dev/null; then
    echo -e "${RED}❌ 오류: Pixelle-Video 프로젝트 디렉토리를 찾을 수 없습니다.${NC}"
    echo ""
    echo "사용법: ./install.sh [Pixelle-Video 경로]"
    echo "예시:   ./install.sh ~/Documents/pixelle-video"
    echo ""
    echo "현재 디렉토리에서 실행하려면: ./install.sh"
    exit 1
fi

echo -e "${YELLOW}📁 대상 경로: $TARGET_DIR${NC}"
echo ""

# 1. 한국어 로케일 파일 복사
echo -e "  ${GREEN}✔${NC} 한국어 번역 파일 설치..."
mkdir -p "$TARGET_DIR/web/i18n/locales"
cp "$SCRIPT_DIR/files/ko_KR.json" "$TARGET_DIR/web/i18n/locales/ko_KR.json"

# 2. 하드코딩 수정된 파일 복사
echo -e "  ${GREEN}✔${NC} UI 오류 메시지 한국어 처리..."
cp "$SCRIPT_DIR/files/History.py" "$TARGET_DIR/web/pages/2_📚_History.py"
cp "$SCRIPT_DIR/files/content_input.py" "$TARGET_DIR/web/components/content_input.py"
cp "$SCRIPT_DIR/files/style_config.py" "$TARGET_DIR/web/components/style_config.py"
cp "$SCRIPT_DIR/files/digital_tts_config.py" "$TARGET_DIR/web/components/digital_tts_config.py"

# 3. 기본 언어 한국어로 설정
echo -e "  ${GREEN}✔${NC} 기본 언어 한국어로 설정..."
cp "$SCRIPT_DIR/files/header.py" "$TARGET_DIR/web/components/header.py"
cp "$SCRIPT_DIR/files/session.py" "$TARGET_DIR/web/state/session.py"

# 4. 한국 숏폼 바이럴 프롬프트 적용
echo -e "  ${GREEN}✔${NC} 한국 숏폼 바이럴 스크립트 프롬프트 적용..."
cp "$SCRIPT_DIR/files/topic_narration.py" "$TARGET_DIR/pixelle_video/prompts/topic_narration.py"

echo ""
echo -e "${GREEN}================================================${NC}"
echo -e "${GREEN}   ✅ 한국어 패치 설치 완료!${NC}"
echo -e "${GREEN}================================================${NC}"
echo ""
echo -e "이제 다음 명령어로 실행하세요:"
echo ""
echo -e "  ${BLUE}cd $TARGET_DIR${NC}"
echo -e "  ${BLUE}.venv/bin/streamlit run web/app.py${NC}"
echo ""
echo -e "UI 우측 상단에서 🌐 언어 선택 → ${YELLOW}한국어${NC} 로 변경하세요."
echo ""
