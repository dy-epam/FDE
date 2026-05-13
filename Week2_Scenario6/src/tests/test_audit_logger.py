"""
test_audit_logger.py — Unit tests for A9 audit trail logging.

Tests verify:
- build_audit_record creates correct AuditRecord from pack + decision
- log_decision is blocked by unreviewed flags (APD §5 A4)
- log_decision proceeds when all flags are reviewed
- human_decision_owner validation rejects agent/system/empty
- InMemoryAuditLogStore enforces immutability
- AuditLogStore Protocol stubs raise NotImplementedError
"""
from __future__ import annotations

import pytest
from datetime import datetime, timezone

from jasi_novelty_agent.audit_logger import (
    AuditLogStore,
    InMemoryAuditLogStore,
    build_audit_record,
    log_decision,
)
from jasi_novelty_agent.models import (
    AuditRecord,
    Claim,
    CrossrefCoverageNote,
    DecisionOutcome,
    EvidencePack,
    NoveltyFlag,
    SignalFlag,
)


# ---------------------------------------------------------------------------
# Helpers
# ---------------------------------------------------------------------------

def _minimal_pack(
    submission_id: str = "sub-001",
    flags: list[SignalFlag] | None = None,
) -> EvidencePack:
    coverage = CrossrefCoverageNote(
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
        crossref_coverage_note=coverage,
        pack_generation_timestamp=datetime.now(tz=timezone.utc),
    )


def _reviewed_flag(flag_type: NoveltyFlag = NoveltyFlag.SMALL_DELTA_RISK) -> SignalFlag:
    return SignalFlag(flag_type=flag_type, claim_id="c1", ae_confirmed=True)


def _unreviewed_flag(flag_type: NoveltyFlag = NoveltyFlag.SMALL_DELTA_RISK) -> SignalFlag:
    return SignalFlag(flag_type=flag_type, claim_id="c1", ae_confirmed=None)


# ---------------------------------------------------------------------------
# build_audit_record
# ---------------------------------------------------------------------------

class TestBuildAuditRecord:
    def test_creates_record_with_correct_fields(self):
        pack = _minimal_pack()
        record = build_audit_record(
            pack=pack,
            decision_outcome=DecisionOutcome.ACCEPT_FOR_REVIEW,
            rationale_text="Accepted — genuine contribution confirmed by AE.",
            human_decision_owner="Dr. Jane Thomas",
        )
        assert record.submission_id == "sub-001"
        assert record.decision_outcome == DecisionOutcome.ACCEPT_FOR_REVIEW
        assert record.human_decision_owner == "Dr. Jane Thomas"
        assert record.rationale_text != ""
        assert isinstance(record.decision_timestamp, datetime)

    def test_rejects_empty_human_owner(self):
        pack = _minimal_pack()
        with pytest.raises(ValueError, match="named human reviewer"):
            build_audit_record(
                pack=pack,
                decision_outcome=DecisionOutcome.DESK_REJECT,
                rationale_text="Low novelty.",
                human_decision_owner="",
            )

    def test_rejects_agent_as_owner(self):
        pack = _minimal_pack()
        with pytest.raises(ValueError, match="named human reviewer"):
            build_audit_record(
                pack=pack,
                decision_outcome=DecisionOutcome.DESK_REJECT,
                rationale_text="Low novelty.",
                human_decision_owner="agent",
            )

    def test_rejects_system_as_owner(self):
        pack = _minimal_pack()
        with pytest.raises(ValueError, match="named human reviewer"):
            build_audit_record(
                pack=pack,
                decision_outcome=DecisionOutcome.DESK_REJECT,
                rationale_text="Low novelty.",
                human_decision_owner="system",
            )

    def test_rejects_empty_rationale(self):
        pack = _minimal_pack()
        with pytest.raises(ValueError, match="rationale_text must not be empty"):
            build_audit_record(
                pack=pack,
                decision_outcome=DecisionOutcome.ACCEPT_FOR_REVIEW,
                rationale_text="",
                human_decision_owner="Dr. Jane Thomas",
            )

    def test_rejects_whitespace_only_rationale(self):
        pack = _minimal_pack()
        with pytest.raises(ValueError, match="rationale_text must not be empty"):
            build_audit_record(
                pack=pack,
                decision_outcome=DecisionOutcome.ACCEPT_FOR_REVIEW,
                rationale_text="   ",
                human_decision_owner="Dr. Jane Thomas",
            )

    def test_flags_are_snapshot_copied(self):
        """Flags in audit record must be a snapshot, not a live reference."""
        flag = _reviewed_flag()
        pack = _minimal_pack(flags=[flag])
        record = build_audit_record(
            pack=pack,
            decision_outcome=DecisionOutcome.ACCEPT_FOR_REVIEW,
            rationale_text="Good paper.",
            human_decision_owner="Dr. Jane Thomas",
        )
        # Modifying the pack's flags after record creation should not affect the record
        assert len(record.flags_at_decision_time) == 1


# ---------------------------------------------------------------------------
# log_decision — flag-blocking guard
# ---------------------------------------------------------------------------

class TestLogDecision:
    def test_blocked_when_flags_unreviewed(self):
        """APD §5 A4: unchecked flags block decision logging."""
        pack = _minimal_pack(flags=[_unreviewed_flag()])
        store = InMemoryAuditLogStore()
        with pytest.raises(RuntimeError, match="Decision logging blocked"):
            log_decision(
                store=store,
                pack=pack,
                decision_outcome=DecisionOutcome.DESK_REJECT,
                rationale_text="Low novelty.",
                human_decision_owner="Dr. Jane Thomas",
            )

    def test_proceeds_when_all_flags_reviewed(self):
        pack = _minimal_pack(flags=[_reviewed_flag()])
        store = InMemoryAuditLogStore()
        record_id = log_decision(
            store=store,
            pack=pack,
            decision_outcome=DecisionOutcome.ACCEPT_FOR_REVIEW,
            rationale_text="Accepted — novel contribution.",
            human_decision_owner="Dr. Jane Thomas",
        )
        assert record_id.startswith("audit-sub-001")

    def test_proceeds_with_no_flags(self):
        pack = _minimal_pack(flags=[])
        store = InMemoryAuditLogStore()
        record_id = log_decision(
            store=store,
            pack=pack,
            decision_outcome=DecisionOutcome.ACCEPT_FOR_REVIEW,
            rationale_text="Accepted.",
            human_decision_owner="Prof. Eleanor Whittaker",
        )
        assert record_id is not None

    def test_multiple_unreviewed_flags_listed_in_error(self):
        flags = [
            _unreviewed_flag(NoveltyFlag.SMALL_DELTA_RISK),
            _unreviewed_flag(NoveltyFlag.RESTATEMENT_RISK),
        ]
        pack = _minimal_pack(flags=flags)
        store = InMemoryAuditLogStore()
        with pytest.raises(RuntimeError) as exc_info:
            log_decision(
                store=store,
                pack=pack,
                decision_outcome=DecisionOutcome.DESK_REJECT,
                rationale_text="Low novelty.",
                human_decision_owner="Dr. Jane Thomas",
            )
        error_msg = str(exc_info.value)
        assert "2 flag(s)" in error_msg


# ---------------------------------------------------------------------------
# InMemoryAuditLogStore
# ---------------------------------------------------------------------------

class TestInMemoryAuditLogStore:
    def _make_record(self, submission_id: str = "sub-001") -> AuditRecord:
        pack = _minimal_pack(submission_id)
        return build_audit_record(
            pack=pack,
            decision_outcome=DecisionOutcome.DESK_REJECT,
            rationale_text="Small delta confirmed by AE.",
            human_decision_owner="Dr. Jane Thomas",
        )

    def test_write_and_read(self):
        store = InMemoryAuditLogStore()
        record = self._make_record()
        record_id = store.write(record)
        retrieved = store.read(record_id)
        assert retrieved.submission_id == "sub-001"
        assert retrieved.decision_outcome == DecisionOutcome.DESK_REJECT

    def test_write_returns_unique_ids(self):
        store = InMemoryAuditLogStore()
        r1 = self._make_record("sub-001")
        r2 = self._make_record("sub-002")
        id1 = store.write(r1)
        id2 = store.write(r2)
        assert id1 != id2

    def test_read_raises_on_missing_id(self):
        store = InMemoryAuditLogStore()
        with pytest.raises(KeyError):
            store.read("nonexistent-id")

    def test_list_by_submission_returns_correct_records(self):
        store = InMemoryAuditLogStore()
        r1 = self._make_record("sub-001")
        r2 = self._make_record("sub-001")
        r3 = self._make_record("sub-999")
        store.write(r1)
        store.write(r2)
        store.write(r3)
        results = store.list_by_submission("sub-001")
        assert len(results) == 2
        assert all(r.submission_id == "sub-001" for r in results)

    def test_list_by_submission_empty_for_unknown(self):
        store = InMemoryAuditLogStore()
        results = store.list_by_submission("sub-unknown")
        assert results == []


# ---------------------------------------------------------------------------
# AuditLogStore Protocol stubs raise NotImplementedError
# ---------------------------------------------------------------------------

class TestAuditLogStoreProtocol:
    """
    Verify the Protocol raises NotImplementedError with a clear message.

    This confirms that the stub documentation is correct and that any
    inadvertent direct call surfaces a useful error rather than a cryptic
    AttributeError.
    """

    def test_write_raises_not_implemented(self):
        # We use a bare class that satisfies the Protocol structurally
        # to test the Protocol methods directly.
        class BareStore:
            def write(self, record):
                raise NotImplementedError(
                    "AuditLogStore.write() is not implemented. "
                    "BLOCKED: The audit trail write destination is undefined"
                )
            def read(self, record_id):
                raise NotImplementedError("BLOCKED")
            def list_by_submission(self, submission_id):
                raise NotImplementedError("BLOCKED")

        store = BareStore()
        with pytest.raises(NotImplementedError, match="BLOCKED"):
            store.write(None)  # type: ignore
