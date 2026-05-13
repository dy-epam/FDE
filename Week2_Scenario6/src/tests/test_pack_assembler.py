"""
test_pack_assembler.py — Unit tests for A7 evidence pack assembly.

Tests verify:
- Pack is assembled correctly from all upstream outputs
- Blank fields are None at creation
- E1, E2, E3 warnings are logged at appropriate thresholds
- validate_pack_completeness catches KPI K5 violations and governance issues
"""
from __future__ import annotations

import logging
from datetime import datetime, timezone

import pytest

from jasi_novelty_agent.models import (
    Claim,
    CrossrefCoverageNote,
    EvidencePack,
    NoveltyFlag,
    ProximityEntry,
    Reference,
    SignalFlag,
)
from jasi_novelty_agent.pack_assembler import assemble_evidence_pack, validate_pack_completeness


# ---------------------------------------------------------------------------
# Helpers
# ---------------------------------------------------------------------------

def _make_claim(claim_id: str, confidence: float = 0.9) -> Claim:
    return Claim(
        claim_id=claim_id,
        claim_text=f"Contribution {claim_id}",
        claim_section="abstract",
        confidence_of_extraction=confidence,
    )


def _make_matched_ref(ref_id: str) -> Reference:
    return Reference(
        ref_id=ref_id,
        crossref_doi=f"10.1234/{ref_id}",
        title=f"Paper {ref_id}",
        journal="Test Journal",
        year=2022,
    )


def _make_unmatched_ref(ref_id: str) -> Reference:
    return Reference(
        ref_id=ref_id,
        crossref_doi=None,
        title=f"Unmatched Paper {ref_id}",
        journal=None,
        year=2021,
    )


# ---------------------------------------------------------------------------
# assemble_evidence_pack
# ---------------------------------------------------------------------------

class TestAssembleEvidencePack:
    def test_blank_fields_at_creation(self):
        """APD §3 A7: ae_verdict and ae_reasoning must be None at pack creation."""
        pack = assemble_evidence_pack(
            submission_id="sub-100",
            claims=[_make_claim("c1")],
            references=[_make_matched_ref("r1")],
            proximity_map=[],
            signal_flags=[],
        )
        assert pack.ae_verdict is None
        assert pack.ae_reasoning is None

    def test_submission_id_preserved(self):
        pack = assemble_evidence_pack(
            submission_id="sub-XYZ",
            claims=[],
            references=[],
            proximity_map=[],
            signal_flags=[],
        )
        assert pack.submission_id == "sub-XYZ"

    def test_all_inputs_included_in_pack(self):
        claims = [_make_claim("c1"), _make_claim("c2")]
        refs = [_make_matched_ref("r1"), _make_matched_ref("r2")]
        proximity = [ProximityEntry(claim_id="c1", linked_ref_ids=["r1"])]
        flags = [SignalFlag(flag_type=NoveltyFlag.SMALL_DELTA_RISK, claim_id="c1", ae_confirmed=None)]

        pack = assemble_evidence_pack(
            submission_id="sub-200",
            claims=claims,
            references=refs,
            proximity_map=proximity,
            signal_flags=flags,
        )
        assert len(pack.extracted_claims) == 2
        assert len(pack.reference_map) == 2
        assert len(pack.proximity_map) == 1
        assert len(pack.signal_flags) == 1

    def test_coverage_note_computed_from_refs_when_not_provided(self):
        refs = [_make_matched_ref("r1"), _make_unmatched_ref("r2")]
        pack = assemble_evidence_pick = assemble_evidence_pack(
            submission_id="sub-300",
            claims=[],
            references=refs,
            proximity_map=[],
            signal_flags=[],
            coverage_note=None,  # Should be computed
        )
        assert pack.crossref_coverage_note.total_references == 2
        assert pack.crossref_coverage_note.matched_references == 1

    def test_pack_generation_timestamp_is_set(self):
        pack = assemble_evidence_pack(
            submission_id="sub-400",
            claims=[],
            references=[],
            proximity_map=[],
            signal_flags=[],
        )
        assert pack.pack_generation_timestamp is not None
        assert isinstance(pack.pack_generation_timestamp, datetime)

    def test_e2_warning_logged_when_high_low_confidence_rate(self, caplog):
        """APD §6 E2: >30% low-confidence claims triggers AE escalation warning."""
        claims = [
            _make_claim("c1", confidence=0.4),  # low
            _make_claim("c2", confidence=0.4),  # low
            _make_claim("c3", confidence=0.4),  # low
            _make_claim("c4", confidence=0.9),  # normal
        ]
        with caplog.at_level(logging.WARNING, logger="jasi_novelty_agent.pack_assembler"):
            assemble_evidence_pack(
                submission_id="sub-500",
                claims=claims,
                references=[],
                proximity_map=[],
                signal_flags=[],
            )
        assert any("E2" in r.message for r in caplog.records)

    def test_e3_warning_logged_when_optics_risk_present(self, caplog):
        """APD §6 E3: OPTICS_RISK_VENUE triggers EiC copy warning."""
        flags = [SignalFlag(
            flag_type=NoveltyFlag.OPTICS_RISK_VENUE,
            claim_id="c1",
            ae_confirmed=None,
        )]
        with caplog.at_level(logging.WARNING, logger="jasi_novelty_agent.pack_assembler"):
            assemble_evidence_pack(
                submission_id="sub-600",
                claims=[],
                references=[],
                proximity_map=[],
                signal_flags=flags,
            )
        assert any("E3" in r.message for r in caplog.records)

    def test_e1_warning_logged_on_low_coverage(self, caplog):
        """APD §6 E1: >20% unmatched refs triggers low-coverage warning."""
        refs = [_make_matched_ref(f"r{i}") for i in range(7)] + \
               [_make_unmatched_ref(f"u{i}") for i in range(3)]  # 30% fail
        with caplog.at_level(logging.WARNING, logger="jasi_novelty_agent.pack_assembler"):
            assemble_evidence_pack(
                submission_id="sub-700",
                claims=[],
                references=refs,
                proximity_map=[],
                signal_flags=[],
            )
        assert any("E1" in r.message for r in caplog.records)


# ---------------------------------------------------------------------------
# validate_pack_completeness
# ---------------------------------------------------------------------------

class TestValidatePackCompleteness:
    def _make_good_pack(self) -> EvidencePack:
        coverage = CrossrefCoverageNote(
            total_references=10,
            matched_references=9,
            unmatched_references=1,
            low_coverage_flag=False,
        )
        return EvidencePack(
            submission_id="sub-001",
            extracted_claims=[_make_claim("c1")],
            reference_map=[_make_matched_ref("r1")],
            proximity_map=[],
            signal_flags=[],
            crossref_coverage_note=coverage,
            pack_generation_timestamp=datetime.now(tz=timezone.utc),
            ae_verdict=None,
            ae_reasoning=None,
        )

    def test_good_pack_has_no_warnings(self):
        pack = self._make_good_pack()
        warnings = validate_pack_completeness(pack)
        assert warnings == []

    def test_low_crossref_match_rate_triggers_kpi_warning(self):
        coverage = CrossrefCoverageNote(
            total_references=10,
            matched_references=7,
            unmatched_references=3,
            low_coverage_flag=True,
        )
        pack = EvidencePack(
            submission_id="sub-002",
            extracted_claims=[],
            reference_map=[],
            proximity_map=[],
            signal_flags=[],
            crossref_coverage_note=coverage,
            pack_generation_timestamp=datetime.now(tz=timezone.utc),
        )
        warnings = validate_pack_completeness(pack)
        assert any("K5" in w for w in warnings)

    def test_prefilled_ae_verdict_triggers_governance_warning(self):
        pack = self._make_good_pack()
        pack.ae_verdict = "Pre-filled verdict"  # Violation of F4
        warnings = validate_pack_completeness(pack)
        assert any("ae_verdict" in w for w in warnings)

    def test_prefilled_ae_reasoning_triggers_governance_warning(self):
        pack = self._make_good_pack()
        pack.ae_reasoning = "Pre-filled reasoning"
        warnings = validate_pack_completeness(pack)
        assert any("ae_reasoning" in w for w in warnings)

    def test_empty_claims_triggers_warning(self):
        coverage = CrossrefCoverageNote(
            total_references=5,
            matched_references=5,
            unmatched_references=0,
            low_coverage_flag=False,
        )
        pack = EvidencePack(
            submission_id="sub-003",
            extracted_claims=[],   # Empty — possible A1 failure
            reference_map=[],
            proximity_map=[],
            signal_flags=[],
            crossref_coverage_note=coverage,
            pack_generation_timestamp=datetime.now(tz=timezone.utc),
        )
        warnings = validate_pack_completeness(pack)
        assert any("no extracted claims" in w.lower() for w in warnings)
