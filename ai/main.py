from fastapi import FastAPI
from ai.models import RankRequest, RankResponse
from ai.service import rank_candidates

app = FastAPI()

@app.get("/")
def health():
    return {"status": "AI Recruiter Service Running"}


@app.post("/rank-candidates", response_model=RankResponse)
async def rank(req: RankRequest):
    ranked = await rank_candidates(req.job_description, req.candidates)
    return {"ranked_candidates": ranked}