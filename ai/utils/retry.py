"""Reusable async retry decorator utilities."""

import asyncio
from functools import wraps
from typing import Any, Awaitable, Callable


def retry(max_retries: int = 3, delay_seconds: float = 1.0, default_return: Any = None):
    """Retry an async function and optionally return a fallback value."""

    def decorator(func: Callable[..., Awaitable[Any]]):
        @wraps(func)
        async def wrapper(*args, **kwargs):
            for attempt in range(max_retries):
                try:
                    return await func(*args, **kwargs)
                except Exception as exc:
                    print(f"exc: {exc}")
                    print(f"[Retry {attempt + 1}] {exc}")
                    await asyncio.sleep(delay_seconds)
            return default_return

        return wrapper

    return decorator
