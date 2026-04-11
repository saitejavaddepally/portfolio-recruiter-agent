"""Pydantic request/response schemas used by the API and service layers."""

from pydantic import BaseModel
from typing import List


class Candidate(BaseModel):
    id: str
    name: str
    resume: str


class RankRequest(BaseModel):
    job_description: str
    candidates: List[Candidate]


class RankedCandidate(BaseModel):
    id: str
    name: str
    score: float
    reason: str


class RankResponse(BaseModel):
    ranked_candidates: List[RankedCandidate]


class CompareRequest(BaseModel):
    job_description: str
    candidates: List[Candidate]


class CompareResponse(BaseModel):
    summary: str
    details: dict