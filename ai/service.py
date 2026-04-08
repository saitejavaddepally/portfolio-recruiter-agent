import os
import json
import asyncio
import httpx
from dotenv import load_dotenv
from ai.models import RankedCandidate
import asyncio

load_dotenv()

API_KEY = os.getenv("OPENROUTER_API_KEY")

OPENROUTER_URL = "https://openrouter.ai/api/v1/chat/completions"

def retry(max_retries=3):
    def decorator(func):
        async def wrapper(*args, **kwargs):
            for attempt in range(max_retries):
                try:
                    return await func(*args, **kwargs)
                except Exception as e:
                    print(f"[Retry {attempt+1}] {e}")
                    await asyncio.sleep(1)
            return {"score": 5, "reason": "Failed after retries"}
        return wrapper
    return decorator

@retry()
async def evaluate_candidate(job_description, candidate):
    prompt = f"""
        You are an expert recruiter.

        Job Description:
        {job_description}

        Candidate Resume:
        {candidate.resume}

        Give:
        1. Score out of 10
        2. Short reason

        Respond ONLY in JSON:
        {{"score": number, "reason": "text"}}
    """

    async with httpx.AsyncClient(timeout=30.0) as client:
        response = await client.post(
            OPENROUTER_URL,
            headers={
                "Authorization": f"Bearer {API_KEY}",
                "Content-Type": "application/json",
            },
            json={
                "model": "openai/gpt-4o-mini",
                "messages": [
                    {"role": "user", "content": prompt}
                ],
            },
        )

    data = response.json()
    content = data["choices"][0]["message"]["content"]

    return safe_parse(content)

async def rank_candidates(job_description, candidates):
    tasks = [
        evaluate_candidate(job_description, c)
        for c in candidates
    ]

    results = await asyncio.gather(*tasks, return_exceptions=True)

    ranked = []

    for c, res in zip(candidates, results):

        if isinstance(res, Exception):
            res = {"score": 5, "reason": "LLM error"}

        score = float(res.get("score", 0))

        # safety check
        if score < 0 or score > 10:
            score = 5

        ranked.append(
            RankedCandidate(
                id=c.id,
                name=c.name,
                score=score,
                reason=res.get("reason", "No reason")
            )
        )

    ranked.sort(key=lambda x: x.score, reverse=True)

    return ranked