"""Business logic for multi-candidate comparison against a job description."""

from ai.clients.llm_client import call_openrouter
from ai.utils.parser import safe_parse_json
from ai.utils.retry import retry


def _format_candidates(candidates) -> str:
    """Build the text block listing candidates and resumes for the LLM prompt."""
    formatted = ""
    for candidate in candidates:
        formatted += f"""
Candidate: {candidate.name}
Resume:
{candidate.resume}

"""
    return formatted


@retry(
    max_retries=3,
    delay_seconds=1.0,
    default_return={"summary": "Comparison failed after retries.", "details": {}},
)
async def compare_candidates(job_description, candidates):
    """Generate a comparison summary and detailed dimensions for candidates."""
    formatted_candidates = _format_candidates(candidates)

    prompt = f"""
You are an expert recruiter.

Job Description:
{job_description}

Compare the following candidates:

{formatted_candidates}

Give:
1. A short summary of who is best
2. A detailed comparison in JSON format like:

{{
  "summary": "text",
  "details": {{
    "skills": "comparison",
    "experience": "comparison",
    "overall": "final verdict"
  }}
}}

Respond ONLY in JSON.
"""

    content = await call_openrouter(prompt)
    print(f"LLM response: {content}")
    return safe_parse_json(content)
