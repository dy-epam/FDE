# Build-Loop Response Memo
## Cascade Public Libraries — Hold Queue System

**Status:** Gate 3 submission — 2026-05-13
**Author:** Denis Yakovlev
**Subject:** Diagnosis and response for 8 build-loop signals raised against the Hold Queue specification and implementation

---

## Signal 1 — notification_deadline.py: 72-hour window semantics

**Classification:** Spec gap

**Rationale:** R3 states that a notified patron has "72 hours" to claim the hold, but neither R3 nor the Assumptions section specifies whether those hours are consecutive calendar hours or business hours, leaving the builder unable to implement deadline calculation with confidence.

**Response:**

This ambiguity should not have reached the build phase as an unresolved assumption. The FDE team owns the gap. Revised R3 reads: "A notified patron has 72 consecutive calendar hours from the timestamp of the hold-ready notification to claim the hold; partial hours are not rounded." The builder should update the deadline calculation in `notification_deadline.py` to use UTC timestamp arithmetic rather than any business-hours calendar. No other requirements are affected by this clarification.

---

## Signal 2 — accessibility_priority.py: weighted score instead of position jump

**Classification:** Builder misread

**Rationale:** R4 requires that an accessibility-priority patron's queue position be set directly to 1, not adjusted by a multiplicative weight, yet `accessibility_priority.py` applies a 0.25x multiplier to the patron's existing score rather than assigning position 1.

**Response:**

Please re-read R4 carefully. The requirement specifies a hard position assignment, not a scoring adjustment: an accessibility-priority patron moves immediately to position 1 in the queue. The 0.25x weight has no basis in the spec and must be removed. Replace the multiplier logic with a direct position assignment, and ensure that when two or more accessibility-priority patrons are present, FIFO order is preserved among them as stated in R4.

---

## Signal 3 — auto_checkout_handler.py: pre-return reminder not in spec

**Classification:** Unjustified implementation choice

**Rationale:** R7 requires automatic loan creation for auto-checkout and R10 defines the 21-day loan period and auto-return trigger, but neither requirement authorises a pre-return reminder message or any renewal-related notification beyond the hold-ready and loan-confirmation events.

**Response:**

The `schedule_reminder` call and any associated renewal messaging must be removed. Auto-checkout behavior is fully defined by R7 and R10: create the loan, set the 21-day period, and send the hold/loan confirmation. Adding a reminder constitutes scope expansion that has not been reviewed, costed, or approved; it also introduces a new notification pathway that has not been tested against the patron contact preferences defined in R12. Revert `auto_checkout_handler.py` to the R7/R10 scope before merge.

---

## Signal 4 — test_overdrive_refresh.py: stale fixture dates

**Classification:** Test/environment issue

**Rationale:** The queue-advance logic implementing R8 is correct; the test failure is caused by `overdrive_refresh_2025_q4.json` containing date-bound fixture data whose expected queue state no longer matches when the test suite is executed in 2026.

**Response:**

This is a fixture staleness problem, not a logic defect. Two remediation paths are acceptable: (1) regenerate `overdrive_refresh_2025_q4.json` to reflect the current catalog state and update the corresponding assertions, or (2) replace the date-bound fixture entirely with a controlled synthetic refresh event and a mocked queue state that carries no calendar dependency. The preferred approach is option 2 because it makes the test permanently date-agnostic. The assertion should verify that a refresh event reporting N newly added copies produces exactly N queue advances for the relevant title, independent of the calendar year in which the suite runs.

---

## Signal 5 — place_hold.py: duplicate check ignores format type

**Classification:** Builder misread

**Rationale:** R11 explicitly states that ebook and audiobook holds for the same title are format-distinct and count as two separate holds, yet `place_hold.py` rejects any active hold on the same `title_id` regardless of `format_type`, blocking the format-distinct holds that R11 permits.

**Response:**

The duplicate detection logic must be scoped to title plus format, not title alone. Revise the check to reject only an existing active hold where both `title_id` and `format_type` match the incoming request; a patron holding the ebook edition must be allowed to place a separate hold on the audiobook edition of the same title. Both holds count individually against the concurrent-hold limit defined in R9, and both are subject to the format-distinct rules in R11. No other duplicate-detection behavior changes.

---

## Signal 6 — paused_holds.py: skip notification to paused patrons

**Classification:** Unjustified implementation choice

**Rationale:** R6 specifies that paused holds retain their queue position but are skipped so that the next eligible patron is notified; it does not authorise any outbound communication to the patron whose hold was skipped.

**Response:**

The skip behavior itself is correctly implemented and should be retained. However, the email sent to paused patrons each time they are skipped has no basis in the spec and must be removed. `handle_title_available` should remain focused on identifying the next eligible, unpaused hold and dispatching the hold-ready notification to that patron only. Adding a new notification channel for paused patrons is a product decision that requires a requirement, not an implementation convenience.

---

## Signal 7 — sms_notification.py: SMS-only channel, dual-channel policy unresolved

**Classification:** Spec gap

**Rationale:** R12 states that email is the default and that patrons with a mobile number on file may opt in to SMS, but the Assumptions section explicitly flagged as unresolved whether SMS-opted patrons receive both email and SMS or SMS only, leaving the builder to choose a channel policy without authorisation.

**Response:**

The FDE team should not have passed this assumption to the build phase without resolution. The gap is owned here. R12 is updated as follows for this build: "Email is always sent for hold-ready notifications. Patrons who have opted in to SMS receive SMS in addition to email; SMS does not replace email." Please revise `send_hold_notification` to send both channels for any patron flagged as SMS-opted, and ensure the email path remains unconditional. Remove any logic that routes SMS-opted patrons to SMS only.

---

## Signal 8 — Builder clarification request: Academic plus accessibility-priority intersection

**Classification:** Legitimate clarification request

**Rationale:** R4 defines the accessibility-priority position jump and R5 defines the 0.5x Academic weight boost, but the Assumptions section explicitly notes that the interaction between these two rules for a patron who qualifies under both has not been resolved and is pending FDE confirmation.

**Response:**

This is exactly the kind of intersection that must be resolved before merge, and it was correctly escalated. Confirmed behavior: accessibility-priority takes precedence. A patron who qualifies under both R4 and R5 jumps to position 1 under R4; the 0.5x Academic weight in R5 does not apply while the patron is in the accessibility-priority group. Among accessibility-priority patrons, FIFO order governs; Academic status confers no additional advantage within that group. The Academic weighting in R5 applies only when comparing Academic-only patrons against Standard patrons outside the accessibility-priority group. R4 and R5 will be updated to state this explicitly, and the Assumptions section entry will be closed.

---

## Classification Summary

| # | File / Artefact | Classification | Spec Reference |
|---|---|---|---|
| 1 | notification_deadline.py | Spec gap | R3 |
| 2 | accessibility_priority.py | Builder misread | R4 |
| 3 | auto_checkout_handler.py | Unjustified implementation choice | R7, R10 |
| 4 | test_overdrive_refresh.py | Test/environment issue | R8 |
| 5 | place_hold.py | Builder misread | R9, R11 |
| 6 | paused_holds.py | Unjustified implementation choice | R6 |
| 7 | sms_notification.py | Spec gap | R12 |
| 8 | Builder clarification request | Legitimate clarification request | R4, R5 |

---

## Reflection

The hardest diagnostic move in this set was distinguishing spec gap from unjustified implementation choice. Both classifications involve behavior that does not appear in the spec, but the direction of responsibility differs: a spec gap means the builder had no guidance and made a reasonable inference, whereas an unjustified implementation choice means the builder added something the spec did not request and should not have assumed. Signal 1 (72-hour window) initially read like a builder misread because the implementation chose calendar hours, but re-reading the Assumptions section confirmed the policy was genuinely unresolved, making it a spec gap the FDE team owns. Signal 7 (SMS-only) carried the same tension — the builder's choice was not unreasonable given the ambiguity, but the ambiguity itself was the root cause. Keeping the accountability question ("whose gap is this?") as the primary sorting criterion made the distinction tractable.
