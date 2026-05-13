"""Dataclass models for every structured record produced by the Apex ETA Lookup Agent.

Each model maps to an Activity output described in the APD Activity Catalog (Section 3).
Field names are derived from the APD; Salesforce-specific API field names are NOT known
(see gap Q2 in build summary) — they are mapped in crm_client.py.
"""

from __future__ import annotations

from dataclasses import dataclass, field
from datetime import datetime
from typing import Optional

from .enums import (
    Channel,
    DeliveryStatusClassification,
    EscalationTrigger,
    ExceptionType,
    ResolutionType,
)


# ---------------------------------------------------------------------------
# A1 — Inquiry intake record
# ---------------------------------------------------------------------------

@dataclass
class InquiryRecord:
    """Structured output of Activity A1: receive and parse ETA inquiry."""
    channel: Channel
    customer_id_candidate: Optional[str]       # May be None if not extractable
    order_number_candidate: Optional[str]      # May be None if not extractable
    inquiry_text: str
    received_timestamp: datetime
    raw_message: str = ""


# ---------------------------------------------------------------------------
# A2 — CRM match result
# ---------------------------------------------------------------------------

@dataclass
class CrmMatchResult:
    """Structured output of Activity A2: match customer and order in CRM."""
    customer_id: Optional[str]
    order_id: Optional[str]
    match_confidence: float                    # 0.0–1.0; <0.8 triggers ET-01
    crm_status: str                            # Raw CRM status field value
    route_code: Optional[str]
    driver_id: Optional[str]
    depot: Optional[str]
    # Populated if ET-01 fires
    escalation_trigger: Optional[EscalationTrigger] = None
    escalation_reason: str = ""


# ---------------------------------------------------------------------------
# A3 — Delivery status and window record
# ---------------------------------------------------------------------------

@dataclass
class DeliveryStatusRecord:
    """Structured output of Activity A3: retrieve delivery status and window."""
    delivery_status: str                       # Raw CRM delivery-status value
    scheduled_window_start: Optional[datetime]
    scheduled_window_end: Optional[datetime]
    last_crm_update_timestamp: datetime
    exception_flags: list[str] = field(default_factory=list)
    # Derived: True if last_crm_update > 30 min ago (failure mode F1)
    is_crm_data_stale: bool = False


# ---------------------------------------------------------------------------
# A4 — Status classification
# ---------------------------------------------------------------------------

@dataclass
class StatusClassification:
    """Structured output of Activity A4: classify delivery status."""
    classification: DeliveryStatusClassification
    exception_type: Optional[ExceptionType] = None
    keyword_hit: Optional[str] = None          # ET-04: which keyword triggered
    escalation_triggers: list[EscalationTrigger] = field(default_factory=list)
    classification_reason: str = ""


# ---------------------------------------------------------------------------
# A5 — Response draft (Wave 1)
# ---------------------------------------------------------------------------

@dataclass
class ResponseDraft:
    """Structured output of Activity A5: standard response draft.

    approved_to_send is non-nullable by design — the agent has no send path
    without an explicit human YES. It must be set to True by the human agent
    before any send action can be taken.
    """
    draft_text: str
    order_id: str
    delivery_window_start: Optional[datetime]
    delivery_window_end: Optional[datetime]
    route_code: Optional[str]
    data_freshness_timestamp: datetime
    channel: Channel
    template_version: str                      # APD F3: version logged in every pack
    # Human approval gate — non-nullable; starts as None (unanswered)
    agent_review_notes: Optional[str] = None   # Human fills "Agent review:" field
    approved_to_send: Optional[bool] = None    # Must be True before send; None = not yet reviewed
    pack_id: str = ""                          # Unique ID for this response pack


# ---------------------------------------------------------------------------
# A6 — GPS last-ping record (Wave 2, GATED)
# ---------------------------------------------------------------------------

@dataclass
class GpsRecord:
    """Output of Activity A6: GPS last-ping from driver app.

    Wave 2 only — this dataclass exists for type-safety but A6 is not
    implemented (Protocol stub).
    """
    driver_id: str
    last_gps_latitude: float
    last_gps_longitude: float
    last_gps_timestamp: datetime
    route_progress_pct: Optional[float] = None  # If available from driver app
    is_stale: bool = False                      # True if ping > 15 min old (ET-03)


# ---------------------------------------------------------------------------
# A7 — Narrowed ETA estimate (Wave 2, GATED)
# ---------------------------------------------------------------------------

@dataclass
class NarrowedEtaEstimate:
    """Output of Activity A7: GPS-narrowed delivery window.

    Wave 2 only — not implemented (Protocol stub).
    The basis field is mandatory: agent must state the evidence for any estimate.
    """
    estimated_window_start_narrow: datetime
    estimated_window_end_narrow: datetime
    basis: str                                 # e.g. "GPS last-ping at [loc] at [time]..."
    is_confirmed: bool = False                 # Always False — agent never commits


# ---------------------------------------------------------------------------
# A8 — Escalation package
# ---------------------------------------------------------------------------

@dataclass
class EscalationPackage:
    """Output of Activity A8: exception case routed to correct handler."""
    exception_type: ExceptionType
    order_id: Optional[str]
    customer_id: Optional[str]
    last_known_status: str
    route_code: Optional[str]
    escalation_reason: str
    assigned_to: Optional[str]                 # handler_id — format unknown (gap Q4)
    consignment_value: Optional[float] = None  # If available from CRM (gap Q7)
    escalation_timestamp: Optional[datetime] = None
    triggering_escalation: Optional[EscalationTrigger] = None


# ---------------------------------------------------------------------------
# A9 — CRM case log record
# ---------------------------------------------------------------------------

@dataclass
class CrmCaseRecord:
    """Output of Activity A9: case logged to CRM on human confirmation."""
    case_id: str
    inquiry_channel: Channel
    order_id: Optional[str]
    customer_id: Optional[str]
    resolution_type: ResolutionType
    response_sent_by_human_timestamp: Optional[datetime]
    agent_pack_id: str
    human_approver_id: str                     # Non-nullable: human confirmation required
    outcome_notes: str = ""
    audit_complete: bool = False               # KPI K7: True when all fields populated


# ---------------------------------------------------------------------------
# Escalation notification (used by escalation triggers throughout pipeline)
# ---------------------------------------------------------------------------

@dataclass
class EscalationNotification:
    """Internal notification raised when an escalation trigger fires."""
    trigger: EscalationTrigger
    order_id: Optional[str]
    customer_id: Optional[str]
    detail: str
    fired_at: Optional[datetime] = None
