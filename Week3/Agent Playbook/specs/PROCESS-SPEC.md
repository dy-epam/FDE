# Process Specification — Gate 3 Pipeline

## Execution pipeline

The orchestrator executes stages in strict order. No skipping permitted.

| Stage | Name | Depends on |
|-------|------|------------|
| 0 | `PRE_FLIGHT_BOOTSTRAP` | — |
| 1 | `REFINE_PROBLEM_FRAMING` | Stage 0 |
| 2 | `REFINE_INTAKE_SCOPE` | Stage 0 |
| 3 | `REFINE_ARCHITECTURE` | Stages 1, 2 |
| 4 | `GENERATE_CAPABILITY_SPECS` | Stage 3 |
| 5 | `FORMAT_BUILD_LOOP_RESPONSE` | Stage 0 |
| 6 | `GENERATE_CLIENT_FEEDBACK` | Stages 1–4, pushback memo |
| 7 | `GENERATE_VALIDATION_PLAN` | Stages 3, 4 |
| 8 | `GENERATE_REFLECTION` | Stages 1–7 |
| 9 | `PREPARE_SELF_SPEC_TEMPLATE` | Stage 4 |
| 10 | `CONSISTENCY_REVIEW` | All prior stages |
| 11 | `FINAL_QA` | Stage 10 |

## Sequencing rationale

- D1–D3 refine existing drafts incorporating discovery insights and Marcus pushback
- D3 must be stable before D4 — capability specs derive directly from architecture components
- D4 must be stable before D7 — validation plan validates the capability specs
- D5 is independent (Cascade fixture, not MedFlex) — can run early in parallel
- D6 requires both the pushback memo AND refined D1–D3 to respond coherently
- D7 requires architecture + capability specs to define what to validate
- D8 requires all other deliverables to reflect on
- D9 is live-only — only the template and instructions are prepared

## Parallelisation opportunities

Stages 1+2 may run in parallel (independent refinements).
Stage 5 may run in parallel with stages 1–4 (different scenario).
All other stages are sequential.

## Output deliverables

| # | Filename | Source stage |
|---|----------|-------------|
| D1 | `01-problem-framing.md` | Stage 1 |
| D2 | `02-intake-scope.md` | Stage 2 |
| D3 | `03-architecture.md` | Stage 3 |
| D4a | `04a-capability-spec-intake-parser.md` | Stage 4 |
| D4b | `04b-capability-spec-matching-agent.md` | Stage 4 |
| D5 | `05-build-loop-response.md` | Stage 5 |
| D6 | `06-client-feedback.md` | Stage 6 |
| D7 | `07-validation-plan.md` | Stage 7 |
| D8 | `08-reflection.md` | Stage 8 |
| D9 | `09-self-spec-reflection.md` | Stage 9 (template only) |

## Run-meta evidence

All stage outcomes are recorded in:
- `run-meta/orchestration-state.json` — current pipeline state
- `run-meta/orchestration-events.jsonl` — append-only event log

## Failure and retry policy

- On gate failure: log criterion, route to rework, re-run gate
- Maximum 2 automatic retries per stage
- Escalate to operator on 3rd failure
- After escalation resolution, resume from failed stage (not from start)

## Completion criteria

- All 9 deliverables exist in target folder (D9 may be template-only pre-exam)
- All stage gates pass
- Consistency review returns PASS or PASS_WITH_CONDITIONS (conditions documented)
- Every gate decision logged in run-meta
- No stage attempted out of order after a failure
- Shared glossary exists and is referenced by both D4a and D4b
