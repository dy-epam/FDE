"""Tests for A1 — Receive and parse ETA inquiry."""

import pytest
from apex_eta_agent.activities import a1_receive_and_parse
from apex_eta_agent.enums import Channel, EscalationTrigger


class TestA1OrderNumberExtraction:
    def test_extracts_ord_format(self):
        record, _ = a1_receive_and_parse(
            "Hi, where is my delivery for order ORD-12345?",
            channel=Channel.EMAIL,
        )
        assert record.order_number_candidate == "ORD-12345"

    def test_extracts_ord_without_dash(self):
        record, _ = a1_receive_and_parse(
            "My order number is ORD12345678, what time will it arrive?",
            channel=Channel.SMS,
        )
        assert record.order_number_candidate is not None
        assert "12345678" in record.order_number_candidate

    def test_extracts_plain_numeric_order(self):
        record, _ = a1_receive_and_parse(
            "Ref: 123456789 — can you confirm the delivery window?",
            channel=Channel.WEB_CHAT,
        )
        assert record.order_number_candidate is not None

    def test_no_order_number_returns_none(self):
        record, _ = a1_receive_and_parse(
            "I need to know when my stuff will arrive.",
            channel=Channel.EMAIL,
        )
        assert record.order_number_candidate is None

    def test_customer_id_threaded_through(self):
        record, _ = a1_receive_and_parse(
            "Order ORD-99999 ETA?",
            channel=Channel.SMS,
            customer_id="CUST-42",
        )
        assert record.customer_id_candidate == "CUST-42"


class TestA1ChannelDetection:
    def test_explicit_channel_used(self):
        record, _ = a1_receive_and_parse(
            "ORD-11111 delivery time?",
            channel=Channel.EMAIL,
        )
        assert record.channel == Channel.EMAIL

    def test_channel_hint_sms(self):
        record, _ = a1_receive_and_parse(
            "Received via sms: where is ORD-22222?",
        )
        assert record.channel == Channel.SMS

    def test_unknown_channel_default(self):
        record, _ = a1_receive_and_parse("ORD-33333 please advise.")
        assert record.channel == Channel.UNKNOWN


class TestA1ET04KeywordScan:
    def test_damage_keyword_triggers_et04(self):
        _, escalations = a1_receive_and_parse(
            "My parcel for ORD-55555 arrived damaged.",
            channel=Channel.EMAIL,
        )
        assert any(e.trigger == EscalationTrigger.ET_04 for e in escalations)

    def test_compensation_keyword_triggers_et04(self):
        _, escalations = a1_receive_and_parse(
            "I want compensation for order ORD-66666.",
            channel=Channel.EMAIL,
        )
        assert any(e.trigger == EscalationTrigger.ET_04 for e in escalations)

    def test_complaint_keyword_triggers_et04(self):
        _, escalations = a1_receive_and_parse(
            "I have a complaint about my delivery ORD-77777.",
            channel=Channel.EMAIL,
        )
        assert any(e.trigger == EscalationTrigger.ET_04 for e in escalations)

    def test_refused_keyword_triggers_et04(self):
        _, escalations = a1_receive_and_parse(
            "The driver refused to deliver my order ORD-88888.",
            channel=Channel.SMS,
        )
        assert any(e.trigger == EscalationTrigger.ET_04 for e in escalations)

    def test_clean_eta_inquiry_no_et04(self):
        _, escalations = a1_receive_and_parse(
            "Hi, can you tell me when ORD-99999 will be delivered today?",
            channel=Channel.EMAIL,
        )
        assert not any(e.trigger == EscalationTrigger.ET_04 for e in escalations)

    def test_only_one_et04_even_with_multiple_keywords(self):
        _, escalations = a1_receive_and_parse(
            "My parcel is damaged and I want compensation for ORD-11111.",
            channel=Channel.EMAIL,
        )
        et04_count = sum(1 for e in escalations if e.trigger == EscalationTrigger.ET_04)
        assert et04_count == 1

    def test_et04_escalation_detail_mentions_keyword(self):
        _, escalations = a1_receive_and_parse(
            "ORD-12345 delivery broken.",
            channel=Channel.EMAIL,
        )
        et04 = next(e for e in escalations if e.trigger == EscalationTrigger.ET_04)
        assert "broken" in et04.detail

    def test_keyword_case_insensitive(self):
        _, escalations = a1_receive_and_parse(
            "ORD-12345 DAMAGED item.",
            channel=Channel.EMAIL,
        )
        assert any(e.trigger == EscalationTrigger.ET_04 for e in escalations)


class TestA1InquiryRecord:
    def test_received_timestamp_set(self):
        record, _ = a1_receive_and_parse("ORD-12345 ETA please.", channel=Channel.EMAIL)
        assert record.received_timestamp is not None

    def test_raw_message_preserved(self):
        msg = "Please confirm ETA for ORD-12345 today."
        record, _ = a1_receive_and_parse(msg, channel=Channel.EMAIL)
        assert record.raw_message == msg

    def test_inquiry_text_set(self):
        msg = "ETA for ORD-12345?"
        record, _ = a1_receive_and_parse(msg, channel=Channel.SMS)
        assert record.inquiry_text == msg
