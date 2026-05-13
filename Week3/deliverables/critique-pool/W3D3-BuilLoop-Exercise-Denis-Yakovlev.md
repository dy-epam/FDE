# W3D3 Build-Loop Diagnosis - Cascade Public Libraries

## Signal 1 - 72-hour notification window

**Classification:** spec gap

**Rationale (1 sentence with citation):** R3 says a notified patron has "72 hours" to claim the hold, and  the Assumptions section explicitly says calendar or business hours are not specified, but assumed as calendar hours.

**Response (2-4 sentences in the correct tone):**

The deadline semantics should be more explicit instead of marked as flagged assumption. 
Updated R3: "A notified patron has 72 consecutive calendar hours from notification to claim the hold. " 

### Signal 2 — accessibility_priority.py (new file the builder added)
**Classification:** builder misread 
**Rationale (1 sentence with citation):** According to R4 the accessibility position should be  immediately set to 1, not be weighted with 0.25 as in code.
**Response (2–4 sentences in the correct tone):**The way how the Accessibility-patron position is implemented is not correct. As described in R4 the accessibility position should be set directly to 1 and not be waited with k=0.25. Pay attention that FIFO rule should be used if 1 or more accessibility positions are present.

## Signal 3 — auto_checkout_handler.py (excerpt)

**Classification:** unjustified implementation choice

**Rationale (1 sentence with citation):** R7 requires automatic loan creation for auto-checkout and R10 defines the 21-day loan period and auto-return, but neither requirement asks for a pre-return reminder or renewal-related messaging.

**Response (2-4 sentences in the correct tone):**
Good idea about the reminder, but the notification or renewal was not directly required. Please remove the `schedule_reminder` from the code and keep auto-checkout scoped to creating the loan and sending the hold/loan confirmation. 

## Signal 4 — test_overdrive_refresh.py

**Classification:** test/environment issue

**Rationale (1 sentence with citation):** The implementation advances the queue once per newly added copy as required by R8, while the failing test depends on a 2025 fixture whose expected queue state changes when run in 2026.

**Response (2-4 sentences in the correct tone):**

This is a fixture problem, not a queue advance logic problem. Fix the test by either 
1) regenerating `overdrive_refresh_2025_q4.json` for the current catalog state or 
2) replacing the date-bound fixture with a controlled synthetic refresh event and mocked queue state.
The assertion should verify that a refresh with `N` added copies produces `N` queue advances for the relevant title, independent of the current calendar year.

## Signal 5 — place_hold.py (excerpt)

**Classification:** builder misread

**Rationale (1 sentence with citation):** R11 explicitly says ebook and audiobook holds for the same title are format-distinct and count as two separate holds, but `place_hold.py` rejects any active hold on the same title regardless of `format_type`.

**Response (2-4 sentences in the correct tone):**

R11 requires duplicate detection to be scoped to title plus format, not title alone. Please change the duplicate check to reject only an existing active hold for the same `title_id` and `format_type`, while letting the same patron to hold the ebook and audiobook editions separately. Keep both holds counted according to the limit in R9 and R11. thanks!

## Signal 6 — paused_holds.py (excerpt)

**Classification:** unjustified implementation choice

**Rationale (1 sentence with citation):** R6 says paused holds retain queue position but are skipped so the next eligible patron is notified instead. It does not ask the system to notify paused patrons each time they are skipped.

**Response (2-4 sentences in the correct tone):**

The skip behavior is correct, but the extra email to paused patrons is a new notification flow outside the spec. Please remove the skipped-hold email and keep `handle_title_available` focused on finding and notifying the next eligible unpaused hold. 

## Signal 7 — sms_notification.py (excerpt)

**Classification:** spec gap

**Rationale (1 sentence with citation):** R12 says email is the default and patrons with mobile numbers can opt in to SMS, while the note and Assumptions section state that the business has not decided whether SMS-opted patrons receive both email and SMS or only SMS.

**Response (2-4 sentences in the correct tone):**

I should not have left the SMS channel policy unresolved in a buildable spec. R12 for this build should say: "Email is always sent for hold-ready notifications. Patrons who opt in to SMS receive SMS in addition to email." Please revise `send_hold_notification` to send both channels for SMS-opted patrons.

## Signal 8 — Builder question filed alongside the PR

**Classification:** legitimate clarification request

**Rationale (1 sentence with citation):** The spec says a patron can be both Academic and Accessibility-priority, and the Assumptions section says the interaction is not fully specified and pending FDE confirmation.

**Response (2-4 sentences in the correct tone):**

Good catch! This is exactly the intersection I should resolve before merge. Confirmed behavior: Accessibility-priority wins, so an Academic plus Accessibility-priority patron jumps under R4 and does not receive an additional 0.5x advantage while already in the accessibility-priority group. I am updating R4/R5 and the Assumptions section to state that FIFO applies among accessibility-priority patrons, regardless of Academic status, and Academic weighting applies only when comparing Academic-only patrons against Standard patrons.

## Reflection

The harderst disgnostic for me was to differentiate "spec gap" from "unjustified implementation choice". Also the S1 I initially undestood as the builder missread as I though the problem is in not checking the paused and claimed patrons, but after re-reading the requirements and assiptions I've realized more obvious issue.
