"""OpenRouter client helpers for chat completion calls."""

import os

import httpx
from dotenv import load_dotenv

load_dotenv()

API_KEY = os.getenv("OPENROUTER_API_KEY")
OPENROUTER_URL = "https://openrouter.ai/api/v1/chat/completions"
DEFAULT_MODEL = "openai/gpt-4o-mini"


async def call_openrouter(prompt: str, model: str = DEFAULT_MODEL) -> str:
    """Send a prompt to OpenRouter and return the assistant message content."""
    async with httpx.AsyncClient(timeout=30.0) as client:
        response = await client.post(
            OPENROUTER_URL,
            headers={
                "Authorization": f"Bearer {API_KEY}",
                "Content-Type": "application/json",
            },
            json={
                "model": model,
                "messages": [{"role": "user", "content": prompt}],
            },
        )

    data = response.json()
    print(f"OpenRouter response: {data}")
    return data["choices"][0]["message"]["content"]
