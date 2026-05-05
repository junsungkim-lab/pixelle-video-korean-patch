# Pixelle-Video 한국어 패치

[Pixelle-Video](https://github.com/AIDC-AI/Pixelle-Video) 원본 레포에 적용하는 한국어 패치 모음입니다.

## 📦 패치 종류

### 1. 한국어 UI 패치 (`korean_patch/`)
- UI 전체 한국어 번역 (500+ 항목)
- 기본 언어 한국어로 설정
- **한국 숏폼 바이럴 스크립트 스타일** 적용 (중국식 나열 → 훅 구조)
- 한국어 TTS 기본 설정 (`ko-KR-SunHiNeural`)

### 2. Gemini 이미지 생성 패치 (`gemini_patch/`)
- RunningHub / 로컬 GPU 없이 **Google Gemini API**로 이미지 생성
- `config.yaml`에 Gemini API 키만 추가하면 자동 적용
- 영상 생성(video_)은 기존 방식 유지

---

## 🚀 설치 방법

### 전제 조건
Pixelle-Video가 먼저 설치되어 있어야 합니다.

```bash
git clone https://github.com/AIDC-AI/Pixelle-Video.git
cd Pixelle-Video
python3 -m venv .venv
source .venv/bin/activate
pip install -e .
```

### Step 1. 이 레포 클론

```bash
git clone https://github.com/[계정명]/pixelle-video-korean-patch.git
```

### Step 2. 한국어 패치 설치

```bash
cd pixelle-video-korean-patch/korean_patch
chmod +x install.sh
./install.sh ../../Pixelle-Video  # Pixelle-Video 경로
```

### Step 3. (선택) Gemini 이미지 생성 패치 설치

RunningHub 없이 이미지 생성을 원할 경우:

```bash
cd ../gemini_patch
chmod +x install.sh
./install.sh ../../Pixelle-Video
```

그 다음 `Pixelle-Video/config.yaml` 파일에 추가:

```yaml
gemini:
  api_key: "AIzaSy여기에붙여넣기"
  model: "imagen-4.0-fast-generate-001"
```

Gemini API 키 발급: https://aistudio.google.com

---

## ⚙️ config.yaml 기본 설정

```yaml
llm:
  api_key: "sk-ant-api03-여기에붙여넣기"
  base_url: "https://api.anthropic.com/v1/"
  model: "claude-sonnet-4-6"

comfyui:
  tts:
    default_workflow: selfhost/tts_edge.json
    inference_mode: local
    local:
      voice: "ko-KR-SunHiNeural"
      speed: 1.0
  image:
    default_workflow: selfhost/image_flux.json
  video:
    default_workflow: selfhost/video_wan2.1_fusionx.json
```

---

## 📋 변경 파일 목록

| 패치 | 파일 | 변경 내용 |
|------|------|----------|
| 한국어 | `web/i18n/locales/ko_KR.json` | 한국어 번역 500+ 항목 |
| 한국어 | `web/components/header.py` | 기본 언어 한국어 |
| 한국어 | `web/state/session.py` | 기본 언어 한국어 |
| 한국어 | `web/pages/2_📚_History.py` | UI 한국어 처리 |
| 한국어 | `web/components/content_input.py` | UI 한국어 처리 |
| 한국어 | `web/components/style_config.py` | UI 한국어 처리 |
| 한국어 | `web/components/digital_tts_config.py` | UI 한국어 처리 |
| 한국어 | `pixelle_video/prompts/topic_narration.py` | 한국 숏폼 바이럴 프롬프트 |
| Gemini | `pixelle_video/services/gemini_image_service.py` | Gemini 이미지 생성 |
| Gemini | `pixelle_video/services/frame_processor.py` | Gemini 라우팅 추가 |
| Gemini | `pixelle_video/config/schema.py` | GeminiConfig 추가 |
