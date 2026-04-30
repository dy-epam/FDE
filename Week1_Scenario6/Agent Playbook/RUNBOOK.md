# RUNBOOK - Operator Guide

Use this file as the human operator guide. The executable orchestration contract lives in `prompts/00-orchestrator-master-prompt.md`; detailed process rules live in `specs/*`.

## Source Files

- Super-agent entry point: `prompts/00-orchestrator-master-prompt.md`
- Process contract: `specs/PROCESS-SPEC.md`
- Artifact requirements: `specs/ARTIFACT-SPEC.md`
- Scenario input contract: `specs/SCENARIO-INPUT-SPEC.md`
- Pass/fail gates: `specs/GATE-CHECKS.md`

## Start A Run

1. Choose `TARGET_FOLDER` (example: `Week1_Scenario7`).
2. Provide one scenario input:
   - `SCENARIO_TEXT`, or
   - `SCENARIO_FILE_PATH`
3. Optionally provide `SCENARIO_ID` and `SCENARIO_NAME`.
4. Start a Cursor agent with `prompts/00-orchestrator-master-prompt.md` and pass the runtime inputs above.

The super-agent is responsible for bootstrap, stage execution, gate checks, retries, and final QA.

## Operator Responsibilities

- Confirm or provide missing runtime inputs when asked.
- Resolve explicit escalations from the super-agent, especially:
  - resume existing run vs start new run vs abort;
  - third failure after automatic retries;
  - ambiguous scenario input;
  - business/product decisions that specs cannot infer.
- Do not manually create or edit generated artifacts unless the super-agent asks for targeted human input.

## Run Evidence

Check `<TARGET_FOLDER>/run-meta/` for execution evidence:

- `orchestration-state.json` - shared run state and gate decisions.
- `orchestration-events.jsonl` - append-only event log for stage attempts, gates, retries, and escalations.
- Future run history should also live under `run-meta/`.

The run is acceptable only if the super-agent reports completion and the final pass conditions in `specs/GATE-CHECKS.md` are satisfied.

## Troubleshooting

- If pre-flight fails, inspect `<TARGET_FOLDER>/run-meta/orchestration-state.json` and `orchestration-events.jsonl`.
- If a gate fails, ask the super-agent for the exact failed criteria and targeted rework stage.
- If a run is interrupted, restart with the same `TARGET_FOLDER`; the super-agent should inspect `run-meta/` and ask whether to resume, start new, or abort.
