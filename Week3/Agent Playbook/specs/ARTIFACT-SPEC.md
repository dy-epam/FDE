# Artifact Specification — Gate 3 Deliverables

## D1 — Problem Framing & Success Metrics (`01-problem-framing.md`)

### Requirements
- "10x without 10x-ing" decoded into concrete architectural requirements (not restated as a goal)
- Quantified: the real multiplier is 14.3x ($14M → $200M in 24 months)
- Architectural requirements (AR-*) that are testable and measurable
- Success metrics for three stakeholder groups: MedFlex operations, hospitals, nurses
- Metrics include baseline, target, measurement method, and 8-week milestone checkpoints
- Problem frame explicitly states "system decides, human reviews exceptions"
- Differentiation from both prior failed AI projects (chatbot = wrong channel; recommendation = advisory-only)
- Assumptions logged with confidence level and validation path

### Quality signals
- No metric without a measurement method
- No architectural requirement without a testability statement
- Every assumption has [CONFIRMED], [INFERRED], or [ASSUMED] tag

---

## D2 — Engagement Intake & Scope (`02-intake-scope.md`)

### Requirements
- Business context (not a scenario copy — interpreted for this engagement)
- Stakeholder map with availability status and what each stakeholder unlocks
- Current systems landscape with integration readiness assessment
- Constraints (hard) — 8-week horizon, channels unchanged, no pricing, no layoffs
- Risk register (R-*) with likelihood, impact, mitigation strategy
- MVP scope: in-scope capabilities with delivery phases; out-of-scope with rationale
- Out-of-scope list is INTERPRETED (not verbatim from scenario) — why each item is deferred for THIS engagement
- Delivery model: who owns what decisions

### Quality signals
- Stakeholder map identifies blockers (Kim, Aaron, Linda) and what unblocks with each
- Risk mitigations are actionable, not aspirational
- In/out scope boundary is defensible under challenge (anticipates Marcus pushback)

---

## D3 — Agentic Solution Architecture (`03-architecture.md`)

### Requirements
- Solution is genuinely AI-native — agents are the mechanism, not a feature on a deterministic matcher
- Named agent decision points where contextual reasoning produces outcomes rules couldn't reach
- Each component: purpose, trigger, inputs, outputs, justification for LLM vs deterministic
- Delegation archetype table (component → type → human involvement level)
- Minimum 2 ADRs with: decision, alternatives considered, consequences, revisitation conditions
- Autonomy ramp: Phase 0 (human reviews all) → Phase 1 (high-confidence auto-submits)
- ASCII or structured pipeline flow diagram
- Open design questions with confidence levels and resolution paths

### Quality signals
- At least 2 components justified as LLM agents with specific decision examples that rules can't handle
- ADRs include rejected alternatives with reasoning (not justification-only)
- Architecture handles concurrency (multi-hospital same-nurse submissions)
- Credential check is explicitly deterministic (resolves contradiction C2)

### Failure modes to avoid
- AI-as-a-feature: LLM call sprinkled on a deterministic matcher
- ADRs without alternatives or revisitation conditions
- Missing concurrency handling for the reservation state

---

## D4a — Capability Spec: Intake Parser Agent (`04a-capability-spec-intake-parser.md`)

### Requirements
- Precise enough for Claude Code to build from without guessing at intent
- Purpose: parse raw free-text ServiceNow entries into structured shift records
- Input contract: exact fields from ServiceNow (or assumptions about them with confidence)
- Output contract: structured shift record schema with all required fields defined
- Confidence scoring: what constitutes low/medium/high parse confidence
- Escalation trigger: confidence threshold below which coordinator reviews
- Edge cases with worked examples (minimum 3):
  - Ambiguous abbreviations (e.g., "ICU" vs "ICCU")
  - Implicit references (e.g., "same as last Tuesday")
  - Multi-shift requests in single entry
- Error handling: malformed input, missing required fields, duplicate detection
- Non-goals: explicit scope boundary (what this agent does NOT do)
- Assumptions named with confidence levels
- References shared glossary (`glossary.md`)

### Quality signals
- A developer could implement this without asking clarifying questions about core behavior
- Worked examples cover the specific hospital terminology problem from discovery
- Confidence threshold is a named assumption, not hardcoded

---

## D4b — Capability Spec: Matching Agent (`04b-capability-spec-matching-agent.md`)

### Requirements
- Precise enough for Claude Code to build from without guessing at intent
- Purpose: rank pre-filtered nurse candidates against shift requirements using multi-criteria contextual reasoning
- Input contract: structured shift record (from D4a) + candidate nurse list (pre-filtered by credential validity)
- Output contract: ranked candidate list with reasoning trace per candidate
- Three specific decision types that require LLM reasoning:
  - D1: Quality-risk trade-off with temporal patterns
  - D2: Interpreting free-text coordinator notes about nurse-hospital history
  - D3: Cross-request priority arbitration under concurrency
- Scoring dimensions with weights (or weight-discovery mechanism)
- Confidence scoring: match confidence per candidate
- Escalation triggers: when to surface to coordinator (confidence, tie-breaking, constraint conflicts)
- Edge cases with worked examples (minimum 3):
  - Nurse available but flagged in coordinator notes
  - Two equally qualified candidates, one with hospital-specific history
  - Concurrent requests competing for same nurse
- Concurrency contract: interaction with reservation state machine
- Non-goals: does not handle submission, credential checking, or notification
- Assumptions named with confidence levels
- References shared glossary (`glossary.md`)

### Quality signals
- Decision types D1–D3 are specific to MedFlex's operational context (not generic)
- Concurrency interaction is explicit — what happens when reservation state changes mid-ranking
- A developer could implement the ranking logic without ambiguity on core dimensions

---

## D4 — Shared glossary (`glossary.md`)

### Requirements
- Single glossary shared by both D4a and D4b
- Defines all domain-specific terms used in either spec
- Covers: shift types, credential categories, nurse tiers, hospital request formats, status codes, escalation levels
- Each term: name, definition, example, usage context

---

## D5 — Build-Loop Response Memo (`05-build-loop-response.md`)

### Requirements
- References the Cascade Public Libraries Hold Queue fixture (NOT MedFlex)
- All 8 signals classified using the FDE diagnostic taxonomy:
  - Spec gap
  - Builder misread
  - Unjustified implementation choice
  - Test/environment issue
  - Legitimate clarification request
- Per signal: classification, one-sentence rationale with spec citation, 2–4 sentence response in FDE Response Protocol tone
- Tone varies by classification type (spec gap = owns the ambiguity; builder misread = redirects to spec; unjustified = requests removal; test issue = technical fix)
- Brief reflection paragraph (100–150 words)

### Quality signals
- Classifications are correct (matches the exercise key)
- Spec citations are specific (requirement number, not vague references)
- Response tone matches classification category
- Reflection identifies the hardest diagnostic distinction

---

## D6 — Client Feedback Response (`06-client-feedback.md`)

### Requirements
- Addresses EVERY point in Marcus's personalised pushback memo
- Each response: acknowledge the concern, address with evidence/reasoning, state outcome (scope held, scope conceded, or scope modified with trade-off)
- Scope held: explain why with concrete consequence of conceding
- Scope conceded: name what changes and what the trade-off costs
- Scope modified: specific adjustment with boundary conditions
- Overall narrative: professional, direct, neither caving nor stonewalling
- References specific architectural decisions and metrics from D1–D3

### Quality signals
- No pushback point left unaddressed
- No blanket agreement ("Yes Marcus, we'll do everything")
- No dismissal ("That's out of scope, next")
- Trade-offs are named explicitly — what we gain, what we lose
- At least one point where scope is held firmly with clear reasoning

### Failure modes to avoid
- Appeasing: agreeing to everything to avoid conflict
- Stonewalling: dismissing valid concerns without engagement
- Vagueness: "We'll look into it" without specific commitment or boundary

---

## D7 — Validation Plan (`07-validation-plan.md`)

### Requirements
- Covers: accuracy, edge cases, failure modes, compliance risk
- Per capability (Intake Parser + Matching Agent):
  - Accuracy measurement method and acceptance threshold
  - Edge case inventory with expected behavior
  - Failure mode catalog with detection and mitigation
- System-level concerns:
  - State portal rate limits (ServiceNow API)
  - Regulatory drift (credential requirements changing)
  - Model accuracy drift over time
  - Single points of failure with redundancy strategy
- Compliance risk: credential validation correctness, patient safety implications of mismatches
- Testing strategy: unit, integration, shadow-mode, production monitoring
- Rollback plan: what happens when validation fails in production

### Quality signals
- Every failure mode has a detection signal AND a mitigation
- Rate limits addressed with specific strategies (backoff, caching, batching)
- Model drift has a monitoring plan (not just acknowledged)
- Compliance risk ties back to specific architectural decisions

---

## D8 — Reflection Document (`08-reflection.md`)

### Requirements
- Honest and specific (not generic platitudes)
- What went well: specific decisions that worked and why
- What would change with more time: concrete improvements, not vague aspirations
- Lessons learned: applicable to future engagements
- Hardest trade-off: which decision had the most tension and how it was resolved
- Biggest uncertainty: what keeps you up at night about this design

### Quality signals
- References specific deliverables and decisions (not abstract)
- "What would change" items are scoped and actionable
- Acknowledges at least one weakness without excusing it

---

## D9 — Self-Spec Build-Loop Reflection (`09-self-spec-reflection.md`)

### Requirements (template only — content is generated live)
- Take ONE of D4a or D4b
- Run through Claude Code under exam conditions (30-minute window)
- Document: (a) what was built vs intent, (b) what Claude Code asked or couldn't build, (c) diagnosis per gap using the FDE taxonomy, (d) what would change with 30 more minutes

### Structure
- This deliverable is produced LIVE during the gate exam
- The playbook prepares only the template and instructions
- Agent role: capture Claude Code output and structure the reflection

---

## Cross-artifact consistency requirements

1. Architectural requirements in D1 map directly to components in D3
2. Scope boundaries in D2 align with non-goals in D4a and D4b
3. Components in D3 correspond to capability specs in D4
4. Metrics in D1 appear in validation thresholds in D7
5. Risks in D2 appear in failure modes in D7
6. D6 responses reference specific decisions from D1–D3
7. D4a output contract matches D4b input contract (shift record schema)
8. Shared glossary terms used consistently across D4a and D4b
9. Escalation triggers in D4a/D4b align with escalation queue design in D3
10. Autonomy ramp in D3 is reflected in validation plan phases in D7
