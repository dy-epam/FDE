"""Integration tests for the full Wave 1 pipeline."""

import pytest
from apex_eta_agent.crm_client import FixtureCrmClient
from apex_eta_agent.enums import Channel, DeliveryStatusClassification, EscalationTrigger
from apex_eta_agent.pipeline import run_intake_pipeline, run_case_closure


class TestPipelineStandardFlow:
    def test_standard_pipeline_produces_draft(self):
        crm = FixtureCrmClient("standard")
        result = run_intake_pipeline(
            "Hi, when will ORD-12345 be delivered?",
            crm=crm,
            channel=Channel.EMAIL,
            customer_id="CUST-001",
        )
        assert result.response_draft is not None

    def test_standard_pipeline_no_escalation_package(self):
        crm = FixtureCrmClient("standard")
        result = run_intake_pipeline(
            "ETA for ORD-12345?", crm=crm, channel=Channel.EMAIL, customer_id="CUST-001",
        )
        assert result.escalation_package is None

    def test_standard_pipeline_classification_is_standard(self):
        crm = FixtureCrmClient("standard")
        result = run_intake_pipeline(
            "ETA for ORD-12345?", crm=crm, channel=Channel.EMAIL, customer_id="CUST-001",
        )
        assert result.classification.classification == DeliveryStatusClassification.STANDARD

    def test_standard_pipeline_draft_not_yet_approved(self):
        crm = FixtureCrmClient("standard")
        result = run_intake_pipeline(
            "ETA for ORD-12345?", crm=crm, channel=Channel.EMAIL, customer_id="CUST-001",
        )
        assert result.response_draft.approved_to_send is None

    def test_standard_pipeline_does_not_require_human_action(self):
        crm = FixtureCrmClient("standard")
        result = run_intake_pipeline(
            "ETA for ORD-12345?", crm=crm, channel=Channel.EMAIL, customer_id="CUST-001",
        )
        assert result.requires_human_action is False


class TestPipelineExceptionFlow:
    def test_exception_failed_halts_at_a8(self):
        crm = FixtureCrmClient("exception_failed")
        result = run_intake_pipeline(
            "ETA for ORD-12345?", crm=crm, channel=Channel.EMAIL, customer_id="CUST-001",
        )
        assert result.halted_at == "A8"
        assert result.response_draft is None
        assert result.escalation_package is not None

    def test_exception_diverted_no_draft(self):
        crm = FixtureCrmClient("exception_diverted")
        result = run_intake_pipeline(
            "ETA for ORD-12345?", crm=crm, channel=Channel.EMAIL, customer_id="CUST-001",
        )
        assert result.response_draft is None

    def test_exception_pipeline_requires_human_action(self):
        crm = FixtureCrmClient("exception_failed")
        result = run_intake_pipeline(
            "ETA for ORD-12345?", crm=crm, channel=Channel.EMAIL, customer_id="CUST-001",
        )
        assert result.requires_human_action is True


class TestPipelineET01Halt:
    def test_low_confidence_halts_at_a2(self):
        crm = FixtureCrmClient("low_confidence")
        result = run_intake_pipeline(
            "ETA for ORD-56789?", crm=crm, channel=Channel.EMAIL, customer_id="CUST-001",
        )
        assert result.halted_at == "A2"
        assert result.response_draft is None

    def test_low_confidence_requires_human_action(self):
        crm = FixtureCrmClient("low_confidence")
        result = run_intake_pipeline(
            "ETA for ORD-56789?", crm=crm, channel=Channel.EMAIL, customer_id="CUST-001",
        )
        assert result.requires_human_action is True

    def test_low_confidence_et01_in_escalations(self):
        crm = FixtureCrmClient("low_confidence")
        result = run_intake_pipeline(
            "ETA for ORD-56789?", crm=crm, channel=Channel.EMAIL, customer_id="CUST-001",
        )
        assert any(e.trigger == EscalationTrigger.ET_01 for e in result.escalations)


class TestPipelineET04Halt:
    def test_damage_keyword_halts_at_a1(self):
        crm = FixtureCrmClient("standard")
        result = run_intake_pipeline(
            "My delivery ORD-12345 was damaged.",
            crm=crm, channel=Channel.EMAIL, customer_id="CUST-001",
        )
        assert result.halted_at == "A1"
        assert result.response_draft is None

    def test_complaint_keyword_halts_at_a1(self):
        crm = FixtureCrmClient("standard")
        result = run_intake_pipeline(
            "I want to make a complaint about ORD-12345.",
            crm=crm, channel=Channel.EMAIL, customer_id="CUST-001",
        )
        assert result.halted_at == "A1"


class TestPipelineCaseClosure:
    def test_case_closure_with_approval(self):
        crm = FixtureCrmClient("standard")
        result = run_intake_pipeline(
            "ETA for ORD-12345?", crm=crm, channel=Channel.EMAIL, customer_id="CUST-001",
        )
        record = run_case_closure(
            result,
            crm=crm,
            human_approver_id="AGENT-001",
            approved_to_send=True,
            agent_review_notes="Confirmed correct.",
            outcome_notes="Customer responded.",
        )
        assert record.case_id != ""
        assert record.human_approver_id == "AGENT-001"

    def test_case_closure_with_no_approval_adds_et07(self):
        crm = FixtureCrmClient("standard")
        result = run_intake_pipeline(
            "ETA for ORD-12345?", crm=crm, channel=Channel.EMAIL, customer_id="CUST-001",
        )
        run_case_closure(
            result,
            crm=crm,
            human_approver_id="AGENT-001",
            approved_to_send=False,
            agent_review_notes="Draft was incorrect.",
        )
        assert any(e.trigger == EscalationTrigger.ET_07 for e in result.escalations)

    def test_case_closure_draft_approved_to_send_updated(self):
        crm = FixtureCrmClient("standard")
        result = run_intake_pipeline(
            "ETA for ORD-12345?", crm=crm, channel=Channel.EMAIL, customer_id="CUST-001",
        )
        run_case_closure(result, crm=crm, human_approver_id="AGENT-001", approved_to_send=True)
        assert result.response_draft.approved_to_send is True


class TestPipelineGPSStub:
    def test_gps_feature_flag_is_off_by_default(self):
        from apex_eta_agent.gps_stub import NullGpsClient
        gps = NullGpsClient()
        assert gps.is_feature_enabled() is False

    def test_a6_raises_not_implemented(self):
        from apex_eta_agent.gps_stub import NullGpsClient, a6_get_gps_last_ping
        from apex_eta_agent.models import CrmMatchResult
        gps = NullGpsClient()
        match = CrmMatchResult(
            customer_id="CUST-001", order_id="ORD-12345", match_confidence=0.97,
            crm_status="In Progress", route_code="RT-07", driver_id="DRV-042", depot="Manchester",
        )
        with pytest.raises(NotImplementedError):
            a6_get_gps_last_ping(match, gps)

    def test_a7_raises_not_implemented(self):
        from apex_eta_agent.gps_stub import a7_generate_narrowed_eta
        with pytest.raises(NotImplementedError):
            a7_generate_narrowed_eta(None, None)  # type: ignore


class TestCrmClientProtocol:
    def test_fixture_satisfies_crm_protocol(self):
        from apex_eta_agent.crm_client import CrmClient, FixtureCrmClient
        assert isinstance(FixtureCrmClient("standard"), CrmClient)

    def test_salesforce_client_raises_on_all_methods(self):
        from apex_eta_agent.crm_client import SalesforceCrmClient
        client = SalesforceCrmClient()
        with pytest.raises(NotImplementedError):
            client.match_customer_and_order("ORD-12345", "CUST-001")
        with pytest.raises(NotImplementedError):
            client.get_delivery_status("ORD-12345")
        with pytest.raises(NotImplementedError):
            client.write_case_record(None)  # type: ignore
