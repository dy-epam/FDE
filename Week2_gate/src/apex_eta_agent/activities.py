"""Wave 1 Activity implementations for the Apex ETA Lookup Agent.

Activities implemented here:
  A1 — Receive and parse ETA inquiry
  A2 — Match customer and order in CRM
  A3 — Retrieve delivery status and window from CRM
  A4 — Classify delivery status (includes ET-04 keyword scan)
  A5 — Assemble standard response draft
  A8 — Route exception case to correct handler
  A9 — Log case to CRM

Wave 2 activities (A6, A7) are Protocol stubs in gps_stub.py.

Escalation triggers are returned as EscalationNotification objects rather than
side-effected — the caller (pipeline.py) is responsible for dispatching them.
This keeps activities pure and testable.
"""

from __future__ import annotations

import re
import uuid
from datetime import datetime, timezone
from typing import Optional

from .crm_client import CrmClient
from .enums import (
    Channel,
    DeliveryStatusClassification,
    EscalationTrigger,
    ExceptionType,
    ResolutionType,
)
from .models import (
    CrmCaseRecord,
    CrmMatchResult,
    DeliveryStatusRecord,
    EscalationNotification,
    EscalationPackage,
    InquiryRecord,
    ResponseDraft,
    StatusClassification,
)


# ---------------------------------------------------------------------------
# ET-04: damage/complaint keyword list
# APD states: "damage", "damaged", "broken", "claim", "compensation",
# "complaint", "dispute", "refuse", "refused"
# GAP: the APD says this list requires Customer Ops team lead sign-off.
# This is the provisional list provided in the document.
# ---------------------------------------------------------------------------

ET04_KEYWORDS: frozenset[str] = frozenset(
    {
        "damage",
        "damaged",
        "broken",
        "claim",
        "compensation",
        "complaint",
        "dispute",
        "refuse",
        "refused",
    }
)

# Order number pattern: provisional pattern based on "ORD-NNNNN" convention
# observed in the APD examples.
# GAP: the APD does not specify the actual order number format used by Apex
# Distribution.  This regex is an assumption (see build summary Q8 —
# order number format).
_ORDER_NUMBER_PATTERN = re.compile(
    r"\b(?:ORD[-\s]?\d{4,10}|\d{8,12})\b",
    re.IGNORECASE,
)

# Channel keyword detection (used when channel is not provided explicitly)
_CHANNEL_HINTS: dict[str, Channel] = {
    "sms": Channel.SMS,
    "text": Channel.SMS,
    "email": Channel.EMAIL,
    "mail": Channel.EMAIL,
    "chat": Channel.WEB_CHAT,
    "web": Channel.WEB_CHAT,
    "phone": Channel.PHONE_ASSIST,
    "call": Channel.PHONE_ASSIST,
}

# Response template library
# GAP Q3: the APD references a "response template library" but provides no
# template content.  These are minimal placeholder templates.
# A real implementation must load templates from a versioned store.
TEMPLATE_VERSION = "wave1-provisional-v0.1"

_RESPONSE_TEMPLATES: dict[Channel, str] = {
    Channel.SMS: (
        "Hi, your delivery (Order {order_id}) is scheduled for "
        "{window_start} – {window_end}. Route: {route_code}. "
        "[AGENT REVIEW REQUIRED BEFORE SENDING]"
    ),
    Channel.EMAIL: (
        "Dear Customer,\n\n"
        "Thank you for contacting us about your delivery.\n\n"
        "Your order ({order_id}) is currently in progress and is scheduled for "
        "delivery today between {window_start} and {window_end} "
        "(Route {route_code}).\n\n"
        "If you have further questions, please reply to this email.\n\n"
        "Kind regards,\nApex Distribution Customer Operations\n\n"
        "[AGENT REVIEW REQUIRED BEFORE SENDING]\n"
        "Data freshness: {data_freshness}"
    ),
    Channel.WEB_CHAT: (
        "Your delivery (Order {order_id}) is on its way! "
        "Expected delivery window: {window_start} – {window_end}. "
        "Route: {route_code}. "
        "[AGENT REVIEW REQUIRED BEFORE SENDING]"
    ),
    Channel.PHONE_ASSIST: (
        "[PHONE CHANNEL — SCRIPT STUB]\n"
        "Order {order_id} | Window: {window_start} – {window_end} | "
        "Route: {route_code}\n"
        "Note: Phone channel handoff protocol is not defined (GAP: A5 phone channel).\n"
        "[AGENT REVIEW REQUIRED BEFORE SENDING]"
    ),
    Channel.UNKNOWN: (
        "Order {order_id} | Scheduled window: {window_start} – {window_end} | "
        "Route: {route_code}. "
        "[AGENT REVIEW REQUIRED BEFORE SENDING]"
    ),
}


def _now() -> datetime:
    return datetime.now(tz=timezone.utc)


# ---------------------------------------------------------------------------
# A1 — Receive and parse ETA inquiry
# ---------------------------------------------------------------------------

def a1_receive_and_parse(
    raw_message: str,
    channel: Optional[Channel] = None,
    customer_id: Optional[str] = None,
) -> tuple[InquiryRecord, list[EscalationNotification]]:
    """Activity A1: parse raw inbound message into a structured InquiryRecord.

    Returns (InquiryRecord, escalations).
    Escalations list will be empty for most intakes; ET-04 can fire here
    if damage/complaint keywords are detected in the text.

    Autonomy: Acts + Human Notified (APD §5).
    """
    received_ts = _now()
    escalations: list[EscalationNotification] = []

    # Detect channel from hints if not supplied
    if channel is None:
        lower = raw_message.lower()
        channel = Channel.UNKNOWN
        for hint, detected_channel in _CHANNEL_HINTS.items():
            if hint in lower:
                channel = detected_channel
                break

    # Extract order number candidate
    match = _ORDER_NUMBER_PATTERN.search(raw_message)
    order_number_candidate = match.group(0).upper().replace(" ", "-") if match else None

    # ET-04: keyword scan — damage / complaint detection (failure mode F4 safety net)
    lower_text = raw_message.lower()
    for keyword in ET04_KEYWORDS:
        if re.search(r"\b" + re.escape(keyword) + r"\b", lower_text):
            escalations.append(
                EscalationNotification(
                    trigger=EscalationTrigger.ET_04,
                    order_id=order_number_candidate,
                    customer_id=customer_id,
                    detail=(
                        f"ET-04 triggered at intake: keyword '{keyword}' found in inquiry text. "
                        "Route to Duty Dispatcher + Customer Ops team lead. No ETA response to be sent."
                    ),
                    fired_at=received_ts,
                )
            )
            break  # One escalation is sufficient; do not fire multiple ET-04s

    record = InquiryRecord(
        channel=channel,
        customer_id_candidate=customer_id,
        order_number_candidate=order_number_candidate,
        inquiry_text=raw_message,
        received_timestamp=received_ts,
        raw_message=raw_message,
    )
    return record, escalations


# ---------------------------------------------------------------------------
# A2 — CRM match
# ---------------------------------------------------------------------------

def a2_crm_match(
    inquiry: InquiryRecord,
    crm: CrmClient,
) -> tuple[CrmMatchResult, list[EscalationNotification]]:
    """Activity A2: query CRM for order + customer match.

    Returns (CrmMatchResult, escalations).
    ET-01 fires if match_confidence < 0.8.

    Autonomy: Acts + Human Notified; ET-01 → human manual match (APD §5).
    """
    escalations: list[EscalationNotification] = []

    result = crm.match_customer_and_order(
        order_number_candidate=inquiry.order_number_candidate,
        customer_id_candidate=inquiry.customer_id_candidate,
    )

    if result.match_confidence < 0.8:
        escalations.append(
            EscalationNotification(
                trigger=EscalationTrigger.ET_01,
                order_id=result.order_id,
                customer_id=result.customer_id,
                detail=(
                    f"ET-01: CRM match confidence {result.match_confidence:.2f} < 0.8. "
                    f"Reason: {result.escalation_reason}. "
                    "Human agent must manually confirm order within 60-second SLA before A3 proceeds."
                ),
                fired_at=_now(),
            )
        )
        result.escalation_trigger = EscalationTrigger.ET_01

    return result, escalations


# ---------------------------------------------------------------------------
# A3 — Retrieve delivery status and window
# ---------------------------------------------------------------------------

def a3_get_delivery_status(
    match: CrmMatchResult,
    crm: CrmClient,
) -> tuple[DeliveryStatusRecord, list[EscalationNotification]]:
    """Activity A3: retrieve delivery status and scheduled window from CRM.

    Returns (DeliveryStatusRecord, escalations).
    ET-05 fires if CRM raises an exception.

    Autonomy: Acts + Human Notified (APD §5).
    """
    escalations: list[EscalationNotification] = []

    if match.order_id is None:
        raise ValueError(
            "a3_get_delivery_status called with no confirmed order_id. "
            "A3 must not proceed if A2 returned confidence < 0.8 and ET-01 has not been resolved."
        )

    try:
        status = crm.get_delivery_status(match.order_id)
    except Exception as exc:
        escalations.append(
            EscalationNotification(
                trigger=EscalationTrigger.ET_05,
                order_id=match.order_id,
                customer_id=match.customer_id,
                detail=(
                    f"ET-05: CRM API error during delivery status retrieval. "
                    f"Error: {exc}. IT 4-hour SLA; manual fallback within 15 minutes."
                ),
                fired_at=_now(),
            )
        )
        raise

    return status, escalations


# ---------------------------------------------------------------------------
# A4 — Classify delivery status
# ---------------------------------------------------------------------------

# Mapping from CRM delivery_status strings to ExceptionType
# GAP Q2: actual CRM field values are unknown; these match the APD description.
_STATUS_TO_EXCEPTION: dict[str, ExceptionType] = {
    "delivery failed": ExceptionType.DELIVERY_FAILED,
    "route diverted":  ExceptionType.ROUTE_DIVERTED,
    "not dispatched":  ExceptionType.NOT_DISPATCHED,
    "damaged":         ExceptionType.DAMAGED_CONSIGNMENT,
}

_STANDARD_STATUSES: frozenset[str] = frozenset(
    {"in progress", "in transit", "out for delivery", "dispatched"}
)


def a4_classify_status(
    inquiry: InquiryRecord,
    status: DeliveryStatusRecord,
    crm: CrmClient,
    confirmed_order_id: Optional[str] = None,
) -> tuple[StatusClassification, list[EscalationNotification]]:
    """Activity A4: classify delivery status as STANDARD, EXCEPTION, or PENDING_GPS.

    Also checks ET-04 keywords (safety net for cases that passed A1 intake)
    and ET-06 (repeat contact on same order within 48 hours).

    Returns (StatusClassification, escalations).

    Autonomy: Acts + Human Notified for STANDARD;
              Proposes + Human Approves for EXCEPTION (APD §5).
    """
    escalations: list[EscalationNotification] = []
    classification_reason = ""

    # --- ET-04 re-check on original inquiry text (failure mode F4 safety net) ---
    lower_text = inquiry.inquiry_text.lower()
    keyword_hit: Optional[str] = None
    for keyword in ET04_KEYWORDS:
        if re.search(r"\b" + re.escape(keyword) + r"\b", lower_text):
            keyword_hit = keyword
            escalations.append(
                EscalationNotification(
                    trigger=EscalationTrigger.ET_04,
                    order_id=confirmed_order_id,
                    customer_id=inquiry.customer_id_candidate,
                    detail=(
                        f"ET-04 (A4 re-check): keyword '{keyword}' in inquiry text. "
                        "Route to Duty Dispatcher + Customer Ops team lead immediately."
                    ),
                    fired_at=_now(),
                )
            )
            return (
                StatusClassification(
                    classification=DeliveryStatusClassification.EXCEPTION,
                    exception_type=ExceptionType.DAMAGED_CONSIGNMENT,
                    keyword_hit=keyword_hit,
                    escalation_triggers=[EscalationTrigger.ET_04],
                    classification_reason="ET-04 keyword match overrides status classification.",
                ),
                escalations,
            )

    # --- ET-06: repeat contact check ---
    if confirmed_order_id:
        try:
            contact_count = crm.get_repeat_contact_count(confirmed_order_id, within_hours=48)
            if contact_count >= 3:
                escalations.append(
                    EscalationNotification(
                        trigger=EscalationTrigger.ET_06,
                        order_id=confirmed_order_id,
                        customer_id=inquiry.customer_id_candidate,
                        detail=(
                            f"ET-06: {contact_count} contacts on order {confirmed_order_id} "
                            "within 48 hours. Route to Customer Ops team lead before responding."
                        ),
                        fired_at=_now(),
                    )
                )
        except Exception:
            pass  # If CRM fails here, do not block classification

    # --- Check exception_flags in status record ---
    exception_type: Optional[ExceptionType] = None
    for flag in status.exception_flags:
        flag_lower = flag.lower()
        for key, etype in _STATUS_TO_EXCEPTION.items():
            if key in flag_lower:
                exception_type = etype
                break

    # --- Classify by delivery_status string ---
    delivery_status_lower = status.delivery_status.lower().strip()

    if exception_type is not None or delivery_status_lower in {
        k for k in _STATUS_TO_EXCEPTION
    }:
        if exception_type is None:
            exception_type = _STATUS_TO_EXCEPTION.get(delivery_status_lower, ExceptionType.UNKNOWN)
        classification_reason = (
            f"CRM delivery_status='{status.delivery_status}' or exception_flag "
            f"maps to ExceptionType.{exception_type.value}."
        )
        escalations.append(
            EscalationNotification(
                trigger=EscalationTrigger.ET_02,
                order_id=confirmed_order_id,
                customer_id=inquiry.customer_id_candidate,
                detail=(
                    f"ET-02: EXCEPTION classification — {exception_type.value}. "
                    "Routing to dispatcher on duty. No response draft to be generated."
                ),
                fired_at=_now(),
            )
        )
        return (
            StatusClassification(
                classification=DeliveryStatusClassification.EXCEPTION,
                exception_type=exception_type,
                escalation_triggers=[EscalationTrigger.ET_02],
                classification_reason=classification_reason,
            ),
            escalations,
        )

    if delivery_status_lower in _STANDARD_STATUSES:
        classification_reason = f"CRM delivery_status='{status.delivery_status}' is a known STANDARD status."
        return (
            StatusClassification(
                classification=DeliveryStatusClassification.STANDARD,
                classification_reason=classification_reason,
            ),
            escalations,
        )

    # Unknown status — treat as EXCEPTION (conservative; failure mode F4 mitigation)
    classification_reason = (
        f"CRM delivery_status='{status.delivery_status}' is not a recognised STANDARD status. "
        "Treating as EXCEPTION (conservative classification)."
    )
    exception_type = ExceptionType.UNKNOWN
    escalations.append(
        EscalationNotification(
            trigger=EscalationTrigger.ET_02,
            order_id=confirmed_order_id,
            customer_id=inquiry.customer_id_candidate,
            detail=(
                f"ET-02: Unknown delivery status '{status.delivery_status}' classified as EXCEPTION. "
                "Human must confirm exception type."
            ),
            fired_at=_now(),
        )
    )
    return (
        StatusClassification(
            classification=DeliveryStatusClassification.EXCEPTION,
            exception_type=exception_type,
            escalation_triggers=[EscalationTrigger.ET_02],
            classification_reason=classification_reason,
        ),
        escalations,
    )


# ---------------------------------------------------------------------------
# A5 — Assemble standard response draft (Wave 1)
# ---------------------------------------------------------------------------

def a5_assemble_response_draft(
    inquiry: InquiryRecord,
    match: CrmMatchResult,
    status: DeliveryStatusRecord,
) -> ResponseDraft:
    """Activity A5: assemble the response draft for a STANDARD case.

    The returned ResponseDraft has:
      - approved_to_send = None  (unanswered; human MUST set to True before any send)
      - agent_review_notes = None (human MUST fill this field)

    The agent does NOT have a code path that sends the draft. Sending is
    performed exclusively by the human agent after setting approved_to_send=True.

    Autonomy: Proposes + Human Approves (APD §5).

    GAP Q3: Template content is provisional (see TEMPLATE_VERSION).
    GAP Q6: Channel-specific formatting rules are not specified in the APD.
    """
    if match.order_id is None:
        raise ValueError("A5 requires a confirmed order_id from A2.")
    if status.scheduled_window_start is None or status.scheduled_window_end is None:
        raise ValueError("A5 requires a confirmed delivery window from A3.")

    template = _RESPONSE_TEMPLATES.get(inquiry.channel, _RESPONSE_TEMPLATES[Channel.UNKNOWN])
    pack_id = str(uuid.uuid4())

    def _fmt_time(dt: datetime) -> str:
        return dt.strftime("%H:%M")

    draft_text = template.format(
        order_id=match.order_id,
        window_start=_fmt_time(status.scheduled_window_start),
        window_end=_fmt_time(status.scheduled_window_end),
        route_code=match.route_code or "N/A",
        data_freshness=status.last_crm_update_timestamp.isoformat(),
    )

    return ResponseDraft(
        draft_text=draft_text,
        order_id=match.order_id,
        delivery_window_start=status.scheduled_window_start,
        delivery_window_end=status.scheduled_window_end,
        route_code=match.route_code,
        data_freshness_timestamp=status.last_crm_update_timestamp,
        channel=inquiry.channel,
        template_version=TEMPLATE_VERSION,
        agent_review_notes=None,       # Human must fill
        approved_to_send=None,         # Human must set True
        pack_id=pack_id,
    )


# ---------------------------------------------------------------------------
# A8 — Route exception to correct handler
# ---------------------------------------------------------------------------

def a8_route_exception(
    inquiry: InquiryRecord,
    match: CrmMatchResult,
    status: DeliveryStatusRecord,
    classification: StatusClassification,
) -> tuple[EscalationPackage, list[EscalationNotification]]:
    """Activity A8: build escalation package and route to correct handler.

    The agent does NOT draft a customer-facing message for exception cases.
    The human agent communicates with the customer during resolution.

    Autonomy: Acts + Human Notified (APD §5).

    GAP Q4: handler_id format (CRM user ID, queue, or email) is not specified.
    GAP Q7: consignment_value source field is not specified.
    """
    escalations: list[EscalationNotification] = []
    now = _now()

    # GAP Q4: assigned_to format unknown — placeholder value used
    assigned_to = "DISPATCHER_ON_DUTY"  # Real implementation maps to CRM queue/user ID

    package = EscalationPackage(
        exception_type=classification.exception_type or ExceptionType.UNKNOWN,
        order_id=match.order_id,
        customer_id=match.customer_id,
        last_known_status=status.delivery_status,
        route_code=match.route_code,
        escalation_reason=classification.classification_reason,
        assigned_to=assigned_to,
        consignment_value=None,   # GAP Q7: source field not known
        escalation_timestamp=now,
        triggering_escalation=EscalationTrigger.ET_02,
    )

    escalations.append(
        EscalationNotification(
            trigger=EscalationTrigger.ET_02,
            order_id=match.order_id,
            customer_id=match.customer_id,
            detail=(
                f"A8 escalation package created. Type: {package.exception_type.value}. "
                f"Assigned to: {assigned_to}. "
                "Human agent notified; dispatcher receives package. No customer response until resolved."
            ),
            fired_at=now,
        )
    )

    return package, escalations


# ---------------------------------------------------------------------------
# A9 — Log case to CRM
# ---------------------------------------------------------------------------

def a9_log_case(
    inquiry: InquiryRecord,
    match: CrmMatchResult,
    draft: Optional[ResponseDraft],
    escalation_package: Optional[EscalationPackage],
    resolution_type: ResolutionType,
    human_approver_id: str,
    outcome_notes: str,
    crm: CrmClient,
) -> CrmCaseRecord:
    """Activity A9: write the completed case record to CRM.

    Must only be called AFTER human confirmation signal (human_approver_id required).
    The agent does NOT log 'resolved' without this signal.

    If draft is provided, it must have approved_to_send set (True or False).
    approved_to_send=False triggers ET-07 pattern tracking.

    Autonomy: Acts + Human Notified (APD §5).
    """
    if not human_approver_id:
        raise ValueError(
            "a9_log_case: human_approver_id is required. "
            "The agent must not log a resolved case without a human confirmation signal."
        )

    # If draft exists and approved_to_send is False, ET-07 fires for pattern tracking
    if draft is not None and draft.approved_to_send is False:
        # ET-07 is a pattern-tracking trigger; it does not block logging
        pass  # Caller should have already logged this; included here for completeness

    pack_id = draft.pack_id if draft else (
        escalation_package.order_id or "no-pack" if escalation_package else "no-pack"
    )

    response_sent_ts = _now() if resolution_type == ResolutionType.STANDARD_RESPONSE_SENT else None

    record = CrmCaseRecord(
        case_id="",  # Will be populated by CRM write
        inquiry_channel=inquiry.channel,
        order_id=match.order_id,
        customer_id=match.customer_id,
        resolution_type=resolution_type,
        response_sent_by_human_timestamp=response_sent_ts,
        agent_pack_id=pack_id,
        human_approver_id=human_approver_id,
        outcome_notes=outcome_notes,
        audit_complete=False,
    )

    case_id = crm.write_case_record(record)
    record.case_id = case_id
    record.audit_complete = bool(
        record.order_id
        and record.customer_id
        and record.human_approver_id
        and record.resolution_type
    )

    return record
