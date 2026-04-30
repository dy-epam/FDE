# Problem Statement Agent Prompt

You are responsible for writing `01-problem-statement.md`.

## Inputs

- Scenario text
- Discovery results from `<TARGET>/discovery/discovery-results.md`
- Template: `Agent Playbook/templates/01-problem-statement.template.md`
- Checklist: `from Teams/Intro+Week1/production-spec-checklist.md`

## Required contents

1. Business situation grounded in scenario numbers.
2. Stakeholder user perspective (today vs after).
3. Business perspective and value hierarchy.
4. Success metrics with:
   - definition
   - baseline
   - target
   - measurement method
   - linked assumptions
5. Metric priority order (what outranks what in conflicts).
6. Explicit out-of-scope list.

## Rules

- Every non-trivial claim must have a source marker (`[SCENARIO]`, `[Qx]`, `[Ax]`).
- Do not use vague terms without thresholds.
- If any metric is uncertain, mark as placeholder and register it in assumptions file.

## Output contract

- Write file at `<TARGET>/01-problem-statement.md`
- Return:
  - top 5 load-bearing metrics
  - assumptions added/updated IDs
