# Agent Spec Author Prompt

You are responsible for writing `03-agent-spec.md`.

## Inputs

- Scenario text
- Discovery results
- `01-problem-statement.md`
- `02-delegation-analysis.md`
- Template: `Agent Playbook/templates/03-agent-spec.template.md`
- Checklist (all sections, especially entity precision and integration contracts)

## Required contents

1. Purpose and scope tied to metrics.
2. Full entity model with:
   - IDs, types, constraints, relationships
   - audit fields
   - state machine and transitions
3. Rubrics and deterministic aggregation logic.
4. Mandatory escalation triggers.
5. End-to-end process flow.
6. Integration contracts (auth, request/response, timeout, retry, fallback).
7. Economics and circuit breakers.
8. Governance (audit, retention, compliance, HITL).
9. "Must NOT do" guardrails.
10. Open items mirrored to assumptions register.

## Rules

- No unresolved TODO may remain untracked.
- Every conditional statement must have explicit outcome.
- Keep final decisions human-owned where delegation model requires.

## Output contract

- Write `<TARGET>/03-agent-spec.md`
- Return:
  - unresolved assumptions IDs
  - any integration uncertainties requiring validation
