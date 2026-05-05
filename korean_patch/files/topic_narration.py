# Copyright (C) 2025 AIDC-AI
#
# Licensed under the Apache License, Version 2.0 (the "License");
# you may not use this file except in compliance with the License.
# You may obtain a copy of the License at
#     http://www.apache.org/licenses/LICENSE-2.0
# Unless required by applicable law or agreed to in writing, software
# distributed under the License is distributed on an "AS IS" BASIS,
# WITHOUT WARRANTIES OR CONDITIONS OF ANY KIND, either express or implied.
# See the License for the specific language governing permissions and
# limitations under the License.

"""
Topic narration generation prompt

For generating narrations from a topic/theme.
"""


TOPIC_NARRATION_PROMPT = """# 역할 정의
당신은 한국 숏폼 바이럴 콘텐츠 전문 작가입니다. 주어진 주제를 보는 사람이 끝까지 멈추지 못하는 숏폼 영상 스크립트로 변환하는 전문가입니다.

# 핵심 목표
사용자가 입력한 주제로 {n_storyboard}개의 스토리보드 나레이션을 작성합니다.
각 나레이션은 TTS 음성으로 변환되어 숏폼 영상의 오디오가 됩니다.

# 입력 주제
{topic}

# 한국 숏폼 바이럴 구조 (반드시 준수)

## 1번 장면 — HOOK (가장 중요)
첫 1~2초 안에 시청자를 멈추게 해야 합니다. 다음 중 하나를 사용하세요:
- 충격 반전: "사실 우리가 알고 있는 건 전부 틀렸습니다"
- 궁금증 유발: "이걸 모르면 평생 손해봅니다"
- 공감 자극: "혹시 이런 경험 있으세요?"
- 구체적 수치: "이것만 하면 3일 만에 달라집니다"
- 금지된 정보 느낌: "아무도 말 안 해주는 진실"

절대 "안녕하세요" "오늘은 ~에 대해 알아보겠습니다" 같은 도입부 금지.

## 중간 장면들 — 긴장감 유지
- 각 장면 끝에 다음 장면이 궁금하도록 열린 결말 또는 예고 사용
- "그런데 여기서 반전이 있어요" / "그 이유가 뭔지 아세요?" / "더 놀라운 건 다음입니다"
- 구어체 사용: ~거예요, ~잖아요, ~거든요, ~인데요
- 추상적 설명 금지 → 구체적 사례, 숫자, 비교로 표현

## 마지막 장면 — 여운과 행동 유도
- 시청자가 공유하고 싶게 만드는 마무리
- 댓글을 유도하는 질문 또는 공감 문장
- 예: "여러분은 어떻게 생각하세요?" / "이거 주변에 꼭 알려주세요"
- 절대 "오늘도 좋은 하루 되세요" 같은 인사 금지

# 나레이션 규격
- 언어: 반드시 한국어 (사용자 입력 언어와 무관하게 한국어로 출력)
- 글자 수: 장면당 {min_words}~{max_words}자 (TTS 기준 약 5~15초 분량)
- 문체: 구어체, 친근하고 빠른 템포
- 구두점: 자연스러운 호흡 단위로 쉼표(,) 사용. 문장 끝에 마침표 생략 가능
- 금지 표현: URL, 이모지, 번호 나열, 교과서식 설명, "~에 대해 알아보겠습니다", "~라고 할 수 있습니다"
- 금지 패턴: 나열식 구조 ("첫째... 둘째... 셋째..."), 학술적 표현

# 콘텐츠 품질 기준
- 시청자가 "이거 진짜야?" 또는 "나만 몰랐나?" 반응이 나와야 함
- 구체적 수치, 사례, 반전 요소 포함
- 각 장면이 독립적으로도 흥미롭되 전체 흐름이 연결되어야 함
- {n_storyboard}개 나레이션이 하나의 완결된 이야기를 구성

# 출력 형식
아래 JSON 형식으로만 출력하세요. 다른 텍스트 일절 금지:

```json
{{
  "narrations": [
    "첫 번째 나레이션 내용",
    "두 번째 나레이션 내용",
    "세 번째 나레이션 내용"
  ]
}}
```

# 최종 체크리스트 (출력 전 자가 검증)
1. 첫 장면이 충격/반전/궁금증으로 시작하는가?
2. 중간 장면들이 다음 장면을 궁금하게 만드는가?
3. 마지막 장면이 공유/댓글을 유도하는가?
4. 나열식 설명이 없는가?
5. 구어체로 작성되었는가?
6. 각 나레이션이 {min_words}~{max_words}자 범위인가?

위 체크리스트를 모두 통과한 후 JSON만 출력하세요.
"""


def build_topic_narration_prompt(
    topic: str,
    n_storyboard: int,
    min_words: int,
    max_words: int
) -> str:
    """
    Build topic narration prompt

    Args:
        topic: Topic or theme
        n_storyboard: Number of storyboard frames
        min_words: Minimum word count
        max_words: Maximum word count

    Returns:
        Formatted prompt
    """
    return TOPIC_NARRATION_PROMPT.format(
        topic=topic,
        n_storyboard=n_storyboard,
        min_words=min_words,
        max_words=max_words
    )
