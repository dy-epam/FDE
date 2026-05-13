"""Pydantic models for the MedFlex Intake Parser shift record schema.
Implements D4a Section 4 Output Contract."""

from __future__ import annotations

import uuid
from datetime import datetime, date, time
from enum import Enum
from typing import Optional

from pydantic import BaseModel, Field, field_validator


class SubmissionChannel(str, Enum):
    EMAIL = "EMAIL"
    PORTAL = "PORTAL"
    PHONE_TRANSCRIBED = "PHONE_TRANSCRIBED"


class ShiftType(str, Enum):
    DAY = "DAY"
    EVENING = "EVENING"
    NIGHT = "NIGHT"


class PriorityFlag(str, Enum):
    URGENT = "URGENT"
    STANDARD = "STANDARD"


class ParseStatus(str, Enum):
    PARSE_COMPLETE = "PARSE_COMPLETE"
    PARSE_PARTIAL = "PARSE_PARTIAL"
    PARSE_FAILED = "PARSE_FAILED"
    SPLIT_REQUIRED = "SPLIT_REQUIRED"


VALID_DURATIONS = {4.0, 6.0, 8.0, 10.0, 12.0, 16.0}


class ServiceNowRecord(BaseModel):
    """Input: raw ServiceNow record as defined in D4a Section 3.1"""
    request_id: str
    hospital_id: str = Field(max_length=64)
    submitted_at: datetime
    raw_text: str = Field(max_length=4000)
    submission_channel: SubmissionChannel
    requester_name: Optional[str] = Field(default=None, max_length=128)
    requester_contact: Optional[str] = Field(default=None, max_length=256)


class FieldConfidence(BaseModel):
    """Per-field confidence scores (D4a Section 4.2)"""
    shift_date: float = Field(ge=0.0, le=1.0)
    shift_start_time: float = Field(ge=0.0, le=1.0)
    shift_duration_hours: float = Field(ge=0.0, le=1.0)
    required_credential_classes: float = Field(ge=0.0, le=1.0)
    specialty: float = Field(ge=0.0, le=1.0)
    priority_flag: float = Field(default=1.0, ge=0.0, le=1.0)


class ShiftRecord(BaseModel):
    """Output: structured shift record as defined in D4a Section 4.1"""
    shift_id: str = Field(default_factory=lambda: f"shift-{uuid.uuid4()}")
    source_request_id: str
    hospital_id: str = Field(max_length=64)
    shift_date: date
    shift_start_time: str  # HH:MM format
    shift_duration_hours: Optional[float] = None
    required_credential_classes: list[str] = Field(min_length=1)
    specialty: str
    unit_identifier: Optional[str] = Field(default=None, max_length=64)
    shift_type: ShiftType
    priority_flag: PriorityFlag
    is_float_pool: bool = False
    multi_shift_parent_id: Optional[str] = None
    multi_shift_index: Optional[int] = None
    parse_confidence: float = Field(ge=0.0, le=1.0)
    unresolved_fields: list[str] = Field(default_factory=list)
    parse_status: ParseStatus
    reasoning_notes: str = Field(max_length=2000)
    implicit_reference_used: bool = False
    implicit_reference_source_id: Optional[str] = None
    parsed_at: datetime = Field(default_factory=datetime.utcnow)
    submission_channel: SubmissionChannel
    field_confidence: FieldConfidence

    @field_validator("shift_duration_hours")
    @classmethod
    def validate_duration(cls, v):
        if v is not None and v not in VALID_DURATIONS:
            raise ValueError(f"Duration must be one of {VALID_DURATIONS}, got {v}")
        return v

    @field_validator("shift_start_time")
    @classmethod
    def validate_time_format(cls, v):
        parts = v.split(":")
        if len(parts) != 2:
            raise ValueError("shift_start_time must be HH:MM format")
        h, m = int(parts[0]), int(parts[1])
        if not (0 <= h <= 23 and 0 <= m <= 59):
            raise ValueError("Invalid time values")
        return v


class EscalationPayload(BaseModel):
    """L1 escalation queue entry (D4a Section 6.1)"""
    escalation_id: str = Field(default_factory=lambda: str(uuid.uuid4()))
    escalation_level: str = "L1"
    escalation_type: str  # PARSE_PARTIAL | PARSE_FAILED | CANNOT_PARSE | SPLIT_CONFIRM
    source_request_id: str
    hospital_id: str
    shift_id: Optional[str] = None
    unresolved_fields: list[str] = Field(default_factory=list)
    candidate_interpretations: dict[str, list[str]] = Field(default_factory=dict)
    raw_text: str
    reasoning_notes: str
    escalated_at: datetime = Field(default_factory=datetime.utcnow)
    sla_due_by: datetime
