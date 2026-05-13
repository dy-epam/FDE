"""
crossref_client.py — A2: Crossref reference verification.

Implements A2 (Execute Crossref reference verification for all cited prior works).
Autonomy level: Acts + Human Notified (APD §5 A2).

Crossref public API — no authentication required.
Rate limit: polite pool when User-Agent mailto: is set; otherwise unknown pool.
We set a mailto to access the polite pool as recommended by Crossref.

API documentation: https://api.crossref.org/swagger-ui/index.html
"""
from __future__ import annotations

import logging
import time
from typing import Optional
from urllib.parse import quote

import urllib.request
import json

from .models import CrossrefCoverageNote, Reference

logger = logging.getLogger(__name__)

# ---------------------------------------------------------------------------
# Constants
# ---------------------------------------------------------------------------

CROSSREF_API_BASE = "https://api.crossref.org"
CROSSREF_WORKS_ENDPOINT = f"{CROSSREF_API_BASE}/works"

# Contact email embedded in User-Agent for Crossref polite pool.
# ASSUMPTION: The deploying organisation must replace this with a real address.
# No organisational email was provided in the APD.
POLITE_MAILTO = "jasi-agent@example.com"

# Conservative inter-request delay (seconds) to stay within polite pool.
# Crossref polite pool allows ~50 req/s but we default to 5 req/s to be safe.
DEFAULT_RATE_LIMIT_DELAY_SECONDS = 0.2

# Minimum Crossref score to consider a title-based match acceptable.
# The APD does not specify this threshold — see Questions gap Q5.
# ASSUMPTION: 70.0 is a conservative starting point; should be validated
# against real editorial data before production use.
CROSSREF_SCORE_THRESHOLD = 70.0


# ---------------------------------------------------------------------------
# Internal HTTP helper (no external dependency — uses stdlib urllib)
# ---------------------------------------------------------------------------

def _get_json(url: str, mailto: str, timeout: int = 10) -> Optional[dict]:
    """
    Perform a GET request and return parsed JSON, or None on failure.

    Uses urllib so there is no external HTTP dependency beyond the standard
    library.  Production code should replace this with requests or httpx
    for better error handling and retry logic.
    """
    user_agent = f"JASI-NoveltyAgent/0.1 (mailto:{mailto})"
    req = urllib.request.Request(url, headers={"User-Agent": user_agent})
    try:
        with urllib.request.urlopen(req, timeout=timeout) as resp:
            return json.loads(resp.read().decode("utf-8"))
    except Exception as exc:
        logger.warning("Crossref request failed for %s: %s", url, exc)
        return None


# ---------------------------------------------------------------------------
# DOI look-up  (fast path — exact DOI provided)
# ---------------------------------------------------------------------------

def lookup_by_doi(doi: str, mailto: str = POLITE_MAILTO) -> Optional[dict]:
    """
    Retrieve a single Crossref work record by DOI.

    Returns the raw Crossref 'message' dict, or None if lookup fails.
    """
    encoded = quote(doi, safe="")
    url = f"{CROSSREF_WORKS_ENDPOINT}/{encoded}"
    data = _get_json(url, mailto)
    if data and data.get("status") == "ok":
        return data.get("message")
    return None


# ---------------------------------------------------------------------------
# Title-based fuzzy look-up  (fallback when no DOI is available)
# ---------------------------------------------------------------------------

def lookup_by_title(title: str, mailto: str = POLITE_MAILTO) -> Optional[dict]:
    """
    Search Crossref by title and return the best-scoring match if above threshold.

    Returns the raw Crossref work record dict, or None if no confident match.
    """
    encoded = quote(title, safe="")
    url = f"{CROSSREF_WORKS_ENDPOINT}?query.title={encoded}&rows=1&select=DOI,title,score,author,published,is-referenced-by-count,container-title"
    data = _get_json(url, mailto)
    if not data or data.get("status") != "ok":
        return None
    items = data.get("message", {}).get("items", [])
    if not items:
        return None
    best = items[0]
    if best.get("score", 0) < CROSSREF_SCORE_THRESHOLD:
        logger.debug(
            "Title match score %.1f below threshold %.1f for: %s",
            best.get("score", 0),
            CROSSREF_SCORE_THRESHOLD,
            title[:80],
        )
        return None
    return best


# ---------------------------------------------------------------------------
# Reference enrichment  (core of A2)
# ---------------------------------------------------------------------------

def _extract_year(work: dict) -> Optional[int]:
    """Extract publication year from a Crossref work record."""
    published = work.get("published") or work.get("published-print") or work.get("published-online")
    if published:
        parts = published.get("date-parts", [[]])
        if parts and parts[0]:
            return parts[0][0]
    return None


def _extract_authors(work: dict) -> list[str]:
    """Return list of 'Family, Given' author strings from a Crossref work record."""
    authors = []
    for author in work.get("author", []):
        family = author.get("family", "")
        given = author.get("given", "")
        if family:
            authors.append(f"{family}, {given}".strip(", "))
    return authors


def _extract_journal(work: dict) -> Optional[str]:
    """Return the container (journal/venue) title from a Crossref work record."""
    titles = work.get("container-title", [])
    return titles[0] if titles else None


def enrich_reference(
    ref: Reference,
    mailto: str = POLITE_MAILTO,
    rate_limit_delay: float = DEFAULT_RATE_LIMIT_DELAY_SECONDS,
) -> Reference:
    """
    Enrich a single Reference by querying Crossref.

    Attempts DOI lookup first (exact), then falls back to title search.
    Returns a new Reference with all available Crossref fields populated.
    Modifies match_confidence based on how the match was found.

    Side-effect: sleeps for rate_limit_delay to stay within polite pool limits.
    """
    work: Optional[dict] = None
    match_confidence: float = 0.0

    # Fast path: DOI already provided
    if ref.crossref_doi:
        work = lookup_by_doi(ref.crossref_doi, mailto)
        if work:
            match_confidence = 1.0  # Exact DOI match = full confidence

    # Fallback: title search
    if work is None and ref.title:
        work = lookup_by_title(ref.title, mailto)
        if work:
            raw_score = work.get("score", 0.0)
            # Normalise Crossref score to 0–1 range (scores are typically 0–200)
            match_confidence = min(raw_score / 200.0, 1.0)

    time.sleep(rate_limit_delay)

    if work is None:
        logger.info("No Crossref match for ref_id=%s title=%s", ref.ref_id, ref.title)
        return Reference(
            ref_id=ref.ref_id,
            crossref_doi=ref.crossref_doi,
            title=ref.title,
            journal=ref.journal,
            year=ref.year,
            authors=ref.authors,
            citation_count=ref.citation_count,
            match_confidence=0.0,
        )

    return Reference(
        ref_id=ref.ref_id,
        crossref_doi=work.get("DOI") or ref.crossref_doi,
        title=(work.get("title", [None]) or [None])[0] or ref.title,
        journal=_extract_journal(work) or ref.journal,
        year=_extract_year(work) or ref.year,
        authors=_extract_authors(work) or ref.authors,
        citation_count=work.get("is-referenced-by-count"),
        match_confidence=match_confidence,
    )


# ---------------------------------------------------------------------------
# Batch enrichment  — main A2 entry point
# ---------------------------------------------------------------------------

def enrich_reference_list(
    references: list[Reference],
    mailto: str = POLITE_MAILTO,
    rate_limit_delay: float = DEFAULT_RATE_LIMIT_DELAY_SECONDS,
) -> tuple[list[Reference], CrossrefCoverageNote]:
    """
    A2 — Execute Crossref reference verification for all cited prior works.

    Accepts a raw reference list (from A1 extraction).
    Returns:
    - enriched_references: list[Reference] with Crossref metadata populated
    - coverage_note: CrossrefCoverageNote summarising match quality

    The coverage note is included in the evidence pack header (A7).
    If low_coverage_flag is True, escalation E1 is triggered (AE must be
    notified at pack delivery per APD §6 E1).

    Failure handling:
    - Individual Crossref lookup failures are logged and result in a Reference
      with match_confidence=0.0. The batch continues.
    - If the entire batch fails (e.g. network outage), the caller should
      trigger escalation E6 (ScholarOne/IT — 4-hour SLA).
    """
    enriched: list[Reference] = []
    for ref in references:
        enriched_ref = enrich_reference(ref, mailto=mailto, rate_limit_delay=rate_limit_delay)
        enriched.append(enriched_ref)

    coverage_note = CrossrefCoverageNote.from_reference_list(enriched)

    if coverage_note.low_coverage_flag:
        logger.warning(
            "LOW CROSSREF COVERAGE — submission has %.0f%% match rate "
            "(%d/%d matched). Escalation E1 required at pack delivery.",
            coverage_note.match_rate * 100,
            coverage_note.matched_references,
            coverage_note.total_references,
        )

    return enriched, coverage_note
