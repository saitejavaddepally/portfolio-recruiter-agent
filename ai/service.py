"""Compatibility module re-exporting refactored service functions."""

from ai.services.comparison_service import compare_candidates
from ai.services.ranking_service import evaluate_candidate, rank_candidates

__all__ = ["evaluate_candidate", "rank_candidates", "compare_candidates"]