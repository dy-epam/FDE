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
