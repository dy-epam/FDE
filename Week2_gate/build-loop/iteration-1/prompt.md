# Iteration 1 — Apex ETA Lookup Agent (Agent Purpose Document build)

> **Context for Claude Code.** This is a **self-contained** Agent Purpose Document for the Apex ETA Lookup Agent (Gate 2: Apex Distribution Customer Operations). Do NOT ask to load other files; if this document is insufficient to build a part, surface the gap as a question — that is the point of this exercise.
>
> **Instructions:**
> 1. Tell me what you can build confidently from this document alone, without asking any questions.
> 2. Tell me what questions you need answered before building the rest — each question is a gap in this document.
> 3. Build the parts you are confident about. Write code to `Week2_gate/src/`.
> 4. At the end of your output, list every place the document was ambiguous and you had to make a call.

---

# Agent Purpose Document
# Gate 2: Apex Distribution — Customer Operations

> Target stream: S1 — ETA Inquiries
> Agent name: Apex ETA Lookup Agent

---

## 1. Agent Purpose

### Purpose statement

The Apex ETA Lookup Agent assembles a complete, pre-formatted response pack for every inbound ETA inquiry, enabling Customer Ops agents to respond to standard "where is my delivery?" queries in under 60 seconds without manually navigating the CRM or calling the dispatch desk. The agent retrieves order status, route assignment, delivery window, and — in Wave 2 — real-time GPS location from the driver app, and delivers a ready-to-send response draft to the Customer Ops agent for review and approval. The agent does not send any communication to customers autonomously. All customer-facing responses require explicit human review and approval before dispatch.

### Target work stream

S1 — ETA Inquiries (~400 cases/day; ~4 min/case current-state; target: reduce human handling time to <60 sec for standard cases by pre-assembling all lookup data before the agent picks up the conversation).

### In-scope outcomes

1. Customer Ops agent receives a pre-populated response pack within 10 seconds of ETA inquiry arriving, containing: order status, route code, driver assignment, and the system-generated delivery window.
2. For Wave 2 (GPS integration confirmed): pack also includes driver last-known GPS location and estimated position in route sequence, enabling a narrowed 1–2 hour window instead of the 4-hour system default.
3. Escalation cases (delivery failed, route diverted, damaged consignment) are automatically detected and routed to the correct handler before the customer agent responds.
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
- Handling delivery exception resolution — these are separate streams with separate archetypes
- Handling billing-related queries — any inquiry referencing a charge, credit, or invoice routes to S4 handler
- Providing GPS location data in Wave 1 — blocked until driver app API confirmed
- Handling complaints, escalations, or high-value consignment cases (>£500)
- Accessing Aurum Billing batch exports for any purpose in the ETA stream

---

## 3. Activity Catalog

| Activity ID | Activity | Trigger | Inputs | Output | Human touchpoint |
|-------------|----------|---------|--------|--------|------------------|
| A1 | Receive and parse ETA inquiry | New inbound message on any channel (SMS, email, web chat, phone-assist) | Raw customer message; channel identifier; customer ID or phone/email for lookup | Structured inquiry record: {channel, customer_id_candidate, order_number_candidate, inquiry_text, received_timestamp} | Human agent is notified of incoming inquiry; agent does not respond yet |
| A2 | Match customer and order in CRM | A1 completes | Inquiry record (A1); CRM REST API | Match result: {customer_id, order_id, match_confidence, crm_status, route_code, driver_id, depot} | Human agent reviews match if match_confidence < 0.8; high-confidence matches proceed automatically |
| A3 | Retrieve delivery status and window from CRM | A2 completes with match | CRM REST API; order ID from A2 | Status record: {delivery_status, scheduled_window_start, scheduled_window_end, last_crm_update_timestamp, exception_flags} | None at this step — automated retrieval |
| A4 | Classify delivery status | A3 completes | Status record from A3 | Classification: STANDARD (in-progress, window available) / EXCEPTION (failed, diverted, not dispatched, unknown) / PENDING_GPS (Wave 2 flag) | If EXCEPTION: immediately trigger ET-02 escalation; do not proceed to response draft |
| A5 | Assemble standard response draft [Wave 1] | A4 = STANDARD | Status record (A3); customer inquiry text (A1); approved response template library | Response draft: {draft_text, order_id, delivery_window_start, delivery_window_end, route_code, data_freshness_timestamp, BLANK: "Agent review:", BLANK: "Approved to send: YES/NO"} | **Human agent must open draft, fill "Agent review:" field, and set "Approved to send: YES" before any send action. This field is non-nullable. No send path exists without it.** |
| A6 | Retrieve GPS last-ping from driver app [Wave 2, GATED] | A4 = STANDARD AND driver app GPS API confirmed | Driver app internal REST API; driver_id from A2 | GPS record: {driver_id, last_gps_latitude, last_gps_longitude, last_gps_timestamp, route_progress_pct_if_available} | Human agent notified if GPS data >15 min stale (ET-03); agent flags staleness in draft |
| A7 | Generate narrowed ETA estimate [Wave 2, GATED] | A6 completes | GPS record (A6); route data from CRM (A3); delivery sequence position | Narrowed estimate: {estimated_delivery_window_start_narrow, estimated_delivery_window_end_narrow, basis: "GPS last-ping at [location] at [time]; estimated position in route"} Note: estimate with explicit basis statement, not a commitment | Human agent reviews narrowed estimate; agent marks estimate as "estimated, not confirmed" |
| A8 | Route exception case to correct handler | A4 = EXCEPTION | Classification result (A4); order record (A2/A3); exception type | Escalation package: {exception_type, order_id, customer_id, last_known_status, route_code, consignment_value_if_available, assigned_to: [handler_id], escalation_reason} | Escalation routes to dispatcher on duty; human agent communicates with customer during resolution — agent does not draft a customer message for exception cases |
| A9 | Log case to CRM | Inquiry resolved (human agent sends response or confirms escalation) | All activity records; human agent approval record; outcome | CRM case record: {case_id, inquiry_channel, order_id, customer_id, resolution_type, response_sent_by_human_timestamp, agent_pack_id, human_approver_id, outcome_notes} | Human agent confirms case closure; agent logs on confirmation — does not log "resolved" without human confirmation signal |

---

## 4. KPI Framework

| KPI | Definition | Baseline | Target |
|-----|-----------|---------|--------|
| K1: Response preparation time | Time from inquiry received (A1) to draft delivered to agent (A5) | ~2–3 min [INFERRED] | ≤10 seconds for standard cases |
| K2: Human agent handling time | Time from draft received to response sent to customer | ~4 min/case [SCENARIO] | ≤60 seconds/case for standard cases |
| K3: Standard-case containment rate | % of ETA inquiries handled as STANDARD without escalation | Unknown [ASSUMED] | ≥75% standard containment |
| K4: False-STANDARD rate | % of STANDARD classifications that human agent subsequently corrects | 0% (no agent) | <5% false-STANDARD rate |
| K5: Escalation accuracy | % of EXCEPTION cases confirmed correct by human agent | Unknown | ≥90% within 90 days |
| K6: GPS data freshness [Wave 2] | % of GPS cases where last-ping is <15 minutes old | N/A | ≥85% |
| K7: Audit trail completeness | % of resolved ETA cases with complete CRM case record | 0% [ASSUMED] | 100% |

---

## 5. Autonomy Matrix

| Activity ID | Autonomy level | Why | Oversight rule |
|-------------|---------------|-----|----------------|
| A1 — Receive and parse inquiry | Acts + Human Notified | Deterministic intake; no customer-facing action | Human agent sees all incoming inquiries in queue; can override parsed order number |
| A2 — CRM match | Acts + Human Notified | Deterministic API call; high-confidence matches proceed | If match_confidence < 0.8, ET-01 fires: human manually confirms order before A3 proceeds |
| A3 — Retrieve delivery status | Acts + Human Notified | Pure data retrieval; no judgment | Human sees data freshness timestamp in draft; can query CRM directly if stale |
| A4 — Classify delivery status | Acts + Human Notified (STANDARD); Proposes + Human Approves (EXCEPTION) | STANDARD is low-risk; EXCEPTION triggers escalation that requires human confirmation of exception type | Human confirms exception type (A8) before escalation is dispatched |
| A5 — Assemble response draft | Proposes + Human Approves | Response draft text will reach customer. Highest-consequence output. | "Approved to send: YES/NO" mandatory and non-nullable. Send performed by human agent only. |
| A6 — GPS last-ping [Wave 2] | Acts + Human Notified | Deterministic API call; staleness flag if >15 min | Human sees staleness flag; can choose to fall back to 4-hour window |
| A7 — Narrowed ETA estimate [Wave 2] | Proposes + Human Approves | Prediction, not commitment; incorrect estimate damages trust | Agent labels estimate as "estimated, not confirmed" with explicit basis. Human can override or omit. |
| A8 — Route exception | Acts + Human Notified | Deterministic routing once EXCEPTION classified; internal action only | Human agent immediately notified; dispatcher receives escalation package; no customer response until resolved |
| A9 — Log case to CRM | Acts + Human Notified | Deterministic write on human confirmation signal | Human confirmation is the trigger. Agent does not log "resolved" without it. |

---

## 6. Escalation Triggers

| Trigger ID | Trigger | Escalate to | Response SLA |
|------------|---------|-------------|-------------|
| ET-01 | A2 match_confidence < 0.8 | Human agent | 60 seconds manual lookup |
| ET-02 | A4 classification = EXCEPTION | Dispatcher on duty + human agent | Immediate; no draft generated |
| ET-03 | GPS data stale >15 min [Wave 2] | Human agent | Human decides: include estimate with caveat or fall back to 4-hour window |
| ET-04 | Inquiry text contains damage/claim/complaint keywords: "damage", "damaged", "broken", "claim", "compensation", "complaint", "dispute", "refuse", "refused" | Duty dispatcher + Customer Ops team lead | Immediate; no ETA response sent |
| ET-05 | CRM API unavailable or error | IT support + Customer Ops team lead | IT 4-hour SLA; manual fallback within 15 minutes |
| ET-06 | Customer third or more contact on same order within 48 hours | Customer Ops team lead | Team lead reviews before response sent |
| ET-07 | Human agent sets "Approved to send: NO" | Customer Ops team lead (pattern tracking) | Team lead reviews overrides weekly |
| ET-08 | Driver app GPS API unavailable [Wave 2] | IT support | Fallback to standard 4-hour window draft; no delay |

---

## 7. Failure Modes

| Failure mode ID | Failure mode | Consequence | Detection | Mitigation |
|----------------|-------------|-------------|-----------|-----------|
| F1 | CRM status stale — delivery failed but CRM not updated | Agent drafts ETA for already-failed delivery | Data freshness timestamp in draft; ET-02 fires if exception flag present | Always include freshness timestamp; flag if last_crm_update > 30 min |
| F2 | Order number parsing failure | Inquiry stalls; ET-01 fires | match_confidence < 0.8 | Human manually matches within 60s SLA; do not guess at partial matches |
| F3 | Response template contains incorrect language | Customer receives factually wrong draft | Human review step (A5) | Template library versioned; agent logs version in every response pack |
| F4 | Exception classification miss — damage case classified as STANDARD | ETA draft sent for unresolved damage case | ET-04 keyword scan; K4 monitoring | ET-04 keyword scan is safety net; K4 >5% triggers classification review |
| F5 | GPS estimate wrong [Wave 2] | Customer receives incorrect narrowed ETA | ET-03 staleness flag; human reviews basis | Explicit basis statement in draft; human verifies plausibility |
| F6 | CRM case log incomplete | No audit record; cannot reconstruct communication | Daily completeness check | Team lead daily alert on incomplete records |
| F7 | GPS integration enabled without confirmation | A6 API fails; responses delayed | A6 returns error; ET-08 fires | A6/A7 feature-flagged OFF by default; activation requires IT confirmation + team lead approval |

---

## 8. Buildability Split

### Can be built now (Wave 1)

Assuming Salesforce CRM REST API access is confirmed (stated in scenario as available):

- **A1:** Inquiry intake and parsing — order number extraction from message text, channel classification
- **A2:** CRM match by order number and customer ID — Salesforce REST API query
- **A3:** Delivery status and window retrieval — same CRM API
- **A4:** Status classification — deterministic rule-based classifier; no ML required
- **A5:** Standard response draft — template selection and field population; mandatory human approval gate
- **A8:** Exception routing — deterministic routing based on A4; CRM task creation or internal notification
- **A9:** CRM case logging — write on human confirmation

### Blocked pending clarification

| Activity | Blocker |
|----------|---------|
| A6 — GPS last-ping | Driver app internal REST API not confirmed; endpoint, auth, and GPS field schema unknown |
| A7 — Narrowed ETA estimate | Depends on A6 |
| A4 ET-04 keyword scan | Approved keyword list requires Customer Ops team lead sign-off; provisional list given |

### Blocked pending integration

| Activity | Blocker |
|----------|---------|
| A6/A7 — Driver app GPS | IT team must confirm endpoint, test sandbox, provide field schema |
| A5 phone channel | Handoff protocol from agent to phone-handling agent undefined |
