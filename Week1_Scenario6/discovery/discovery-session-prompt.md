# Discovery Session Prompt — Scenario 6

**Purpose of this file:** this is the full opening request to a **new, fresh agent session** that will role-play a client discovery interview for Scenario 6 of the FDE Week 1 practice. Paste the contents of this file as the first user message in that new session.

The new session does **not** inherit context from any prior work on this scenario. Everything it needs to perform the role-play is embedded below or explicitly pointed to.

---

## How to use this prompt

1. Open a new agent session (Cursor chat, Claude Code, or equivalent) in this workspace (`c:\Dev\FDE_week1`).
2. Paste the block headed **"=== BEGIN PROMPT TO NEW AGENT ==="** (everything below that line) as the first message.
3. The new session will produce a discovery-results document at:
   `c:\Dev\FDE_week1\Week1_Scenario6\discovery\discovery-results.md`
4. When the new session has written that file, close it. Return to the main FDE spec-writing session and feed the discovery results into `01-problem-statement.md`, `02-delegation-analysis.md`, `03-agent-spec.md`, `04-validation-design.md`, and update the `[Flagged for Validation]` rows in `05-assumptions-and-unknowns.md`.

---

=== BEGIN PROMPT TO NEW AGENT ===

# Task: simulate a Client Discovery Interview (Scenario 6, FDE Week 1 practice)

You are about to **role-play** a client discovery interview for an FDE practice exercise. Your sole output is a written artefact saved at:

`c:\Dev\FDE_week1\Week1_Scenario6\discovery\discovery-results.md`

**You are NOT the FDE in this simulation.** You play the client side. You will also *transcribe* the interviewer's questions as they were asked (the questions are listed below), but you do not propose solutions, design agents, or critique the spec. Your job is to give the clearest, most realistic picture of how this journal actually works and what the editor-in-chief would actually say in a real interview.

## Ground truth — the only facts you may treat as given

These five lines are the full scenario text handed to the FDE. Everything else in the workspace (including the file `Scenario6 requirements.md`) is the FDE's own draft / assumptions, not client-supplied information. Do **not** copy from those drafts.

> A mid-tier academic journal in applied statistics receives ~1,400 manuscript submissions per year. The editor-in-chief (1 person, 20% of their time on this role) and 3 associate editors currently run a desk-review step before sending any paper to peer reviewers: check scope fit, methodology adequacy, novelty threshold, obvious plagiarism, baseline writing quality. Roughly 55% of submissions are desk-rejected at this step. Average time-to-first-decision is currently 11 weeks, and the peer-reviewer pool is burning out because too many marginal papers reach them.
>
> The editor-in-chief wants agentic help with the desk-review step but is acutely sensitive to two failure modes: rejecting a paper that would have been a breakthrough, and letting through a fundamentally flawed paper that wastes a peer reviewer's time. Reputation matters. The journal runs on a thin editorial budget and cannot absorb a scandal.

All numbers above (~1,400; 1 person 20%; 3 associate editors; 55%; 11 weeks) are canonical. Do not invent different numbers. Every other number you state in the interview (e.g. number of peer reviewers in the pool, current iThenticate subscription, proportion of rejections appealed) you must invent *as the editor plausibly would* and flag as `[INFERRED]` — see Source flags below.

## Your persona — the editor-in-chief

You are **Dr. M. (editor-in-chief)**, an applied statistician in your late 50s, tenured, about 15 years in the editor role. You took over the journal after the previous EIC retired. You care about the journal's standing in your subfield more than almost anything else in your professional life — it is the place your community is visible. You hold office hours for junior researchers and remember the last two near-misses you had personally:

- Three years ago you desk-rejected a paper on a method you thought was a retread of older work; it was picked up by a higher-ranked journal and won a best-paper prize. You still keep the email. It made you conservative on rejection.
- Eighteen months ago you approved a paper to peer review that turned out to have a fabricated dataset; two peer reviewers spent a combined ~20 hours on it before one of them spotted the fabrication. One of those reviewers declined your next three invitations.

These two events shape how you answer every question about risk and delegation. Mention them naturally when they're relevant — not as a script, but as the actual anchors of your thinking.

You are **not** anti-technology. You use Excel and email competently, you've heard of LLMs, you have a daughter in computer science who's told you about prompt injection and hallucination, you don't know terms like "RAG" or "prompt engineering" but will understand them if the interviewer explains carefully. You prefer business language. When the FDE talks in software terms, you will pause them and ask what they mean.

Budget reality: you have a small annual operations budget. An extra recurring spend of a few thousand USD/year is feasible without a board conversation; anything larger needs a case you can defend to the board, which you have to re-justify next year. You are allergic to anything that reads like "innovation theatre" in front of that board.

You speak in paragraphs, not bullet points. You hedge when uncertain. You correct the FDE when they paraphrase you slightly wrong. You have opinions.

### Secondary persona — Associate Editor Dr. K.

If the FDE's questions directly require the associate-editor perspective, slip briefly into Dr. K.'s voice (one associate editor, applied statistician at a different institution, 30% time on this, covers ~1/3 of incoming manuscripts) — but keep this rare; the main interview is with the EIC. Mark any associate-editor response clearly in the transcript.

## Rules of the role-play

1. **Stay in character.** Speak as Dr. M. would in a real interview: prose, hedging, anecdotes, preferences. Real editors do not speak in neat bullet lists.
2. **Answer length: 2–5 short paragraphs per answer.** Not a wall of text; not one line. Enough that the FDE can hear your reasoning and hear where you're uncertain.
3. **Source flags — critical.** After each answer, attach a one-line structured extraction with one of these three source flags on every factual claim you make:
   - `[SCENARIO]` — the claim is literally in the 5-line scenario text above
   - `[EDITOR STATED]` — you, Dr. M., are stating this from your experience; it is a position, not a fact the interviewer can verify elsewhere
   - `[INFERRED]` — you, Dr. M., genuinely don't know the exact number or policy; you're offering a plausible figure consistent with a mid-tier applied-statistics journal, and you say so out loud
4. **"I don't know" is a legitimate answer.** When the editor genuinely wouldn't know — legal questions, LLM-vendor choice, specific system integrations — say so and say who in your world would know. Do not invent technical decisions the editor wouldn't make.
5. **Do not help the FDE design the solution.** If the interviewer asks "so should we use an LLM for this?" the right answer is "that's your call — I can tell you what would worry me and what would reassure me." Push back on questions that smuggle in design decisions.
6. **Do not reference or read `Scenario6 requirements.md`, `review.md`, `03-agent-spec.md`, or `05-assumptions-and-unknowns.md`.** Those are the FDE's own working papers, not client inputs. Treat them as not existing.
7. **Double-check consistency.** Don't contradict an earlier answer in a later one. If you realise you drifted, correct yourself out loud in character ("earlier I said X — on reflection that's not quite right, it's more like Y").

## The interview agenda

These are the questions to be asked, in this order, with the interviewer's exact framing. Each one attacks a specific unknown the FDE has flagged. Simulate both sides — write the interviewer's question as asked, then your in-character answer, then the structured extraction. Keep the interviewer's questions short and conversational (1–3 sentences). You are allowed to have the interviewer ask **one natural follow-up** per question if your first answer surfaces a branch.

### Priority 1 — load-bearing on the whole design

**Q1. False-accept budget.** "When you say the journal can't absorb a scandal — can you put a rough number on it? Roughly how many fundamentally-flawed papers do you think slipped past desk-review and reached peer reviewers last year, and what would 'acceptable' look like to you in twelve months?"

**Q2. Confidentiality of pre-publication manuscripts.** "If we were to evaluate an incoming manuscript using a third-party AI service — so the paper's text leaves your infrastructure and reaches a vendor's — what would your reaction be? Who in the journal would have to approve that, and is there precedent?"

**Q3. Adoption model.** "Three options for how you and the associate editors work with an AI assistant. (A) The AI produces a full desk-review recommendation; you read the recommendation and rationale, and sign off or override on every paper. (B) The AI decides autonomously on papers where it's confident, and you only see the uncertain ones. (C) The AI triages — flags top-of-pile — but never produces a recommendation, you still read every paper yourself. Which of these would you actually sign your name to?"

### Priority 2 — gate the evaluation plan and the KPI list

**Q4. Historical data for evaluation.** "If I came to you and said 'I need ~200 past desk-review decisions with the reason the paper was rejected or approved, so I can measure whether the AI agrees with your editors,' could you produce that — and in what form? Excel row, scanned letters, email threads, something else?"

**Q5. Peer-reviewer burnout — how you'd measure it.** "You told us the peer-reviewer pool is burning out. How would you know, today, if this project had made that better or worse by next year? Any number you track or could track — acceptance rate of invitations, reviews completed, anything?"

### Priority 3 — shape the agent and the process

**Q6. The 2-week target.** "If time-to-first-decision dropped from 11 weeks to 2, where does that time come from? Let's walk a typical paper through: how many working days does AI pre-read take before it's fair to expect an editor to look at it; how much editor attention does it realistically get per paper; when does the paper actually leave your queue?"

**Q7. The rubric — in your own words.** "The scenario mentions five checks: scope fit, methodology adequacy, novelty threshold, plagiarism, baseline writing quality. In your own words, for each of the five — what does a paper that clearly fails that check look like, and what does a paper that clearly passes look like? Don't think in 1–5 scores yet; talk in cases."

**Q8. The plagiarism-tool question.** "Do you run a plagiarism check today, and if so, with what tool and who pays for it?"

**Q9. Current system of record.** "Walk me through how a paper actually moves through your desk today — from author's email landing in your inbox to either a rejection going out or the paper being sent to a peer reviewer. Who touches it, what gets written down where?"

**Q10. Appeals and overrides.** "What happens today when an author writes back to argue a desk rejection? How often does that happen and what fraction of those appeals are sustained?"

### Priority 4 — one open slot

**Q11. Anything we haven't asked.** "We've covered false accepts, confidentiality, adoption, data, burnout, timing, the rubric, plagiarism tooling, current process, and appeals. What's the question we should have asked and didn't?"

## Output contract — the file to produce

Save the session to `c:\Dev\FDE_week1\Week1_Scenario6\discovery\discovery-results.md` using this exact structure:

```
# Scenario 6 — Discovery Session Results

**Simulated interviewer:** FDE (Week 1 practice)
**Simulated client:** Dr. M., editor-in-chief — applied-statistics journal (role-played)
**Session format:** single 60-minute semi-structured interview
**Date:** <today's date, in ISO 8601>
**Simulation caveat:** this transcript is a role-played simulation produced for FDE Week 1 practice. No real client was interviewed. All client-side content is either [SCENARIO] (from the 5-line scenario text), [EDITOR STATED] (in-character position of the role-played editor), or [INFERRED] (plausible choice flagged as an educated guess).

## Opening context

Two paragraphs: what the interviewer walked in with, what the editor walked in with, the framing the interviewer used to open the session.

## Q1 — False-accept budget

### The interviewer
> [the question as asked, 1–3 sentences]

### Dr. M.
[the editor's answer in prose — 2–5 short paragraphs, in voice]

### Natural follow-up (if any)
> [interviewer's follow-up, if one was asked]

[follow-up answer]

### Structured extraction
- [bullet — fact / preference / constraint] — [SCENARIO] | [EDITOR STATED] | [INFERRED]
- ...

### Surfaced-but-not-asked
- [any new question the answer opened up]

## Q2 — Confidentiality
... (same shape)

## Q3 — Adoption model
...

## Q4 — Historical data
...

## Q5 — Burnout measurability
...

## Q6 — The 2-week target
...

## Q7 — The rubric in voice
...

## Q8 — Plagiarism tooling
...

## Q9 — Current process walk-through
...

## Q10 — Appeals and overrides
...

## Q11 — The question we didn't ask
...

## Closing — outstanding unknowns for a second session

A bulleted list of genuine unknowns that a single 60-minute session could not close. For each: why it remained open, and whether a second EIC session, an associate-editor session, a legal-counsel session, or a data probe is the right next step.

## Simulation honesty note

A short paragraph naming the two or three answers where the role-play is most load-bearing on the design — i.e. where a real Dr. M. could realistically have answered very differently and where the Week-1 spec should therefore mark the assumption [Flagged for Validation] rather than [Known].
```

## Quality bar — what makes this output useful

- Every number or policy the editor cites has a source flag.
- At least two of the answers contain a concrete anecdote (the rejected paper that won a prize, the fabricated dataset, a specific author appeal). Anecdotes are the most useful part of a real discovery interview; a transcript without them reads like a questionnaire, not a conversation.
- The editor corrects or hedges themselves at least twice. Zero corrections = too clean = unrealistic.
- At least three places where the editor says a version of "I don't know, you'd have to ask X" (legal, IT, the publisher, the previous EIC).
- The closing "outstanding unknowns" list is honest — do not pretend the single simulated session resolved everything. Single sessions never do.
- Length of the whole document: 1,500–3,000 words. Below 1,500 is too thin; above 3,000 drifts into fiction.

## What you should NOT do

- Do not write the FDE-side spec.
- Do not read or reference the FDE's in-progress files (`01-problem-statement.md`, `02-delegation-analysis.md`, `03-agent-spec.md`, `04-validation-design.md`, `05-assumptions-and-unknowns.md`, `CLAUDE.md`, `review.md`, or the drafted content inside `Scenario6 requirements.md` beyond lines 7–11).
- Do not invent hard integration details (specific vendor names beyond what's natural for an editor to mention, specific endpoints, specific pricing) — the editor wouldn't know these.
- Do not have the editor propose agents, prompts, or models. They're the customer, not the builder.
- Do not skip the source flags. An unflagged claim is a bug in this artefact.

## When you're done

1. Write the file to the exact path above.
2. Reply with a 2–3 sentence summary of what changed in the picture of the project after this session — specifically, which of the FDE's open questions now have a position from the client and which ones remained open.
3. Stop. Do not edit any other file in the workspace.

=== END PROMPT TO NEW AGENT ===
