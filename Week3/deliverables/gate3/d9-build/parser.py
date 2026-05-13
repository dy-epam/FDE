"""MedFlex Intake Parser Agent — core parsing logic.
Implements D4a specification: transforms raw ServiceNow free-text into structured shift records."""

from __future__ import annotations

import json
import re
from datetime import datetime, date, timedelta
from pathlib import Path
from typing import Optional

import httpx
from openai import OpenAI

from models import (
    ServiceNowRecord,
    ShiftRecord,
    ShiftType,
    PriorityFlag,
    ParseStatus,
    SubmissionChannel,
    FieldConfidence,
    EscalationPayload,
    VALID_DURATIONS,
)


PARSE_CONFIDENCE_THRESHOLD = 0.70
PHONE_TRANSCRIBED_PENALTY = 0.08
IMPLICIT_REF_CONFIDENCE_CAP = 0.74
HOSPITAL_PROFILE_MISSING_PENALTY = 0.05


def load_taxonomy(filename: str) -> dict:
    path = Path(__file__).parent / filename
    with open(path) as f:
        return json.load(f)


CREDENTIAL_TAXONOMY = load_taxonomy("credential_taxonomy.json")
UNIT_TAXONOMY = load_taxonomy("unit_taxonomy.json")


def classify_shift_type(start_time: str) -> ShiftType:
    """Derive shift_type from start_time per Glossary definitions."""
    hour = int(start_time.split(":")[0])
    if 6 <= hour < 14:
        return ShiftType.DAY
    elif 14 <= hour < 22:
        return ShiftType.EVENING
    else:
        return ShiftType.NIGHT


def compute_priority(submitted_at: datetime, shift_date: date, shift_start_time: str) -> PriorityFlag:
    """URGENT if shift starts within 12 hours of submission."""
    hour, minute = map(int, shift_start_time.split(":"))
    shift_start_dt = datetime(
        shift_date.year, shift_date.month, shift_date.day, hour, minute
    )
    diff = shift_start_dt - submitted_at.replace(tzinfo=None)
    if diff.total_seconds() <= 12 * 3600:
        return PriorityFlag.URGENT
    return PriorityFlag.STANDARD


def resolve_credentials(raw_text: str, hospital_profile: Optional[dict] = None) -> tuple[list[str], float]:
    """Resolve credential references from raw text against taxonomy.
    Returns (list of canonical credentials, minimum confidence across resolved creds)."""
    text_lower = raw_text.lower()
    resolved = []
    min_confidence = 1.0

    for cred in CREDENTIAL_TAXONOMY["credential_classes"]:
        canonical = cred["canonical"]
        if canonical.lower() in text_lower:
            resolved.append(canonical)
            min_confidence = min(min_confidence, 0.97)
            continue

        for synonym in cred["synonyms"]:
            if synonym.lower() in text_lower:
                # check hospital-specific mapping first
                if hospital_profile and "terminology_mapping" in hospital_profile:
                    mapping = hospital_profile["terminology_mapping"]
                    if synonym in mapping:
                        resolved.append(mapping[synonym])
                        min_confidence = min(min_confidence, 0.88)
                        break
                resolved.append(canonical)
                min_confidence = min(min_confidence, 0.82)
                break

    if not resolved:
        resolved.append("RN")
        min_confidence = 0.50

    return resolved, min_confidence


def resolve_specialty(raw_text: str) -> tuple[str, float]:
    """Resolve specialty/unit type from raw text against taxonomy."""
    text_lower = raw_text.lower()

    for unit in UNIT_TAXONOMY["unit_types"]:
        if unit["canonical"].lower() in text_lower:
            return unit["canonical"], 0.97

        for synonym in unit["synonyms"]:
            if synonym.lower() in text_lower:
                return unit["canonical"], 0.85

    return "MED_SURG", 0.50  # default fallback


def parse_duration(raw_text: str) -> tuple[Optional[float], float]:
    """Extract shift duration from raw text.
    Returns (duration_hours or None, confidence)."""
    # Try explicit time range: "7pm to 7am", "7p-7a", "19:00-07:00"
    time_range_pattern = r'(\d{1,2})\s*([ap]m?|:?\d{2})\s*[-–to]+\s*(\d{1,2})\s*([ap]m?|:?\d{2})'
    match = re.search(time_range_pattern, raw_text.lower())
    if match:
        start_h = int(match.group(1))
        end_h = int(match.group(3))
        start_suffix = match.group(2)
        end_suffix = match.group(4)

        if 'p' in start_suffix and start_h != 12:
            start_h += 12
        if 'a' in start_suffix and start_h == 12:
            start_h = 0
        if 'p' in end_suffix and end_h != 12:
            end_h += 12
        if 'a' in end_suffix and end_h == 12:
            end_h = 0

        duration = (end_h - start_h) % 24
        if duration == 0:
            duration = 24

        if float(duration) in VALID_DURATIONS:
            return float(duration), 0.95

    # Try explicit "X hour shift"
    hour_pattern = r'(\d+)\s*[-]?\s*hour'
    match = re.search(hour_pattern, raw_text.lower())
    if match:
        hours = float(match.group(1))
        if hours in VALID_DURATIONS:
            return hours, 0.93

    return None, 0.0


def parse_shift_date(raw_text: str, submitted_at: datetime) -> tuple[Optional[date], float]:
    """Extract shift date from raw text relative to submission date."""
    text_lower = raw_text.lower()
    today = submitted_at.date()

    days_of_week = {
        "monday": 0, "tuesday": 1, "wednesday": 2,
        "thursday": 3, "friday": 4, "saturday": 5, "sunday": 6,
        "mon": 0, "tue": 1, "tues": 1, "wed": 2,
        "thu": 3, "thur": 3, "thurs": 3, "fri": 4, "sat": 5, "sun": 6,
    }

    for day_name, day_num in days_of_week.items():
        if day_name in text_lower:
            current_day = today.weekday()
            days_ahead = (day_num - current_day) % 7
            if days_ahead == 0:
                # ambiguous: could be today or next week
                if "next" in text_lower:
                    days_ahead = 7
                elif "this" in text_lower:
                    days_ahead = 0
                else:
                    days_ahead = 7  # default to next occurrence
                    return today + timedelta(days=days_ahead), 0.80
            target_date = today + timedelta(days=days_ahead)
            return target_date, 0.94

    # Try "tomorrow"
    if "tomorrow" in text_lower:
        return today + timedelta(days=1), 0.96

    # Try "today"
    if "today" in text_lower:
        return today, 0.96

    return None, 0.0


def parse_start_time(raw_text: str) -> tuple[Optional[str], float]:
    """Extract shift start time from raw text. Returns HH:MM format."""
    # Match patterns like "7pm", "7:00pm", "19:00", "7 am"
    time_pattern = r'(\d{1,2}):?(\d{2})?\s*([ap]\.?m\.?)?'
    matches = re.findall(time_pattern, raw_text.lower())

    for h_str, m_str, ampm in matches:
        h = int(h_str)
        m = int(m_str) if m_str else 0
        if h > 24:
            continue
        if ampm:
            if 'p' in ampm and h != 12:
                h += 12
            elif 'a' in ampm and h == 12:
                h = 0
        if 0 <= h <= 23 and 0 <= m <= 59:
            return f"{h:02d}:{m:02d}", 0.95

    return None, 0.0


def check_implicit_reference(raw_text: str) -> bool:
    """Check if raw text contains implicit reference patterns."""
    patterns = [
        r"same as",
        r"like last",
        r"repeat",
        r"usual",
    ]
    text_lower = raw_text.lower()
    return any(re.search(p, text_lower) for p in patterns)


def check_multi_shift(raw_text: str) -> bool:
    """Detect if raw text contains multiple shift dates."""
    text_lower = raw_text.lower()
    days_of_week = ["monday", "tuesday", "wednesday", "thursday", "friday", "saturday", "sunday"]
    found_days = [d for d in days_of_week if d in text_lower]
    # Also check patterns like "Mon, Tue, and Wed"
    if len(found_days) >= 2:
        return True
    # check for "and" between dates
    if re.search(r'\d+\s*(st|nd|rd|th)\s*,?\s*(and|&)\s*\d+', text_lower):
        return True
    return False


class IntakeParser:
    """Main parser class implementing the D4a Intake Parser Agent."""

    def __init__(self, llm_client: Optional[OpenAI] = None, hospital_api_base: str = "http://localhost:8000"):
        self.llm_client = llm_client
        self.hospital_api_base = hospital_api_base
        self._shift_store: dict[str, ShiftRecord] = {}  # for idempotency

    def parse(self, record: ServiceNowRecord) -> ShiftRecord | list[ShiftRecord] | EscalationPayload:
        """Main entry point: parse a ServiceNow record into shift record(s)."""

        # Idempotency check (D4a Section 2)
        if record.request_id in self._shift_store:
            return self._shift_store[record.request_id]

        # Fetch hospital profile (degraded mode if unavailable)
        hospital_profile = self._fetch_hospital_profile(record.hospital_id)

        # Check for multi-shift
        if check_multi_shift(record.raw_text):
            return self._handle_multi_shift(record, hospital_profile)

        # Check for implicit reference
        if check_implicit_reference(record.raw_text):
            return self._handle_implicit_reference(record, hospital_profile)

        # Standard single-shift parse
        return self._parse_single(record, hospital_profile)

    def _parse_single(
        self,
        record: ServiceNowRecord,
        hospital_profile: Optional[dict],
    ) -> ShiftRecord | EscalationPayload:
        """Parse a standard single-shift request."""

        # Parse each field
        shift_date, date_conf = parse_shift_date(record.raw_text, record.submitted_at)
        start_time, time_conf = parse_start_time(record.raw_text)
        duration, duration_conf = parse_duration(record.raw_text)
        credentials, cred_conf = resolve_credentials(record.raw_text, hospital_profile)
        specialty, spec_conf = resolve_specialty(record.raw_text)

        # Apply PHONE_TRANSCRIBED penalty (D4a Section 5.2)
        if record.submission_channel == SubmissionChannel.PHONE_TRANSCRIBED:
            date_conf = max(0.0, date_conf - PHONE_TRANSCRIBED_PENALTY)
            time_conf = max(0.0, time_conf - PHONE_TRANSCRIBED_PENALTY)
            duration_conf = max(0.0, duration_conf - PHONE_TRANSCRIBED_PENALTY)
            cred_conf = max(0.0, cred_conf - PHONE_TRANSCRIBED_PENALTY)
            spec_conf = max(0.0, spec_conf - PHONE_TRANSCRIBED_PENALTY)

        # Apply hospital profile missing penalty
        if hospital_profile is None:
            date_conf = max(0.0, date_conf - HOSPITAL_PROFILE_MISSING_PENALTY)
            time_conf = max(0.0, time_conf - HOSPITAL_PROFILE_MISSING_PENALTY)
            duration_conf = max(0.0, duration_conf - HOSPITAL_PROFILE_MISSING_PENALTY)
            cred_conf = max(0.0, cred_conf - HOSPITAL_PROFILE_MISSING_PENALTY)
            spec_conf = max(0.0, spec_conf - HOSPITAL_PROFILE_MISSING_PENALTY)

        # Collect unresolved fields
        unresolved = []
        if shift_date is None or date_conf < PARSE_CONFIDENCE_THRESHOLD:
            unresolved.append("shift_date")
        if start_time is None or time_conf < PARSE_CONFIDENCE_THRESHOLD:
            unresolved.append("shift_start_time")
        if duration is None:
            unresolved.append("shift_duration_hours")
        if cred_conf < PARSE_CONFIDENCE_THRESHOLD:
            unresolved.append("required_credential_classes")
        if spec_conf < PARSE_CONFIDENCE_THRESHOLD:
            unresolved.append("specialty")

        # Check for PARSE_FAILED (D4a Section 5.3)
        if shift_date is None and date_conf < 0.50:
            return self._create_escalation(record, "PARSE_FAILED", unresolved, "shift_date unresolvable")
        if "shift_date" in unresolved and date_conf < 0.50:
            return self._create_escalation(record, "PARSE_FAILED", unresolved, "shift_date confidence critically low")

        # Determine parse_status
        field_confidence = FieldConfidence(
            shift_date=round(date_conf, 2),
            shift_start_time=round(time_conf, 2),
            shift_duration_hours=round(duration_conf, 2),
            required_credential_classes=round(cred_conf, 2),
            specialty=round(spec_conf, 2),
            priority_flag=1.0,
        )

        confidences = [date_conf, time_conf, duration_conf, cred_conf, spec_conf, 1.0]
        parse_confidence = round(min(c for c in confidences if c > 0.0), 2) if any(c > 0 for c in confidences) else 0.0

        if unresolved:
            parse_status = ParseStatus.PARSE_PARTIAL
        else:
            parse_status = ParseStatus.PARSE_COMPLETE

        # Compute derived fields
        if start_time:
            shift_type = classify_shift_type(start_time)
        else:
            shift_type = ShiftType.DAY  # fallback

        if shift_date and start_time:
            priority = compute_priority(record.submitted_at, shift_date, start_time)
        else:
            priority = PriorityFlag.STANDARD

        # Check float pool
        is_float = "float" in record.raw_text.lower() or "any unit" in record.raw_text.lower()

        # Build reasoning notes
        reasoning = self._build_reasoning(
            record.raw_text, shift_date, start_time, duration, credentials, specialty, hospital_profile
        )

        # Build shift record
        shift_record = ShiftRecord(
            source_request_id=record.request_id,
            hospital_id=record.hospital_id,
            shift_date=shift_date or date.today(),
            shift_start_time=start_time or "00:00",
            shift_duration_hours=duration,
            required_credential_classes=credentials,
            specialty=specialty,
            shift_type=shift_type,
            priority_flag=priority,
            is_float_pool=is_float,
            parse_confidence=parse_confidence,
            unresolved_fields=unresolved,
            parse_status=parse_status,
            reasoning_notes=reasoning,
            submission_channel=record.submission_channel,
            field_confidence=field_confidence,
        )

        # Store for idempotency
        self._shift_store[record.request_id] = shift_record

        # If PARSE_PARTIAL, also create escalation
        if parse_status == ParseStatus.PARSE_PARTIAL:
            self._create_escalation(record, "PARSE_PARTIAL", unresolved, reasoning, shift_record.shift_id)

        return shift_record

    def _handle_multi_shift(
        self, record: ServiceNowRecord, hospital_profile: Optional[dict]
    ) -> list[ShiftRecord]:
        """Handle multi-shift entries by splitting into individual records."""
        # For now: extract all day-of-week mentions and create one record per day
        text_lower = record.raw_text.lower()
        days_of_week = {
            "monday": 0, "tuesday": 1, "wednesday": 2,
            "thursday": 3, "friday": 4, "saturday": 5, "sunday": 6,
        }
        today = record.submitted_at.date()
        found_dates = []

        for day_name, day_num in days_of_week.items():
            if day_name in text_lower:
                current_day = today.weekday()
                days_ahead = (day_num - current_day) % 7
                if days_ahead == 0:
                    days_ahead = 7
                found_dates.append(today + timedelta(days=days_ahead))

        found_dates.sort()
        records = []

        for idx, shift_date in enumerate(found_dates, start=1):
            start_time, time_conf = parse_start_time(record.raw_text)
            duration, duration_conf = parse_duration(record.raw_text)
            credentials, cred_conf = resolve_credentials(record.raw_text, hospital_profile)
            specialty, spec_conf = resolve_specialty(record.raw_text)

            if start_time:
                shift_type = classify_shift_type(start_time)
            else:
                shift_type = ShiftType.DAY

            priority = compute_priority(record.submitted_at, shift_date, start_time or "07:00")

            field_confidence = FieldConfidence(
                shift_date=0.94,
                shift_start_time=round(time_conf, 2),
                shift_duration_hours=round(duration_conf, 2),
                required_credential_classes=round(cred_conf, 2),
                specialty=round(spec_conf, 2),
                priority_flag=1.0,
            )

            confidences = [0.94, time_conf, duration_conf, cred_conf, spec_conf, 1.0]
            parse_confidence = round(min(c for c in confidences if c > 0), 2)

            shift = ShiftRecord(
                source_request_id=record.request_id,
                hospital_id=record.hospital_id,
                shift_date=shift_date,
                shift_start_time=start_time or "07:00",
                shift_duration_hours=duration,
                required_credential_classes=credentials,
                specialty=specialty,
                shift_type=shift_type,
                priority_flag=priority,
                is_float_pool=False,
                multi_shift_parent_id=record.request_id,
                multi_shift_index=idx,
                parse_confidence=parse_confidence,
                unresolved_fields=[],
                parse_status=ParseStatus.SPLIT_REQUIRED,
                reasoning_notes=f"Multi-shift entry: {len(found_dates)} dates detected. Record {idx} of {len(found_dates)}.",
                submission_channel=record.submission_channel,
                field_confidence=field_confidence,
            )
            records.append(shift)

        return records

    def _handle_implicit_reference(
        self, record: ServiceNowRecord, hospital_profile: Optional[dict]
    ) -> ShiftRecord | EscalationPayload:
        """Handle implicit reference resolution by looking up request history."""
        # Attempt to fetch history
        history = self._fetch_request_history(record.hospital_id)

        if history is None or len(history) == 0:
            # No matching records - confidence 0.20, escalate
            return self._create_escalation(
                record, "PARSE_PARTIAL",
                ["shift_start_time", "shift_duration_hours", "required_credential_classes", "specialty"],
                "Implicit reference found but no matching prior record in history. All inherited fields unresolvable."
            )

        # Use most recent record as reference
        ref_record = history[0]

        # Parse explicit fields from current text (like shift_date)
        shift_date, date_conf = parse_shift_date(record.raw_text, record.submitted_at)

        field_confidence = FieldConfidence(
            shift_date=round(date_conf, 2) if shift_date else 0.0,
            shift_start_time=IMPLICIT_REF_CONFIDENCE_CAP,
            shift_duration_hours=IMPLICIT_REF_CONFIDENCE_CAP,
            required_credential_classes=IMPLICIT_REF_CONFIDENCE_CAP,
            specialty=IMPLICIT_REF_CONFIDENCE_CAP,
            priority_flag=1.0,
        )

        confidences = [date_conf, IMPLICIT_REF_CONFIDENCE_CAP, IMPLICIT_REF_CONFIDENCE_CAP,
                       IMPLICIT_REF_CONFIDENCE_CAP, IMPLICIT_REF_CONFIDENCE_CAP, 1.0]
        parse_confidence = round(min(confidences), 2)

        start_time = ref_record.get("shift_start_time", "07:00")
        duration = ref_record.get("shift_duration_hours")
        credentials = ref_record.get("required_credential_classes", ["RN"])
        specialty = ref_record.get("specialty", "MED_SURG")

        shift_type = classify_shift_type(start_time)
        priority = compute_priority(record.submitted_at, shift_date or date.today(), start_time)

        shift = ShiftRecord(
            source_request_id=record.request_id,
            hospital_id=record.hospital_id,
            shift_date=shift_date or date.today(),
            shift_start_time=start_time,
            shift_duration_hours=duration,
            required_credential_classes=credentials,
            specialty=specialty,
            shift_type=shift_type,
            priority_flag=priority,
            is_float_pool=False,
            implicit_reference_used=True,
            implicit_reference_source_id=ref_record.get("shift_id"),
            parse_confidence=parse_confidence,
            unresolved_fields=[],
            parse_status=ParseStatus.PARSE_COMPLETE if parse_confidence >= PARSE_CONFIDENCE_THRESHOLD else ParseStatus.PARSE_PARTIAL,
            reasoning_notes=f"Implicit reference resolved via history lookup. Reference record: {ref_record.get('shift_id')}. All non-date fields inherited with confidence {IMPLICIT_REF_CONFIDENCE_CAP}.",
            submission_channel=record.submission_channel,
            field_confidence=field_confidence,
        )

        self._shift_store[record.request_id] = shift
        return shift

    def _fetch_hospital_profile(self, hospital_id: str) -> Optional[dict]:
        """Fetch hospital profile from API. Returns None if unavailable."""
        try:
            resp = httpx.get(f"{self.hospital_api_base}/hospitals/{hospital_id}", timeout=5.0)
            if resp.status_code == 200:
                return resp.json()
        except (httpx.HTTPError, httpx.TimeoutException):
            pass
        return None

    def _fetch_request_history(self, hospital_id: str) -> Optional[list[dict]]:
        """Fetch last 30 days of shift records for a hospital."""
        try:
            resp = httpx.get(
                f"{self.hospital_api_base}/shift-records",
                params={"hospital_id": hospital_id, "limit": 30, "sort": "submitted_at_desc"},
                timeout=5.0,
            )
            if resp.status_code == 200:
                return resp.json()
        except (httpx.HTTPError, httpx.TimeoutException):
            pass
        return None

    def _create_escalation(
        self,
        record: ServiceNowRecord,
        escalation_type: str,
        unresolved: list[str],
        reasoning: str,
        shift_id: Optional[str] = None,
    ) -> EscalationPayload:
        """Create an escalation payload for the escalation queue."""
        sla_minutes = 10 if self._is_urgent(record) else 30
        return EscalationPayload(
            escalation_type=escalation_type,
            source_request_id=record.request_id,
            hospital_id=record.hospital_id,
            shift_id=shift_id,
            unresolved_fields=unresolved,
            raw_text=record.raw_text,
            reasoning_notes=reasoning,
            sla_due_by=datetime.utcnow() + timedelta(minutes=sla_minutes),
        )

    def _is_urgent(self, record: ServiceNowRecord) -> bool:
        """Quick check if this request is likely urgent."""
        return "urgent" in record.raw_text.lower() or "asap" in record.raw_text.lower()

    def _build_reasoning(
        self,
        raw_text: str,
        shift_date: Optional[date],
        start_time: Optional[str],
        duration: Optional[float],
        credentials: list[str],
        specialty: str,
        hospital_profile: Optional[dict],
    ) -> str:
        """Build human-readable reasoning notes."""
        notes = []
        if shift_date:
            notes.append(f"shift_date resolved to {shift_date}")
        if start_time:
            notes.append(f"start_time={start_time}")
        if duration:
            notes.append(f"duration={duration}h")
        notes.append(f"credentials={credentials}")
        notes.append(f"specialty={specialty}")
        if hospital_profile is None:
            notes.append("hospital profile unavailable — context not applied")
        return "; ".join(notes)
