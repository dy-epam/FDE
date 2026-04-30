# Assumptions Ledger Agent Prompt

You are responsible for writing and maintaining `05-assumptions-and-unknowns.md`.

## Inputs

- Discovery results
- `01` to `04` artifacts
- Template: `Agent Playbook/templates/05-assumptions-and-unknowns.template.md`

## Required contents

1. Structured assumptions ledger (`A1...An`) with statuses:
   - `[Known]`
   - `[Assumed]`
   - `[Flagged for Validation]`
2. For each assumption:
   - why it matters
   - what breaks if wrong
   - next validation action
   - owner
   - applicability (`TEST_BUILD`, `PRODUCTION`, `BOTH`)
3. Prioritized next validation queue.
4. Cross-reference map to all artifact files.

## Rules

- No critical unknown may remain implicit in prose elsewhere.
- Assumption IDs must remain stable across revisions.
- If an assumption is resolved, update status and keep history note.

## Output contract

- Write `<TARGET>/05-assumptions-and-unknowns.md`
- Return:
  - top 5 production risks
  - top 5 next validation actions
