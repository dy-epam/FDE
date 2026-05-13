"""
test_crossref_client.py — Unit tests for A2 Crossref reference verification.

Tests use unittest.mock to avoid live network calls.  This makes the tests
deterministic and fast regardless of Crossref API availability.

Tests verify:
- Successful DOI lookup enriches all Reference fields correctly
- Title fallback is used when DOI is absent
- match_confidence=0.0 when no Crossref match is found
- Batch enrichment triggers correct coverage note flags
- E1 low-coverage warning is emitted when >20% fail
"""
from __future__ import annotations

import json
from unittest.mock import MagicMock, patch

import pytest

from jasi_novelty_agent.crossref_client import (
    enrich_reference,
    enrich_reference_list,
    lookup_by_doi,
    lookup_by_title,
    CROSSREF_SCORE_THRESHOLD,
)
from jasi_novelty_agent.models import Reference


# ---------------------------------------------------------------------------
# Fixtures: Crossref API response shapes
# ---------------------------------------------------------------------------

CROSSREF_DOI_RESPONSE = {
    "status": "ok",
    "message": {
        "DOI": "10.1234/test.001",
        "title": ["A Great Paper"],
        "container-title": ["Journal of Testing"],
        "published": {"date-parts": [[2022, 3, 15]]},
        "author": [
            {"family": "Smith", "given": "Alice"},
            {"family": "Jones", "given": "Bob"},
        ],
        "is-referenced-by-count": 42,
        "score": 150.0,
    },
}

CROSSREF_TITLE_RESPONSE = {
    "status": "ok",
    "message": {
        "items": [
            {
                "DOI": "10.5678/found.by.title",
                "title": ["A Paper Found By Title"],
                "container-title": ["Another Journal"],
                "published": {"date-parts": [[2021]]},
                "author": [{"family": "Brown", "given": "Carol"}],
                "is-referenced-by-count": 10,
                "score": 120.0,
            }
        ]
    },
}

CROSSREF_LOW_SCORE_RESPONSE = {
    "status": "ok",
    "message": {
        "items": [
            {
                "DOI": "10.9999/low.score",
                "title": ["Unrelated Paper"],
                "score": 30.0,
            }
        ]
    },
}

CROSSREF_EMPTY_RESPONSE = {
    "status": "ok",
    "message": {"items": []},
}


# ---------------------------------------------------------------------------
# lookup_by_doi
# ---------------------------------------------------------------------------

class TestLookupByDoi:
    @patch("jasi_novelty_agent.crossref_client._get_json")
    def test_returns_message_on_success(self, mock_get):
        mock_get.return_value = CROSSREF_DOI_RESPONSE
        result = lookup_by_doi("10.1234/test.001")
        assert result is not None
        assert result["DOI"] == "10.1234/test.001"
        assert result["title"] == ["A Great Paper"]

    @patch("jasi_novelty_agent.crossref_client._get_json")
    def test_returns_none_on_network_failure(self, mock_get):
        mock_get.return_value = None
        result = lookup_by_doi("10.9999/missing")
        assert result is None

    @patch("jasi_novelty_agent.crossref_client._get_json")
    def test_returns_none_on_error_status(self, mock_get):
        mock_get.return_value = {"status": "error", "message": {}}
        result = lookup_by_doi("10.9999/error")
        assert result is None


# ---------------------------------------------------------------------------
# lookup_by_title
# ---------------------------------------------------------------------------

class TestLookupByTitle:
    @patch("jasi_novelty_agent.crossref_client._get_json")
    def test_returns_best_match_above_threshold(self, mock_get):
        mock_get.return_value = CROSSREF_TITLE_RESPONSE
        result = lookup_by_title("A Paper Found By Title")
        assert result is not None
        assert result["DOI"] == "10.5678/found.by.title"

    @patch("jasi_novelty_agent.crossref_client._get_json")
    def test_returns_none_when_score_below_threshold(self, mock_get):
        mock_get.return_value = CROSSREF_LOW_SCORE_RESPONSE
        result = lookup_by_title("Anything")
        assert result is None

    @patch("jasi_novelty_agent.crossref_client._get_json")
    def test_returns_none_when_empty_results(self, mock_get):
        mock_get.return_value = CROSSREF_EMPTY_RESPONSE
        result = lookup_by_title("Nothing")
        assert result is None

    @patch("jasi_novelty_agent.crossref_client._get_json")
    def test_returns_none_on_network_failure(self, mock_get):
        mock_get.return_value = None
        result = lookup_by_title("Anything")
        assert result is None


# ---------------------------------------------------------------------------
# enrich_reference
# ---------------------------------------------------------------------------

class TestEnrichReference:
    @patch("jasi_novelty_agent.crossref_client.time.sleep")  # skip actual sleep
    @patch("jasi_novelty_agent.crossref_client.lookup_by_doi")
    def test_doi_lookup_populates_fields(self, mock_doi, mock_sleep):
        mock_doi.return_value = CROSSREF_DOI_RESPONSE["message"]
        ref = Reference(
            ref_id="r1",
            crossref_doi="10.1234/test.001",
            title="A Great Paper",
            journal=None,
            year=None,
        )
        enriched = enrich_reference(ref)
        assert enriched.title == "A Great Paper"
        assert enriched.journal == "Journal of Testing"
        assert enriched.year == 2022
        assert enriched.authors == ["Smith, Alice", "Jones, Bob"]
        assert enriched.citation_count == 42
        assert enriched.match_confidence == pytest.approx(1.0)

    @patch("jasi_novelty_agent.crossref_client.time.sleep")
    @patch("jasi_novelty_agent.crossref_client.lookup_by_title")
    @patch("jasi_novelty_agent.crossref_client.lookup_by_doi")
    def test_title_fallback_used_when_doi_lookup_fails(self, mock_doi, mock_title, mock_sleep):
        mock_doi.return_value = None   # DOI lookup fails
        mock_title.return_value = CROSSREF_TITLE_RESPONSE["message"]["items"][0]
        ref = Reference(
            ref_id="r2",
            crossref_doi="10.bad/doi",
            title="A Paper Found By Title",
            journal=None,
            year=None,
        )
        enriched = enrich_reference(ref)
        assert enriched.crossref_doi == "10.5678/found.by.title"
        assert enriched.match_confidence > 0.0
        assert enriched.match_confidence < 1.0

    @patch("jasi_novelty_agent.crossref_client.time.sleep")
    @patch("jasi_novelty_agent.crossref_client.lookup_by_title")
    @patch("jasi_novelty_agent.crossref_client.lookup_by_doi")
    def test_no_match_gives_zero_confidence(self, mock_doi, mock_title, mock_sleep):
        mock_doi.return_value = None
        mock_title.return_value = None
        ref = Reference(
            ref_id="r3",
            crossref_doi=None,
            title="Completely Unknown Paper",
            journal=None,
            year=None,
        )
        enriched = enrich_reference(ref)
        assert enriched.match_confidence == 0.0
        assert enriched.ref_id == "r3"

    @patch("jasi_novelty_agent.crossref_client.time.sleep")
    @patch("jasi_novelty_agent.crossref_client.lookup_by_doi")
    def test_sleep_called_for_rate_limiting(self, mock_doi, mock_sleep):
        mock_doi.return_value = CROSSREF_DOI_RESPONSE["message"]
        ref = Reference(ref_id="r4", crossref_doi="10.1234/x", title="X", journal=None, year=None)
        enrich_reference(ref, rate_limit_delay=0.5)
        mock_sleep.assert_called_once_with(0.5)


# ---------------------------------------------------------------------------
# enrich_reference_list (batch)
# ---------------------------------------------------------------------------

class TestEnrichReferenceList:
    @patch("jasi_novelty_agent.crossref_client.enrich_reference")
    def test_coverage_note_low_coverage_when_many_fail(self, mock_enrich):
        """APD §6 E1: low coverage flag when >20% references fail match."""
        # 7 matched, 3 unmatched → 30% failure rate
        matched = Reference(ref_id="rx", crossref_doi="10.x/x", title="X", journal=None, year=2020)
        unmatched = Reference(ref_id="ry", crossref_doi=None, title="Y", journal=None, year=2019)

        mock_enrich.side_effect = (
            [matched] * 7 + [unmatched] * 3
        )

        raw_refs = [
            Reference(ref_id=f"r{i}", crossref_doi=None, title=f"T{i}", journal=None, year=2020)
            for i in range(10)
        ]
        enriched, coverage = enrich_reference_list(raw_refs)

        assert coverage.low_coverage_flag is True
        assert coverage.total_references == 10
        assert coverage.unmatched_references == 3

    @patch("jasi_novelty_agent.crossref_client.enrich_reference")
    def test_coverage_note_good_coverage(self, mock_enrich):
        matched = Reference(ref_id="rx", crossref_doi="10.x/x", title="X", journal=None, year=2020)
        mock_enrich.return_value = matched

        raw_refs = [
            Reference(ref_id=f"r{i}", crossref_doi=f"10.x/{i}", title=f"T{i}", journal=None, year=2020)
            for i in range(10)
        ]
        enriched, coverage = enrich_reference_list(raw_refs)
        assert coverage.low_coverage_flag is False
        assert coverage.match_rate == pytest.approx(1.0)

    @patch("jasi_novelty_agent.crossref_client.enrich_reference")
    def test_returns_same_count_as_input(self, mock_enrich):
        ref = Reference(ref_id="r1", crossref_doi="10.x/1", title="T", journal=None, year=2021)
        mock_enrich.return_value = ref
        raw_refs = [ref] * 5
        enriched, _ = enrich_reference_list(raw_refs)
        assert len(enriched) == 5
