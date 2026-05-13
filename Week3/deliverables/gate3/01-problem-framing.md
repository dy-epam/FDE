# 01 — Problem Framing & Success Metrics
# MedFlex Engagement — Gate 3

> Status: Gate 3 submission — 2026-05-13
> Source material: Gate3-Participant-Pack.md, discovery-session-result (Marcus Reyes role-play), discovery-results.md
> Author: Denis Yakovlev

---

## 1. The Stated Request vs. The Real Problem

**Stated request:** *"10x the business without 10x-ing the coordinators — in 8 weeks."*

**What Marcus actually said:** Revenue $14M now, target $200M in two years. That is a 14.3x growth target, not 10x. The "10x" framing is a marketing handle for what is operationally a capacity and speed crisis.

**The real problem:**

> MedFlex cannot compete on speed in a multi-agency market where hospital procurement managers select the first qualified proposal. At 4.2 hours average time-to-fill, MedFlex loses bids before many requests have been picked from the queue. The constraint is not headcount — it is that every matching decision requires a human to manually parse a free-text hospital request, mentally search a nurse database, check credential validity, verify availability, and submit — in serial, one case at a time, across a queue of 120 daily decisions per coordinator.

Speed is the primary competitive lever. Qualification accuracy is the secondary competitive lever. Both are currently bottlenecked by the manual, serial nature of coordinator work.

### 1.1 The two prior AI failures in context

| Failure | Why it failed | Design implication |
|---|---|---|
| Hospital-facing chatbot | Wrong channel — hospitals work with multiple agencies and won't use agency-specific interfaces; email is preferred | Do not change hospital submission channels. This engagement is an internal processing layer. |
| Nurse recommendation engine | Accuracy gaps + insufficient coordinator training + staff fear of job replacement | Accuracy must be measurable before deployment. Coordinators must be positioned as supervisors of the agent, not replaced. Change management is a first-class delivery risk. |

Both failures were solutioning without stakeholder fit. This engagement must solve the bottleneck Marcus named, not add a new interface layer.

**Differentiation from the recommendation engine:** The recommendation engine was advisory — coordinators still performed every step of the work, with a suggestion appended. This system changes the default from "human decides, system helps" to "system decides, human reviews exceptions." The agent is the primary decision-maker on routine high-confidence cases; coordinator judgment is reserved for cases that genuinely require it. That is an architectural inversion, not an incremental improvement to the prior tool.

**Differentiation from the hospital chatbot:** That failure introduced a new external channel hospitals did not want. This engagement adds no new interface for hospitals. The submission channel (email) is unchanged; the agent operates on the internal processing side only.

---

## 2. "10x Without 10x-ing" Decoded into Architectural Requirements

### 2.1 Capacity arithmetic

| Metric | Current state | Implication |
|---|---|---|
| Coordinators | 8 | [SCENARIO] |
| Decisions per coordinator per day | ~120 | [SCENARIO] |
| Total daily matching capacity | ~960 decisions/day | Derived |
| Revenue target multiplier | 14.3x ($14M → $200M) | [SCENARIO] |
| Coordinator-equivalent capacity required | ~13,700 decisions/day at same match ratio | Derived |
| Growth in headcount Marcus is willing to accept | Modest — prefers to avoid proportional growth; may add staff but not 14x | [DISCOVERY] |

**Architectural requirement AR-1:** The agent system must support at minimum a 10x increase in matching throughput capacity without proportional headcount growth. This means the agent must handle the deterministic and high-confidence portions of the matching decision autonomously, reserving human coordinator time for exception handling and escalation.

### 2.2 Speed arithmetic

| Metric | Current state | Target | Architectural requirement |
|---|---|---|---|
| Average time-to-fill | 4.2 hours | < 1 hour [SCENARIO] | AR-2: Time from request receipt to first qualified proposal sent to hospital must be < 10 minutes for high-confidence matches. Human review must not be the default path. |
| Queue wait time | Variable — requests sit until a coordinator picks them up | Near-zero | AR-3: Agent must process all incoming requests concurrently, not serially. No queue-based waiting for a human to initiate. |
| Coordinator pickup time | Depends on queue depth and coordinator availability | < 1 min for escalated cases | AR-4: Coordinator touchpoint must be exception-only — agent surfaces only cases below confidence threshold or with explicit flags. |

**AR-2 is the most important architectural constraint.** The hospital's decision window is minutes to hours after submitting a request. A system that still takes 4+ hours because a human must confirm each proposal before it goes out will not close the competitive gap.

### 2.3 Matching quality arithmetic

| Metric | Current state | Target | Architectural requirement |
|---|---|---|---|
| Mismatch rate (credential-based portion of 7%) | Unknown exact split | < 2% | AR-5: Credential validation must be a hard filter enforced at machine speed, not a manual check. |
| Mismatch rate (preference/quality-based portion of 7%) | Unknown exact split | < 4% | AR-6: Quality scoring (nurse-hospital historical fit) must be a ranking signal in the matching algorithm, not ignored. |
| No-show rate | 12% | < 6% | AR-7: No-show risk scoring must be a flag in the proposal — both for coordinator review and for multi-hospital submission sequencing. |

### 2.4 Concurrency requirement

Marcus confirmed that MedFlex submits the same nurse to multiple hospitals simultaneously and withdraws from other submissions when one hospital confirms. [DISCOVERY]

**AR-8:** The agent must maintain reservation state per nurse across open submissions. When a hospital confirms, the agent must withdraw that nurse from all other in-flight proposals within seconds. Without this, a confirmed nurse can be double-booked, which generates a no-show MedFlex cannot prevent.

---

## 3. Success Metrics

### 3.1 MedFlex operational metrics

| Metric | Baseline | Target | Measurement method | Owner |
|---|---|---|---|---|
| M1 — Time-to-first-proposal | 4.2 hours average | < 10 minutes for high-confidence matches (> 85% confidence) | Timestamp: request-received → proposal-sent-to-hospital. Logged per request by the intake parser; exportable from ServiceNow integration layer. | Operations (Kim) + IT (Aaron) |
| M2 — Time-to-fill (hospital confirmation) | 4.2 hours | < 1 hour | Timestamp: request-received → hospital-confirmation-received. Pulled from ServiceNow confirmation event log. | Operations (Kim) |
| M3 — Credential mismatch rate | 7% (mixed) | < 2% | Hospital rejection logs, filtered by rejection reason "credential mismatch." Requires classification field in rejection tracking; to be confirmed with Linda. | Operations (Kim) + Compliance (Linda) |
| M4 — Preference/quality mismatch rate | 7% (mixed) | < 4% | Hospital rejection logs, filtered by "preference / fit" rejection reason. Same classification field as M3. | Operations (Kim) |
| M5 — No-show rate | 12% | < 6% | Incidents where hospital calls to report no-show / total confirmed assignments. Tracked in operations log. | Operations (Kim) |
| M6 — Coordinator supported throughput | ~120 decisions/day/coordinator | >= 800 decisions processed/coordinator/day (coordinator handles exceptions only) | Total requests processed / 8 coordinators. Target: >= 800 per day within 8 weeks. Measured from system request log. | Operations (Kim) + FDE team |
| M7 — Coordinator onboarding time | Multiple weeks (training-heavy) | < 3 days to reach operational competence | Days from hire to first unsupervised shift handled. Tracked by HR with Kim sign-off. | HR + Operations (Kim) |

### 3.2 Hospital metrics

| Metric | Baseline | Target | Measurement method |
|---|---|---|---|
| Response time from submission | 4.2 hours | < 1 hour | Directly tracks M2 from hospital's perspective. Measured from inbound email timestamp to outbound proposal timestamp. |
| Proposed-nurse credential pass rate | ~93% (7% mismatch) | > 98% | Hospital-flagged rejections due to credential mismatch, divided by total proposals sent. Source: rejection log classified under M3. |
| First-proposal acceptance rate | Unknown — no baseline tracked | Establish baseline in Weeks 1–2; then improve | Percentage of proposals where hospital accepts the first nurse offered without requesting alternatives. Logged per proposal in ServiceNow. |

### 3.3 Nurse metrics

| Metric | Baseline | Target | Measurement method |
|---|---|---|---|
| Notification lead time | 2–3 days | >= 2 days (maintain, do not regress) | Marcus confirmed this is currently acceptable. [DISCOVERY]. Measured from assignment-confirmed timestamp to shift-start timestamp. |
| Preference match quality | Not tracked | Track via no-show correlation | Nurses who are well-matched to their preferences should have lower no-show rates. Measure correlation over 90 days post-deployment by cross-referencing preference flags in nurse profile against no-show incidents. |

### 3.4 8-week delivery milestone metrics

Marcus's framing: *"Tell me what's the best I can get in 8 weeks so I could start getting my money back."* [DISCOVERY]

| Week | Milestone | Tangible software output | Key dependency |
|---|---|---|---|
| Week 1 | Build starts: integration + parser hardening on real records | ServiceNow integration scaffolding (connection confirmed, event polling stubbed); intake parser test harness running against 50 real historical requests; nurse database schema confirmed | Kim and Aaron system access required to connect to live ServiceNow and nurse DB. Access confirmation is a Week 1 dependency, not a precondition that delays build start. Integration scaffolding and parser test harness proceed against anonymised/sample data until live access is granted. |
| Week 2 | Integration confirmed end-to-end; parser accuracy baseline established | Parser accuracy report across 50 historical requests; schema mapping document; ServiceNow read integration live | Kim/Aaron access confirmed by end of Week 1 or early Week 2 |
| Week 3–4 | Matching agent in coordinator-review mode (all proposals require coordinator confirmation); M1 baseline established | Matching agent v1 deployed to staging; coordinator review UI/queue live; M1 measurement logging active | None blocking |
| Week 5–6 | Pilot-bounded autonomous submission: high-confidence cases (>= 0.85 match confidence) on a defined pilot slice submitted without coordinator confirmation | Autonomous submission active for pilot slice; M1 target achievable for routine cases within pilot; board-presentable metrics showing proof-of-mechanism | Confidence threshold decision from Marcus (A5 below) must be confirmed no later than end of Week 4 |
| Week 7–8 | Concurrency state management live; no-show risk scoring active; M5 baseline established; coordinator load monitoring active | Reservation state engine live; no-show risk flag in proposals; coordinator dashboard with load metrics | None blocking |

**Note on Week 5–6 scope:** The autonomous submission milestone is scoped to a defined pilot slice, not full-network autonomy. The purpose is proof-of-mechanism — demonstrating that the confidence threshold routes correctly and that M1 targets are achievable — before expanding to all cases in a subsequent phase. This is a deliberate risk boundary, not a limitation of the architecture.

---

## 4. The Problem Frame for Architecture

The problem is not "build an AI assistant for coordinators." It is:

> **Build an agent system that processes shift requests in parallel at machine speed, submits qualified proposals to hospitals within minutes of request receipt, and reserves coordinator attention for cases where judgment is genuinely required — at a scale that supports 10–14x revenue growth without proportional headcount growth.**

The agents are the mechanism of throughput. Coordinators become the exception-handling and quality-oversight layer, not the primary decision-makers on routine cases. This framing must survive Marcus's scepticism: it is the direct answer to "how is this different from the recommendation engine that failed?" The recommendation engine was advisory — coordinators still did all the work, just with a suggestion in front of them. This system changes the default from "human decides, system helps" to "system decides, human reviews exceptions." That is an architectural inversion, not an iteration on the prior tool.

---

## 5. Assumptions Log

| # | Assumption | Confidence | Why needed now | How to validate |
|---|---|---|---|---|
| A1 | 7% mismatch rate has a credential-based component and a preference-based component | High | Required to set separate targets for AR-5 and AR-6 | Analyse historical hospital rejection logs with Kim; classify by rejection type. Week 1–2 task. |
| A2 | Nurse profile, availability, and credential validity data in the existing database is broadly accurate | Medium | Core dependency — if data is stale, matching quality degrades regardless of agent capability | Validate with Kim and Aaron in Week 1 before build commitment on matching logic |
| A3 | 8 coordinators processing ~960 decisions/day today with average 4.2h fill time implies significant idle/queue time per request | High | Derived from scenario numbers; implies throughput increase is achievable without more nurses in the database | Confirm actual daily request volume and queue size with Kim |
| A4 | Same-nurse multi-hospital submission concurrency is a frequent occurrence, not an edge case | Medium | Drives AR-8 concurrency requirement; if rare, AR-8 can be deferred | Confirm volume of concurrent submissions with coordinator team in Week 1 |
| A5 | Human-in-the-loop at 85% confidence threshold is acceptable to Marcus as the autonomous-submission trigger | Low | Marcus deferred this decision to FDE; we need a starting point for architecture | Present consequences framework to Marcus in Week 1; get explicit threshold decision before Week 5 build |
| A6 | Linda's compliance requirements can be satisfied by a hard credential-validation filter at match time, without a separate compliance review step | Medium | If a separate review step is required, the < 10-minute M1 target is at risk | Confirm with Linda in Week 1–2; adjust AR-5 design if manual compliance step is mandated |
