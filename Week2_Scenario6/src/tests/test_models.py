"""
test_models.py — Unit tests for domain models.

Tests verify that all APD-specified field contracts, threshold guards,
and immutability rules are correctly represented in the dataclasses.
"""
from __future__ import annotations

import pytest
from datetime import datetime, timezone

from jasi_novelty_agent.models import (
    AuditRecord,
    Claim,
    CrossrefCoverageNote,
    DecisionOutcome,
    EvidencePack,
    NoveltyFlag,
    ProximityEntry,
    RationaleTemplate,
    Reference,
    SignalFlag,
)


# ---------------------------------------------------------------------------
# Claim
# ---------------------------------------------------------------------------

class TestClaim:
    def test_low_confidence_below_threshold(self):
        """APD §5 A1: claims with confidence <0.6 must be flagged."""
        claim = Claim(
            claim_id="c1",
            claim_text="We propose a novel method for X",
            claim_section="abstract",
            confidence_of_extraction=0.55,
        )
        assert claim.is_low_confidence() is True

    def test_not_low_confidence_at_threshold(self):
        """Boundary: confidence == 0.6 is NOT low-confidence."""
        claim = Claim(
            claim_id="c2",
            claim_text="We show improved results on Y",
            claim_section="introduction",
            confidence_of_extraction=0.60,
        )
        assert claim.is_low_confidence() is False

    def test_not_low_confidence_above_threshold(self):
        claim = Claim(
            claim_id="c3",
            claim_text="Contribution Z is novel",
            claim_section="introduction",
            confidence_of_extraction=0.95,
        )
        assert claim.is_low_confidence() is False


# ---------------------------------------------------------------------------
# Reference
# ---------------------------------------------------------------------------

class TestReference:
    def test_is_matched_with_doi(self):
        ref = Reference(
            ref_id="r1",
            crossref_doi="10.1234/example",
            title="Some Title",
            journal="Some Journal",
            year=2022,
        )
        assert ref.is_matched() is True

    def test_is_not_matched_without_doi(self):
        ref = Reference(
            ref_id="r2",
            crossref_doi=None,
            title="Missing DOI Paper",
            journal=None,
            year=2021,
        )
        assert ref.is_matched() is False

    def test_is_not_matched_with_empty_doi(self):
        ref = Reference(
            ref_id="r3",
            crossref_doi="  ",
            title="Empty DOI Paper",
            journal=None,
            year=2020,
        )
        assert ref.is_matched() is False

    def test_default_authors_is_empty_list(self):
        ref = Reference(ref_id="r4", crossref_doi=None, title=None, journal=None, year=None)
        assert ref.authors == []


# ---------------------------------------------------------------------------
# CrossrefCoverageNote
# ---------------------------------------------------------------------------

class TestCrossrefCoverageNote:
    def _make_refs(self, doi_count: int, no_doi_count: int) -> list[Reference]:
        refs = []
        for i in range(doi_count):
            refs.append(Reference(
                ref_id=f"r_doi_{i}",
                crossref_doi=f"10.1234/test.{i}",
                title=f"Title {i}",
                journal=None,
                year=2020,
            ))
        for i in range(no_doi_count):
            refs.append(Reference(
                ref_id=f"r_nodoi_{i}",
                crossref_doi=None,
                title=f"Unmatched Title {i}",
                journal=None,
                year=2019,
            ))
        return refs

    def test_low_coverage_flag_true_above_20_percent(self):
        """APD §5 A2: E1 triggered when >20% fail Crossref match."""
        refs = self._make_refs(doi_count=7, no_doi_count=3)  # 30% unmatched
        note = CrossrefCoverageNote.from_reference_list(refs)
        assert note.low_coverage_flag is True
        assert note.total_references == 10
        assert note.matched_references == 7
        assert note.unmatched_references == 3

    def test_low_coverage_flag_false_at_20_percent(self):
        """Boundary: exactly 20% failure rate — NOT a low-coverage flag."""
        refs = self._make_refs(doi_count=8, no_doi_count=2)   # 20% unmatched
        note = CrossrefCoverageNote.from_reference_list(refs)
        assert note.low_coverage_flag is False

    def test_low_coverage_flag_false_below_threshold(self):
        refs = self._make_refs(doi_count=10, no_doi_count=1)  # 9% unmatched
        note = CrossrefCoverageNote.from_reference_list(refs)
        assert note.low_coverage_flag is False

    def test_empty_reference_list(self):
        note = CrossrefCoverageNote.from_reference_list([])
        assert note.match_rate == 0.0
        assert note.low_coverage_flag is False

    def test_match_rate_calculation(self):
        refs = self._make_refs(doi_count=3, no_doi_count=1)
        note = CrossrefCoverageNote.from_reference_list(refs)
        assert note.match_rate == pytest.approx(0.75)


# ---------------------------------------------------------------------------
# EvidencePack
# ---------------------------------------------------------------------------

def _make_minimal_pack(
    submission_id: str = "sub-001",
    flags: list[SignalFlag] | None = None,
) -> EvidencePack:
    coverage_note = CrossrefCoverageNote(
        total_references=5,
        matched_references=5,
        unmatched_references=0,
        low_coverage_flag=False,
    )
    return EvidencePack(
        submission_id=submission_id,
        extracted_claims=[],
        reference_map=[],
        proximity_map=[],
        signal_flags=flags or [],
        crossref_coverage_note=coverage_note,
        pack_generation_timestamp=datetime.now(tz=timezone.utc),
        ae_verdict=None,
        ae_reasoning=None,
    )


class TestEvidencePack:
    def test_blank_fields_at_creation(self):
        """APD §3 A7, §7 F4: ae_verdict and ae_reasoning must be None at creation."""
        pack = _make_minimal_pack()
        assert pack.ae_verdict is None
        assert pack.ae_reasoning is None

    def test_has_optics_risk_true(self):
        """APD §6 E3: OPTICS_RISK_VENUE flag triggers EiC copy."""
        flag = SignalFlag(
            flag_type=NoveltyFlag.OPTICS_RISK_VENUE,
            claim_id="c1",
            ref_id="r1",
        )
        pack = _make_minimal_pack(flags=[flag])
        assert pack.has_optics_risk() is True

    def test_has_optics_risk_false(self):
        flag = SignalFlag(
            flag_type=NoveltyFlag.SMALL_DELTA_RISK,
            claim_id="c1",
            ref_id="r1",
        )
        pack = _make_minimal_pack(flags=[flag])
        assert pack.has_optics_risk() is False

    def test_unreviewed_flags_returns_unreviewed(self):
        """APD §5 A4: unreviewed flags block decision logging."""
        reviewed_flag = SignalFlag(
            flag_type=NoveltyFlag.SMALL_DELTA_RISK,
            claim_id="c1",
            ae_confirmed=True,
        )
        unreviewed_flag = SignalFlag(
            flag_type=NoveltyFlag.RESTATEMENT_RISK,
            claim_id="c2",
            ae_confirmed=None,
        )
        pack = _make_minimal_pack(flags=[reviewed_flag, unreviewed_flag])
        unreviewed = pack.unreviewed_flags()
        assert len(unreviewed) == 1
        assert unreviewed[0].flag_type == NoveltyFlag.RESTATEMENT_RISK

    def test_is_decision_blocked_with_unreviewed_flags(self):
        unreviewed_flag = SignalFlag(
            flag_type=NoveltyFlag.SMALL_DELTA_RISK,
            claim_id="c1",
            ae_confirmed=None,
        )
        pack = _make_minimal_pack(flags=[unreviewed_flag])
        assert pack.is_decision_blocked() is True

    def test_is_decision_not_blocked_all_reviewed(self):
        reviewed_flag = SignalFlag(
            flag_type=NoveltyFlag.SMALL_DELTA_RISK,
            claim_id="c1",
            ae_confirmed=True,
        )
        pack = _make_minimal_pack(flags=[reviewed_flag])
        assert pack.is_decision_blocked() is False

    def test_is_decision_not_blocked_no_flags(self):
        pack = _make_minimal_pack(flags=[])
        assert pack.is_decision_blocked() is False


# ---------------------------------------------------------------------------
# RationaleTemplate
# ---------------------------------------------------------------------------

class TestRationaleTemplate:
    def test_all_blanks_filled_false_when_empty(self):
        """APD §7 F4: template with empty blanks must fail completeness check."""
        tmpl = RationaleTemplate(
            submission_id="sub-001",
            pack_id="pack-sub-001",
            language_stubs=[],
            ae_final_assessment=None,
            eic_endorsement=None,
        )
        assert tmpl.all_blanks_filled() is False

    def test_all_blanks_filled_false_when_only_ae_filled(self):
        tmpl = RationaleTemplate(
            submission_id="sub-001",
            pack_id="pack-sub-001",
            language_stubs=[],
            ae_final_assessment="Accepted for review",
            eic_endorsement=None,
        )
        assert tmpl.all_blanks_filled() is False

    def test_all_blanks_filled_true_when_both_filled(self):
        tmpl = RationaleTemplate(
            submission_id="sub-001",
            pack_id="pack-sub-001",
            language_stubs=[],
            ae_final_assessment="Accepted for review",
            eic_endorsement="EiC endorses AE assessment",
        )
        assert tmpl.all_blanks_filled() is True

    def test_whitespace_only_fields_not_considered_filled(self):
        tmpl = RationaleTemplate(
            submission_id="sub-001",
            pack_id="pack-sub-001",
            language_stubs=[],
            ae_final_assessment="   ",
            eic_endorsement="EiC endorses",
        )
        assert tmpl.all_blanks_filled() is False


# ---------------------------------------------------------------------------
# NoveltyFlag vocabulary completeness
# ---------------------------------------------------------------------------

class TestNoveltyFlagVocabulary:
    def test_all_apd_flags_present(self):
        """APD §3 A4: all five flags from the controlled vocabulary must exist."""
        expected = {
            "SMALL_DELTA_RISK",
            "RESTATEMENT_RISK",
            "SELF_CITATION_OVERLAP",
            "OPTICS_RISK_VENUE",
            "INSUFFICIENT_CROSSREF_COVERAGE",
        }
        actual = {f.value for f in NoveltyFlag}
        assert actual == expected
