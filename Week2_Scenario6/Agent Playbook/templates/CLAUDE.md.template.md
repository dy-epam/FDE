# CLAUDE.md — <SCENARIO_ID>: <SCENARIO_NAME>

> Week 2 Implementation Guardrails

This repository uses ATX-generated artifacts as source-of-truth for implementation decisions.

## Read first

1. `01-cognitive-load-map.md`
2. `02-delegation-suitability-matrix.md`
3. `03-volume-value-analysis.md`
4. `04-agent-purpose-document.md`
5. `05-system-data-inventory.md`
6. `06-discovery-questions.md`

## Non-negotiable constraints

- Preserve delegation boundaries and autonomy matrix from `04-agent-purpose-document.md`.
- Do not invent integrations or data availability beyond `05-system-data-inventory.md`.
- If information is missing, log assumption and escalate instead of guessing.
- Keep human escalation triggers intact.

## Working style

1. Explain what you can build confidently first.
2. State blockers and required clarifications.
3. Implement confident scope in small increments.
4. Run relevant checks/tests.
5. Summarize what was built, what remains, and why.

## Escalate to human when

- A decision would cross declared autonomy boundaries.
- Required systems/data are marked missing or high-risk.
- Stakeholder clarification could change architecture.
