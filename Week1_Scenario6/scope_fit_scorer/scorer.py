"""Scope-fit scorer for desk-review agent — iteration 1 (deterministic, embedding-based)."""
from __future__ import annotations

import re
from dataclasses import dataclass
from datetime import date, timedelta
from statistics import median
from typing import Optional

_MODEL_NAME = "sentence-transformers/all-MiniLM-L6-v2"
_TOP_K = 5
_RECENT_SIM_THRESHOLD = 0.55
_LOW_RETRIEVAL_THRESHOLD = 0.30
_HIGH_CONF_SIM_THRESHOLD = 0.50
_HIGH_CONF_MIN_COUNT = 3

# Module-level singleton — loaded once, reused for determinism and speed.
_sentence_model = None


def _get_model():
    global _sentence_model
    if _sentence_model is None:
        from sentence_transformers import SentenceTransformer  # noqa: PLC0415
        _sentence_model = SentenceTransformer(_MODEL_NAME)
    return _sentence_model


def _embed(texts: list[str]):
    return _get_model().encode(texts, normalize_embeddings=True)


# ---------------------------------------------------------------------------
# Public dataclasses
# ---------------------------------------------------------------------------

@dataclass(frozen=True)
class Manuscript:
    id: str
    external_id: str
    title: str
    abstract: str
    introduction: str
    keywords: list[str]
    language_detected: str
    sections_parsed_ok: bool


@dataclass(frozen=True)
class CorpusArticle:
    id: str
    title: str
    abstract: str
    published_at: date
    article_type: str


@dataclass(frozen=True)
class EvidenceCitation:
    source: str          # "manuscript" | "corpus"
    location: str        # e.g. "abstract:sentence_2" or corpus article id
    quote: str           # <= 300 chars
    relevance_score: float  # 0.0–1.0


@dataclass(frozen=True)
class ScopeFitScore:
    value: int                    # 1..5
    sub_scores: dict[str, int]    # audience_alignment, recent_content_match, article_type_match
    evidence: list[EvidenceCitation]
    confidence: str               # "HIGH" | "MEDIUM" | "LOW"
    rubric_version: str
    rationale: str                # <= 800 chars


class InvalidManuscriptError(ValueError):
    pass


# ---------------------------------------------------------------------------
# Internal helpers
# ---------------------------------------------------------------------------

def _avg_sim_to_score(avg_sim: float) -> int:
    # Derived from test expectations: PSM≈high (≥0.55), pure-math≈very-low (<0.25).
    # Ambiguity: spec §5 step 3 does not supply explicit thresholds; these are a
    # judgement call documented in output.md.
    if avg_sim >= 0.55:
        return 5
    if avg_sim >= 0.45:
        return 4
    if avg_sim >= 0.35:
        return 3
    if avg_sim >= 0.25:
        return 2
    return 1


def _split_sentences(text: str) -> list[str]:
    return [s.strip() for s in re.split(r"(?<=[.!?])\s+", text) if s.strip()]


def _infer_article_type(manuscript: Manuscript) -> tuple[str, str, str]:
    """Return (inferred_type, evidence_location, evidence_quote)."""
    sentences = _split_sentences(manuscript.abstract)
    patterns: list[tuple[list[str], str]] = [
        (["in this comment", "we comment on"], "comment"),
        (
            [
                "in this review",
                "we review",
                "systematic review",
                "literature review",
                "scoping review",
            ],
            "review",
        ),
        (["in this letter", "in this correspondence"], "letter"),
        (
            [
                "we propose",
                "we evaluate",
                "we present",
                "we develop",
                "we introduce",
                "we investigate",
                "we assess",
                "we analyze",
                "we analyse",
                "we compare",
                "we apply",
                "we demonstrate",
                "we describe",
            ],
            "research",
        ),
    ]
    for i, sent in enumerate(sentences):
        sent_lower = sent.lower()
        for kws, typ in patterns:
            if any(kw in sent_lower for kw in kws):
                return typ, f"abstract:sentence_{i}", sent[:300]
    fallback = sentences[0][:300] if sentences else ""
    return "ambiguous", "abstract:sentence_0", fallback


def _cutoff_date(today: date) -> date:
    try:
        return today.replace(year=today.year - 2)
    except ValueError:
        # Feb-29 in a non-leap target year
        return today - timedelta(days=730)


def _build_rationale(
    audience_alignment: int,
    recent_content_match: int,
    article_type_match: int,
    value: int,
    top_k: list[tuple[CorpusArticle, float]],
    has_corpus: bool,
    inferred_type: str,
) -> str:
    parts: list[str] = [
        f"Embedding model: {_MODEL_NAME}.",
        (
            f"Sub-scores — audience_alignment={audience_alignment}, "
            f"recent_content_match={recent_content_match}, "
            f"article_type_match={article_type_match}; "
            f"overall value={value} (median of sub-scores)."
        ),
    ]
    if not has_corpus:
        parts.append(
            "Empty corpus: no journal articles provided for comparison; "
            "retrieval is meaningless and no applied statistical content match "
            "could be established."
        )
    elif top_k:
        max_sim = top_k[0][1]
        avg_sim = sum(s for _, s in top_k) / len(top_k)
        if max_sim < _LOW_RETRIEVAL_THRESHOLD:
            parts.append(
                f"Retrieval was weak (max_sim={max_sim:.2f}, avg_sim={avg_sim:.2f}): "
                "no corpus article showed meaningful similarity, suggesting no "
                "applied statistical method or topic overlap with recent journal content."
            )
        elif max_sim >= 0.55:
            parts.append(
                f"Retrieval was strong (max_sim={max_sim:.2f}, avg_sim={avg_sim:.2f})."
            )
        else:
            parts.append(
                f"Retrieval was moderate (max_sim={max_sim:.2f}, avg_sim={avg_sim:.2f})."
            )
    if inferred_type == "ambiguous":
        parts.append("Article type inference was ambiguous (no clear marker phrase found).")
    else:
        parts.append(f"Inferred article type: '{inferred_type}'.")
    return " ".join(parts)[:800]


# ---------------------------------------------------------------------------
# Public entry point
# ---------------------------------------------------------------------------

def score(
    manuscript: Manuscript,
    corpus: list[CorpusArticle],
    rubric_version: str,
    today: Optional[date] = None,
) -> ScopeFitScore:
    """Score a manuscript's scope fit against the journal corpus.

    Raises InvalidManuscriptError for structurally invalid manuscripts.
    The `today` parameter exists for deterministic testing; defaults to date.today().
    """
    if today is None:
        today = date.today()

    # Step 1 – input validation
    if not manuscript.abstract:
        raise InvalidManuscriptError("abstract is empty")
    if not manuscript.sections_parsed_ok:
        raise InvalidManuscriptError("sections_parsed_ok is False")

    # Step 2 – non-English fast return (neutral scores, LOW confidence)
    if manuscript.language_detected != "en":
        lang = manuscript.language_detected
        rationale = (
            f"Language detected as '{lang}' (not 'en'). "
            "The scope rubric cannot be applied confidently on non-English content. "
            "Returning neutral scores with LOW confidence pending manual review."
        )[:800]
        return ScopeFitScore(
            value=3,
            sub_scores={
                "audience_alignment": 3,
                "recent_content_match": 3,
                "article_type_match": 3,
            },
            evidence=[
                EvidenceCitation(
                    source="manuscript",
                    location="abstract:sentence_0",
                    quote=manuscript.abstract[:300],
                    relevance_score=0.0,
                )
            ],
            confidence="LOW",
            rubric_version=rubric_version,
            rationale=rationale,
        )

    # Step 3 – embed manuscript and corpus; compute top-K similarities
    ms_text = f"{manuscript.title} {manuscript.abstract}"
    top_k: list[tuple[CorpusArticle, float]] = []

    if corpus:
        corpus_texts = [f"{a.title} {a.abstract}" for a in corpus]
        all_embs = _embed([ms_text] + corpus_texts)
        ms_emb = all_embs[0]
        corpus_embs = all_embs[1:]
        # Stable sort: primary desc by similarity, secondary asc by id for determinism
        raw = sorted(
            [(corpus[i], float(corpus_embs[i] @ ms_emb)) for i in range(len(corpus))],
            key=lambda x: (-x[1], x[0].id),
        )
        top_k = raw[:_TOP_K]

    max_sim = top_k[0][1] if top_k else 0.0
    avg_sim = sum(s for _, s in top_k) / len(top_k) if top_k else 0.0

    # audience_alignment: average top-K similarity mapped to 1–5
    audience_alignment = _avg_sim_to_score(avg_sim)

    # Step 4 – recent_content_match
    cutoff = _cutoff_date(today)
    n_recent_high = sum(
        1 for a, s in top_k if a.published_at >= cutoff and s >= _RECENT_SIM_THRESHOLD
    )
    if n_recent_high >= 3:
        recent_content_match = 5
    elif n_recent_high == 2:
        recent_content_match = 4
    elif n_recent_high == 1:
        recent_content_match = 3
    elif max_sim >= 0.40:
        recent_content_match = 2
    else:
        recent_content_match = 1

    # Step 5 – article_type_match
    inferred_type, type_loc, type_quote = _infer_article_type(manuscript)
    if inferred_type == "comment":
        article_type_match = 1
    elif inferred_type in ("research", "review", "letter"):
        article_type_match = 5
    else:
        article_type_match = 3

    # Step 6 – overall value = median of sub-scores (robust to one-outlier)
    value = int(median([audience_alignment, recent_content_match, article_type_match]))

    # Step 7 – confidence
    high_sim_count = sum(1 for _, s in top_k if s >= _HIGH_CONF_SIM_THRESHOLD)
    if max_sim < _LOW_RETRIEVAL_THRESHOLD:
        confidence = "LOW"
    elif (
        abs(audience_alignment - recent_content_match) <= 1
        and high_sim_count >= _HIGH_CONF_MIN_COUNT
    ):
        confidence = "HIGH"
    else:
        confidence = "MEDIUM"

    # Step 8 – evidence (at least one per sub-score)
    evidence: list[EvidenceCitation] = []
    if top_k:
        for art, sim in top_k[:2]:
            evidence.append(
                EvidenceCitation(
                    source="corpus",
                    location=art.id,
                    quote=f"{art.title}: {art.abstract}"[:300],
                    relevance_score=round(sim, 4),
                )
            )
    else:
        # Empty corpus – cite manuscript to satisfy minimum evidence requirement
        evidence.append(
            EvidenceCitation(
                source="manuscript",
                location="abstract:sentence_0",
                quote=manuscript.abstract[:300],
                relevance_score=0.0,
            )
        )
    # article_type_match evidence: sentence that drove the inference
    evidence.append(
        EvidenceCitation(
            source="manuscript",
            location=type_loc,
            quote=type_quote[:300],
            relevance_score=1.0,
        )
    )

    # Step 9 – rationale
    rationale = _build_rationale(
        audience_alignment,
        recent_content_match,
        article_type_match,
        value,
        top_k,
        bool(corpus),
        inferred_type,
    )

    return ScopeFitScore(
        value=value,
        sub_scores={
            "audience_alignment": audience_alignment,
            "recent_content_match": recent_content_match,
            "article_type_match": article_type_match,
        },
        evidence=evidence,
        confidence=confidence,
        rubric_version=rubric_version,
        rationale=rationale,
    )
