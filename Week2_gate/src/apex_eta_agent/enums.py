"""Enumerations used across the Apex ETA Lookup Agent."""

from enum import Enum


class Channel(str, Enum):
    SMS = "sms"
    EMAIL = "email"
    WEB_CHAT = "web_chat"
    PHONE_ASSIST = "phone_assist"
    UNKNOWN = "unknown"


class DeliveryStatusClassification(str, Enum):
    """Output of Activity A4 — classify delivery status."""
    STANDARD = "STANDARD"       # In-progress, window available — proceed to A5
    EXCEPTION = "EXCEPTION"     # Failed, diverted, not dispatched, unknown — trigger ET-02
    PENDING_GPS = "PENDING_GPS" # Wave 2 flag: GPS-narrowed window available


class ExceptionType(str, Enum):
    DELIVERY_FAILED = "delivery_failed"
    ROUTE_DIVERTED = "route_diverted"
    NOT_DISPATCHED = "not_dispatched"
    DAMAGED_CONSIGNMENT = "damaged_consignment"
    CRM_API_ERROR = "crm_api_error"
    ORDER_MATCH_FAILED = "order_match_failed"
    UNKNOWN = "unknown"


class EscalationTrigger(str, Enum):
    ET_01 = "ET-01"   # A2 match_confidence < 0.8
    ET_02 = "ET-02"   # A4 = EXCEPTION
    ET_03 = "ET-03"   # GPS stale >15 min (Wave 2)
    ET_04 = "ET-04"   # Damage/claim/complaint keywords in inquiry text
    ET_05 = "ET-05"   # CRM API unavailable
    ET_06 = "ET-06"   # Third+ contact on same order within 48 hours
    ET_07 = "ET-07"   # Human agent sets Approved to send: NO
    ET_08 = "ET-08"   # Driver app GPS API unavailable (Wave 2)


class ResolutionType(str, Enum):
    STANDARD_RESPONSE_SENT = "standard_response_sent"
    ESCALATED_EXCEPTION = "escalated_exception"
    ESCALATED_HUMAN_MATCH = "escalated_human_match"
    CLOSED_NO_SEND = "closed_no_send"
