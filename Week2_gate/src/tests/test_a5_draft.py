"""Tests for A5 — Response draft assembly."""

import pytest
from apex_eta_agent.activities import (
    a1_receive_and_parse,
    a2_crm_match,
    a3_get_delivery_status,
    a5_assemble_response_draft,
)
from apex_eta_agent.crm_client import FixtureCrmClient
from apex_eta_agent.enums import Channel


def _build_standard_draft(channel: Channel = Channel.EMAIL):
    crm = FixtureCrmClient("standard")
    inquiry, _ = a1_receive_and_parse(
        "Hi, ETA for ORD-12345 please?", channel=channel, customer_id="CUST-001"
    )
    match, _ = a2_crm_match(inquiry, crm)
    status, _ = a3_get_delivery_status(match, crm)
    draft = a5_assemble_response_draft(inquiry, match, status)
    return draft


class TestA5ApprovalGate:
    """The approval gate is the most safety-critical part of A5."""

    def test_approved_to_send_starts_none(self):
        draft = _build_standard_draft()
        assert draft.approved_to_send is None

    def test_agent_review_notes_starts_none(self):
        draft = _build_standard_draft()
        assert draft.agent_review_notes is None

    def test_pack_id_is_non_empty_string(self):
        draft = _build_standard_draft()
        assert isinstance(draft.pack_id, str)
        assert len(draft.pack_id) > 0

    def test_two_drafts_have_distinct_pack_ids(self):
        d1 = _build_standard_draft()
        d2 = _build_standard_draft()
        assert d1.pack_id != d2.pack_id


class TestA5DraftContent:
    def test_order_id_in_draft_text(self):
        draft = _build_standard_draft()
        assert draft.order_id in draft.draft_text

    def test_review_required_marker_in_draft_text(self):
        draft = _build_standard_draft()
        assert "REVIEW" in draft.draft_text.upper()

    def test_delivery_window_set(self):
        draft = _build_standard_draft()
        assert draft.delivery_window_start is not None
        assert draft.delivery_window_end is not None

    def test_window_start_before_end(self):
        draft = _build_standard_draft()
        assert draft.delivery_window_start < draft.delivery_window_end

    def test_template_version_logged(self):
        draft = _build_standard_draft()
        assert draft.template_version != ""

    def test_data_freshness_timestamp_set(self):
        draft = _build_standard_draft()
        assert draft.data_freshness_timestamp is not None


class TestA5ChannelVariants:
    def test_sms_channel_draft(self):
        draft = _build_standard_draft(Channel.SMS)
        assert draft.channel == Channel.SMS
        assert draft.order_id in draft.draft_text

    def test_web_chat_channel_draft(self):
        draft = _build_standard_draft(Channel.WEB_CHAT)
        assert draft.channel == Channel.WEB_CHAT

    def test_email_draft_includes_window_times(self):
        draft = _build_standard_draft(Channel.EMAIL)
        # Email template should include time strings
        assert "12:00" in draft.draft_text
        assert "16:00" in draft.draft_text


class TestA5ValidationErrors:
    def test_raises_without_order_id(self):
        from apex_eta_agent.models import CrmMatchResult, DeliveryStatusRecord
        from datetime import datetime, timezone
        crm = FixtureCrmClient("standard")
        inquiry, _ = a1_receive_and_parse("ETA for ORD-12345?", channel=Channel.EMAIL)
        no_id_match = CrmMatchResult(
            customer_id="CUST-001", order_id=None, match_confidence=0.95,
            crm_status="In Progress", route_code="RT-07", driver_id="DRV-042", depot="Manchester",
        )
        _, status = a3_get_delivery_status(
            CrmMatchResult(
                customer_id="CUST-001", order_id="ORD-12345", match_confidence=0.97,
                crm_status="In Progress", route_code="RT-07", driver_id="DRV-042", depot="Manchester",
            ),
            crm,
        )
        with pytest.raises(ValueError, match="order_id"):
            a5_assemble_response_draft(inquiry, no_id_match, status)

    def test_raises_without_delivery_window(self):
        from apex_eta_agent.models import CrmMatchResult, DeliveryStatusRecord
        from datetime import datetime, timezone
        crm = FixtureCrmClient("standard")
        inquiry, _ = a1_receive_and_parse("ETA for ORD-12345?", channel=Channel.EMAIL)
        match, _ = a2_crm_match(inquiry, crm)
        no_window_status = DeliveryStatusRecord(
            delivery_status="In Progress",
            scheduled_window_start=None,
            scheduled_window_end=None,
            last_crm_update_timestamp=datetime.now(tz=timezone.utc),
        )
        with pytest.raises(ValueError, match="delivery window"):
            a5_assemble_response_draft(inquiry, match, no_window_status)
