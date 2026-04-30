# Process Spec

This file defines the execution contract for producing the artifact pack.

## Stage order (mandatory)

0. `PRE_FLIGHT_BOOTSTRAP`
1. `DISCOVERY`
2. `PROBLEM_STATEMENT`
3. `DELEGATION_ANALYSIS`
4. `AGENT_SPEC`
5. `VALIDATION_DESIGN`
6. `ASSUMPTIONS_FINALIZE`
7. `CONSISTENCY_REVIEW`
8. `IMPLEMENTATION_PLAN`
9. `BUILD_LOOP_ITERATION_1`
10. `FINAL_QA`

No stage skipping is allowed.

## Stage order rationale

- `DISCOVERY` precedes artifacts because it supplies scenario-grounded constraints and unknowns.
- `PROBLEM_STATEMENT` and `DELEGATION_ANALYSIS` precede `AGENT_SPEC` because agent design depends on business goals and human/agent boundaries.
- `VALIDATION_DESIGN` follows `AGENT_SPEC` because tests need concrete entities, states, and decision logic.
- `ASSUMPTIONS_FINALIZE` follows validation design because open risks from `01-04` must be consolidated before review.
- `CONSISTENCY_REVIEW` precedes `IMPLEMENTATION_PLAN` so implementation planning starts from a coherent artifact pack.
- `BUILD_LOOP_ITERATION_1` follows `IMPLEMENTATION_PLAN` and must build the first selected feature/slice from that plan.

## Shared run state and log

The orchestrator records all stage attempts, gate results, retries, escalations, and final status in:

- `run-meta/orchestration-state.json` - current checkpoint and latest gate state.
- `run-meta/orchestration-events.jsonl` - append-only event history.

No stage should use a separate gate report file as the source of truth.

## Stage-to-prompt routing

- `PRE_FLIGHT_BOOTSTRAP` -> `Agent Playbook/scripts/bootstrap-playbook.ps1` + `Agent Playbook/scripts/validate-bootstrap.ps1`
- `DISCOVERY` -> `prompts/01-discovery-agent-prompt.md`
- `PROBLEM_STATEMENT` -> `prompts/02-problem-statement-agent-prompt.md`
- `DELEGATION_ANALYSIS` -> `prompts/03-delegation-analysis-agent-prompt.md`
- `AGENT_SPEC` -> `prompts/04-agent-spec-agent-prompt.md`
- `VALIDATION_DESIGN` -> `prompts/05-validation-design-agent-prompt.md`
- `ASSUMPTIONS_FINALIZE` -> `prompts/06-assumptions-agent-prompt.md`
- `CONSISTENCY_REVIEW` -> `prompts/07-consistency-reviewer-prompt.md`
- `IMPLEMENTATION_PLAN` -> `prompts/08-implementation-plan-agent-prompt.md`
- `BUILD_LOOP_ITERATION_1` -> `prompts/09-build-loop-agent-prompt.md`

## Stage outputs

### Pre-flight bootstrap output

- `run-meta/orchestration-state.json` contains `PRE_FLIGHT_BOOTSTRAP` gate result.
- `run-meta/orchestration-events.jsonl` contains the bootstrap attempt event.

### Core artifacts

- `01-problem-statement.md`
- `02-delegation-analysis.md`
- `03-agent-spec.md`
- `04-validation-design.md`
- `05-assumptions-and-unknowns.md`
- `06-implementation-plan.md`

### Discovery output

- `discovery/discovery-session-prompt.md` (customized from `templates/discovery-session-prompt.template.md`)
- `discovery/discovery-results.md`

### Build-loop iteration output

For each build-loop iteration, outputs live under `build-loop/iteration-<k>/` where `<k>` is `1`, `2`, `3`, ... (one folder per iteration). The first playbook build-loop stage uses `iteration-1`; later stages use the next free index.

- `build-loop/iteration-<k>/prompt.md` — **only** canonical build prompt for Codemie (no duplicate under `src/`)
- `build-loop/iteration-<k>/output.md`
- `build-loop/iteration-<k>/diagnosis.md`
- `build-loop/iteration-<k>/fix.md`
- Real execution evidence inside `output.md` (commands, exit codes, outputs)

Pre-flight bootstrap creates `build-loop/iteration-1/`; the orchestrator must create additional `iteration-<k>/` folders when running further build-loop iterations.

Before invoking the Codemie Claude coding agent for a build-loop iteration, the orchestrator writes or refreshes **`CLAUDE.md`** at the target pack root from `Agent Playbook/templates/CLAUDE.md.template.md` (links to core artifacts; no long content duplication). The headless Codemie invocation should use settings that load this file (for example, **not** `--bare` when using `run-codemie-claude-template.ps1` with `-NoBare`).

## Failure and retry policy

For any stage failure:

1. Log explicit failed gate.
2. Route to targeted rework stage only.
3. Re-run gate.
4. Max automatic retries per stage: `2`.
5. On third failure: escalate to human approval.

The orchestrator must not attempt any later stage after a `FAIL` until the failed stage records a subsequent `PASS`.

## Completion criteria

Run is complete only if:

1. All six artifacts exist and pass gates.
2. Shared run state/log records bootstrap evidence as `PASS`.
3. Shared run state/log records every stage gate result.
4. Shared run log has no later-stage attempt after a failed gate before that failed gate is rerun to `PASS`.
5. Consistency review is `PASS` or `PASS_WITH_CONDITIONS` with all conditions closed.
6. Implementation plan exists and maps features to build-loop order.
7. Build-loop iteration is closed with rerun evidence.
8. No untracked unresolved TODO remains in core artifacts.
9. Build-loop evidence is based on real execution, not simulated artifacts.
