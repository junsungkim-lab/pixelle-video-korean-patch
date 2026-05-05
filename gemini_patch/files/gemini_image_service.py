"""
Gemini Image Generation Service

Calls Google Gemini Imagen 3 API to generate images.
Drop-in alternative to ComfyUI-based image generation.
"""

import os
import uuid
from pathlib import Path
from typing import Optional

import httpx
from loguru import logger

from pixelle_video.models.media import MediaResult


def _width_height_to_aspect_ratio(width: int, height: int) -> str:
    """Map pixel dimensions to Imagen aspect ratio string."""
    ratio = width / height
    if ratio > 1.5:
        return "16:9"
    elif ratio < 0.7:
        return "9:16"
    elif 0.95 <= ratio <= 1.05:
        return "1:1"
    elif ratio >= 1.2:
        return "4:3"
    else:
        return "3:4"


async def generate_image_gemini(
    prompt: str,
    api_key: str,
    width: int = 1024,
    height: int = 1024,
    output_dir: str = "output",
    index: int = 0,
    task_id: Optional[str] = None,
) -> MediaResult:
    """
    Generate an image using Google Imagen 3 via Gemini API.

    Returns a MediaResult with is_image=True and url pointing to the saved local file.
    """
    aspect_ratio = _width_height_to_aspect_ratio(width, height)
    logger.info(f"🎨 Gemini Imagen: prompt={prompt[:60]}... | size={width}x{height} | ratio={aspect_ratio}")

    url = f"https://generativelanguage.googleapis.com/v1beta/models/imagen-4.0-fast-generate-001:predict?key={api_key}"
    payload = {
        "instances": [{"prompt": prompt}],
        "parameters": {
            "sampleCount": 1,
            "aspectRatio": aspect_ratio,
            "safetyFilterLevel": "block_few",
            "personGeneration": "allow_adult",
        },
    }

    async with httpx.AsyncClient(timeout=60) as client:
        response = await client.post(url, json=payload)

    if response.status_code != 200:
        raise RuntimeError(f"Gemini API error {response.status_code}: {response.text[:300]}")

    data = response.json()
    predictions = data.get("predictions", [])
    if not predictions:
        raise RuntimeError("Gemini returned no images")

    image_bytes = __import__("base64").b64decode(predictions[0]["bytesBase64Encoded"])

    # Save to local file
    subfolder = task_id or "gemini"
    save_dir = Path(output_dir) / subfolder
    save_dir.mkdir(parents=True, exist_ok=True)
    filename = f"frame_{index:03d}_{uuid.uuid4().hex[:6]}.jpg"
    local_path = save_dir / filename
    local_path.write_bytes(image_bytes)

    logger.info(f"✅ Gemini image saved: {local_path}")
    return MediaResult(media_type="image", url=str(local_path))
