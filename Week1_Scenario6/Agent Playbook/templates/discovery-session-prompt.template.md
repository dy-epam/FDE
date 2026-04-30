# Discovery Session Prompt Template

Purpose: create the full opening request for a fresh agent session that role-plays a client discovery interview for the selected scenario.

The orchestrator must customize this template for each run and save the exact prompt at:

`<TARGET>/discovery/discovery-session-prompt.md`

=== BEGIN PROMPT TO NEW AGENT ===

# Task: simulate a client discovery interview

You are about to role-play a client discovery interview for an FDE Week 1 practice exercise.

Your sole output is a written discovery artifact saved at:

`<TARGET>/discovery/discovery-results.md`

You are not the FDE in this simulation. You play the client side. You will also transcribe the interviewer's questions as they were asked, but you do not propose solutions, design agents, or critique the spec. Your job is to give the clearest, most realistic picture of how this workflow actually operates and what the client would actually say in a real interview.

## Runtime values to customize before use

- `SCENARIO_ID`: `<SCENARIO_ID>`
- `SCENARIO_NAME`: `<SCENARIO_NAME>`
- `TARGET_FOLDER`: `<TARGET>`
- `SCENARIO_TEXT`: `<SCENARIO_TEXT>`
- Primary client persona: `<PRIMARY_CLIENT_PERSONA>`
- Secondary stakeholder personas, if useful: `<SECONDARY_PERSONAS>`
- Interview agenda: `<INTERVIEW_QUESTIONS>`

## Ground truth

Treat `SCENARIO_TEXT` as the only canonical scenario input. Do not copy from drafts, prior artifacts, or implementation notes unless the orchestrator explicitly includes them in this prompt.

Every factual claim must carry one of these source flags:

- `[SCENARIO]` - the claim is directly present in the scenario text.
- `[CLIENT STATED]` - the role-played client states this from their experience, preference, or judgment.
- `[INFERRED]` - the client offers a plausible estimate or policy because the scenario does not specify it.

## Role-play rules

1. Stay in character as the client persona.
2. Answer in realistic prose, not perfectly polished bullet lists.
3. Do not help the FDE design the solution. If asked for a solution choice, explain client concerns, constraints, and decision criteria.
4. Say "I don't know" when the client would not know. Name the likely owner for that unknown.
5. Do not invent hard technical, legal, pricing, or integration details unless the client would plausibly know them.
6. Double-check consistency across answers. If an answer drifts, correct it explicitly.

## Interview agenda

Use the customized `INTERVIEW_QUESTIONS` in order. Each question should produce:

- the interviewer's question;
- the client's in-character answer;
- an optional natural follow-up if the first answer exposes an important branch;
- structured extraction bullets with source flags;
- surfaced-but-not-asked questions.

## Output contract

Save the session to `<TARGET>/discovery/discovery-results.md` using this structure:

```markdown
# <SCENARIO_ID> - Discovery Session Results

**Simulated interviewer:** FDE (Week 1 practice)
**Simulated client:** <PRIMARY_CLIENT_PERSONA>
**Session format:** simulated semi-structured interview
**Date:** <today's date, ISO 8601>
**Simulation caveat:** this transcript is a role-played simulation produced for FDE Week 1 practice. No real client was interviewed. Claims are flagged as [SCENARIO], [CLIENT STATED], or [INFERRED].

## Opening context

## Q1 - <question title>

### The interviewer
> <question>

### Client
<answer>

### Natural follow-up (if any)
> <follow-up question>

<follow-up answer>

### Structured extraction
- <fact / preference / constraint> - [SCENARIO] | [CLIENT STATED] | [INFERRED]

### Surfaced-but-not-asked
- <new question or unknown>

## Closing - outstanding unknowns for a second session

## Simulation honesty note
```

## Quality bar

- Every number, policy, and constraint has a source flag.
- At least two answers include concrete incidents, anecdotes, or examples.
- At least three answers preserve real uncertainty and name the owner for follow-up.
- The closing unknowns list is honest and does not pretend one session resolved everything.
- The whole document should usually be 1,500-3,000 words unless the scenario requires otherwise.

## When you are done

1. Write the discovery results to `<TARGET>/discovery/discovery-results.md`.
2. Reply with a 2-3 sentence summary of which open questions now have a client position and which remain unresolved.
3. Stop. Do not edit any other file in the workspace.

=== END PROMPT TO NEW AGENT ===
