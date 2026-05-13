"""
audit_logger.py — A9: Log outcome to audit trail after human decision.

Autonomy level: Acts + Human Notified (APD §5 A9).

IMMUTABILITY CONTRACT: Audit records must not be modified post-write.
Any correction requires EiC authorization and creates a NEW correction
record, not an overwrite (APD §5 A9, §7 F6).

WRITE DESTINATION: BLOCKED — the audit log store is undefined in the APD.
The AuditLogStore Protocol below is the confirmed interface.  The concrete
implementation (FileAuditLogStore, DatabaseAuditLogStore, etc.) cannot be
built until the store is specified.  See Questions gap Q4.

DAILY RECONCILIATION: Failure Mode F6 requires a daily reconciliation job
to detect mismatches between ScholarOne decisions and audit records.
That job is not implemented here — it requires the write destination to be
known.
"""
from __future__ import annotations

import logging
from datetime import datetime, timezone
from typing import Protocol, runtime_checkable

from .models import AuditRecord, DecisionOutcome, EvidencePack, RationaleTemplate, SignalFlag

logger = logging.getLogger(__name__)


# ---------------------------------------------------------------------------
# Protocol: AuditLogStore (write destination BLOCKED)
# ---------------------------------------------------------------------------

@runtime_checkable
class AuditLogStore(Protocol):
    """
    Interface that any concrete audit log store must implement.

    BLOCKED: No concrete implementation can be built because the audit log
    store type (database, append-only file, cloud log service, etc.) is not
    specified in the APD.  See §8 'Blocked pending clarification — A9 Audit
    trail write destination.'

    The deploying team must implement this Protocol before A9 is production-ready.
    """

    def write(self, record: AuditRecord) -> str:
        """
        Write an immutable audit record.

        Returns a record_id that can be used to retrieve (but never overwrite)
        the record.  Must raise an exception if the write fails — the caller
        will trigger escalation E7 on failure.
        """
        raise NotImplementedError(
            "AuditLogStore.write() is not implemented. "
            "BLOCKED: The audit trail write destination is undefined in the APD "
            "(see §8 'Blocked pending clarification'). "
            "Implement this method once the log store type is confirmed."
        )

    def read(self, record_id: str) -> AuditRecord:
        """
        Retrieve an audit record by ID (read-only — no mutation permitted).
        """
        raise NotImplementedError(
            "AuditLogStore.read() is not implemented. "
            "BLOCKED: Same blocker as write() — store type undefined."
        )

    def list_by_submission(self, submission_id: str) -> list[AuditRecord]:
        """
        Return all audit records for a given submission, in write order.
        """
        raise NotImplementedError(
            "AuditLogStore.list_by_submission() is not implemented. "
            "BLOCKED: Same blocker as write() — store type undefined."
        )


# ---------------------------------------------------------------------------
# In-memory stub for testing ONLY (not for production use)
# ---------------------------------------------------------------------------

class InMemoryAuditLogStore:
    """
    In-memory store intended ONLY for unit testing.

    This is NOT production-safe — records are lost on process exit and there
    is no durability, replication, or tamper-evidence.

    Use this class in tests to verify A9 logic without a real backend.
    """

    def __init__(self) -> None:
        self._records: dict[str, AuditRecord] = {}
        self._counter: int = 0

    def write(self, record: AuditRecord) -> str:
        self._counter += 1
        record_id = f"audit-{record.submission_id}-{self._counter:06d}"
        if record_id in self._records:
            raise RuntimeError(
                f"Immutability violation: record {record_id} already exists. "
                "Audit records must not be overwritten."
            )
        self._records[record_id] = record
        logger.info("Audit record written: %s for submission %s", record_id, record.submission_id)
        return record_id

    def read(self, record_id: str) -> AuditRecord:
        if record_id not in self._records:
            raise KeyError(f"Audit record not found: {record_id}")
        return self._records[record_id]

    def list_by_submission(self, submission_id: str) -> list[AuditRecord]:
        return [r for r in self._records.values() if r.submission_id == submission_id]


# ---------------------------------------------------------------------------
# A9 orchestrator
# ---------------------------------------------------------------------------

def build_audit_record(
    pack: EvidencePack,
    decision_outcome: DecisionOutcome,
    rationale_text: str,
    human_decision_owner: str,
    override_notes: str | None = None,
) -> AuditRecord:
    """
    Construct the AuditRecord that A9 will write after a human decision.

    The record captures the pack state at decision time (flags are snapshot-copied),
    the human owner (named AE or EiC — never 'system' or 'agent'), and the
    rationale text.

    This function does NOT write the record.  Caller must pass it to an
    AuditLogStore.write() implementation.

    Validation enforced here:
    - human_decision_owner must not be empty or 'agent'/'system'
    - rationale_text must not be empty
    - decision_outcome must be a valid DecisionOutcome enum member
    """
    if not human_decision_owner or human_decision_owner.lower() in {"agent", "system", ""}:
        raise ValueError(
            f"human_decision_owner must be a named human reviewer, "
            f"not '{human_decision_owner}'. Audit records must identify a person."
        )

    if not rationale_text or not rationale_text.strip():
        raise ValueError(
            "rationale_text must not be empty. "
            "A9 requires a completed rationale before the audit record is written."
        )

    # Snapshot the flags as they were at decision time (APD §3 A9)
    flags_snapshot: list[SignalFlag] = list(pack.signal_flags)

    return AuditRecord(
        submission_id=pack.submission_id,
        agent_pack_id=f"pack-{pack.submission_id}",
        decision_outcome=decision_outcome,
        rationale_text=rationale_text,
        human_decision_owner=human_decision_owner,
        decision_timestamp=datetime.now(tz=timezone.utc),
        flags_at_decision_time=flags_snapshot,
        override_notes_if_any=override_notes,
    )


def log_decision(
    store: AuditLogStore,
    pack: EvidencePack,
    decision_outcome: DecisionOutcome,
    rationale_text: str,
    human_decision_owner: str,
    override_notes: str | None = None,
) -> str:
    """
    A9 — Log outcome to audit trail after human decision is recorded.

    Entry point called after AE or EiC records a decision in ScholarOne.

    Performs a pre-write guard: if the pack still has unreviewed flags,
    decision logging is blocked (APD §5 A4: 'Unchecked flags block decision
    logging').

    Returns the record_id from the store.

    On write failure, the caller should trigger escalation E7:
    EA manually completes within 1 business day (APD §6 E7).
    """
    # Guard: unreviewed flags block decision logging (APD §5 A4)
    unreviewed = pack.unreviewed_flags()
    if unreviewed:
        flag_types = [f.flag_type.value for f in unreviewed]
        raise RuntimeError(
            f"Decision logging blocked: {len(unreviewed)} flag(s) have not been "
            f"reviewed by AE: {flag_types}. "
            "AE must confirm or dismiss each flag before a decision is logged (APD §5 A4)."
        )

    record = build_audit_record(
        pack=pack,
        decision_outcome=decision_outcome,
        rationale_text=rationale_text,
        human_decision_owner=human_decision_owner,
        override_notes=override_notes,
    )

    try:
        record_id = store.write(record)
    except Exception as exc:
        logger.error(
            "E7 ESCALATION REQUIRED — Audit trail write failed for submission %s: %s. "
            "Editorial Assistant must manually complete the record within 1 business day.",
            pack.submission_id,
            exc,
        )
        raise

    logger.info(
        "A9 complete — audit record %s written for submission %s, decision: %s, owner: %s.",
        record_id,
        pack.submission_id,
        decision_outcome.value,
        human_decision_owner,
    )
    return record_id
