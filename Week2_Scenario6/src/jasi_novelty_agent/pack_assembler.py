"""
pack_assembler.py — A7: Assemble evidence pack for AE/EiC review.

Autonomy level: Acts + Human Notified (APD §5 A7).

Assembly is mechanical aggregation of A1–A6 outputs.  This module
accepts all upstream activity outputs and produces the EvidencePack.
The AE receives a pack delivery notification (out of scope for this
module — notification dispatch depends on ScholarOne integration).

The pack always ends with two blank human-fill fields:
  - ae_verdict   → BLANK: "AE verdict:"
  - ae_reasoning → BLANK: "Reasoning:"
These are intentionally None at creation time.  See Failure Mode F4.
"""
from __future__ import annotations

import logging
import uuid
from datetime import datetime, timezone
from typing import Optional

from .models import (
    Claim,
    CrossrefCoverageNote,
    EvidencePack,
    ProximityEntry,
    Reference,
    SignalFlag,
    NoveltyFlag,
)

logger = logging.getLogger(__name__)


def _generate_pack_id(submission_id: str) -> str:
    """Generate a deterministic-ish pack ID for traceability."""
    short_uuid = str(uuid.uuid4())[:8]
    return f"pack-{submission_id}-{short_uuid}"


def assemble_evidence_pack(
    submission_id: str,
    claims: list[Claim],
    references: list[Reference],
    proximity_map: list[ProximityEntry],
    signal_flags: list[SignalFlag],
    coverage_note: Optional[CrossrefCoverageNote] = None,
) -> EvidencePack:
    """
    A7 — Assemble evidence pack for AE/EiC review.

    Aggregates outputs from A1 (claims), A2 (references), A3 (proximity_map),
    A4/A5/A6 (signal_flags) into a single immutable evidence pack.

    The coverage_note is computed from the reference list if not provided.

    Returns:
        EvidencePack with ae_verdict=None and ae_reasoning=None (mandatory
        blank fields for human completion).

    Post-assembly checks performed:
    - Logs E2 warning if >30% of claims are low-confidence (APD §6 E2).
    - Logs E3 warning if OPTICS_RISK_VENUE flag is present (APD §6 E3).
    - Logs E1 warning if coverage_note.low_coverage_flag is True (APD §6 E1).
    """
    if coverage_note is None:
        coverage_note = CrossrefCoverageNote.from_reference_list(references)

    # --- E2: Low-confidence claim extraction warning ---
    if claims:
        low_conf_claims = [c for c in claims if c.is_low_confidence()]
        low_conf_rate = len(low_conf_claims) / len(claims)
        if low_conf_rate > 0.30:
            logger.warning(
                "E2 ESCALATION REQUIRED — %.0f%% of claims are low-confidence "
                "(<0.6) for submission %s. AE must review before proximity map.",
                low_conf_rate * 100,
                submission_id,
            )

    # --- E1: Low Crossref coverage warning ---
    if coverage_note.low_coverage_flag:
        logger.warning(
            "E1 ESCALATION REQUIRED — Crossref match rate %.0f%% for submission %s.",
            coverage_note.match_rate * 100,
            submission_id,
        )

    pack = EvidencePack(
        submission_id=submission_id,
        extracted_claims=claims,
        reference_map=references,
        proximity_map=proximity_map,
        signal_flags=signal_flags,
        crossref_coverage_note=coverage_note,
        pack_generation_timestamp=datetime.now(tz=timezone.utc),
        ae_verdict=None,      # BLANK: "AE verdict:" — human fill only
        ae_reasoning=None,    # BLANK: "Reasoning:" — human fill only
    )

    # --- E3: EiC copy trigger ---
    if pack.has_optics_risk():
        logger.warning(
            "E3 ESCALATION REQUIRED — OPTICS_RISK_VENUE flag present in pack "
            "for submission %s. EiC (Prof. Eleanor Whittaker) must be copied "
            "on evidence pack. EiC review SLA: 3 business days.",
            submission_id,
        )

    logger.info(
        "Evidence pack assembled for submission %s — %d claims, %d references, "
        "%d proximity entries, %d signal flags.",
        submission_id,
        len(claims),
        len(references),
        len(proximity_map),
        len(signal_flags),
    )
    return pack


def validate_pack_completeness(pack: EvidencePack) -> list[str]:
    """
    Validate that the evidence pack satisfies KPI K5 and governance requirements.

    Returns a list of validation warnings.  An empty list means the pack
    passes all completeness checks.

    KPI K5: ≥80% of packs must have Crossref match rate ≥80%.
    Governance: blank fields must remain None at creation; flags must be
    reviewable by AE before decision logging.
    """
    warnings: list[str] = []

    if pack.crossref_coverage_note.match_rate < 0.80:
        warnings.append(
            f"KPI K5 risk: Crossref match rate is "
            f"{pack.crossref_coverage_note.match_rate:.0%} (target ≥80%)."
        )

    if pack.ae_verdict is not None:
        warnings.append(
            "Governance violation: ae_verdict is pre-filled at pack creation. "
            "This field must remain blank until AE fills it (Failure Mode F4)."
        )

    if pack.ae_reasoning is not None:
        warnings.append(
            "Governance violation: ae_reasoning is pre-filled at pack creation. "
            "This field must remain blank until AE fills it (Failure Mode F4)."
        )

    if not pack.extracted_claims:
        warnings.append("Pack has no extracted claims — A1 may have failed.")

    return warnings
