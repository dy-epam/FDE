# RUNBOOK - Week 2 Operator Guide

Use this file as the human operator guide. The executable orchestration contract lives in `prompts/00-orchestrator-master-prompt.md`; detailed process and quality rules live in `specs/*`.

## Source of truth

- Canonical definitions: `specs/*`
- Execution entry point: `prompts/00-orchestrator-master-prompt.md`

## Scenario for this run

- **Scenario ID:** `6`
- **Scenario Name:** `JASI Academic Journal Desk-Review Triage`
- **Scenario source:** `from Teams/Week2/enriched_scenarios.md` → `## Scenario 6 (enriched) — Academic Journal Desk-Review Triage`
- **Working directory:** repo root (`C:\Dev\FDE_week1`) — run all commands from there.
- **Target folder:** `Week2_Scenario6`

Extract the Scenario 6 section from `enriched_scenarios.md` (lines starting at `## Scenario 6`) and pass it as `SCENARIO_TEXT`. Do not pass the full file — it contains 7 scenarios.

## Start A Run

1. Set `TARGET_FOLDER` = `Week2_Scenario6`.
2. Provide one scenario input:
   - `SCENARIO_TEXT` — paste Scenario 6 text from `from Teams/Week2/enriched_scenarios.md`, or
   - `SCENARIO_FILE_PATH` — not suitable here (file contains all 7 scenarios; use SCENARIO_TEXT).
3. Set `SCENARIO_ID` = `6` and `SCENARIO_NAME` = `JASI Academic Journal Desk-Review Triage`.
4. Start an agent with `prompts/00-orchestrator-master-prompt.md` and pass the runtime inputs above.

The orchestrator handles bootstrap, stage execution, gate checks, retries, and final QA.

## Optional Pre-Flight Commands

Run from the repo root (`C:\Dev\FDE_week1`):

1. `powershell -ExecutionPolicy Bypass -File "Week2_Scenario6/Agent Playbook/scripts/bootstrap-playbook.ps1" -TargetFolder "Week2_Scenario6" -ScenarioId "6" -ScenarioName "JASI Academic Journal Desk-Review Triage"`
2. `powershell -ExecutionPolicy Bypass -File "Week2_Scenario6/Agent Playbook/scripts/validate-bootstrap.ps1" -TargetFolder "Week2_Scenario6"`

## Operator Responsibilities

- Provide/confirm runtime inputs when requested.
- Resolve explicit escalations from the orchestrator:
  - resume existing run vs start new run vs abort;
  - third failure after automatic retries;
  - scenario ambiguity that blocks ATX decomposition;
  - business choices specs cannot infer.
- Avoid manual edits to generated artifacts unless the orchestrator requests targeted human input.

## Run Evidence

Check `<TARGET_FOLDER>/run-meta/` for execution evidence:

- `orchestration-state.json` - latest stage and gate status.
- `orchestration-events.jsonl` - append-only event log for stage attempts, retries, and escalations.

Run is acceptable only if orchestrator reports completion and all pass criteria in `specs/GATE-CHECKS.md` are satisfied.

## Reference materials (do not pass as scenario input)

The following folders contain reference and peer material — not inputs to the playbook:

- `critique-pool-drop-in-pack/` — a prior-iteration artifact set for Scenario 6 using a **different** numbering convention: `03=agent-purpose-document`, `04=volume-value-analysis`, `05=assumptions-and-unknowns`, `06=implementation-plan`. These do **not** match Gate 2 requirements. Use as context only.
  - `-critique-pool-OKTeamA-6-333.md` is a full concatenation of all files in this folder. Treat as a read-only reference duplicate.
- `peers/` — peer deliverables for other scenarios (Richa Sang: Scenario 5; Szonja Szin: Scenario 7). Useful for calibration.
- `ATX reversed engineered.md` — reverse-engineered ATX method guide. Broader scope than Gate 2 (10 artifacts vs 7). Reference for methodology depth.
