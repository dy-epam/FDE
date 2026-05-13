"""
models.py — Domain dataclasses for the JASI Novelty Evidence Agent.

All field names and types are derived directly from the Activity Catalog
in the Agent Purpose Document (APD v1.0, 2026-05-05).  No fields have
been invented; every field is traceable to a specific activity output row.
"""
from __future__ import annotations

from dataclasses import dataclass, field
from datetime import datetime
from enum import Enum
from typing import Optional


# ---------------------------------------------------------------------------
# Controlled flag vocabulary  (APD §3 — A4 output specification)
# ---------------------------------------------------------------------------

class NoveltyFlag(str, Enum):
    """
    Deterministic pattern flags produced by A4 / A5 / A6.

    These are the ONLY permitted flag values.  The vocabulary is closed and
    confirmed in the APD.  Introducing new values requires a governance
    change — see Failure Mode F3.
    """
    SMALL_DELTA_RISK = "SMALL_DELTA_RISK"
    RESTATEMENT_RISK = "RESTATEMENT_RISK"
    SELF_CITATION_OVERLAP = "SELF_CITATION_OVERLAP"
    OPTICS_RISK_VENUE = "OPTICS_RISK_VENUE"
    INSUFFICIENT_CROSSREF_COVERAGE = "INSUFFICIENT_CROSSREF_COVERAGE"


class AutonomyLevel(str, Enum):
    """Autonomy levels from APD §5 Autonomy Matrix."""
    ACTS_HUMAN_NOTIFIED = "acts_human_notified"
    PROPOSES_HUMAN_APPROVES = "proposes_human_approves"


class DecisionOutcome(str, Enum):
    """Known S3 desk-review decision outcomes recorded by human reviewers."""
    ACCEPT_FOR_REVIEW = "accept_for_review"
    DESK_REJECT = "desk_reject"
    BORDERLINE_BP5 = "borderline_bp5"   # APD §6 E4 — substance/optics conflict
    PENDING = "pending"


# ---------------------------------------------------------------------------
# A1 output — Contribution claims
# ---------------------------------------------------------------------------

@dataclass
class Claim:
    """
    One extracted contribution claim from the manuscript abstract / introduction.

    Output of A1 (Ingest manuscript and extract structured contribution claims).
    Field names are verbatim from the APD A1 output column.

    NOTE: A1 itself is BLOCKED — ScholarOne full-text API schema is unconfirmed.
    This dataclass defines the contract that A1 must satisfy when unblocked.
    """
    claim_id: str
    claim_text: str
    claim_section: str          # e.g. "abstract", "introduction"
    confidence_of_extraction: float  # 0.0–1.0; <0.6 triggers F1 / E2

    def is_low_confidence(self) -> bool:
        """True when confidence is below the 0.6 AE-review threshold (APD §5 A1)."""
        return self.confidence_of_extraction < 0.6


# ---------------------------------------------------------------------------
# A2 output — Enriched reference list
# ---------------------------------------------------------------------------

@dataclass
class Reference:
    """
    One enriched reference entry produced by A2 (Crossref reference verification).

    Field names are verbatim from the APD A2 output column.
    """
    ref_id: str
    crossref_doi: Optional[str]
    title: Optional[str]
    journal: Optional[str]
    year: Optional[int]
    authors: list[str] = field(default_factory=list)
    citation_count: Optional[int] = None
    match_confidence: float = 0.0   # Crossref match quality, 0.0–1.0

    def is_matched(self) -> bool:
        """True when Crossref returned a usable DOI match."""
        return self.crossref_doi is not None and self.crossref_doi.strip() != ""


# ---------------------------------------------------------------------------
# A3 output — Prior-work proximity map entry
# ---------------------------------------------------------------------------

@dataclass
class ProximityEntry:
    """
    One entry in the claim-to-reference proximity map produced by A3.

    Field names are verbatim from the APD A3 output column.

    NOTE: A3 is BLOCKED — proximity_score_raw threshold is unconfirmed
    (no numeric value given in the APD) and A3 depends on A1 completing.
    """
    claim_id: str
    linked_ref_ids: list[str] = field(default_factory=list)
    overlap_type: str = ""          # e.g. "methodological", "empirical", "conceptual"
    overlap_description: str = ""
    proximity_score_raw: float = 0.0  # Deterministic score; threshold TBD (BLOCKED)


# ---------------------------------------------------------------------------
# A4 / A5 / A6 output — Signal flags
# ---------------------------------------------------------------------------

@dataclass
class SignalFlag:
    """
    One deterministic signal flag produced by A4 (summary) or A5/A6 (sub-triggers).

    Covers all three flag-producing activities:
    • A4 — general novelty signal summary
    • A5 — SMALL_DELTA_RISK flag with citation evidence
    • A6 — OPTICS_RISK_VENUE flag with venue metadata

    The APD field names for A5 and A6 outputs are merged here because they
    share the same claim_id / ref_id / flag_type spine.
    """
    flag_type: NoveltyFlag
    claim_id: str
    ref_id: Optional[str] = None             # May be None for coverage-level flags
    overlap_summary: Optional[str] = None     # A5 field
    triggering_evidence_text: Optional[str] = None  # A5 field
    venue: Optional[str] = None              # A6 field
    year: Optional[int] = None               # A6 field
    rationale: Optional[str] = None          # A6 field

    # Human-action tracking (set after AE interacts with flag per APD §5 A4)
    ae_confirmed: Optional[bool] = None      # None = not yet reviewed
    ae_dismissal_reason: Optional[str] = None


# ---------------------------------------------------------------------------
# Crossref coverage note (embedded in A7 pack header)
# ---------------------------------------------------------------------------

@dataclass
class CrossrefCoverageNote:
    """
    Summary of Crossref match quality for the full reference list.

    Used to determine whether E1 escalation is needed (>20% failure rate).
    """
    total_references: int
    matched_references: int
    unmatched_references: int
    low_coverage_flag: bool  # True when unmatched > 20%  (APD §5 A2, E1)

    @property
    def match_rate(self) -> float:
        if self.total_references == 0:
            return 0.0
        return self.matched_references / self.total_references

    @classmethod
    def from_reference_list(cls, references: list[Reference]) -> "CrossrefCoverageNote":
        total = len(references)
        matched = sum(1 for r in references if r.is_matched())
        unmatched = total - matched
        low_coverage = (unmatched / total > 0.20) if total > 0 else False
        return cls(
            total_references=total,
            matched_references=matched,
            unmatched_references=unmatched,
            low_coverage_flag=low_coverage,
        )


# ---------------------------------------------------------------------------
# A7 output — Evidence pack
# ---------------------------------------------------------------------------

@dataclass
class EvidencePack:
    """
    Complete structured evidence pack assembled by A7.

    Field names and the two mandatory blank fields are verbatim from the
    APD A7 output column.

    The blank fields ('ae_verdict' and 'ae_reasoning') MUST remain None /
    empty until a human fills them.  Any downstream action that reads
    ae_verdict must verify it is non-None (Failure Mode F4 guard).
    """
    submission_id: str
    extracted_claims: list[Claim]
    reference_map: list[Reference]
    proximity_map: list[ProximityEntry]
    signal_flags: list[SignalFlag]
    crossref_coverage_note: CrossrefCoverageNote
    pack_generation_timestamp: datetime

    # These two fields MUST be blank at pack creation (APD §3 A7, §5 A7, F4)
    ae_verdict: Optional[str] = None       # BLANK: "AE verdict:" — human fill only
    ae_reasoning: Optional[str] = None     # BLANK: "Reasoning:" — human fill only

    def has_optics_risk(self) -> bool:
        """True when any OPTICS_RISK_VENUE flag is present — triggers EiC copy (E3)."""
        return any(f.flag_type == NoveltyFlag.OPTICS_RISK_VENUE for f in self.signal_flags)

    def unreviewed_flags(self) -> list[SignalFlag]:
        """
        Returns flags that have not yet received an AE confirm/dismiss action.

        Unchecked flags block decision logging per APD §5 A4.
        """
        return [f for f in self.signal_flags if f.ae_confirmed is None]

    def is_decision_blocked(self) -> bool:
        """
        True when AE cannot yet log a decision because flags are unreviewed.

        Per APD §5 A4: 'Unchecked flags block decision logging.'
        """
        return len(self.unreviewed_flags()) > 0


# ---------------------------------------------------------------------------
# A8 output — Draft rationale template
# ---------------------------------------------------------------------------

@dataclass
class RationaleTemplate:
    """
    Draft rationale template produced by A8.

    Language stubs are intentionally left as empty strings because the
    approved policy language is BLOCKED (APD §8 — 'Approved language stubs
    require confirmed policy; AI governance policy unknown').

    The three blank sections are verbatim from the APD A8 output column.
    """
    submission_id: str
    pack_id: str                             # Links back to EvidencePack
    language_stubs: list[str]                # Pre-populated pattern stubs — BLOCKED

    # These fields MUST be filled by named humans before any author action
    ae_final_assessment: Optional[str] = None   # BLANK — human fill only
    eic_endorsement: Optional[str] = None        # BLANK — human fill only (borderline-reject)
    override_reason: Optional[str] = None        # BLANK — human fill only (if override)

    def all_blanks_filled(self) -> bool:
        """
        Guard for Failure Mode F4: returns False if any mandatory blank is empty.

        Note: override_reason is optional (only required if AE overrides a flag).
        """
        return (
            bool(self.ae_final_assessment and self.ae_final_assessment.strip())
            and bool(self.eic_endorsement and self.eic_endorsement.strip())
        )


# ---------------------------------------------------------------------------
# A9 output — Immutable audit record
# ---------------------------------------------------------------------------

@dataclass
class AuditRecord:
    """
    Immutable audit record written by A9 after a human decision is recorded.

    Field names are verbatim from the APD A9 output column.

    IMMUTABILITY CONTRACT: Once written, this record must not be modified.
    Any correction requires EiC authorization and creates a *new* correction
    record — it does NOT overwrite this record (APD §5 A9, §7 F6).
    """
    submission_id: str
    agent_pack_id: str
    decision_outcome: DecisionOutcome
    rationale_text: str
    human_decision_owner: str        # Named AE or EiC — not 'agent' or 'system'
    decision_timestamp: datetime
    flags_at_decision_time: list[SignalFlag]
    override_notes_if_any: Optional[str] = None
