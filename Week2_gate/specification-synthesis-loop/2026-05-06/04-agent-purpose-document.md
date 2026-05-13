# 04 — Agent Purpose Document
## Gate 2 Scenario: Apex Distribution — Customer Operations Agentic Transformation

> Status: Specification v1.0 — 2026-05-06
> Scenario ID: G2
> Target stream: S1 — ETA Inquiries
> Agent name: Apex ETA Lookup Agent
> Source material: scenario-input.md (artefacts 1–5), 01-cognitive-load-map.md, 02-delegation-suitability-matrix.md, 03-volume-value-analysis.md
> Author: ATX Stage 4 synthesis

---

## 1. Agent Purpose

### Purpose statement

The Apex ETA Lookup Agent assembles a complete, pre-formatted response pack for every inbound ETA inquiry, enabling Customer Ops agents to respond to standard "where is my delivery?" queries in under 60 seconds without manually navigating the CRM or calling the dispatch desk. The agent retrieves order status, route assignment, delivery window, and — in Wave 2 — real-time GPS location from the driver app, and delivers a ready-to-send response draft to the Customer Ops agent for review and approval. The agent does not send any communication to customers autonomously. All customer-facing responses require explicit human review and approval before dispatch.

### Target work stream

S1 — ETA Inquiries (~400 cases/day; ~4 min/case current-state; target: reduce human handling time to <60 sec for standard cases by pre-assembling all lookup data before the agent picks up the conversation).

### In-scope outcomes

1. Customer Ops agent receives a pre-populated response pack within 10 seconds of ETA inquiry arriving, containing: order status, route code, driver assignment, and the system-generated delivery window.
2. For Wave 2 (GPS integration confirmed): pack also includes driver last-known GPS location and estimated position in route sequence, enabling a narrowed 1–2 hour window instead of the 4-hour system default.
3. Escalation cases (delivery failed, route diverted, damaged consignment) are automatically detected and routed to the correct handler before the customer agent responds — eliminating the risk of giving a customer an ETA for a delivery that has already failed.
4. Every agent action and human decision is logged to a structured audit trail.
5. Response drafts always include a review-required field that must be confirmed by the human agent before the message is sent — the agent does not have a "send without review" path.

---

## 2. Scope Boundaries

### In scope

- Inbound ETA inquiry intake across channels: SMS, email, phone (agent-assisted), web chat
- CRM lookup: order number → route code → driver assignment → delivery window → delivery status
- Status classification: standard (in progress, window available), exception (failed, diverted, not dispatched, pending)
- Response draft generation: pre-formatted, channel-appropriate message with order status and delivery window
- Delivery window display: 4-hour system window from CRM (Wave 1); GPS-narrowed estimate (Wave 2, gated)
- Escalation routing: automatic detection of exception states and routing to the correct handler
- Case logging: every inquiry and its resolution outcome logged to CRM case record
- Wave 2 GPS integration: driver app GPS last-ping and route progress, if driver app API is confirmed

### Out of scope

- Sending any response to the customer without explicit human agent approval — permanently out of scope
- Making any routing decision or modifying dispatch assignments — permanently out of scope
- Accessing or modifying the dispatch console — permanently out of scope
- Handling delivery exception resolution (TC-05, TC-06, TC-07) — these are separate streams with separate archetypes
- Handling billing-related queries — any inquiry that references a charge, credit, or invoice routes to S4 handler
- Providing GPS location data in Wave 1 — this requires driver app API confirmation (blocked until discovery Q1 answered)
- Handling complaints, escalations, or high-value consignment cases (>£500) — these route to HUMAN_ONLY handlers
- Accessing Aurum Billing batch exports for any purpose in the ETA stream

### Non-goals

- Replacing the Customer Ops agent: the agent is a lookup assistant, not a customer service representative. The human agent reviews, personalises if needed, and approves every response.
- Providing real-time route optimisation or ETA predictions: the agent reports what the system says; it does not compute independent ETAs from traffic or route models.
- Guaranteeing ETA accuracy: the agent surfaces the system window and, in Wave 2, the GPS last-ping — it is explicit that these are estimates, not commitments.
- Handling the 10–15% of ETA inquiries that are exception cases: those route to human immediately; the agent's value is in the 85–90% standard cases.

---

## 3. Activity Catalog

| Activity ID | Activity | Trigger | Inputs | Output | Human touchpoint |
|-------------|----------|---------|--------|--------|------------------|
| A1 | Receive and parse ETA inquiry | New inbound message on any channel (SMS, email, web chat, phone-assist) | Raw customer message; channel identifier; customer ID or phone/email for lookup | Structured inquiry record: {channel, customer_id_candidate, order_number_candidate: extracted using format `AX-\d{3}-\d{4}` (e.g. AX-771-3344 — from scenario artefact 3); numeric references ≥8 digits accepted as fallback; if no reference detected match_confidence=0.0 and ET-01 fires immediately, inquiry_text, received_timestamp} | Human agent is notified of incoming inquiry; agent does not respond yet |
| A2 | Match customer and order in CRM | A1 completes | Inquiry record (A1); CRM REST API | Match result: {customer_id, order_id, match_confidence: float 0.0–1.0 — exact order_id match→1.0; customer_id+partial order ref→0.7; phone/email match only→0.4; no match→0.0. ET-01 fires when match_confidence<0.8 (only exact order_id match proceeds automatically), crm_status, route_code, driver_id, depot} | Human agent reviews match if confidence is below threshold (see ET-01); high-confidence matches proceed automatically |
| A3 | Retrieve delivery status and window from CRM | A2 completes with match | CRM REST API; order ID from A2 | Status record: {delivery_status, scheduled_window_start, scheduled_window_end, last_crm_update_timestamp, exception_flags: list of strings from taxonomy — exception flags: DELIVERY_FAILED, ROUTE_DIVERTED, NOT_YET_DISPATCHED, CONSIGNMENT_DAMAGED, ADDRESS_UNATTENDED, REFUSED_BY_RECIPIENT; informational flags (NOT exceptions): SIGNATURE_REQUIRED, LARGE_CONSIGNMENT, SCHEDULED_AM, SCHEDULED_PM} | None at this step — automated retrieval |
| A4 | Classify delivery status | A3 completes | Status record from A3 | Classification: STANDARD (delivery_status IN {IN_TRANSIT, SCHEDULED, OUT_FOR_DELIVERY} AND no exception flags) / EXCEPTION (delivery_status NOT IN those values OR any exception flag from taxonomy present) / PENDING_GPS (STANDARD case where customer previously requested tighter window — flag for Wave 2; Wave 1 handling: treat as STANDARD, include advisory note in A5 draft) | If EXCEPTION: immediately trigger ET-02 escalation; do not proceed to response draft |
| A5 | [Wave 1] Assemble standard response draft | A4 = STANDARD | Status record (A3); customer inquiry text (A1); approved response template library | Response draft: {draft_text, order_id, delivery_window_start, delivery_window_end, route_code, data_freshness_timestamp, BLANK: "Agent review:", BLANK: "Approved to send: YES/NO"} | **Human agent must open draft, verify content, fill "Agent review:" field, and set "Approved to send: YES" before any send action. This field is non-nullable. No send path exists without it.** |
| A6 | [Wave 2, GATED] Retrieve GPS last-ping from driver app | A4 = STANDARD AND driver app GPS API confirmed available | Driver app internal REST API; driver_id from A2 | GPS record: {driver_id, last_gps_latitude, last_gps_longitude, last_gps_timestamp, route_progress_pct_if_available} | Human agent notified if GPS data is >15 min stale (ET-03); agent flags staleness in draft |
| A7 | [Wave 2, GATED] Generate narrowed ETA estimate | A6 completes | GPS record (A6); route data from CRM (A3); delivery sequence position | Narrowed estimate: {estimated_delivery_window_start_narrow, estimated_delivery_window_end_narrow, basis: "GPS last-ping at [location] at [time]; estimated position in route"} Wave 2 algorithm (provisional): count remaining stops before target; multiply by avg_time_per_stop (provisional: 8 min/stop — confirm with dispatch); add to GPS timestamp to derive midpoint; window = midpoint ±30 min. Requires route sequence data from driver app or CRM — confirm in discovery Q1. | Human agent reviews narrowed estimate before including in response draft; agent marks estimate clearly as "estimated, not confirmed" in draft text |
| A8 | Route exception case to correct handler | A4 = EXCEPTION | Classification result (A4); order record (A2/A3); exception type | Escalation package: {exception_type, order_id, customer_id, last_known_status, route_code, consignment_value_if_available, assigned_to: Wave 1 interim — create Salesforce CRM Task subject "EXCEPTION: [exception_type] — Order [order_id]" assigned to queue "Dispatcher_OnDuty" (confirm queue name in CRM review); Priority=High; DueDate=immediate. Fallback if CRM Task creation fails: ET-05 path. Do not deploy until routing tested end-to-end., escalation_reason} | Escalation routes to dispatcher on duty; human agent communicates with customer during resolution — agent does not draft a customer message for exception cases |
| A9 | Log case to CRM | Inquiry resolved (human agent sends response or confirms escalation) | All activity records; human agent's approval record; outcome | CRM case record: {case_id, inquiry_channel, order_id, customer_id, resolution_type, response_sent_by_human_timestamp, agent_pack_id, human_approver_id, outcome_notes} | Human agent confirms case closure; agent logs on confirmation — does not log "resolved" without human confirmation signal |

---

## 4. KPI Framework

| KPI | Definition | Baseline | Target | Measurement method | Reporting cadence |
|-----|-----------|---------|--------|-------------------|-------------------|
| K1: Response preparation time | Time from inquiry received (A1) to response draft delivered to agent (A5) | Unknown — no current measurement; estimated 2–3 min lookup time [INFERRED] | ≤10 seconds for standard cases (TC-01) | CRM case log: A1 received_timestamp vs. A5 draft_delivered_timestamp | Daily for first 30 days; weekly thereafter |
| K2: Human agent handling time (with agent) | Time from draft received by human agent to response sent to customer | ~4 min/case current-state [SCENARIO] | ≤60 seconds/case for standard TC-01 cases | CRM case log: draft_delivered_timestamp vs. response_sent_timestamp | Weekly |
| K3: Standard-case containment rate | % of ETA inquiries handled as TC-01 (standard) without requiring escalation or exception routing | Unknown — exception rate unconfirmed [ASSUMED] | Establish baseline in first 30 days; target ≥75% standard containment | CRM: count of STANDARD classifications (A4) vs. total inquiries | Monthly |
| K4: False-STANDARD rate | % of cases classified as STANDARD (A4) that the human agent subsequently identifies as an exception | 0% (no agent; humans catch their own errors) | <5% false-STANDARD rate | Human agent correction log: cases where agent set "approved" then corrected | Monthly |
| K5: Escalation accuracy | % of EXCEPTION cases (A4) that the human agent confirms were correctly classified as exceptions | Unknown baseline | ≥90% escalation classification accuracy within 90 days | Human agent confirmation field in CRM escalation record | Monthly |
| K6: GPS data freshness (Wave 2) | % of GPS-narrowed ETA cases where GPS last-ping is <15 minutes old at time of response draft | N/A (Wave 1) | ≥85% of GPS-assisted cases have fresh (<15 min) GPS data | Agent log: GPS timestamp vs. response draft timestamp | Monthly (Wave 2 only) |
| K7: Audit trail completeness | % of resolved ETA cases with complete CRM case record (all A9 fields populated, human approver ID captured) | 0% (no structured trail currently [ASSUMED]) | 100% of resolved cases have complete record | CRM: completeness check on required fields per case | Weekly |

---

## 5. Autonomy Matrix

| Activity ID | Autonomy level | Why | Oversight rule |
|-------------|---------------|-----|----------------|
| A1 — Receive and parse inquiry | Acts + Human Notified | Intake and parsing is deterministic. No customer-facing action taken. Parsing errors are non-consequential — human agent is notified of the incoming inquiry regardless. | Human agent sees all incoming inquiries in queue; can override agent's parsed order number if incorrect |
| A2 — CRM match (customer + order) | Acts + Human Notified | CRM lookup is a deterministic API call. High-confidence matches proceed automatically. Match result is reviewed by human before response is drafted. | If match_confidence < 0.8 (provisional threshold), ET-01 triggers: human agent manually confirms the correct order before A3 proceeds |
| A3 — Retrieve delivery status and window | Acts + Human Notified | Pure data retrieval from CRM. No judgment involved. Data freshness timestamp is always included in output so human can assess staleness. | Human sees data freshness in draft; can query CRM directly if timestamp is >30 minutes old |
| A4 — Classify delivery status | Acts + Human Notified for STANDARD; Proposes + Human Approves for EXCEPTION | STANDARD classification is low-risk — if wrong, human catches it in A5 review. EXCEPTION classification triggers immediate escalation and requires human to confirm exception type before routing. | Human agent confirms exception type (A8) before escalation is dispatched. Agent does not send any customer communication while an exception is pending. Wave 1 PENDING_GPS: treat as STANDARD; A5 draft includes advisory note "Customer previously requested tighter window — human may choose to call dispatch". Agent does not make dispatch contact decision. |
| A5 — Assemble response draft | Proposes + Human Approves | Response draft contains text that will reach the customer. This is the most consequential agent output. Human must explicitly review, personalise if needed, and approve before any send. | "Approved to send: YES/NO" field is mandatory and non-nullable. No send path exists without a YES. Send action is performed by human agent, not agent software. |
| A6 — Retrieve GPS last-ping [Wave 2] | Acts + Human Notified | GPS retrieval is a deterministic API call with no customer-facing output at this step. Staleness flag triggers ET-03 if >15 min old. | Human agent sees staleness flag in A7 draft; can choose not to include GPS estimate if data is too old |
| A7 — Generate narrowed ETA estimate [Wave 2] | Proposes + Human Approves | GPS-derived estimate is explicitly a prediction, not a commitment. Incorrect estimates damage customer trust. Human reviews basis of estimate and approves inclusion in response. | Agent labels estimate clearly as "estimated, not confirmed" with explicit basis statement. Human agent can override estimate or omit it from response. |
| A8 — Route exception to handler | Acts + Human Notified | Exception routing is deterministic once A4 classifies EXCEPTION. The routing action is internal (dispatcher notification), not customer-facing. | Human agent is immediately notified of exception routing; dispatcher receives escalation package; neither sends customer response until exception is resolved |
| A9 — Log case to CRM | Acts + Human Notified | Case logging is a deterministic write operation triggered after human agent confirms resolution. No judgment involved. | Human agent's confirmation signal is the trigger. Agent does not log "resolved" without it. CRM completeness check runs daily; alerts team lead on any incomplete records. |

---

## 6. Escalation Triggers

| Trigger ID | Trigger | Detection signal | Escalate to | Response SLA | Temporary fallback |
|------------|---------|-----------------|-------------|-------------|-------------------|
| ET-01 | A2 CRM match confidence <0.8 — order or customer cannot be reliably matched | match_confidence field below threshold after CRM API response | Human agent (assigned) | Human agent manually looks up order within 60 seconds; agent waits | Agent holds inquiry in pending state; no draft generated until match confirmed |
| ET-02 | A4 classification = EXCEPTION (delivery failed, route diverted, not yet dispatched) | exception_flags from CRM status OR delivery_status not in {IN_TRANSIT, SCHEDULED, OUT_FOR_DELIVERY} | Dispatcher on duty (exception handler) + human agent | Dispatcher notified immediately; human agent takes over customer communication | Agent prepares exception summary pack (order status, route, last known event) but does not draft a customer message; human agent communicates using agent data pack |
| ET-03 | GPS data stale >15 minutes (Wave 2) | GPS last_gps_timestamp > 15 min before response draft timestamp | Human agent (assigned) | Human agent decides whether to include GPS estimate with explicit staleness caveat or fall back to 4-hour window | Agent includes staleness warning in draft: "GPS data is [N] min old — confirm before narrowing window" |
| ET-04 | Customer message contains damage, claim, or complaint signal | Keyword pattern in inquiry_text: "damage", "damaged", "broken", "claim", "compensation", "complaint", "dispute" | Duty dispatcher + Customer Ops team lead | Immediate routing to HUMAN_ONLY handler; no ETA response sent | Agent generates alert: "Inquiry contains damage/claim language — do not send ETA response until reviewed by team lead" |
| ET-05 | CRM API unavailable or returning errors | A2 or A3 API call returns error or timeout | IT support + Customer Ops team lead | IT 4-hour response SLA; manual fallback within 15 minutes | Agent notifies human agents that CRM lookup is unavailable; all ETA inquiries handled manually; agent logs each manual case for catch-up when API restores |
| ET-06 | Customer inquiry is third or more contact on the same order | CRM lookup reveals 2+ prior ETA inquiries on same order_id within 48 hours | Customer Ops team lead | Team lead reviews case for pattern (failed delivery? customer not in? incorrect address?) before response is sent | Agent flags in draft: "Customer has contacted [N] times about this order — review before responding" |
| ET-07 | Human agent override: agent draft rejected by human | Human agent sets "Approved to send: NO" and corrects draft content | Customer Ops team lead (for pattern tracking) | Team lead reviews overrides weekly; if >5% override rate, flag logic reviewed | Human agent sends corrected response; agent logs the override event and original draft for review |
| ET-08 | Driver app GPS API unavailable (Wave 2) | A6 returns error or timeout | IT support | Fall back to 4-hour window response (A5 standard path); no delay to customer | Agent automatically falls back to standard response draft without GPS component; human agent informed that GPS data is unavailable |

---

## 7. Failure Modes

| Failure mode ID | Failure mode | Consequence | Detection | Mitigation |
|----------------|-------------|-------------|-----------|-----------|
| F1 | CRM delivery status stale at time of inquiry — delivery has failed or been diverted but CRM not yet updated | Agent drafts a response confirming an ETA for a delivery that has already failed; customer is misled | Data freshness timestamp in A3 output; human agent reviews timestamp before approving; ET-02 fires if exception flag is present in CRM | Include data freshness timestamp in every response draft with a human-visible staleness indicator. If last_crm_update > 30 min ago, add "Note: data last updated [N] minutes ago — verify with dispatch if critical" to draft |
| F2 | Order number parsing failure — customer provides partial order number, nickname, or reference number | Agent cannot match to CRM; inquiry stalls in ET-01 pending state; customer waits | match_confidence < 0.8; ET-01 triggers; human is notified | Human agent manually matches within 60s SLA; agent does not guess at partial matches. Do not proceed to A3 without confirmed match. |
| F3 | Response template contains incorrect or outdated language | Customer receives a draft that is grammatically correct but factually wrong (wrong depot name, wrong contact number) | Human agent review step (A5) is the primary catch; template version is logged in agent pack | Maintain response template library with version numbers; agent logs template version used in every response pack; template review cycle every 30 days |
| F4 | Exception classification miss — damaged consignment case is classified as STANDARD | Agent drafts an ETA response for a delivery that should be escalated for damage handling; dispatcher is not notified | Customer may receive an ETA; damage case is not actioned; ET-04 keyword check is the safety net | ET-04 keyword scan of inquiry_text is the primary safety net for damage language. Additionally: if CRM delivery_status = "EXCEPTION" for any reason, always escalate regardless of parsed text. False-STANDARD rate (K4) is monitored monthly — if >5%, classification logic is reviewed. |
| F5 | GPS estimate is wrong — last-ping was at a location already passed (Wave 2) | Customer receives a narrowed ETA that is incorrect; trust damaged | GPS timestamp staleness (ET-03 fires if >15 min); human agent reviews basis of estimate in A7 | GPS estimate draft includes explicit basis statement ("GPS last-ping at [location] at [time]"). Human agent must verify plausibility before approving. If GPS data appears implausible (location behind current expected position), human overrides with 4-hour window. |
| F6 | CRM case log incomplete — human agent resolves inquiry without confirming A9 | No audit record of resolution; cannot reconstruct what was communicated to customer if dispute arises | Daily CRM completeness check: compare open inquiry cases vs. A9 records; alert team lead on gaps | Team lead receives daily alert on incomplete case records. Human agent workflow reminder: case cannot be marked "closed" without A9 completion. If agent cannot write A9 (CRM API failure), manual log entry required by end of shift. |
| F7 | Agent deployed without GPS integration confirmed (Wave 2 feature incorrectly enabled) | Agent attempts A6 GPS lookup; API does not exist or is not authorised; errors cascade; ETA responses delayed | A6 API call fails; ET-08 fires | GPS integration (A6/A7) is feature-flagged. Default state is OFF. Activation requires: (a) driver app API confirmed by IT (discovery Q1 answered), (b) integration tested against sandbox, (c) team lead approval. Do not enable in production until all three conditions are met. |

---

## 8. Buildability Split

### Can be built now (Wave 1 — pre-discovery-resolution)

The following activities are buildable without any outstanding discovery answers, assuming Salesforce CRM REST API access is confirmed (this is stated in the scenario brief [SCENARIO] and is the primary prerequisite):

- **A1 (Inquiry intake and parsing):** Channel-agnostic intake; order number extraction from message text; customer ID lookup. Standard NLP pattern extraction. Buildable as standalone intake service.
- **A2 (CRM match):** Salesforce REST API query by order number and customer ID. API is confirmed available [SCENARIO]. Schema confirmation is required before build but is a low-risk step (Salesforce has well-documented APIs).
- **A3 (Delivery status and window retrieval):** CRM data pull; delivery status, scheduled window. Same API dependency as A2.
- **A4 (Status classification):** Deterministic decision tree: is delivery_status in the STANDARD set? If not, classify EXCEPTION. Buildable as rule-based classifier; no ML required in Wave 1.
- **A5 (Standard response draft):** Template library + field population. Response templates are pre-authored by Customer Ops team; agent selects and populates. Buildable now; requires template library sign-off from Customer Ops lead.
- **A8 (Exception routing):** Deterministic routing based on A4 classification. Requires dispatcher on-duty notification mechanism (CRM task creation or Slack/Teams message — confirm preferred channel).
- **A9 (Case logging to CRM):** CRM write via REST API. Write capability confirmed as available in Salesforce standard edition [ASSUMED]. Confirm write scope in CRM API access review.

### Blocked pending clarification (discovery-dependent)

| Activity | Blocker | Required discovery answer | Default assumption if not answered |
|----------|---------|--------------------------|-------------------------------------|
| A6 — GPS last-ping retrieval | Driver app API not confirmed to expose GPS data via internal REST endpoint [INFERRED] | Q1 (discovery questions): Does driver app expose real-time GPS via internal REST API? | Default: GPS integration blocked; A6 not built; Wave 1 delivers 4-hour window only |
| A7 — Narrowed ETA estimate | Depends on A6 confirmation | Same as A6 | Default: no narrowed estimate in Wave 1 |
| A4 keyword scan (ET-04) | Requires approved keyword list for damage/complaint detection | Customer Ops team lead to approve keyword pattern list | Provisional list: ["damage", "damaged", "broken", "claim", "compensation", "complaint", "dispute", "refuse", "refused"] |

### Blocked pending integration (systems-dependent)

| Activity | Blocker | Required integration action |
|----------|---------|----------------------------|
| A6/A7 — Driver app GPS | Driver app internal API endpoint, auth mechanism, and GPS field schema unconfirmed | IT team to confirm endpoint; test against sandbox; confirm response format and field names |
| A5 template delivery — phone channel | Phone-assist agent workflow for populating and approving response is manual | Define handoff protocol: how does agent deliver draft to phone-handling agent? (CRM screen pop? Internal message?) |

### Required discovery follow-ups (before Wave 2 commit)

1. **Q1 (driver app API):** Confirm existence of internal REST API, GPS field availability, auth mechanism, and latency profile. This is the single most important blocker for TC-02 (GPS-narrowed ETA) and determines whether the Wave 2 GPS feature is a 2-week integration or a 6-month development project.
2. **CRM write API scope:** Confirm that the Salesforce CRM REST API allows case creation and field writes from an external agent. (Salesforce APIs generally permit this but licence tier and admin config can restrict it.)
3. **Response template library:** Customer Ops lead to review and approve the template set used in A5 before production deployment. Templates should cover: standard in-transit, standard scheduled (not yet dispatched), exception routing acknowledgement.
4. **Notification channel for A8 exception routing:** Confirm preferred channel for notifying dispatcher on-duty of escalated exception cases (CRM task? Slack? Internal message system?).
5. **K3 baseline measurement:** Before deploying agent, measure the current standard-vs-exception ratio in ETA inquiries over a 30-day period. This is the baseline for K3 (containment rate) and shapes Wave 1 capacity planning.
