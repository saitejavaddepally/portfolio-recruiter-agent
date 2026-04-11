"""Centralized helpers for parsing LLM JSON responses."""

import json
from typing import Any


DEFAULT_LLM_PARSE_FALLBACK = {
    "score": 5,
    "reason": "Invalid JSON from LLM",
}


def safe_parse_json(content: str, fallback: Any = None) -> Any:
    """Parse a JSON string and return fallback when parsing fails."""
    if fallback is None:
        fallback = DEFAULT_LLM_PARSE_FALLBACK

    try:
        return json.loads(content)
    except Exception:
        return fallback
