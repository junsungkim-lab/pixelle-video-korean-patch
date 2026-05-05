#!/bin/bash
# ============================================================
#  Pixelle-Video Gemini 이미지 생성 패치 설치 스크립트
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
echo -e "${BLUE}   Pixelle-Video Gemini 패치 설치 중...${NC}"
echo -e "${BLUE}================================================${NC}"
echo ""

if [ ! -f "$TARGET_DIR/pyproject.toml" ] || ! grep -q "pixelle-video" "$TARGET_DIR/pyproject.toml" 2>/dev/null; then
    echo -e "${RED}❌ 오류: Pixelle-Video 프로젝트 디렉토리를 찾을 수 없습니다.${NC}"
    echo "사용법: ./install.sh [Pixelle-Video 경로]"
    echo "예시:   ./install.sh ~/Documents/pixelle-video"
    exit 1
fi

echo -e "${YELLOW}📁 대상 경로: $TARGET_DIR${NC}"
echo ""

echo -e "  ${GREEN}✔${NC} Gemini 이미지 서비스 설치..."
cp "$SCRIPT_DIR/files/gemini_image_service.py" "$TARGET_DIR/pixelle_video/services/gemini_image_service.py"

echo -e "  ${GREEN}✔${NC} 프레임 프로세서 업데이트 (Gemini 라우팅)..."
cp "$SCRIPT_DIR/files/frame_processor.py" "$TARGET_DIR/pixelle_video/services/frame_processor.py"

echo -e "  ${GREEN}✔${NC} Config 스키마 업데이트 (GeminiConfig)..."
cp "$SCRIPT_DIR/files/schema.py" "$TARGET_DIR/pixelle_video/config/schema.py"

echo ""
echo -e "${GREEN}================================================${NC}"
echo -e "${GREEN}   ✅ Gemini 패치 설치 완료!${NC}"
echo -e "${GREEN}================================================${NC}"
echo ""
echo -e "이제 config.yaml 에 아래 내용을 추가하세요:"
echo ""
echo -e "${YELLOW}gemini:${NC}"
echo -e "${YELLOW}  api_key: \"AIzaSy여기에붙여넣기\"${NC}"
echo -e "${YELLOW}  model: \"imagen-4.0-fast-generate-001\"${NC}"
echo ""
echo -e "Gemini API 키 발급: ${BLUE}https://aistudio.google.com${NC}"
echo ""
