"""Tests for A8 (exception routing) and A9 (CRM case logging)."""

import pytest
from apex_eta_agent.activities import (
    a1_receive_and_parse,
    a2_crm_match,
    a3_get_delivery_status,
    a4_classify_status,
    a8_route_exception,
    a9_log_case,
)
from apex_eta_agent.crm_client import FixtureCrmClient
from apex_eta_agent.enums import (
    Channel,
    DeliveryStatusClassification,
    EscalationTrigger,
    ExceptionType,
    ResolutionType,
)
from apex_eta_agent.models import StatusClassification


def _setup_exception(scenario: str):
    crm = FixtureCrmClient(scenario)
    inquiry, _ = a1_receive_and_parse("ETA for ORD-12345?", channel=Channel.EMAIL, customer_id="CUST-001")
    match, _ = a2_crm_match(inquiry, crm)
    status, _ = a3_get_delivery_status(match, crm)
    classification, _ = a4_classify_status(inquiry, status, crm, match.order_id)
    return inquiry, match, status, classification, crm


class TestA8ExceptionRouting:
    def test_exception_package_has_exception_type(self):
        inquiry, match, status, classification, crm = _setup_exception("exception_failed")
        pkg, escalations = a8_route_exception(inquiry, match, status, classification)
        assert pkg.exception_type == ExceptionType.DELIVERY_FAILED

    def test_exception_package_has_order_id(self):
        inquiry, match, status, classification, crm = _setup_exception("exception_failed")
        pkg, _ = a8_route_exception(inquiry, match, status, classification)
        assert pkg.order_id is not None

    def test_exception_package_has_customer_id(self):
        inquiry, match, status, classification, crm = _setup_exception("exception_failed")
        pkg, _ = a8_route_exception(inquiry, match, status, classification)
        assert pkg.customer_id is not None

    def test_exception_package_has_route_code(self):
        inquiry, match, status, classification, crm = _setup_exception("exception_failed")
        pkg, _ = a8_route_exception(inquiry, match, status, classification)
        assert pkg.route_code is not None

    def test_exception_package_has_escalation_timestamp(self):
        inquiry, match, status, classification, crm = _setup_exception("exception_failed")
        pkg, _ = a8_route_exception(inquiry, match, status, classification)
        assert pkg.escalation_timestamp is not None

    def test_exception_routing_fires_et02(self):
        inquiry, match, status, classification, crm = _setup_exception("exception_failed")
        _, escalations = a8_route_exception(inquiry, match, status, classification)
        assert any(e.trigger == EscalationTrigger.ET_02 for e in escalations)

    def test_assigned_to_is_set(self):
        inquiry, match, status, classification, crm = _setup_exception("exception_diverted")
        pkg, _ = a8_route_exception(inquiry, match, status, classification)
        assert pkg.assigned_to is not None and pkg.assigned_to != ""

    def test_a8_does_not_generate_response_draft(self):
        """A8 must not produce any customer-facing draft — escalation only."""
        inquiry, match, status, classification, crm = _setup_exception("exception_failed")
        result = a8_route_exception(inquiry, match, status, classification)
        # result is (EscalationPackage, list) — no ResponseDraft in the tuple
        assert len(result) == 2
        pkg, escalations = result
        from apex_eta_agent.models import ResponseDraft
        assert not isinstance(pkg, ResponseDraft)


class TestA9CaseLogs:
    def test_standard_case_log_returns_case_id(self):
        crm = FixtureCrmClient("standard")
        inquiry, _ = a1_receive_and_parse("ETA for ORD-12345?", channel=Channel.EMAIL, customer_id="CUST-001")
        match, _ = a2_crm_match(inquiry, crm)
        status, _ = a3_get_delivery_status(match, crm)
        from apex_eta_agent.activities import a5_assemble_response_draft
        draft = a5_assemble_response_draft(inquiry, match, status)
        draft.approved_to_send = True
        draft.agent_review_notes = "Looks correct."

        record = a9_log_case(
            inquiry=inquiry,
            match=match,
            draft=draft,
            escalation_package=None,
            resolution_type=ResolutionType.STANDARD_RESPONSE_SENT,
            human_approver_id="AGENT-001",
            outcome_notes="Customer informed.",
            crm=crm,
        )
        assert record.case_id != ""

    def test_a9_requires_human_approver_id(self):
        crm = FixtureCrmClient("standard")
        inquiry, _ = a1_receive_and_parse("ETA for ORD-12345?", channel=Channel.EMAIL, customer_id="CUST-001")
        match, _ = a2_crm_match(inquiry, crm)
        status, _ = a3_get_delivery_status(match, crm)
        from apex_eta_agent.activities import a5_assemble_response_draft
        draft = a5_assemble_response_draft(inquiry, match, status)
        draft.approved_to_send = True

        with pytest.raises(ValueError, match="human_approver_id"):
            a9_log_case(
                inquiry=inquiry,
                match=match,
                draft=draft,
                escalation_package=None,
                resolution_type=ResolutionType.STANDARD_RESPONSE_SENT,
                human_approver_id="",   # Empty — must fail
                outcome_notes="",
                crm=crm,
            )

    def test_a9_audit_complete_when_all_fields_set(self):
        crm = FixtureCrmClient("standard")
        inquiry, _ = a1_receive_and_parse("ETA for ORD-12345?", channel=Channel.EMAIL, customer_id="CUST-001")
        match, _ = a2_crm_match(inquiry, crm)
        status, _ = a3_get_delivery_status(match, crm)
        from apex_eta_agent.activities import a5_assemble_response_draft
        draft = a5_assemble_response_draft(inquiry, match, status)
        draft.approved_to_send = True

        record = a9_log_case(
            inquiry=inquiry,
            match=match,
            draft=draft,
            escalation_package=None,
            resolution_type=ResolutionType.STANDARD_RESPONSE_SENT,
            human_approver_id="AGENT-001",
            outcome_notes="Done.",
            crm=crm,
        )
        assert record.audit_complete is True

    def test_a9_escalation_case_logs_correctly(self):
        inquiry, match, status, classification, crm = _setup_exception("exception_failed")
        pkg, _ = a8_route_exception(inquiry, match, status, classification)

        record = a9_log_case(
            inquiry=inquiry,
            match=match,
            draft=None,
            escalation_package=pkg,
            resolution_type=ResolutionType.ESCALATED_EXCEPTION,
            human_approver_id="AGENT-002",
            outcome_notes="Escalated to dispatcher.",
            crm=crm,
        )
        assert record.resolution_type == ResolutionType.ESCALATED_EXCEPTION
        assert record.case_id != ""
