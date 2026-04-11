"""Business logic for ranking candidates against a job description."""

import asyncio

from ai.clients.llm_client import call_openrouter
from ai.models import RankedCandidate
from ai.utils.parser import DEFAULT_LLM_PARSE_FALLBACK, safe_parse_json
from ai.utils.retry import retry


@retry(max_retries=3, delay_seconds=1.0, default_return=DEFAULT_LLM_PARSE_FALLBACK)
async def evaluate_candidate(job_description, candidate):
    """Evaluate one candidate using the LLM."""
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

    content = await call_openrouter(prompt)
    return safe_parse_json(content)


async def rank_candidates(job_description, candidates):
    """Evaluate and sort all candidates by score descending."""
    tasks = [evaluate_candidate(job_description, candidate) for candidate in candidates]
    results = await asyncio.gather(*tasks, return_exceptions=True)

    ranked = []
    for candidate, result in zip(candidates, results):
        if isinstance(result, Exception):
            result = {"score": 5, "reason": "LLM error"}

        score = float(result.get("score", 0))
        if score < 0 or score > 10:
            score = 5

        ranked.append(
            RankedCandidate(
                id=candidate.id,
                name=candidate.name,
                score=score,
                reason=result.get("reason", "No reason"),
            )
        )

    ranked.sort(key=lambda candidate: candidate.score, reverse=True)
    return ranked
