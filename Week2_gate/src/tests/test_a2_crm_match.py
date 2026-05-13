"""Tests for A2 — CRM match using FixtureCrmClient."""

import pytest
from apex_eta_agent.activities import a1_receive_and_parse, a2_crm_match
from apex_eta_agent.crm_client import FixtureCrmClient
from apex_eta_agent.enums import Channel, EscalationTrigger


def _make_inquiry(text: str, channel: Channel = Channel.EMAIL, customer_id: str = "CUST-001"):
    record, _ = a1_receive_and_parse(text, channel=channel, customer_id=customer_id)
    return record


class TestA2HighConfidenceMatch:
    def test_standard_returns_high_confidence(self):
        crm = FixtureCrmClient("standard")
        inquiry = _make_inquiry("ETA for ORD-12345?")
        match, escalations = a2_crm_match(inquiry, crm)
        assert match.match_confidence >= 0.8
        assert not any(e.trigger == EscalationTrigger.ET_01 for e in escalations)

    def test_standard_returns_order_id(self):
        crm = FixtureCrmClient("standard")
        inquiry = _make_inquiry("ETA for ORD-12345?")
        match, _ = a2_crm_match(inquiry, crm)
        assert match.order_id is not None

    def test_standard_returns_route_code(self):
        crm = FixtureCrmClient("standard")
        inquiry = _make_inquiry("ETA for ORD-12345?")
        match, _ = a2_crm_match(inquiry, crm)
        assert match.route_code is not None

    def test_standard_returns_driver_id(self):
        crm = FixtureCrmClient("standard")
        inquiry = _make_inquiry("ETA for ORD-12345?")
        match, _ = a2_crm_match(inquiry, crm)
        assert match.driver_id is not None


class TestA2LowConfidence:
    def test_low_confidence_triggers_et01(self):
        crm = FixtureCrmClient("low_confidence")
        inquiry = _make_inquiry("ETA for ORD-56789?")
        match, escalations = a2_crm_match(inquiry, crm)
        assert match.match_confidence < 0.8
        assert any(e.trigger == EscalationTrigger.ET_01 for e in escalations)

    def test_et01_escalation_detail_is_informative(self):
        crm = FixtureCrmClient("low_confidence")
        inquiry = _make_inquiry("ETA for ORD-56789?")
        _, escalations = a2_crm_match(inquiry, crm)
        et01 = next(e for e in escalations if e.trigger == EscalationTrigger.ET_01)
        assert "0.8" in et01.detail
        assert "60" in et01.detail  # SLA mentioned

    def test_et01_sets_escalation_trigger_on_result(self):
        crm = FixtureCrmClient("low_confidence")
        inquiry = _make_inquiry("ETA for ORD-56789?")
        match, _ = a2_crm_match(inquiry, crm)
        assert match.escalation_trigger == EscalationTrigger.ET_01


class TestA2NoOrderNumber:
    def test_no_order_number_triggers_et01(self):
        crm = FixtureCrmClient("no_order_number")
        inquiry = _make_inquiry("When will my delivery arrive?")
        match, escalations = a2_crm_match(inquiry, crm)
        assert any(e.trigger == EscalationTrigger.ET_01 for e in escalations)

    def test_no_order_number_confidence_zero(self):
        crm = FixtureCrmClient("no_order_number")
        inquiry = _make_inquiry("When will my delivery arrive?")
        match, _ = a2_crm_match(inquiry, crm)
        assert match.match_confidence == 0.0
