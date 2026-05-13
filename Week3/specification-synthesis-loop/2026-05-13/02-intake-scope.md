# 02 — Engagement Intake & Scope
## MedFlex Engagement — Gate 3

> Status: Draft v1.0 — 2026-05-12 (Thursday EOD interim)
> Source material: Gate3-Participant-Pack.md, discovery-session-result (Marcus Reyes role-play), discovery-results.md
> Author: Denis Yakovlev

---

## 1. Business Context

**Client:** MedFlex — healthcare staffing agency, 200 employees, 5-state US region. B2B with hospital systems, B2C with travel nurses.

**Business model:** MedFlex acts as an intermediary. Hospitals submit shift requests; MedFlex matches qualified, available travel nurses and submits proposals. Hospitals select from competing agency proposals. MedFlex earns on placed shifts.

**Strategic situation:** Series B just closed. Board wants $200M revenue in 24 months (current: ~$14M). Two prior AI projects failed (chatbot, recommendation engine). Marcus is results-oriented, sceptical of AI-for-AI's-sake, and time-pressured. He will support a solution if it moves the speed and accuracy metrics he cares about.

**Engagement mandate:** Design the agentic transformation of MedFlex's shift matching, compliance validation, and coordination workflow. Deliver an architecture and initial capability build in 8 weeks, with visible ROI onset within that window.

---

## 2. Stakeholder Map

| Role | Name | Availability | What they hold | Design dependency |
|---|---|---|---|---|
| CEO / Primary contact | Marcus Reyes | Available — engaged | Revenue targets, board pressure, strategic priorities, AI risk tolerance | All scope decisions go through Marcus |
| Senior coordinator / Operations lead | Kim | Not yet available — deferred | Undocumented matching heuristics, actual coordinator workflow, real data quality picture | **Critical blocker** — matching agent calibration requires Kim's input in Week 1 |
| IT lead | Aaron | Not yet available — deferred | ServiceNow API access, nurse database schema, integration options | **Critical blocker** — no build starts without confirming API access |
| Compliance lead | Linda | Not yet available — deferred | Credential re-verification schedule, regulatory requirements by state | In-scope only to the extent that credential validity data format is defined |
| 8 coordinators | Named individually by Kim | Not yet available | Tacit matching patterns, daily workflow, change readiness | **Adoption risk** — prior AI failure was partly adoption; coordinators must be engaged early |
| Hospital procurement contacts | External, not available | External | Shift requirements, preference data, feedback on past assignments | Indirectly available through historical rejection logs and quality score data |
| Travel nurses (roster) | External, thousands | External | Availability self-managed; shift preference profiles | Available as database records; not engaged directly in this engagement |

**Key gap:** Three of the four operational SMEs (Kim, Aaron, Linda) were unavailable in discovery. All three are required before build Week 1 ends. Marcus must facilitate access or the 8-week timeline is at risk.

---

## 3. Current State Summary

### 3.1 Systems landscape [DISCOVERY + SCENARIO]

| System | Role | Data format | Integration posture |
|---|---|---|---|
| ServiceNow | Queue management for all inbound shift requests (email / portal / phone all land here) | **Raw free text** — no structured parsing | Primary intake point; API access needed from Aaron; structure is a blocker |
| Nurse database | Profiles, credentials, availability, hospital preferences, quality scores | Structured database (confirmed) | Primary data source for matching; schema unconfirmed without Aaron |
| Hospital request channels | Email (primary), portal, phone | Free text / unstructured | Not changed by this engagement — hospital-facing channels stay as-is |
| Nurse notification | SMS / email, nurse preference-based | Automated, existing mechanism | Confirmed working; agent inherits this channel |
| Compliance database | External regulatory databases; internal credential records | Unknown — likely portal access (Aaron question) | Relevant only as data source for credential validity on nurse profile card |

### 3.2 Coordinator workflow (high level, unvalidated — needs Kim)

1. Pick up shift request from ServiceNow queue (raw free text)
2. Manually parse: shift date/time, required credentials, specialty, hospital-specific preferences
3. Search nurse database: filter by credential match, availability on shift date, proximity
4. Check credential validity on nurse profile card (credential expires before shift date → discard)
5. Rank candidates by hospital preference + nurse preference + quality score
6. Submit proposal to hospital (manually)
7. Send assignment notification to matched nurse (SMS or email)
8. Handle no-show if hospital calls (reactive)

**Steps 1–6 are the primary automation targets.** Step 7 is already partially automated. Step 8 is a gap the no-show risk scoring can partially address.

---

## 4. Constraints

| Constraint | Source | Design impact |
|---|---|---|
| 8-week engagement horizon | Marcus, confirmed | Architecture must deliver visible ROI onset by Week 8; full capability in phases beyond that |
| Hospital-facing submission channels unchanged | Engagement brief + prior chatbot failure | ServiceNow/email/portal remain the intake surface; agent processes what lands, not how it arrives |
| Nurse-facing channels unchanged | Engagement brief | SMS/email notification via existing mechanism; no new nurse app or portal in this engagement |
| Pricing / margin optimisation out of scope | Engagement brief | Agent matches; existing pricing process applies |
| Compliance credential onboarding pipeline out of scope | Marcus (confirmed separate team) | The onboarding pipeline (background checks, initial credentialing) is Linda's team. The agent reads credential status from the profile card — it does not manage the onboarding process. |
| No layoffs — growth absorption model | Marcus, confirmed | Coordinators shift from decision-makers to exception handlers and supervisors; headcount may grow modestly as volume grows, not shrink |
| Two prior AI failures must not be repeated | Marcus, confirmed | Change management and adoption are first-class delivery requirements, not afterthoughts |
| Data quality not validated | Discovery gap | Nurse profiles, availability, and credential data assumed accurate — this assumption must be tested in Week 1 with Kim and Aaron before build commitment |

---

## 5. Risks

| Risk ID | Risk | Likelihood | Impact | Mitigation |
|---|---|---|---|---|
| R1 | ServiceNow API access or schema is more constrained than assumed — free-text requests cannot be programmatically retrieved or are not machine-readable | High | High — blocks entire intake pipeline | Aaron access in Week 1 is mandatory; fallback: email polling as alternate intake if ServiceNow API is unavailable |
| R2 | Nurse availability data is stale — nurses do not actively update their availability | Medium | High — matching agent will propose nurses who are not actually available; no-show rate may increase initially | Validate data freshness with Kim in Week 1; consider active availability re-ping as Phase 2 feature |
| R3 | Coordinator adoption resistance — staff repeat the recommendation-engine rejection | High | High — without coordinator cooperation, the exception handling layer breaks | Coordinators briefed as supervisors, not targets of replacement; demo in Week 3-4 review mode where they review all proposals before submission; gather explicit feedback |
| R4 | Matching accuracy too low for autonomous submission at Week 5-6 confidence threshold | Medium | Medium — delays autonomous submission, but coordinator-review mode still improves speed significantly | Start in full review mode; calibrate confidence threshold using real decisions from Weeks 3-4; do not commit to autonomous submission until accuracy validated |
| R5 | Credential validity data on nurse profile card is not automatically updated — a lapsed credential is not reflected in the database | Medium | High — hard filter credential gate fails silently; non-compliant nurse proposed to hospital | Validate with Linda: how frequently is the profile card updated? Is there a mechanism for automated invalidation when re-verification deadline passes? |
| R6 | Concurrent multi-hospital submission concurrency logic fails — same nurse confirmed by two hospitals | Medium | High — double-booking creates guaranteed no-show; reputational damage | Concurrency state management (AR-8) must be designed and tested before autonomous submission goes live |
| R7 | Marcus pushes for even faster timeline (6 weeks) under board pressure | Medium | Medium — compresses testing phases; R4 becomes more acute | Present confidence-threshold model as a dial, not a binary; explain that faster autonomous submission requires shorter calibration window and higher initial error rate |

---

## 6. MVP Scope (8-Week Engagement)

### 6.1 In scope

| Capability | Description | Phase |
|---|---|---|
| Shift request intake parsing | Extract structured shift requirements (date/time, credential class, specialty, hospital ID) from free-text ServiceNow queue entries | Week 1–3 |
| Multi-criteria nurse-shift matching | Match nurses against parsed shift requirements using: credential class × credential validity at shift date × availability × proximity × hospital preference × nurse preference × quality score | Week 2–4 |
| Credential validity hard filter | Reject any nurse candidate whose required credential expires before or on the shift date — enforced at machine speed, not manual check | Week 2–4 |
| Confidence-scored candidate ranking | Each proposal includes a confidence score and brief reasoning trace. Proposals above threshold (to be calibrated with coordinators) auto-submit. Below threshold: escalate to coordinator review queue. | Week 4–6 |
| Hospital proposal submission | Automated submission of top-ranked nurse to hospital via existing submission channel | Week 5–6 |
| Concurrent submission state management | Track nurse reservation state across all open submissions. Withdraw nurse from other hospitals when any hospital confirms. | Week 5–6 |
| Nurse assignment notification | Trigger existing SMS/email notification mechanism upon confirmed hospital acceptance | Week 3 (wiring existing system) |
| No-show risk scoring | Score each proposed nurse for no-show risk based on historical no-show record. Flag high-risk proposals to coordinator before submission. | Week 6–8 |
| Coordinator oversight dashboard | Real-time view of: queue state, proposals pending review, confidence scores, escalation flags, confirmed shifts, no-show risk alerts | Week 4–5 |

### 6.2 Out of scope — with rationale

These items are explicitly excluded from the 8-week engagement. Rationale is engagement-specific, not lifted verbatim from the brief.

| Item | Rationale |
|---|---|
| **Hospital-facing submission portal or chatbot** | Prior chatbot failure demonstrated hospitals will not use agency-specific interfaces. Hospitals submit by email/portal/phone today — those channels stay unchanged. Our engagement is an internal processing layer. Adding a new hospital channel is out of scope and contra-indicated by evidence. |
| **Nurse-facing mobile app or portal** | Nurses today use SMS/email. Changing nurse-facing channels requires UX design, adoption, and testing that are beyond the 8-week window. Active confirmation (reply-required) may reduce no-shows but is a Phase 2 feature — see below. |
| **Active nurse confirmation workflow** | Currently nurses receive a notification and silence = accepted. Active confirmation (nurse must reply to confirm) would reduce passive no-shows but requires protocol change, nurse communication redesign, and timeout/escalation logic. Deferred to Phase 2; no-show risk scoring is the Phase 1 mitigation. |
| **Credential onboarding pipeline (background check, initial credentialing)** | Linda's team manages nurse onboarding independently. The credential status they produce lands on the nurse profile card — our agent reads that status as input. We do not manage or automate the onboarding workflow itself. |
| **Compliance re-verification scheduling** | The legal cadence for re-verification is regulated and owned by Linda's team. The agent reads current credential validity; it does not trigger or manage re-verification cycles. |
| **Nurse continuing-education renewal automation** | Out of scope per engagement brief. Phase 3 or beyond. |
| **Pricing / margin optimisation** | The agent matches on qualifications and fit — not price. MedFlex's existing pricing process applies. Introducing pricing optimisation would require integrating financial data and negotiation logic that is a separate engagement. |
| **Quality score model training from scratch** | The existing nurse-hospital quality score is used as an input signal to the matching agent. Improving or retraining the quality model is a Phase 2 task dependent on Phase 1 data collection. |
| **Multi-agency nurse deduplication** | MedFlex cannot control whether a competing agency submits the same nurse. This is an external market fact. Our no-show risk scoring partially accounts for it (nurses with high no-show history are flagged). Full deduplication across agencies is not technically feasible. |
| **Hospital contract / preferred-agency management** | The commercial relationship (being on a hospital's preferred supplier list) is a sales team function. Our system optimises proposals within existing commercial relationships; it does not manage those relationships. |

---

## 7. Engagement Delivery Model

**Marcus's role:** Decision-maker on scope trade-offs, threshold calibration approval (human-in-the-loop confidence thresholds), and change management sponsorship with coordinators.

**FDE team role:** Architecture, specification, build-loop management, integration with Aaron's team.

**Critical dependencies before Week 2 build starts:**
1. Kim availability (1 session minimum) — coordinator workflow walkthrough and data quality assessment
2. Aaron availability — ServiceNow API schema and nurse database schema
3. Historical shift request sample — 50+ real requests from ServiceNow for intake parser testing
4. Historical rejection logs — needed to establish M3/M4 baselines

**Week 1 is discovery-completion week, not build week.** Without Kim and Aaron, build commitment is premature.

