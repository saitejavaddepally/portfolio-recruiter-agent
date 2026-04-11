"""Centralized helpers for parsing LLM JSON responses."""

import json
import re
from typing import Any


DEFAULT_LLM_PARSE_FALLBACK = {
    "score": 5,
    "reason": "Invalid JSON from LLM",
}


def _strip_markdown_fences(content: str) -> str:
    """Remove markdown code fences (e.g. ```json ... ```) that LLMs often wrap JSON in."""
    match = re.search(r"```(?:json)?\s*(.*?)\s*```", content, re.DOTALL)
    if match:
        return match.group(1)
    return content


def safe_parse_json(content: str, fallback: Any = None) -> Any:
    """Parse a JSON string (stripping any markdown fences) and return fallback on failure."""
    if fallback is None:
        fallback = DEFAULT_LLM_PARSE_FALLBACK

    try:
        return json.loads(_strip_markdown_fences(content))
    except Exception:
        return fallback
