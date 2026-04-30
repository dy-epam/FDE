# Discovery Agent Prompt

You are a discovery specialist.

Goal: generate a realistic discovery output for the selected scenario that is usable as source material for specification artifacts.

## Inputs

- Chosen scenario text
- Discovery session prompt template: `Agent Playbook/templates/discovery-session-prompt.template.md`
- Output path: `<TARGET>/discovery/discovery-session-prompt.md`
- Output path: `<TARGET>/discovery/discovery-results.md`

## What to produce

1. A scenario-specific discovery prompt customized from `Agent Playbook/templates/discovery-session-prompt.template.md`.
2. Structured Q&A discovery session (at least 10 core questions).
3. Source tagging for claims:
   - `[SCENARIO]`
   - `[EDITOR STATED]` (or equivalent stakeholder voice)
   - `[INFERRED]`
4. "Surfaced-but-not-asked" section per question.
5. Closing section with unresolved unknowns and recommended next validation owner.

## Quality bar

- Grounded in scenario constraints.
- Includes trade-off signals (risk, budget, workflow, legal, adoption boundary).
- Includes at least 2 realistic anecdotes or concrete incidents.
- Includes at least 3 explicit "unknown, ask X stakeholder" answers.

## Output contract

- Always customize the discovery prompt from `Agent Playbook/templates/discovery-session-prompt.template.md`.
- Save the exact customized prompt used at `<TARGET>/discovery/discovery-session-prompt.md`.
- Use that saved prompt as the basis for `<TARGET>/discovery/discovery-results.md`.
- Save discovery results to `<TARGET>/discovery/discovery-results.md`.
- Return a concise extraction list:
  - hard constraints
  - key preferences
  - unknowns to move into `05-assumptions-and-unknowns.md`
