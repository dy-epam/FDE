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
