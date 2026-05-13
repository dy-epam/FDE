"""Tests for the MedFlex Intake Parser — based on D4a worked examples."""

import pytest
from datetime import datetime, date

from models import ServiceNowRecord, SubmissionChannel, ShiftRecord, ParseStatus, ShiftType, PriorityFlag, EscalationPayload
from parser import IntakeParser, resolve_credentials, resolve_specialty, parse_duration, parse_shift_date, classify_shift_type


# --- Unit tests for helper functions ---

class TestClassifyShiftType:
    def test_night_shift(self):
        assert classify_shift_type("19:00") == ShiftType.NIGHT

    def test_day_shift(self):
        assert classify_shift_type("07:00") == ShiftType.DAY

    def test_evening_shift(self):
        assert classify_shift_type("15:00") == ShiftType.EVENING

    def test_midnight(self):
        assert classify_shift_type("00:00") == ShiftType.NIGHT

    def test_boundary_day_evening(self):
        assert classify_shift_type("14:00") == ShiftType.EVENING

    def test_boundary_evening_night(self):
        assert classify_shift_type("22:00") == ShiftType.NIGHT


class TestResolveCredentials:
    def test_exact_match(self):
        creds, conf = resolve_credentials("Need ICU RN with ACLS and BLS")
        assert "RN" in creds
        assert "ACLS" in creds
        assert "BLS" in creds
        assert conf >= 0.95

    def test_synonym_match(self):
        creds, conf = resolve_credentials("Need registered nurse with advanced cardiac life support")
        assert "RN" in creds
        assert "ACLS" in creds
        assert conf >= 0.80

    def test_no_credentials_found(self):
        creds, conf = resolve_credentials("Need someone for tomorrow")
        assert "RN" in creds  # default
        assert conf == 0.50


class TestResolvSpecialty:
    def test_exact_icu(self):
        spec, conf = resolve_specialty("ICU RN needed")
        assert spec == "ICU"
        assert conf >= 0.95

    def test_synonym_match(self):
        spec, conf = resolve_specialty("Need nurse for intensive care unit")
        assert spec == "ICU"
        assert conf >= 0.80

    def test_fallback(self):
        spec, conf = resolve_specialty("Need a nurse please")
        assert spec == "MED_SURG"
        assert conf == 0.50


class TestParseDuration:
    def test_explicit_range(self):
        dur, conf = parse_duration("7pm to 7am shift")
        assert dur == 12.0
        assert conf >= 0.90

    def test_explicit_hours(self):
        dur, conf = parse_duration("8 hour shift needed")
        assert dur == 8.0
        assert conf >= 0.90

    def test_no_duration(self):
        dur, conf = parse_duration("Need RN for Friday")
        assert dur is None
        assert conf == 0.0


class TestParseShiftDate:
    def test_day_of_week(self):
        submitted = datetime(2026, 5, 12, 14, 0, 0)  # Tuesday
        result, conf = parse_shift_date("Need nurse for Friday", submitted)
        assert result == date(2026, 5, 15)
        assert conf >= 0.90

    def test_tomorrow(self):
        submitted = datetime(2026, 5, 12, 14, 0, 0)
        result, conf = parse_shift_date("Need someone tomorrow", submitted)
        assert result == date(2026, 5, 13)
        assert conf >= 0.95

    def test_no_date(self):
        submitted = datetime(2026, 5, 12, 14, 0, 0)
        result, conf = parse_shift_date("Need RN with ACLS", submitted)
        assert result is None
        assert conf == 0.0


# --- Integration tests based on D4a worked examples ---

class TestWorkedExample1:
    """D4a Example 1 — Standard Single-Shift Request"""

    def setup_method(self):
        self.parser = IntakeParser(hospital_api_base="http://fake:9999")
        self.record = ServiceNowRecord(
            request_id="sn-20260512-00437",
            hospital_id="HOSP-042",
            submitted_at=datetime(2026, 5, 12, 14, 3, 0),
            raw_text="Hi, we need an ICU RN with ACLS and BLS for Friday night shift, 7pm to 7am, Unit 4B. Thanks, Sarah",
            submission_channel=SubmissionChannel.EMAIL,
        )

    def test_parses_to_complete(self):
        result = self.parser.parse(self.record)
        assert isinstance(result, ShiftRecord)
        assert result.parse_status == ParseStatus.PARSE_COMPLETE

    def test_credentials(self):
        result = self.parser.parse(self.record)
        assert "RN" in result.required_credential_classes
        assert "ACLS" in result.required_credential_classes
        assert "BLS" in result.required_credential_classes

    def test_specialty(self):
        result = self.parser.parse(self.record)
        assert result.specialty == "ICU"

    def test_shift_type_night(self):
        result = self.parser.parse(self.record)
        assert result.shift_type == ShiftType.NIGHT

    def test_duration(self):
        result = self.parser.parse(self.record)
        assert result.shift_duration_hours == 12.0

    def test_priority_standard(self):
        result = self.parser.parse(self.record)
        assert result.priority_flag == PriorityFlag.STANDARD

    def test_date_is_friday(self):
        result = self.parser.parse(self.record)
        assert result.shift_date == date(2026, 5, 15)
        assert result.shift_date.weekday() == 4  # Friday

    def test_idempotency(self):
        result1 = self.parser.parse(self.record)
        result2 = self.parser.parse(self.record)
        assert result1.shift_id == result2.shift_id


class TestWorkedExample4:
    """D4a Example 4 — Multi-Shift Single Entry"""

    def setup_method(self):
        self.parser = IntakeParser(hospital_api_base="http://fake:9999")
        self.record = ServiceNowRecord(
            request_id="sn-20260512-00501",
            hospital_id="HOSP-031",
            submitted_at=datetime(2026, 5, 12, 8, 0, 0),
            raw_text="We need ICU coverage Monday, Tuesday, and Wednesday next week, all 12-hour night shifts 7pm-7am, RN with ACLS and BLS please.",
            submission_channel=SubmissionChannel.EMAIL,
        )

    def test_splits_into_three(self):
        result = self.parser.parse(self.record)
        assert isinstance(result, list)
        assert len(result) == 3

    def test_all_split_required(self):
        result = self.parser.parse(self.record)
        for r in result:
            assert r.parse_status == ParseStatus.SPLIT_REQUIRED

    def test_parent_id_set(self):
        result = self.parser.parse(self.record)
        for r in result:
            assert r.multi_shift_parent_id == "sn-20260512-00501"

    def test_sequential_index(self):
        result = self.parser.parse(self.record)
        indices = [r.multi_shift_index for r in result]
        assert indices == [1, 2, 3]


class TestPhoneTranscribedPenalty:
    """D4a Section 5.2 — PHONE_TRANSCRIBED flat penalty"""

    def setup_method(self):
        self.parser = IntakeParser(hospital_api_base="http://fake:9999")

    def test_penalty_applied(self):
        record = ServiceNowRecord(
            request_id="sn-phone-001",
            hospital_id="HOSP-042",
            submitted_at=datetime(2026, 5, 12, 14, 0, 0),
            raw_text="ICU RN ACLS BLS Friday 7pm to 7am",
            submission_channel=SubmissionChannel.PHONE_TRANSCRIBED,
        )
        result = self.parser.parse(record)
        assert isinstance(result, ShiftRecord)
        # All field confidences should be lower than equivalent EMAIL
        email_record = ServiceNowRecord(
            request_id="sn-email-001",
            hospital_id="HOSP-042",
            submitted_at=datetime(2026, 5, 12, 14, 0, 0),
            raw_text="ICU RN ACLS BLS Friday 7pm to 7am",
            submission_channel=SubmissionChannel.EMAIL,
        )
        email_result = self.parser.parse(email_record)
        assert result.parse_confidence < email_result.parse_confidence
