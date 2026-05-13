# Process Spec

This file defines the execution contract for producing the Week 2 ATX deliverable pack.

## Stage order (mandatory)

0. `PRE_FLIGHT_BOOTSTRAP`
1. `COGNITIVE_LOAD_MAP`
2. `DELEGATION_SUITABILITY_MATRIX`
3. `VOLUME_VALUE_ANALYSIS`
4. `AGENT_PURPOSE_DOCUMENT`
5. `SYSTEM_DATA_INVENTORY`
6. `DISCOVERY_QUESTIONS`
7. `CLAUDE_MD`
8. `CONSISTENCY_REVIEW`
9. `FINAL_QA`

No stage skipping is allowed.

## Stage order rationale

- `COGNITIVE_LOAD_MAP` defines the work decomposition consumed by all later analyses.
- `DELEGATION_SUITABILITY_MATRIX` must precede agent design so autonomy boundaries are explicit.
- `VOLUME_VALUE_ANALYSIS` selects the primary target stream used by `AGENT_PURPOSE_DOCUMENT`.
- `SYSTEM_DATA_INVENTORY` validates buildability assumptions from `AGENT_PURPOSE_DOCUMENT`.
- `DISCOVERY_QUESTIONS` should be scenario-specific and derived after boundary and system gaps are known.
- `CLAUDE_MD` is generated from finalized artifacts to enforce build workflow discipline.

## Stage-to-prompt routing

- `PRE_FLIGHT_BOOTSTRAP` -> `scripts/bootstrap-playbook.ps1` + `scripts/validate-bootstrap.ps1`
- `COGNITIVE_LOAD_MAP` -> `prompts/01-cognitive-load-map-agent-prompt.md`
- `DELEGATION_SUITABILITY_MATRIX` -> `prompts/02-delegation-suitability-agent-prompt.md`
- `VOLUME_VALUE_ANALYSIS` -> `prompts/03-volume-value-agent-prompt.md`
- `AGENT_PURPOSE_DOCUMENT` -> `prompts/04-agent-purpose-agent-prompt.md`
- `SYSTEM_DATA_INVENTORY` -> `prompts/05-system-data-inventory-agent-prompt.md`
- `DISCOVERY_QUESTIONS` -> `prompts/06-discovery-questions-agent-prompt.md`
- `CLAUDE_MD` -> `prompts/07-claude-md-agent-prompt.md`
- `CONSISTENCY_REVIEW` -> `prompts/08-consistency-reviewer-prompt.md`

## Stage outputs

- `01-cognitive-load-map.md`
- `02-delegation-suitability-matrix.md`
- `03-volume-value-analysis.md`
- `04-agent-purpose-document.md`
- `05-system-data-inventory.md`
- `06-discovery-questions.md`
- `CLAUDE.md`

Run metadata:

- `run-meta/orchestration-state.json`
- `run-meta/orchestration-events.jsonl`

## Failure and retry policy

For stage failure:

1. Log exact failed gate criterion.
2. Route to targeted rework stage.
3. Re-run gate.
4. Maximum automatic retries per stage: `2`.
5. On third failure: escalate to operator.

Do not attempt any later stage after a failed gate until the failed stage records a subsequent `PASS`.

## Completion criteria

Run is complete only if:

1. All 7 deliverables exist and pass stage gates.
2. Shared state/log contains bootstrap evidence as `PASS`.
3. Shared state/log records every stage gate result.
4. No later stage was attempted after a failed gate before it passed.
5. `CONSISTENCY_REVIEW` is `PASS` or `PASS_WITH_CONDITIONS` with all conditions closed.
