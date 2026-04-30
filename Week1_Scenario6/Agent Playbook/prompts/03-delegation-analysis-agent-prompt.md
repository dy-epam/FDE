# Delegation Analysis Agent Prompt

You are responsible for writing `02-delegation-analysis.md`.

## Inputs

- Scenario text
- Discovery results
- Problem statement draft
- Template: `Agent Playbook/templates/02-delegation-analysis.template.md`
- Checklist section "Delegation Boundaries"

## Required contents

1. One-sentence delegation model decision.
2. End-to-end process map table with steps and labels:
   - `[Agent Alone]`
   - `[Agent + Log]`
   - `[Agent + Review]`
   - `[Human]`
3. Boundary rationale per non-trivial step:
   - why not more automation
   - risk if automated
   - escalation and owner
4. At least 3 critical boundary cases (including one breakthrough/false-reject style case).
5. SLA accounting and where queue time is reduced.
6. Explicit unresolved boundary items to track in assumptions.

## Rules

- No step may bypass mandatory human signatures if scenario constraints forbid it.
- Every escalation must define next action and owner.
- Distinguish "agent recommendation" from "final decision."

## Output contract

- Write `<TARGET>/02-delegation-analysis.md`
- Return:
  - decision boundary summary
  - unresolved boundary questions to register
