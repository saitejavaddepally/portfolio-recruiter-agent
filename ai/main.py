"""FastAPI API layer exposing recruiter ranking and comparison endpoints."""

from fastapi import FastAPI
from ai.models import RankRequest, RankResponse
from ai.models import CompareRequest, CompareResponse
from ai.services.comparison_service import compare_candidates
from ai.services.ranking_service import rank_candidates


app = FastAPI()

@app.get("/")
def health():
    return {"status": "AI Recruiter Service Running"}


@app.post("/rank-candidates", response_model=RankResponse)
async def rank(req: RankRequest):
    ranked = await rank_candidates(req.job_description, req.candidates)
    return {"ranked_candidates": ranked}


@app.post("/compare-candidates", response_model=CompareResponse)
async def compare(req: CompareRequest):
    result = await compare_candidates(req.job_description, req.candidates)
    return result