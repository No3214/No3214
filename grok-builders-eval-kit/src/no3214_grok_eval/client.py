"""Minimal xAI Responses API client with bounded and sanitized errors."""

from __future__ import annotations

import json
from typing import Any
from urllib.error import HTTPError, URLError
from urllib.request import Request, urlopen

API_URL = "https://api.x.ai/v1/responses"
MAX_RESPONSE_BYTES = 2_000_000


class ProviderError(RuntimeError):
    """Sanitized provider/network error; never includes request headers or secrets."""


def _extract_text(payload: dict[str, Any]) -> str:
    if payload.get("status") not in (None, "completed"):
        raise ProviderError("xAI response did not complete")
    chunks: list[str] = []
    for item in payload.get("output", []):
        if not isinstance(item, dict) or item.get("type") != "message":
            continue
        for part in item.get("content", []):
            if isinstance(part, dict) and part.get("type") == "output_text":
                text = part.get("text")
                if isinstance(text, str):
                    chunks.append(text)
    if not chunks:
        raise ProviderError("xAI response contained no output_text message")
    return "\n".join(chunks)


def call_xai(
    *, api_key: str, model: str, system_prompt: str, user_prompt: str, timeout: int = 45
) -> str:
    """Call the official xAI Responses endpoint once; no retries or hidden spend."""
    if not api_key.strip():
        raise ProviderError("XAI_API_KEY is required for live mode")
    if not model.strip():
        raise ProviderError("a model name is required for live mode")
    if not 1 <= timeout <= 120:
        raise ProviderError("timeout must be between 1 and 120 seconds")

    body = {
        "model": model,
        "input": [
            {"role": "system", "content": system_prompt},
            {"role": "user", "content": user_prompt},
        ],
        "store": False,
        "max_output_tokens": 900,
        "temperature": 0,
    }
    request = Request(
        API_URL,
        data=json.dumps(body, ensure_ascii=False).encode("utf-8"),
        headers={
            "Authorization": f"Bearer {api_key}",
            "Content-Type": "application/json",
        },
        method="POST",
    )
    try:
        with urlopen(request, timeout=timeout) as response:
            raw = response.read(MAX_RESPONSE_BYTES + 1)
    except HTTPError as exc:
        status = exc.code
        exc.close()
        raise ProviderError(
            f"xAI API request failed (HTTP {status}); response body suppressed"
        ) from None
    except (URLError, TimeoutError, OSError):
        raise ProviderError("xAI API network request failed; transport details suppressed") from None

    if len(raw) > MAX_RESPONSE_BYTES:
        raise ProviderError("xAI API response exceeded the 2 MB safety limit")
    try:
        payload = json.loads(raw.decode("utf-8"))
    except (UnicodeDecodeError, json.JSONDecodeError):
        raise ProviderError("xAI API returned an invalid JSON response") from None
    if not isinstance(payload, dict):
        raise ProviderError("xAI API response was not a JSON object")
    return _extract_text(payload)