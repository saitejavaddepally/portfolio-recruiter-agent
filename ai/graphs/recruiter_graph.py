from typing import Any, List, TypedDict

from langgraph.graph import END, StateGraph

from ai.services.ranking_service import rank_candidates
from ai.services.comparison_service import compare_candidates


class RecruiterState(TypedDict, total=False):
    job_description: str
    candidates: List[Any]
    ranked_candidates: List[Any]
    comparison: dict[str, Any]


async def rank_node(state: RecruiterState):
    job_description = state.get("job_description", "")
    candidates = state.get("candidates", [])

    print("Running ranking...")

    ranked = await rank_candidates(job_description, candidates)

    print(f"Ranking complete. Top score: {ranked[0].score if ranked else 'N/A'}")

    return {"ranked_candidates": ranked}


def decision_node(state):
    ranked = state.get("ranked_candidates", [])

    if len(ranked) < 2:
        return "end"

    # 🛡️ safety: ensure sorted
    ranked = sorted(ranked, key=lambda x: x.score, reverse=True)

    top_score = ranked[0].score
    second_score = ranked[1].score

    print(f"Top: {top_score}, Second: {second_score}")

    if abs(top_score - second_score) <= 1:
        return "compare"

    if top_score >= 8:
        return "end"

    return "compare"

async def compare_node(state: RecruiterState):
    job_description = state.get("job_description", "")
    candidates = state.get("candidates", [])

    print("Running comparison...")

    result = await compare_candidates(job_description, candidates)

    print("Comparison complete")

    return {"comparison": result}


builder = StateGraph(RecruiterState)

builder.add_node("rank", rank_node)
builder.add_node("compare", compare_node)

builder.set_entry_point("rank")

# Conditional flow (decision-based)
builder.add_conditional_edges(
    "rank",
    decision_node,
    {
        "compare": "compare",
        "end": END,
    },
)

builder.add_edge("compare", END)

graph = builder.compile()