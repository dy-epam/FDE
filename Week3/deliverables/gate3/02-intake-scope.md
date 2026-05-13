# 02 — Engagement Intake & Scope
## MedFlex Engagement — Gate 3

> Status: Gate 3 submission — 2026-05-13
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
| Senior coordinator / Operations lead | Kim | Not yet available — deferred | Undocumented matching heuristics, actual coordinator workflow, real data quality picture | **Critical blocker** — matching agent calibration requires Kim's input; without Kim, matching logic rests on unvalidated assumptions. **Fallback if unavailable past Day 4:** Marcus facilitates access or FDE calibrates against 50 historical requests from ServiceNow export as proxy; Kim session deferred to Week 2 with explicit scope risk notation. |
| IT lead | Aaron | Not yet available — deferred | ServiceNow API access, nurse database schema, integration options | **Critical blocker** — integration scaffolding and parser test harness cannot be validated without schema confirmation. **Fallback if unavailable past Day 4:** Marcus escalates access as a project dependency; FDE begins parser development against schema assumptions documented as open assumptions, with a mandatory validation gate before merge. |
| Compliance lead | Linda | Not yet available — deferred | Credential re-verification schedule, regulatory requirements by state | In-scope only to the extent that credential validity data format is defined on the nurse profile card. **Fallback if unavailable past Day 4:** FDE treats credential validity as a boolean field on nurse profile card (valid/expired) with an expiry date — no further compliance logic is built until Linda confirms or corrects this model. |
| 8 coordinators | Named individually by Kim | Not yet available | Tacit matching patterns, daily workflow, change readiness | **Adoption risk** — prior AI failure was partly adoption; coordinators must be engaged early. Access brokered through Kim once Kim is onboarded. |
| Hospital procurement contacts | External, not available | External | Shift requirements, preference data, feedback on past assignments | Indirectly available through historical rejection logs and quality score data |
| Travel nurses (roster) | External, thousands | External | Availability self-managed; shift preference profiles | Available as database records; not engaged directly in this engagement |

**Key gap:** Three of the four operational SMEs (Kim, Aaron, Linda) were unavailable in discovery. All three are required within the first four days. Marcus must facilitate access or the 8-week timeline degrades; specific fallbacks per stakeholder are documented above.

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
| R1 | ServiceNow API access or schema is more constrained than assumed — free-text requests cannot be programmatically retrieved or are not machine-readable | High | High — blocks entire intake pipeline | Schedule Aaron session by Day 2. If Aaron is unavailable by Day 4, escalate to Marcus for access facilitation as a named project dependency. Fallback: use email polling as alternate intake channel and document 50 historical ServiceNow requests (exported by Marcus or delegate) as the parser calibration corpus. Parser development proceeds against documented schema assumptions with a mandatory validation gate before any build merge. |
| R2 | Nurse availability data is stale — nurses do not actively update their availability | Medium | High — matching agent will propose nurses who are not actually available; no-show rate may increase initially | Schedule Kim session by Day 2. If Kim is unavailable by Day 4, escalate to Marcus for access facilitation. Fallback: use 50 historical shift requests from ServiceNow export as calibration proxy; flag data freshness as an open assumption in sprint tracking. Active availability re-ping deferred to Phase 2. |
| R3 | Coordinator adoption resistance — staff repeat the recommendation-engine rejection | High | High — without coordinator cooperation, the exception handling layer breaks | Coordinators are briefed as supervisors, not targets of replacement, beginning in Week 1 kickoff communication. Demo in Weeks 3–4 uses review mode where coordinators evaluate all proposals before submission; feedback is logged and incorporated. Marcus sponsors the communication; FDE prepares the coordinator briefing materials. If coordinator access is withheld past Day 7, escalate to Marcus — adoption risk becomes a delivery risk. |
| R4 | Matching accuracy too low for autonomous submission at Week 5–6 confidence threshold | Medium | Medium — delays autonomous submission, but coordinator-review mode still improves speed significantly | Start in full review mode; calibrate confidence threshold using real decisions from Weeks 3–4; do not commit to autonomous submission until accuracy is validated against a minimum of 200 reviewed decisions. Present to Marcus as a confidence dial, not a binary — faster board timeline requires a shorter calibration window and an explicitly accepted higher initial error rate. |
| R5 | Credential validity data on nurse profile card is not automatically updated — a lapsed credential is not reflected in the database | Medium | High — hard filter credential gate fails silently; non-compliant nurse proposed to hospital | Schedule Linda session by Day 2. If Linda is unavailable by Day 4, escalate to Marcus. Fallback: treat credential validity as a boolean field with an expiry date; build the hard filter on that model; document as an open assumption requiring Linda validation. Do not move credential filter to autonomous mode until Linda confirms the update mechanism. |
| R6 | Concurrent multi-hospital submission concurrency logic fails — same nurse confirmed by two hospitals | Medium | High — double-booking creates guaranteed no-show; reputational damage | Concurrency state management (AR-8) must be designed and tested before autonomous submission goes live. Coordinator review mode is the safety net during Weeks 3–5; autonomous submission does not activate until concurrency logic has passed integration testing. |
| R7 | Marcus pushes for a compressed timeline (6 weeks) under board pressure | Medium | Medium — compresses testing phases; R4 becomes more acute | Present the confidence-threshold model as a dial: faster autonomous submission requires a shorter calibration window and an explicitly accepted higher initial error rate. Document this trade-off in writing for Marcus sign-off before any timeline compression is agreed. |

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

These items are explicitly excluded from the 8-week engagement. Each rationale answers "why not now, specifically for MedFlex in 8 weeks?"

| Item | Rationale |
|---|---|
| **Hospital-facing submission portal or chatbot** | The prior MedFlex chatbot failure demonstrated that hospitals will not adopt agency-specific interfaces — the failure was an adoption failure, not a technology failure. Hospitals submit by email/portal/phone today and will continue to do so. Our engagement is an internal processing layer. Building a new hospital channel would repeat the channel-adoption risk that already failed once, with no available timeline to run a second adoption effort in 8 weeks. |
| **Nurse-facing mobile app or portal** | MedFlex nurses currently work through SMS/email; changing that requires UX design, app distribution, nurse onboarding, and a support model. None of that can be safely designed, built, and adopted within 8 weeks alongside the core matching build. Active confirmation (reply-required) may reduce no-shows but is a Phase 2 feature — no-show risk scoring is the Phase 1 mitigation and does not require a new nurse channel. |
| **Active nurse confirmation workflow** | Currently nurses receive a notification and silence = accepted. Active confirmation would reduce passive no-shows but requires protocol change, nurse communication redesign, and timeout/escalation logic. At MedFlex's current ~14M revenue scale, the no-show rate reduction from active confirmation does not justify the protocol redesign risk within the 8-week window. Deferred to Phase 2. |
| **Credential onboarding pipeline (background check, initial credentialing)** | Linda's team manages nurse onboarding independently of this engagement. The credential status they produce lands on the nurse profile card — the agent reads that status as input. Automating the onboarding pipeline would require displacing Linda's team's existing process and regulatory compliance posture; that is a separate engagement with separate change management. Not in 8 weeks. |
| **Compliance re-verification scheduling** | The re-verification cadence is a regulated legal obligation owned by Linda's team in each of MedFlex's 5 states. The agent reads current credential validity; it does not determine when re-verification is legally required. Introducing re-verification scheduling would require legal review per state — work that cannot be completed in 8 weeks and is outside FDE's mandate. |
| **Nurse continuing-education renewal automation** | Not in scope per engagement brief. MedFlex is in early-phase AI adoption; automating a compliance-adjacent education workflow before the core matching system is stable inverts priority. Phase 3 or beyond. |
| **Pricing / margin optimisation** | The agent matches on qualifications and fit — not price. Introducing pricing signals requires integrating financial data, margin models, and potentially renegotiating the decision logic with MedFlex finance. That is a separate engagement. Doing it inside this one would dilute matching focus and create a dependency on financial data that is not in scope. |
| **Quality score model training from scratch** | The existing nurse-hospital quality score is used as an input signal. Improving or retraining the quality model requires collecting Phase 1 outcome data (which hospital accepted, which proposal won). That data does not exist until Phase 1 runs. Model improvement is a Phase 2 task. Building a new quality model now would be building on no data. |
| **Multi-agency nurse deduplication** | MedFlex cannot observe whether a competing agency has also submitted a given nurse. This is an external market constraint, not a data or engineering problem. No-show risk scoring partially accounts for it via no-show history. Full cross-agency deduplication is not technically feasible within MedFlex's data perimeter. |
| **Hospital contract / preferred-agency management** | Being on a hospital's preferred supplier list is a sales team function driven by commercial relationships. The matching agent optimises proposals within existing commercial relationships; it does not manage those relationships. Scope creep into contract management would require integration with CRM and commercial data that is entirely outside the 8-week mandate. |

---

## 7. Engagement Delivery Model

**Marcus's role:** Decision-maker on scope trade-offs, threshold calibration approval (human-in-the-loop confidence thresholds), stakeholder access facilitation (Kim, Aaron, Linda), and change management sponsorship with coordinators.

**FDE team role:** Architecture, specification, build-loop management, integration with Aaron's team.

**Week 1 delivers integration scaffolding and parser test harness while completing discovery dependencies. Build starts Day 1 — Kim/Aaron/Linda access is a parallel dependency, not a sequential gate.** Specifically:

- Day 1–2: Integration scaffolding initialised; parser development begins against documented schema assumptions; discovery sessions with Kim, Aaron, Linda scheduled.
- Day 3–4: If any of Kim, Aaron, or Linda remain unscheduled, FDE escalates to Marcus. Fallbacks per Section 2 activate. Build continues on validated scope; open assumptions logged as gated items.
- Day 5–7: Validated assumptions incorporated; gated items resolved or explicitly deferred with Marcus sign-off.

**Critical dependencies — tracked as project risks, not sequential gates:**

1. Kim availability (1 session minimum) — coordinator workflow walkthrough and data quality assessment. Fallback: 50 historical ServiceNow requests as calibration proxy (see R2).
2. Aaron availability — ServiceNow API schema and nurse database schema. Fallback: schema assumptions documented; parser development proceeds with validation gate (see R1).
3. Historical shift request sample — 50+ real requests from ServiceNow for intake parser testing; exportable by Marcus or delegate independently of Aaron.
4. Historical rejection logs — needed to establish M3/M4 baselines; exportable independently.

---

## 8. Phase 0 Capacity Accounting

The coordinator review layer in Phase 0 (Weeks 3–5) requires a controlled pilot volume ramp, not a full-day-one cutover of all 960 daily decisions through the review queue.

**Pilot throughput cap:** Initial pilot routes a maximum of 50–100 shift requests per day through the agent pipeline, selected from the lower-complexity end of the queue (clear credential class, single-specialty, hospitals with rich preference history). The remaining volume is handled through the existing manual workflow in parallel.

**Review-time classes (calibrated from coordinator input — to be validated with Kim):**

| Class | Description | Estimated coordinator review time |
|---|---|---|
| Green | High-confidence match; all hard filters passed; hospital preference signal strong | 30–90 seconds |
| Yellow | Moderate confidence; one ambiguous criterion (e.g., proximity borderline, nurse preference signal weak) | 3–7 minutes |
| Red | Low confidence or flagged risk (no-show score elevated, credential expiry within 14 days of shift, concurrent reservation conflict) | 10–20 minutes |

**Pilot volume rationale:** Eight coordinators with a mixed Green/Yellow/Red queue can absorb approximately 50–100 daily pilot requests without displacing manual workflow capacity, assuming a predominantly Green distribution in the initial pilot cohort. The pilot cohort is selected to maximise Green volume initially.

**Expansion criteria:** Pilot volume ramps to 250+/day when:
1. Confidence threshold calibration is stable across at least 200 reviewed decisions.
2. Green classification rate is confirmed above 60% of pilot volume.
3. Coordinator team has confirmed review workflow integration (sign-off from Kim).
4. No critical matching errors (wrong credential class, expired credential passed through) observed in prior 100 decisions.

Full autonomous submission (no mandatory coordinator review for Green class) activates only after expansion criteria are met and Marcus formally approves the threshold setting.
