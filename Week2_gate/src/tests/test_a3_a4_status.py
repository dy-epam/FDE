"""Tests for A3 (delivery status retrieval) and A4 (status classification)."""

import pytest
from apex_eta_agent.activities import (
    a1_receive_and_parse,
    a2_crm_match,
    a3_get_delivery_status,
    a4_classify_status,
)
from apex_eta_agent.crm_client import FixtureCrmClient
from apex_eta_agent.enums import Channel, DeliveryStatusClassification, EscalationTrigger, ExceptionType


def _run_to_a3(scenario: str, text: str = "ETA for ORD-12345?"):
    crm = FixtureCrmClient(scenario)
    inquiry, _ = a1_receive_and_parse(text, channel=Channel.EMAIL, customer_id="CUST-001")
    match, _ = a2_crm_match(inquiry, crm)
    return inquiry, match, crm


class TestA3DeliveryStatus:
    def test_standard_returns_status_record(self):
        inquiry, match, crm = _run_to_a3("standard")
        status, escalations = a3_get_delivery_status(match, crm)
        assert status.delivery_status == "In Progress"
        assert status.scheduled_window_start is not None
        assert status.scheduled_window_end is not None

    def test_standard_window_start_before_end(self):
        inquiry, match, crm = _run_to_a3("standard")
        status, _ = a3_get_delivery_status(match, crm)
        assert status.scheduled_window_start < status.scheduled_window_end

    def test_stale_crm_sets_is_stale_flag(self):
        crm = FixtureCrmClient("stale_crm")
        inquiry, _ = a1_receive_and_parse("ETA for ORD-12345?", channel=Channel.EMAIL, customer_id="CUST-001")
        match, _ = a2_crm_match(inquiry, crm)
        status, _ = a3_get_delivery_status(match, crm)
        assert status.is_crm_data_stale is True

    def test_non_stale_does_not_flag(self):
        inquiry, match, crm = _run_to_a3("standard")
        status, _ = a3_get_delivery_status(match, crm)
        assert status.is_crm_data_stale is False

    def test_exception_failed_has_flags(self):
        crm = FixtureCrmClient("exception_failed")
        inquiry, _ = a1_receive_and_parse("ETA for ORD-12345?", channel=Channel.EMAIL, customer_id="CUST-001")
        match, _ = a2_crm_match(inquiry, crm)
        status, _ = a3_get_delivery_status(match, crm)
        assert len(status.exception_flags) > 0

    def test_a3_raises_without_order_id(self):
        from apex_eta_agent.models import CrmMatchResult
        crm = FixtureCrmClient("standard")
        empty_match = CrmMatchResult(
            customer_id=None, order_id=None, match_confidence=0.5,
            crm_status="unknown", route_code=None, driver_id=None, depot=None,
        )
        with pytest.raises(ValueError, match="order_id"):
            a3_get_delivery_status(empty_match, crm)


class TestA4Classification:
    def test_standard_delivery_classifies_standard(self):
        inquiry, match, crm = _run_to_a3("standard")
        status, _ = a3_get_delivery_status(match, crm)
        classification, escalations = a4_classify_status(inquiry, status, crm, match.order_id)
        assert classification.classification == DeliveryStatusClassification.STANDARD
        assert not any(e.trigger == EscalationTrigger.ET_02 for e in escalations)

    def test_exception_failed_classifies_exception(self):
        crm = FixtureCrmClient("exception_failed")
        inquiry, _ = a1_receive_and_parse("ETA for ORD-12345?", channel=Channel.EMAIL, customer_id="CUST-001")
        match, _ = a2_crm_match(inquiry, crm)
        status, _ = a3_get_delivery_status(match, crm)
        classification, escalations = a4_classify_status(inquiry, status, crm, match.order_id)
        assert classification.classification == DeliveryStatusClassification.EXCEPTION
        assert classification.exception_type == ExceptionType.DELIVERY_FAILED
        assert any(e.trigger == EscalationTrigger.ET_02 for e in escalations)

    def test_exception_diverted_classifies_exception(self):
        crm = FixtureCrmClient("exception_diverted")
        inquiry, _ = a1_receive_and_parse("ETA for ORD-12345?", channel=Channel.EMAIL, customer_id="CUST-001")
        match, _ = a2_crm_match(inquiry, crm)
        status, _ = a3_get_delivery_status(match, crm)
        classification, escalations = a4_classify_status(inquiry, status, crm, match.order_id)
        assert classification.classification == DeliveryStatusClassification.EXCEPTION
        assert classification.exception_type == ExceptionType.ROUTE_DIVERTED

    def test_not_dispatched_classifies_exception(self):
        crm = FixtureCrmClient("not_dispatched")
        inquiry, _ = a1_receive_and_parse("ETA for ORD-12345?", channel=Channel.EMAIL, customer_id="CUST-001")
        match, _ = a2_crm_match(inquiry, crm)
        status, _ = a3_get_delivery_status(match, crm)
        classification, escalations = a4_classify_status(inquiry, status, crm, match.order_id)
        assert classification.classification == DeliveryStatusClassification.EXCEPTION
        assert classification.exception_type == ExceptionType.NOT_DISPATCHED

    def test_damage_flag_triggers_et04_in_a4(self):
        crm = FixtureCrmClient("exception_damage")
        inquiry, _ = a1_receive_and_parse(
            "My delivery ORD-12345 looks damaged.",
            channel=Channel.EMAIL, customer_id="CUST-001",
        )
        match, _ = a2_crm_match(inquiry, crm)
        status, _ = a3_get_delivery_status(match, crm)
        classification, escalations = a4_classify_status(inquiry, status, crm, match.order_id)
        # ET-04 fires because the inquiry text contains "damaged"
        assert any(e.trigger == EscalationTrigger.ET_04 for e in escalations)

    def test_repeat_contact_triggers_et06(self):
        crm = FixtureCrmClient("repeat_contact")
        inquiry, _ = a1_receive_and_parse("ETA for ORD-12345?", channel=Channel.EMAIL, customer_id="CUST-001")
        match, _ = a2_crm_match(inquiry, crm)
        status, _ = a3_get_delivery_status(match, crm)
        _, escalations = a4_classify_status(inquiry, status, crm, match.order_id)
        assert any(e.trigger == EscalationTrigger.ET_06 for e in escalations)
