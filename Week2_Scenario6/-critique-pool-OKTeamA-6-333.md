# 01 - Cognitive Load Map

## Scope

This map is based on `discovery/discovery-session-result.md` and covers all four desk-review streams:

1. `Scope/Fit screening`
2. `Methodology adequacy check`
3. `Novelty assessment`
4. `Similarity + writing-quality screen`

## Stream 1 - Scope/Fit screening

### Trigger
- New manuscript enters desk-review intake in ScholarOne.

### Definition of done
- Clear in-scope pass to downstream checks, or clear out-of-scope desk-reject recommendation.

### Inputs
- Title, abstract, keywords.
- Declared subject area and journal scope framing.
- AE topic ownership + current assignment context.

### Cognitive operations
- Fast pattern check of fit-to-journal boundary.
- Boundary interpretation for cross-disciplinary or weakly framed submissions.
- Routing sanity-check against AE load realities.

### Pause points / judgment calls
- "Applied enough" vs "too theoretical".
- Metadata appears weak, full text suggests partial fit.
- Topic-owner mismatch under overload pressure.
- Fail-fast on scope vs forward for deeper methodology/novelty review.

### Tools touched
- ScholarOne (primary metadata and queue state).
- AE Tracker (informal capacity signal).
- Slack/email (informal clarification in exceptions).

### Lived vs documented divergence
- Documented: assignment by declared AE topic boundaries.
- Lived: informal reroutes under load occur in practice.

### Escalation breakpoint
- Borderline fit plus routing trade-off with quality/fairness implications.

### Codifiability signal
- High for clear in/out edges.
- Medium-low for ambiguous fit with operational constraints.

## Stream 2 - Methodology adequacy check

### Trigger
- Manuscript has passed initial scope/fit gate.

### Definition of done
- Adequate basis for peer review, or desk-reject recommendation for fundamental inadequacy.

### Inputs
- Methods section and assumptions.
- Design choices and link to contribution claim.
- Similarity context when overlap may be legitimate recap.
- AE technical expertise with optional EiC consult.

### Cognitive operations
- Adequacy test: "peer-reviewable" vs "desk-stage blocker".
- Robustness/sensitivity expectation check in applied context.
- Boundary split between technical adequacy and novelty weakness.

### Pause points / judgment calls
- Technically clean structure with uncertain practical adequacy.
- Method appears valid, incremental value is unclear.
- Mixed evidence (formal coherence but weak support quality).
- Confidence level too low for a defensible single-owner decision.

### Tools touched
- ScholarOne manuscript content.
- iThenticate output as context input (not sole decision source).
- Crossref reference checks (supporting evidence).
- Slack/email for borderline deliberation.

### Lived vs documented divergence
- Documented: defined stream with nominal timing.
- Lived: borderline adequacy often requires informal AE/EiC consultation.

### Escalation breakpoint
- Borderline methodology with low confidence or audit-grade rationale need.

### Codifiability signal
- Medium for explicit methodological failures.
- Low for nuanced borderline adequacy judgments.

## Stream 3 - Novelty assessment

### Trigger
- Manuscript passes baseline scope/method adequacy and enters contribution-value review.

### Definition of done
- Clear recommendation that novelty contribution is sufficient for peer-review consideration, or desk-reject recommendation for insufficient contribution.

### Inputs
- Claimed contribution statements in abstract/introduction/discussion.
- Reference graph and nearby prior work context (including Crossref-supported checks).
- AE domain context and competitive landscape awareness.
- Optional EiC guidance for borderline framing and reputational sensitivity.

### Cognitive operations
- Compare contribution claim against known baseline in field.
- Distinguish substantive novelty from minor re-parameterization.
- Balance substance-first rule against optics/context pressure.

### Pause points / judgment calls
- "Small delta" papers with technically clean methodology.
- Novelty appears low but rejection optics may be sensitive.
- Contribution is plausible but evidence language is weak.
- Disagreement between AE gut signal and EiC framing strategy.

### Tools touched
- ScholarOne manuscript content.
- Crossref/reference verification tools.
- Slack/email for gut-check deliberation.

### Lived vs documented divergence
- Documented: novelty is a formal stream with nominal time budget.
- Lived: borderline novelty regularly triggers informal consultation and EiC-authored rationale framing.

### Escalation breakpoint
- Borderline novelty with high uncertainty, disagreement, or reputationally sensitive decision framing.

### Codifiability signal
- Medium for clearly repetitive/no-added-value cases.
- Low for borderline novelty where context and editorial judgment dominate.

## Stream 4 - Similarity + writing-quality screen

### Trigger
- iThenticate output and readability checks become available for desk-review packet.

### Definition of done
- Recommendation to proceed, reject, or escalate based on interpreted similarity evidence and writing clarity threshold.

### Inputs
- iThenticate similarity score and match breakdown.
- Manuscript sections associated with high-overlap segments.
- Citation context (self-citation, methods boilerplate, unattributed reuse).
- Readability signal for reviewer usability.

### Cognitive operations
- Interpret similarity threshold as signal, not automatic decision.
- Separate legitimate overlap from potential misconduct risk.
- Decide whether writing issues are desk-stage blockers or reviewer-stage fixables.

### Pause points / judgment calls
- High overall score driven by legitimate self-overlap.
- Mixed matches: methods boilerplate plus unclear unattributed text.
- Writing quality weak but potentially repairable.
- Conflict between threshold flag and contextual legitimacy evidence.

### Tools touched
- iThenticate (primary similarity evidence).
- ScholarOne manuscript and metadata.
- Crossref/reference context where needed.
- AE/EiC notes and informal channels for exception handling.

### Lived vs documented divergence
- Documented: thresholded similarity check is a defined stream.
- Lived: threshold exceedance is frequently overridden with explicit human rationale when reuse is legitimate.

### Escalation breakpoint
- Any threshold breach with ambiguous legitimacy or any case requiring override rationale.

### Codifiability signal
- High for clear plagiarism-risk cases and clean low-risk cases.
- Medium-low when legitimate reuse vs misconduct is ambiguous.

## Cross-stream load pattern (for next artifacts)

- Most deterministic work sits in intake/completeness/clear-edge checks.
- Peak cognitive load is concentrated in borderline novelty/similarity interpretation and exception handling.
- Escalation points are embedded in all streams, not separate process lanes.

## Jobs to be Done — decomposition per stream

Each JtD row represents a cognitive contract: the trigger that starts the task, who owns it, the intended outcome, the judgment calls involved, the systems required, and what "done" looks like.

### Stream 1 — Scope/Fit Screening

| JtD | Trigger | Actor | Goal | Key decisions | Key systems | Expected output |
|-----|---------|-------|------|---------------|-------------|-----------------|
| Metadata completeness check | Manuscript arrives in ScholarOne queue | Agent (delegatable) | Confirm required metadata fields are present | Complete / Incomplete / Borderline-missing | ScholarOne | Completeness flag + missing-field list |
| Scope boundary evaluation | Metadata confirmed complete | AE (agent supports) | Determine whether submission is within JASI scope | Clear in / Clear out / Borderline | ScholarOne, journal scope policy | Scope verdict + confidence level + rationale draft |
| AE assignment recommendation | Scope passes | AE / EiC | Route to appropriate topic-area AE with capacity | Primary AE / Secondary / Escalate for load | AE Tracker, ScholarOne | Assignment recommendation (human approves) |

### Stream 2 — Methodology Adequacy Check

| JtD | Trigger | Actor | Goal | Key decisions | Key systems | Expected output |
|-----|---------|-------|------|---------------|-------------|-----------------|
| Methods section extraction | Scope gate passed | Agent (delegatable) | Identify stated methodology, design choices, validation approach | Extractable / Unclear / Missing | ScholarOne manuscript | Structured methods summary |
| Methodological adequacy evaluation | Methods extracted | AE (agent supports) | Determine if methodology is peer-reviewable or has desk-stage blockers | Adequate / Borderline / Inadequate | ScholarOne, iThenticate context, Crossref | Adequacy verdict + confidence + rationale draft |

### Stream 3 — Novelty Assessment

| JtD | Trigger | Actor | Goal | Key decisions | Key systems | Expected output |
|-----|---------|-------|------|---------------|-------------|-----------------|
| Contribution claim extraction | Scope + methodology gate passed | Agent (delegatable) | Identify claimed novelty from abstract, introduction, discussion | Claims extractable / Vague / Missing | ScholarOne manuscript | Structured contribution-claims list |
| Prior-work evidence mapping | Claims extracted | Agent (agent-led, AE reviews) | Map claims against known prior work and reference baseline | Novel / Incremental / Derivative | Crossref, reference verification tools | Novelty evidence map with uncertainty labels |
| Novelty verdict with rationale | Evidence map complete | AE (+ optional EiC) | Determine if contribution is sufficient for peer review | Sufficient / Borderline / Insufficient | AE editorial judgment, EiC consultation | Novelty recommendation + rationale draft |

### Stream 4 — Similarity + Writing Quality

| JtD | Trigger | Actor | Goal | Key decisions | Key systems | Expected output |
|-----|---------|-------|------|---------------|-------------|-----------------|
| Similarity report interpretation | iThenticate output available | Agent (AE reviews threshold cases) | Classify similarity evidence into risk categories | Low-risk / Legitimate overlap / Potential misconduct | iThenticate, ScholarOne, Crossref | Structured risk classification + evidence breakdown |
| Writing quality triage | Manuscript available for readability check | Agent (AE confirms rejects) | Determine if writing meets reviewer readability baseline | Sufficient / Borderline / Desk-stage blocker | ScholarOne manuscript | Writing quality flag + reviewer impact note |
| Override rationale drafting | Similarity threshold breached | AE with named human approval | Produce defensible rationale for overriding threshold flag | Override justified / Escalate / Reject | AE/EiC judgment, audit log | Override evidence packet + named approval record |

---

## Micro-task inventory — 8-dimension scores

Each micro-task scored H (High) / M (Medium) / L (Low) per ATX Phase 2 Step 4.

| Micro-task | Cognitive Load | Input Structure | Decision Determinism | Exception Frequency | Turn-Taking Degree | Latency Constraint | Compliance/Risk Sensitivity | Tool/API Availability |
|------------|---------------|-----------------|---------------------|--------------------|--------------------|--------------------|-----------------------------|----------------------|
| Metadata completeness check | L | H | H | L | L | L | L | M |
| Clear in/out scope check | L | M | M | M | L | L | M | M |
| Borderline scope interpretation | H | M | L | H | H | L | H | M |
| AE assignment recommendation | M | M | M | M | M | L | M | M |
| Methods section extraction | L | M | M | L | L | L | L | M |
| Methodological adequacy evaluation | H | M | L | H | H | L | H | M |
| Contribution claim extraction | M | M | M | M | L | L | M | M |
| Prior-work evidence mapping | H | M | M | M | L | L | M | M |
| Novelty verdict + rationale | H | L | L | H | H | L | H | L |
| Similarity report interpretation | M | M | L | H | M | L | H | M |
| Writing quality triage | M | M | M | M | L | L | M | H |
| Override rationale drafting | H | M | L | H | H | L | H | L |

**Key observations from the table:**
- Cognitive load is highest for borderline cases (scope, adequacy, novelty, override) — these must remain human-gated.
- Tool/API availability is Low for novelty verdict and override drafting because both depend on editorial judgment with no structured tool.
- Compliance/Risk Sensitivity is High for all borderline and threshold-breach tasks — this constrains autonomy regardless of input structure.
- Exception Frequency is High in 5 of 12 tasks, consistent with the >20% exception rule concern identified in discovery.

---

## Open items

- Quantify exception rate per stream from historical cases (target: identify where exceptions exceed 20%).
- Confirm event-level data in ScholarOne for replay and latency analysis.


# 02 - Delegation Suitability Matrix

## Decision scale

- `High delegation fit`: agent-led with human oversight.
- `Medium delegation fit`: human-led with agent support.
- `Low delegation fit`: human-only decision authority.

## Matrix (all 4 streams)

| Task cluster | Input structure | Determinism | Exception pressure | Risk if wrong | Delegation fit | Required gate |
|---|---|---|---|---|---|---|
| Scope metadata completeness check | High | High | Low | Low-Med | High | Agent flags; AE reviews exceptions |
| Initial in-scope/out-of-scope edge check | Medium | Medium-High | Medium | Medium | Medium | AE confirms all rejects |
| Borderline scope interpretation | Medium-Low | Low | High | High | Low | Mandatory EiC/AE escalation |
| Methodological red-flag detection (explicit failures) | Medium | Medium | Medium | High | Medium | AE sign-off required |
| Borderline adequacy assessment | Low-Medium | Low | High | High | Low | Mandatory AE + optional EiC review |
| Novelty evidence extraction and prior-work map | Medium | Medium | Medium | Medium-High | Medium | AE reviews evidence packet |
| Borderline novelty adjudication | Low | Low | High | High | Low | Mandatory AE + EiC escalation |
| Similarity threshold interpretation with context | Medium | Low-Medium | High | High | Low-Medium | Mandatory human review on threshold breaches |
| Clear plagiarism-risk pattern detection | Medium-High | Medium-High | Medium | High | Medium | AE sign-off required |
| Writing-quality triage (reviewer readability baseline) | Medium | Medium | Medium | Medium | Medium | AE confirms reject-level writing decisions |
| Similarity override rationale drafting | Medium | Medium | Medium-High | High | Medium | Named human approval for override decisions |
| Rationale draft for scope/method decision | Medium | Medium | Medium | Medium-High | Medium | Named human approval before outbound use |
| Queue prioritization recommendation | Medium | Medium | Medium | Medium | Medium | Human approves priority policy |

## Deterministic vs judgment-heavy boundary

### Deterministic-leaning zone
- Completeness/format checks.
- Clear-signal in-scope or out-of-scope cases.
- Explicit methodological disqualifiers with documented policy criteria.

### Judgment-heavy zone
- Borderline fit cases requiring editorial interpretation.
- Borderline methodology adequacy with mixed evidence.
- Borderline novelty where context and optics complicate substance-only calls.
- Similarity threshold exceptions requiring contextual legitimacy interpretation.
- Cases where operational load balancing changes routing decisions.

## Escalation gates

1. **Scope gate:** ambiguous fit or fairness-sensitive reroute -> escalate.
2. **Method gate:** low-confidence adequacy judgment -> escalate.
3. **Novelty gate:** borderline novelty or AE/EiC disagreement -> escalate.
4. **Similarity gate:** threshold breach or override candidate -> escalate.
5. **Rationale gate:** high-risk desk reject/override requires fuller rationale and named approval.
6. **Policy gate:** if policy text is missing/ambiguous, no autonomous action.

## Archetype mapping

- `Human-led + Automation support`
  - Deterministic screening micro-tasks.
- `Human-led + Agent support`
  - Evidence extraction and rationale drafting in borderline contexts.
- `Agent-led + Human oversight`
  - Narrow, reversible, deterministic pre-checks only.
- `Human only`
  - Final desk-reject/forward decisions in borderline or policy-sensitive cases.

## 20% exception rule (codifiability safeguard)

- If stream-level exception rate exceeds 20%, that stream is treated as non-fully-codifiable.
- Operating rule in that case:
  - agent provides recommendation + uncertainty,
  - mandatory escalation path remains active,
  - no autonomy expansion until exception causes are reduced or policy clarifies criteria.

## ATX suitability gate — per stream

Per ATX scoring reference: pass requires at least Medium on Input Structure, Decision Determinism, and Tool Coverage; no hard block on Risk/Compliance. Results below are for the stream as a whole (individual task clusters vary — see matrix above).

| Stream | Input Structure | Decision Determinism | Tool Coverage | Exception Rate | Compliance Risk | Gate result |
|--------|----------------|---------------------|---------------|----------------|-----------------|-------------|
| Scope/Fit screening | M | M | M | M | M | **Conditional Pass** |
| Methodology adequacy check | M | L–M | M | H | H | **Conditional Pass** (borderline tasks require HITL by design) |
| Novelty assessment | L–M | L | L–M | H | H | **Conditional Pass** (agent-support only; full autonomy fails gate) |
| Similarity + writing quality | M–H | L–M | M–H | H | H | **Conditional Pass** (iThenticate available; interpretation tasks require HITL) |

**Interpretation:** All four streams pass for an **agent-support role**. None pass for a **fully autonomous agent** role — the combination of Low Decision Determinism and High Compliance Risk in borderline tasks disqualifies autonomous final decisions in all streams.

---

## Volume × Value scoring — per stream

Scores per ATX Use Case Scoring Reference, Step 2. Volume reflects decisions requiring agent involvement (not raw manuscript count); Non-Determinism reflects the reasoning burden per case.

| Stream | Execution Frequency (1–5) | Non-Deterministic Decision Effort (1–5) | Agentic Value Score (V × N) | Threshold band |
|--------|--------------------------|----------------------------------------|----------------------------|----------------|
| Scope/Fit screening | 3 | 3 | **9** | Consider agentic — validate TCO |
| Methodology adequacy check | 3 | 4 | **12** | Consider agentic — validate TCO |
| Novelty assessment | 3 | 5 | **15** | Strong agentic candidate |
| Similarity + writing quality | 3 | 3 | **9** | Consider agentic — validate TCO |

**Volume score rationale (score 3 — Regular, ~10–50/day):** Based on discovery data point (Volume 5/5 on 5-point ATX draft scale interpreted as high relative to a single journal; mapped conservatively to score 3 on absolute scale for a single journal receiving ~300–500 submissions/year; score would rise to 4–5 if analysis covers publisher-group volume across multiple journals).

**Primary agentic target by score:** Novelty Assessment (AV 15) — highest reasoning value. However, novelty also has the lowest Decision Determinism and highest Compliance Risk, meaning agent support rather than agent-led is the safe operating mode. See `04-volume-value-analysis.md` for full prioritisation rationale including feasibility gate.

---

## Dependencies for final calibration

- ScholarOne event schema for measurable exception routing.
- Board-approved risk language for false-accept/false-reject trade-off.
- Decision-note taxonomy (audit-grade vs short-note).


# 03 - Agent Purpose Document

## Agent name

JASI Desk Review Assistant (all 4 desk-review streams).

## Job to be Done

Given a manuscript entering JASI desk review, produce a structured evidence pack — completeness checks, scope/methodology/novelty assessment evidence, similarity classification — that enables an Associate Editor to reach a desk-review decision in less than half the current review time, with audit-grade rationale available for every recommendation.

## Business context

Editorial Operations, JASI journal (or publisher group). Desk-review triage stage: manuscripts have been submitted but not yet assigned to peer reviewers. The agent operates between manuscript intake (ScholarOne) and AE/EiC decision on desk accept or desk reject.

## Delegation archetype

**Agent-led + Human Oversight** for deterministic pre-checks and evidence gathering (completeness, clear-edge scope, methods extraction, claim extraction, iThenticate parsing).

**Human-led + Agent Support** for all borderline assessment tasks (borderline scope, methodology adequacy, novelty adjudication, similarity override decisions).

No fully autonomous final decisions in v1.

## Purpose

Reduce editorial cognitive burden across all desk-review streams by producing structured evidence packs and draft rationale for `Scope/Fit`, `Methodology adequacy`, `Novelty assessment`, and `Similarity + writing-quality` decisions, while preserving AE/EiC authority on all high-risk or ambiguous outcomes.

## In-scope capabilities

1. Parse submission metadata and manuscript sections needed for all four streams.
2. Run deterministic pre-checks (completeness, obvious rule failures, explicit red flags).
3. Produce structured decision memo:
   - evidence extracted,
   - confidence statement,
   - escalation recommendation when criteria are ambiguous.
4. Produce novelty evidence mapping (claim vs prior-work context) for human adjudication.
5. Interpret similarity reports into structured risk categories with uncertainty labels.
6. Draft internal rationale text in audit-friendly format.
7. Draft reviewer-facing readability notes for internal use only.
8. Suggest queue priority candidates using transparent rules.

## Out-of-scope capabilities

- Autonomous desk reject / forward decisions.
- Autonomous author-facing communication.
- Autonomous reassignment of manuscripts between AEs.
- Policy creation or interpretation in absence of approved governance text.
- Final novelty-only judgments as decision authority.
- Autonomous similarity override approval when thresholded cases are ambiguous.

## Primary users

- Associate Editors (first review + decision recommendation).
- Editor-in-Chief (final human authority and exception adjudication).

## Human-in-the-loop boundaries (mandatory)

1. **Reject gate:** every desk-reject requires named human approval.
2. **Borderline gate:** ambiguous scope, methodology, novelty, or similarity confidence -> escalate to human.
3. **Policy gate:** missing policy text (AI-use, rationale standard, risk tolerance) -> no autonomous progression.
4. **Outbound gate:** any author-facing text requires explicit human sign-off.
5. **Reroute gate:** any off-topic or load-balancing reroute requires human approval.

## Escalation triggers

- Borderline scope interpretation.
- Borderline methodology adequacy.
- Borderline novelty adjudication.
- Similarity threshold breach requiring contextual interpretation.
- Confidence below accepted threshold.
- Conflict between deterministic check and contextual evidence.
- Exception-rate signal above 20% in a stream (codifiability warning).

## Failure boundaries and safeguards

- If evidence is incomplete or schema fields are unavailable, return `insufficient_evidence` and escalate.
- If tool outputs conflict (for example, metadata vs manuscript body), present both and escalate.
- If rationale confidence is low, prohibit auto-recommendation as final action.
- Preserve audit trace: inputs used, checks run, and why escalation was triggered.

## KPIs (numeric targets — to be validated in pilot, Phase 7)

| KPI | Target | Acceptable ceiling | Measurement method |
|-----|--------|-------------------|--------------------|
| Accuracy (non-borderline cases) | ≥ 90% agreement with final human decision | < 85% triggers review | Retrospective case labeling in pilot |
| Coverage (evidence pack produced without critical failure) | ≥ 70% of submissions | < 60% triggers rebuild | ScholarOne event log vs agent log |
| Throughput | Evidence pack ready within 5 min of intake trigger | > 15 min average = SLA breach | Timestamp delta in event trace |
| Cost per case (token + tool + infra) | ≤ €2 per desk-review case | > €5 per case requires re-scoping | Monthly cost report vs submission count |
| HITL rate — v1 | 100% (all final decisions human-approved) | Hard ceiling: 0% autonomous final decisions in v1 | Audit log completeness check |
| Escalation appropriateness | ≥ 95% of borderline cases correctly escalated | < 90% = miscalibration signal | AE/EiC override log review |

## Success metrics

- Reduction in AE/EiC time spent on deterministic pre-check work.
- Stable or improved quality of desk-review rationale clarity.
- No increase in high-impact review errors.
- High agreement between agent support output and final human decision on non-borderline cases.
- Stable handling quality for novelty/similarity borderline cases (measured via override consistency and escalation appropriateness).

## Dependencies and prerequisites

- ScholarOne API/export schema (events, actors, transitions).
- Decision-note policy (audit-grade vs short-note).
- Publisher AI-use and retention governance rules.
- Board-level risk statement for false-accept/false-reject tolerance.

## Agent Activity Catalog

Every micro-task the agent performs, with delegation level and tooling.

| Task | Type | Delegation level | Data required | Tool required | Risk level |
|------|------|-----------------|---------------|---------------|------------|
| Parse submission metadata | Retrieval | Fully agentic | ScholarOne metadata | ScholarOne API | Low |
| Metadata completeness check | Decision | Fully agentic | Metadata fields | None | Low |
| Clear scope edge classification (confidence ≥ 0.90) | Decision | Fully agentic | Title, abstract, keywords, scope policy | Scope policy RAG | Low |
| Borderline scope flag (confidence 0.60–0.90) | Decision | Agent-led + HITL required | Manuscript, scope policy, AE context | ScholarOne, scope policy RAG | High |
| AE assignment recommendation | Generation | Agent proposes, human approves | AE Tracker, assignment history | AE Tracker API | Medium |
| Methods section extraction and structuring | Retrieval | Fully agentic | Manuscript body | ScholarOne API | Low |
| Methodological adequacy assessment | Reasoning | Agent-led + HITL on all conclusions | Methods section, policy | None | High |
| Adequacy rationale draft | Generation | Agent proposes, human approves | Methods evidence, adequacy verdict | None | Medium |
| Contribution claim extraction | Retrieval | Fully agentic | Abstract, introduction, discussion | ScholarOne API | Low |
| Prior-work evidence map (Crossref) | Reasoning | Fully agentic (AE reviews output) | References, Crossref data | Crossref REST API | Low |
| Novelty uncertainty scoring | Decision | Agent-led + HITL always | Evidence map, AE domain judgment | None | High |
| Novelty rationale draft | Generation | Agent proposes, human approves | Evidence + AE verdict | None | High |
| iThenticate report parsing | Retrieval | Fully agentic | iThenticate output | iThenticate API | Low |
| Similarity risk classification | Decision | Agent-led + HITL on threshold breach | iThenticate breakdown | iThenticate API | High |
| Override evidence completeness check | Decision | Agent-led + HITL required | Similarity report, manuscript | iThenticate API | High |
| Writing quality triage — baseline pass | Decision | Fully agentic (flag only) | Manuscript text | None | Low |
| Writing quality triage — desk-reject candidate | Decision | Agent-led + HITL required | Manuscript text | None | Medium |
| Decision memo assembly | Generation | Fully agentic (agent assembles; human approves use) | All above outputs | None | Low |
| Escalation trigger and routing | Action | Fully agentic | Confidence scores, exception flags | ScholarOne workflow | Medium |
| Audit trace capture | Action | Fully agentic | Inputs used, checks run, escalation reason | Audit log write API | Low |

---

## Autonomy Matrix

Defines what the agent decides alone vs. what requires human approval. This is the operational contract between the agent and editorial governance.

```
AGENT DECIDES ALONE (no HITL required):
  - Metadata completeness check
  - Clear scope classification (confidence ≥ 0.90)
  - Methods section extraction and structuring
  - Contribution claim extraction
  - Prior-work reference mapping via Crossref
  - iThenticate report parsing (risk pre-classification only)
  - Writing quality baseline flag (clear pass only)
  - Decision memo assembly from agent-produced components
  - Escalation trigger and routing
  - Audit trace capture

AGENT ACTS, HUMAN NOTIFIED AFTER:
  - Queue priority recommendation (transparent rule-based output only)
  - Completeness flag with missing-field list

AGENT PROPOSES, HUMAN APPROVES BEFORE ACTION:
  - Scope verdict for borderline cases (confidence 0.60–0.90)
  - AE assignment recommendation
  - Methodological adequacy assessment and rationale draft
  - Novelty evidence package + preliminary verdict
  - Similarity override evidence packet
  - Any rationale text used beyond internal review (e.g., outbound letter basis)

HUMAN TAKES OVER (agent supports only):
  - All final desk-reject / desk-accept decisions (v1 hard rule)
  - Borderline novelty adjudication (agent confidence < 0.60)
  - Similarity threshold override approvals
  - Any case with AE/EiC disagreement on agent output
  - Any case requiring policy interpretation where policy text is missing or ambiguous
  - Any stream where exception rate exceeds 20% (agent demoted to evidence-only mode)
```

---

## System and Data Inventory

| System | Data needed | Access type | Availability | Gap / Risk |
|--------|-------------|-------------|--------------|------------|
| ScholarOne | Manuscript metadata, submission events, assignment state, timestamps | Read | API exists (schema TBC — U-01) | Event schema not confirmed; event-level replay design blocked until resolved |
| iThenticate | Similarity score + match breakdown by segment | Read | API likely available (confirm access pathway) | Access confirmation needed; integration effort: low if API is available |
| Crossref | Reference metadata, DOI resolution, prior-work context | Read | Public REST API | Rate limits; partial coverage for non-DOI references |
| AE Tracker | AE capacity, current assignments, topic ownership | Read | Informal tool; API/integration TBC — U-04 | Sync policy not decided; shadow or integrated is an open architectural question |
| Journal scope policy | Scope boundaries, editorial criteria, JASI in/out-of-scope definitions | Read (RAG) | Static documents (assumed available) | Requires chunking, versioning, and approval before deployment |
| Novelty and similarity policies | Override protocol, rationale standards, novelty threshold guidance | Read (RAG) | Absent or informal — U-02, U-06, U-07 | Must be created and board-approved before any policy-dependent output |
| Audit log | Evidence inputs used, checks run, escalation reasons, named approvals | Read/Write | To be built in Phase 1 | Governance requirement; no acceptable production operation without it |

---

## Context Engineering Design

### Memory architecture

| Memory type | Content | Storage | Lifecycle |
|-------------|---------|---------|-----------|
| In-context (short-term) | Current manuscript metadata, active evidence extraction results, session decision state | Prompt window | Per manuscript session |
| Episodic (medium-term) | Author submission history (for self-citation context), AE calibration patterns (for override consistency) | Vector DB / summary | Per author / per AE |
| Semantic (long-term) | Journal scope policy, novelty rubric, override protocols, methodological adequacy criteria | RAG / vector search | Updated on each policy revision |
| Procedural (static) | Agent instructions, escalation rules, confidence thresholds, HITL gate definitions, version-controlled guardrails | System prompt | Version-controlled; change-gated |

### Retrieval strategy

- **Trigger:** manuscript intake event or tool invocation during evidence extraction step.
- **Target:** scope policy chunks (top-3 relevant paragraphs), Crossref prior-work references (exact DOI match + semantic similarity for non-DOI sources), iThenticate segment context.
- **Quality evaluation:** relevance scoring for policy retrieval; exact-match for Crossref DOIs; AE agreement rate on non-borderline cases as downstream proxy.
- **Cost management:** cache static policy context per session (unchanged across manuscripts in same batch); batch Crossref lookups; avoid re-fetching iThenticate output already in context.

---

## Phase expansion logic

Move to broader autonomy only when:
1. exception rate is measured and controlled,
2. policy dependencies are closed,
3. human override patterns show stable and explainable behavior,
4. risk owner signs off on expansion.

# 04 - Volume × Value Analysis

## Purpose

Plot the four desk-review work streams against the ATX Volume × Value grid to identify the primary agentic target, justify sequencing, and provide a preliminary economics sense-check.

## Step 1 — Suitability gate per stream

Pass criteria (ATX scoring reference): at least Medium on Input Structure, Decision Determinism, and Tool Coverage; no hard block on Risk/Compliance.

```
Use Case: Scope/Fit Screening
Process: JASI Desk Review — Stream 1
Volume: ~300–500 submissions/year (~2–4/working day for single journal;
        10–20/day for publisher group — assumption A-06)

Suitability gate:
  Input structure:       M   (metadata structured; manuscript body semi-structured)
  Decision determinism:  M   (clear-edge cases rule-based; borderline = judgment)
  Tool coverage:         M   (ScholarOne API available; scope policy retrievable)
  Exception rate:        M   (borderline scope cases moderate; historical rate TBC)
  Compliance risk:       M   (reversible at desk stage; wrong rejects carry fairness risk)
  Gate result:           Conditional Pass
```

```
Use Case: Methodology Adequacy Check
Process: JASI Desk Review — Stream 2
Volume: Subset of Scope/Fit passers (~60–80% of intake)

Suitability gate:
  Input structure:       M   (methods section semi-structured; design choices vary)
  Decision determinism:  L–M (explicit red flags codifiable; nuanced adequacy = judgment)
  Tool coverage:         M   (ScholarOne manuscript accessible; Crossref available)
  Exception rate:        H   (borderline adequacy with mixed evidence is frequent)
  Compliance risk:       H   (wrong adequacy decision affects publication record)
  Gate result:           Conditional Pass (borderline tasks require mandatory HITL)
```

```
Use Case: Novelty Assessment
Process: JASI Desk Review — Stream 3
Volume: Subset of Methodology passers (~50–70% of intake)

Suitability gate:
  Input structure:       L–M (contribution claims narrative; no structured novelty field)
  Decision determinism:  L   (no deterministic novelty threshold exists in policy)
  Tool coverage:         L–M (Crossref partial; no authoritative novelty-check API)
  Exception rate:        H   (borderline novelty is the most frequent escalation driver)
  Compliance risk:       H   (wrong novelty reject may affect author relationships and journal reputation)
  Gate result:           Conditional Pass — agent-support role only;
                         full autonomy fails gate on Decision Determinism and Tool Coverage
```

```
Use Case: Similarity + Writing Quality Screen
Process: JASI Desk Review — Stream 4
Volume: All submissions receive iThenticate (~same as Stream 1)

Suitability gate:
  Input structure:       M–H (iThenticate output structured; manuscript text semi-structured)
  Decision determinism:  L–M (threshold numeric; interpretation of legitimacy = judgment)
  Tool coverage:         M–H (iThenticate API; ScholarOne; Crossref)
  Exception rate:        H   (threshold overrides with legitimate reuse are common)
  Compliance risk:       H   (plagiarism/misconduct implications if wrong)
  Gate result:           Conditional Pass (iThenticate tasks partially agentic;
                         threshold-breach interpretation requires HITL)
```

---

## Step 2 — Volume × Value scoring

Per ATX scoring reference:
- Execution Frequency (Volume): 1–5 scale.
- Non-Deterministic Decision Effort (Value): 1–5 scale.
- Agentic Value Score = V × N (1–25).

**Volume score basis:** Single-journal mode = score 2 (several/day); publisher-group mode = score 3–4. Scored at 3 here (Regular: ~10–50/day across journal group), consistent with discovery Volume signal of 5/5 on relative scale interpreted as high within academic publishing context. See assumption A-06 for volume sensitivity.

| Stream | Execution Frequency | Rationale | Non-Deterministic Effort | Rationale | AV Score | Threshold band |
|--------|--------------------|-----------|--------------------------|-----------|---------:|----------------|
| Scope/Fit screening | 3 | All submissions; ~10–25/day across group | 3 | Core path rule-based; ~30–40% borderline need interpretation | **9** | Consider agentic — validate TCO |
| Methodology adequacy | 3 | Subset of intake; ~7–20/day | 4 | Follows patterns but requires contextual adaptation; exception handling significant | **12** | Consider agentic — validate TCO |
| Novelty assessment | 3 | Smaller subset; ~5–15/day | 5 | Synthesis of multiple sources; policy interpretation; editorial judgment | **15** | Strong agentic candidate |
| Similarity + writing | 3 | All submissions for iThenticate; ~10–25/day | 3 | Threshold numeric; legitimate-reuse interpretation needs contextual reasoning | **9** | Consider agentic — validate TCO |

---

## Step 3 — Volume × Value quadrant placement

```
Non-Deterministic Effort
5 │                        ● Novelty (AV 15)
  │
4 │         ● Methodology (AV 12)
  │
3 │ ● Scope/Fit (AV 9)     ● Similarity+Writing (AV 9)
  │
2 │
  │
1 │
  └──────────────────────────────────────────
    1       2       3       4       5
                    Execution Frequency (Volume)
```

**Top-right zone (primary agentic targets):** Novelty (AV 15) — highest reasoning value, scored as strong candidate.

**Middle zone (consider with TCO validation):** Methodology (AV 12), Scope/Fit (AV 9), Similarity+Writing (AV 9).

**Primary agentic target:** Novelty Assessment — highest AV score (15). However, Novelty also has the **lowest suitability** (Decision Determinism: Low, Tool Coverage: Low–Medium), meaning the agent operates in evidence-gathering and rationale-drafting mode, not decision-making mode. This is the correct interpretation: high value precisely because the judgment is hard and AE time is most costly here.

**Practical Wave 1 starting point:** Scope/Fit + Similarity+Writing — better suitability gate scores (more of the work is codifiable), lower compliance risk than Novelty, high volume, and shared tooling (ScholarOne + iThenticate) builds integrations reused across all streams.

---

## Step 4 — Preliminary economics sense-check

Assumptions (to be validated — see `05-assumptions-and-unknowns.md` A-06):

```
Baseline cost per desk-review case (human AE time):
  AE time per manuscript (desk review):    ~25 min
  Fully loaded AE cost:                    ~€90/hr (academic, part-time editorial role)
  Baseline cost per case:                  25 min × €90/hr = €37.50/case

Annual baseline (single journal, 400 desk reviews/year):
  400 × €37.50 = €15,000/year
  (Publisher group with 5 journals: ~€75,000/year)

Agent cost model (estimated, pre-calibration):
  Input tokens per case:                   ~8,000 (manuscript abstract + methods + claims + iThenticate)
  Output tokens per case:                  ~1,500 (structured memos, confidence labels)
  Model:                                   Claude Sonnet (mid-tier)
  Token cost estimate:                     ~€0.05 per case (at mid-tier pricing)
  Tool calls per case (API):               ~4–6 (ScholarOne fetch, Crossref, iThenticate)
  Tool call cost:                          ~€0.02 per case
  HITL cost (100% human review in v1):     Not a net saving in v1; saving is in prep time reduction
  Estimated agent infrastructure:          ~€0.05 per case
  Total agent cost per case:               ~€0.12

  Note: Agent cost is negligible relative to human baseline (€0.12 vs €37.50).
  Value is captured through time savings, not cost elimination.

Time saving estimate (AE prep time reduction):
  If agent reduces AE active review time by 40% on non-borderline cases
  and borderline rate is ~35%:
    Non-borderline (65%) × 40% time saving × €37.50 = €9.75 saving/case
    Borderline (35%) × 10% saving × €37.50 = €1.31 saving/case
  Blended saving per case: ~€11.06/case

Annual saving (single journal, 400 cases):
  400 × €11.06 = €4,424/year
  Publisher group (5 journals, 2,000 cases): €22,120/year

Estimated build cost:
  Phase 0–2 (policy closure + data model + Scope/Fit module): ~€30,000
  Full build (Phases 0–7): ~€80,000–120,000

Payback period (publisher group):
  €100,000 build ÷ €22,120/year saving = ~4.5 years

Year 1 ROI (publisher group, single year):
  (€22,120 - €100,000) / €100,000 = -78% (Year 1 negative)

3-year ROI (publisher group):
  (€22,120 × 3 - €100,000) / €100,000 = -33% (still negative)
```

**Economics interpretation:** Pure cost-reduction ROI does not close at current estimates for a single journal. The case depends on:
1. **Scale:** publisher-group deployment across 10+ journals narrows payback to ~2 years.
2. **Quality premium:** reduction in high-impact review errors (false accepts with flawed methodology; false rejects of strong papers) has reputational and subscription-revenue value not captured in the cost model.
3. **AE throughput:** if agent support enables AEs to process 30–40% more submissions without quality loss, volume-driven value improves significantly.
4. **Compounding:** ScholarOne and iThenticate integrations built here reuse across other journal-operations agents (e.g., peer-reviewer matching, editorial board analytics).

**Economic gate:** Proceed to pilot on quality and throughput value basis. Revisit pure cost ROI at publisher-group scale (U-01 through U-07 closures required first).

---

## Step 5 — Feasibility scoring

| Factor | Stream 1: Scope/Fit | Stream 2: Methodology | Stream 3: Novelty | Stream 4: Similarity |
|--------|---------------------|-----------------------|-------------------|----------------------|
| Data availability | 3 | 3 | 2 | 4 |
| System integration feasibility | 3 | 3 | 3 | 4 |
| Compliance risk | 3 | 2 | 2 | 2 |
| Context stability | 4 | 3 | 3 | 4 |
| Organisational readiness | 3 | 3 | 2 | 3 |
| TCO viability | 3 | 3 | 3 | 3 |
| **Total (max 30)** | **19** | **17** | **15** | **20** |

**Scores 1–5 where 5 = fully favourable.**

**Feasibility interpretation:**
- Similarity + Writing Quality (20/30): highest feasibility. iThenticate is structured, schema is stable, tool is already in use. Best candidate for Wave 1 build alongside Scope/Fit.
- Scope/Fit (19/30): second highest. Clear policy boundaries make scope codifiable. AE Tracker uncertainty is the main gap.
- Methodology (17/30): moderate feasibility. Compliance risk higher due to publication-record consequences. Data availability depends on U-01.
- Novelty (15/30): lowest feasibility despite highest AV score. Low data availability for authoritative novelty check; organizational readiness is weakest here (AEs most protective of novelty judgment).

---

## Step 6 — Wave sequencing

| Wave | Streams included | Rationale | Target payback | Key integrations built |
|------|-----------------|-----------|----------------|----------------------|
| **Wave 1** | Scope/Fit + Similarity+Writing | Highest feasibility, shared tooling (ScholarOne + iThenticate), lower compliance risk relative to Novelty/Methodology, builds reusable integrations | ≤ 18 months (quality+throughput basis) | ScholarOne read API, iThenticate API, scope policy RAG, audit log |
| **Wave 2** | Methodology adequacy | Inherits ScholarOne + audit log from Wave 1; higher compliance risk so deferred | 12–18 months from Wave 2 start | Crossref integration, methodology evidence extractor |
| **Wave 3** | Novelty assessment | Highest value but lowest feasibility; requires novelty policy (U-06), organizational trust built from Wave 1–2 success, Crossref matured from Wave 2 | 18–24 months from Wave 3 start | Novelty rubric RAG, prior-work evidence map |

**Primary target recommendation:** Begin with **Wave 1 (Scope/Fit + Similarity+Writing)** to build foundational integrations, establish governance confidence, and demonstrate measurable AE time reduction on the most codifiable work. This funds and de-risks the higher-value but higher-risk Novelty stream.


# 05 - Assumptions and Unknowns

## Purpose

Track non-confirmed items that materially affect delegation boundaries, risk, and build sequencing.

## Assumptions log

| ID | Assumption | Confidence | Impact if wrong | Validation path | Owner |
|---|---|---|---|---|---|
| A-01 | Similarity threshold is advisory and supports justified human overrides | High | Over-automation risk in plagiarism/similarity decisions | Review policy text + historical override records | Editorial ops |
| A-02 | Novelty/method borderline cases are among top escalation drivers | Medium | Wrong boundary between agent support and human-only judgment | Tag 50 historical cases by escalation reason | EiC + AEs |
| A-03 | Informal AE rerouting is frequent enough to affect fairness and cycle time | Medium | Agent routing logic may be misaligned with lived workflow | Compare AE Tracker patterns vs ScholarOne assignments | Editorial ops + IT |
| A-04 | Author-facing wording is a meaningful risk-control mechanism | Medium | Under-specified HITL controls for outbound messaging | Review appeals/reversals linked to letter variants | EiC |
| A-05 | Crossref alone is insufficient for novelty determination in edge cases | Medium | Over-trust in deterministic novelty proxy | Backtest novelty decisions against reference-only evidence | AE leads |
| A-06 | Submission pressure is bursty and influences queue strategy | Low | Mis-prioritized build for latency controls | Pull monthly/weekly arrival and decision timeline data | Publisher IT |
| A-07 | Similarity overrides require a consistent evidence packet to remain defensible | Medium | Inconsistent override quality and audit risk | Define and test override packet template on historical flagged cases | EiC + AEs |
| A-08 | Writing-quality desk rejects are less frequent than writing-quality escalations | Low-Medium | Overfitting strict writing filters and false rejects | Label writing-quality outcomes in historical sample | Editorial ops |

## Confirmed unknowns (from latest discovery answers)

| ID | Unknown | Why it matters | Required evidence | Blocking level |
|---|---|---|---|---|
| U-01 | Exact ScholarOne API field/event dictionary is unavailable | Cannot build reliable process replay and transition analytics | Publisher IT API schema/export spec (events, timestamps, actors, transitions, assignment markers) | High |
| U-02 | Formal taxonomy for audit-grade vs short-note decisions is missing | Inconsistent rationale requirements and weak auditability | Current policy text or board guidance defining rationale tiers | High |
| U-03 | Formal AI-use, retention, and confidentiality policy set is unknown | Compliance and legal risk for agent processing | Publisher policy set + governance addendum | High |
| U-04 | AE Tracker sync policy (integrated vs controlled shadow) is not decided | Impacts architecture and workflow truth source | IT constraints + data ownership/compliance decision | Medium-High |
| U-05 | Board-approved false-accept/false-reject tolerance statement is absent | Cannot finalize risk gates and KPI acceptance criteria | Board minutes, risk appetite language, KPI template | High |
| U-06 | Written novelty threshold guidance for consistent AE/EiC use is missing | Weak consistency in borderline novelty outcomes | Policy text or agreed novelty rubric language | High |
| U-07 | Minimum evidence required for similarity override is not formally documented | Override decisions may be under-justified | Approved override protocol and evidence checklist | High |

## Validation queue (ordered)

1. Resolve `U-01` (ScholarOne schema) before event-based analytics design.
2. Resolve `U-03` (AI governance policy) before any production-grade data handling.
3. Resolve `U-02` (decision-note taxonomy) before rationale automation rollout.
4. Resolve `U-05` (risk tolerance statement) before autonomy expansion decisions.
5. Resolve `U-04` (AE Tracker operating model) before routing optimization build.
6. Resolve `U-06` (novelty threshold guidance) before novelty automation expansion.
7. Resolve `U-07` (similarity override protocol) before similarity override assistance scales.

## Interim operating defaults (until validated)

- Treat all borderline scope/method decisions as human-gated.
- Treat all borderline novelty/similarity decisions as human-gated.
- No autonomous author-facing output.
- No autonomous rerouting between AEs.
- Escalate when confidence is low or required policy text is missing.


# 06 - Implementation Plan

## Objective

Deliver a human-gated desk-review assistant for all four streams (`Scope/Fit`, `Methodology adequacy`, `Novelty assessment`, `Similarity + writing-quality`) that reduces deterministic workload while preserving editorial control on borderline or high-risk decisions.

## Build principles

- Start with assistive mode, not autonomous decisions.
- Build around explicit escalation gates and auditability.
- Treat unresolved unknowns as hard constraints in sequencing.

## Workstreams

1. Data and event foundation.
2. Decision-support logic across all four streams.
3. Human-in-the-loop workflow and governance controls.
4. Measurement and calibration loop.

## Sequenced phases

### Phase 0 - Preconditions and policy closure

- Obtain ScholarOne API/export schema (`U-01`).
- Obtain AI-use/retention/confidentiality policies (`U-03`).
- Define audit-grade vs short-note rationale standard (`U-02`).
- Gather board risk tolerance statement (`U-05`).

Exit criteria:
- Required docs are available and approved for design use.

### Phase 1 - Data model and instrumentation

- Define normalized event model for submission lifecycle replay.
- Map assignment and reassignment events (including potential shadow AE Tracker links).
- Implement trace fields for:
  - input evidence used,
  - checks executed,
  - confidence level,
  - escalation reason.

Exit criteria:
- Replayable timeline exists for pilot sample.
- Required fields for audit trace are populated.

### Phase 2 - Scope/Fit support module

- Implement deterministic checks:
  - completeness,
  - clear in/out scope heuristics,
  - explicit uncertainty labeling for borderline cases.
- Add escalation logic for ambiguous fit and fairness-sensitive reroutes.
- Produce structured internal decision memo draft.

Exit criteria:
- Non-borderline cases show stable agent/human agreement.
- Borderline cases always escalate as expected.

### Phase 3 - Methodology adequacy support module

- Implement explicit methodological red-flag extraction.
- Add adequacy confidence scoring with conservative thresholds.
- Generate rationale draft with cited evidence spans and uncertainty notes.
- Enforce escalation when confidence is low or evidence is mixed.

Exit criteria:
- No autonomous closeout on low-confidence cases.
- AE/EiC report reduced prep effort for deterministic portions.

### Phase 4 - Novelty assessment support module

- Implement contribution-claim extraction and prior-work evidence map generation.
- Add novelty uncertainty scoring with conservative escalation defaults.
- Enforce escalation when novelty is borderline, evidence is weak, or AE/EiC disagreement appears.
- Provide structured rationale draft focused on substance-first criteria.

Exit criteria:
- Borderline novelty cases consistently escalate with transparent evidence.
- Non-borderline novelty cases show stable human agreement with agent support output.

### Phase 5 - Similarity + writing-quality support module

- Implement structured interpretation of iThenticate breakdown (including self-overlap context).
- Add explicit protocol checks for similarity override evidence completeness.
- Add writing-quality triage support for reviewer-readability baseline.
- Enforce escalation on threshold breaches with ambiguity.

Exit criteria:
- Similarity override candidates include complete evidence packet.
- No threshold-breach case bypasses mandatory human review.

### Phase 6 - HITL workflow integration

- Integrate named approval gates for:
  - desk-reject outcomes,
  - borderline cases,
  - all author-facing output.
- Add policy gate: block autonomous progression when required policy references are missing.
- Capture override reasons for later calibration.

Exit criteria:
- Every decision action is attributable to a human approver.
- Override logs are complete and queryable.

### Phase 7 - Pilot and calibration

- Run limited pilot on sampled historical + live-shadow cases.
- Measure:
  - agreement on non-borderline cases,
  - escalation rate by stream,
  - exception rate by stream,
  - time saved on deterministic tasks.
- Apply 20% exception rule:
  - if exceptions >20% in a stream, keep stream human-led and refine criteria before autonomy expansion.

Exit criteria:
- Pilot metrics meet risk and quality thresholds agreed with editorial leadership.

## Dependency map

```mermaid
flowchart TD
  policyClosure[Phase0PolicyClosure] --> dataFoundation[Phase1DataFoundation]
  dataFoundation --> scopeModule[Phase2ScopeFitModule]
  dataFoundation --> methodModule[Phase3MethodModule]
  dataFoundation --> noveltyModule[Phase4NoveltyModule]
  dataFoundation --> similarityModule[Phase5SimilarityWritingModule]
  scopeModule --> hitlIntegration[Phase6HITLIntegration]
  methodModule --> hitlIntegration
  noveltyModule --> hitlIntegration
  similarityModule --> hitlIntegration
  hitlIntegration --> pilotCalibration[Phase7PilotCalibration]
```

## Immediate next sprint (practical)

1. Finalize schema request packet for publisher IT.
2. Draft rationale standard v0 (audit-grade vs short-note) for board review.
3. Define escalation reason taxonomy for all four streams.
4. Build memo output template with confidence + evidence sections.
5. Prepare pilot case-sampling plan (including novelty/similarity borderline-heavy sample).


# CLAUDE.md — JASI Desk Review Assistant (Week 2 Scenario 6)

## Project context

This project designs an AI agent to assist editorial staff at JASI (academic journal) with desk-review triage across four work streams: Scope/Fit screening, Methodology adequacy check, Novelty assessment, and Similarity + writing-quality screen.

The agent is an **evidence-gathering and decision-support assistant**. It does not make final desk-reject or desk-accept decisions. All final decisions require named human approval.

## Methodology in use

ATX (Agentic Transformation) assessment methodology. All artefacts follow ATX phase structure:
- Phase 1: Discovery (`discovery/`)
- Phase 2: Cognitive Load Map (`01-cognitive-load-map.md`)
- Phase 3: Delegation Qualification (`02-delegation-suitability-matrix.md`)
- Phase 4: Candidate Prioritisation (`04-volume-value-analysis.md`)
- Agent Mapping: `03-agent-purpose-document.md`
- Assumptions/Unknowns: `05-assumptions-and-unknowns.md`
- Implementation sequencing: `06-implementation-plan.md`

## Hard constraints — do not violate

1. **No autonomous final decisions.** The agent may classify, score, and draft; it may not approve desk rejects, override similarity thresholds, or issue author-facing communications without named human sign-off.
2. **Policy dependencies block build.** Seven confirmed unknowns (U-01 through U-07 in `05-assumptions-and-unknowns.md`) must be resolved before building the affected modules. Do not invent policy text.
3. **Exception rate ≥ 20% triggers demotion.** If any stream's measured exception rate exceeds 20%, that stream reverts to evidence-only mode. Do not add autonomy before measuring.
4. **Audit trail is non-negotiable.** Every agent action must log: inputs used, checks run, confidence level, escalation reason. No production operation without a complete audit log.
5. **Scope policy is authoritative.** Do not infer scope boundaries from manuscript content alone. Retrieve from the approved scope policy document.

## Key assumptions (check before extending)

- ScholarOne API/event schema availability: **unconfirmed** (U-01) — do not design event-based analytics until schema is in hand.
- AI-use and data-retention governance policy: **unconfirmed** (U-03) — do not handle manuscript content in production until confirmed.
- AE Tracker integration model: **undecided** (U-04) — build routing logic against ScholarOne only until integration model is decided.
- Novelty threshold policy: **absent** (U-06) — novelty module must treat all novelty verdicts as requiring human adjudication until policy exists.

## What to build (Wave 1 scope only)

Build Phases 0–2 and Phase 5 per `06-implementation-plan.md`:
- Phase 0: policy closure steps (gather docs, do not proceed past this without them)
- Phase 1: event data model and audit trace
- Phase 2: Scope/Fit support module
- Phase 5: Similarity + writing-quality support module

Do not build Phases 3 (Methodology), 4 (Novelty), or 6 (HITL workflow expansion) until Wave 1 pilot data is available.

## What not to build

- Author-facing letter generation (out of scope for v1).
- Autonomous AE reassignment logic.
- Novelty final-verdict module (agent support for evidence gathering only).
- Any feature that requires confirmed unknowns U-01 through U-07 to be safe.

## File map

```
Week2_Scenario6/
├── CLAUDE.md                          ← this file
├── 01-cognitive-load-map.md           ← ATX Phase 2: JtD decomposition + micro-task inventory
├── 02-delegation-suitability-matrix.md ← ATX Phase 3: suitability gate + V×V scores
├── 03-agent-purpose-document.md       ← ATX Agent Mapping: purpose, KPIs, activity catalog,
│                                          autonomy matrix, system inventory, context engineering
├── 04-volume-value-analysis.md        ← ATX Phase 4: V×V grid, economics, feasibility, waves
├── 05-assumptions-and-unknowns.md     ← 8 assumptions + 7 confirmed unknowns + validation queue
├── 06-implementation-plan.md          ← 8-phase build sequence with dependency map
└── discovery/
    ├── discovery-session-prompt.md    ← structured stakeholder simulation + question bank
    └── discovery-session-result.md    ← full session output including ATX scoring draft
```

## Tone and output standards for agent-generated artefacts

- Rationale drafts must cite the specific evidence spans they are based on.
- Confidence labels must accompany every non-deterministic output.
- Escalation recommendations must state the escalation reason explicitly.
- All outputs must be internally consistent with the constraints in this file.
