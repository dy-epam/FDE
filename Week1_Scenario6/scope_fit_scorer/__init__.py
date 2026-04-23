"""scope_fit_scorer — Scope-Fit rubric scorer for the desk-review agent (iteration 1)."""
from .scorer import (
    CorpusArticle,
    EvidenceCitation,
    InvalidManuscriptError,
    Manuscript,
    ScopeFitScore,
    score,
)

__all__ = [
    "CorpusArticle",
    "EvidenceCitation",
    "InvalidManuscriptError",
    "Manuscript",
    "ScopeFitScore",
    "score",
]
