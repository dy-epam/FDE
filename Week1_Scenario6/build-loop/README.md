# Closed Build-Loop Log

Per `README-Participants-Intro-Week1.md` §The closed build loop, every participant must complete **at least one** full closed loop against their chosen scenario between Virtual Monday and end-of-day Virtual Thursday.

The loop:

1. Draft a spec for one feature or capability
2. Hand it to Claude Code — let it build
3. Review the output; identify at least one gap between what you asked for and what got built
4. Diagnose the gap using `spec-ambiguity-vs-builder-mistakes.md`:
   - **Category 1 — Spec Ambiguity** (you own the fix; rewrite the spec)
   - **Category 2 — Builder Misread** (builder owns the fix; re-prompt with the section highlighted)
   - **Category 3 — Test Problem** (validation owns the fix)
   - **Category 4 — Design Gap** (spec was silent on something obviously needed; add it)
5. Apply the fix to the root cause
6. Re-run and verify the fix actually closed the gap

---

## Target capability for iteration 1

**Scope-fit scorer** — full definition in `03-agent-spec.md §3.1` and anchored by `[05 Q7 / A3]`. Picked because:

- Narrowest of the five rubrics (tight input surface: title + abstract + introduction + journal corpus)
- Most testable (score 1–5 + sub-scores + evidence citations; EIC gave anchor cases in Q7)
- A gap here exercises the broader `Rubric` + `AIRun` + confidence-emission contract and de-risks the other four criteria by reuse
- Plays directly against validation scenario S1 (happy path) and E1 (non-English) from `04-validation-design.md`

Planned iteration-2+: novelty scorer (where the prize-paper failure mode lives), then full aggregation rule table, then the two multi-section rubrics (methodology, baseline quality).

---

## Folder layout

Each iteration lives in its own folder:

```
build-loop/
  iteration-1/
    prompt.md      # the spec handed to Claude Code (standalone, no pack-loading required)
    output.md      # what Claude Code produced (code + commentary)
    diagnosis.md   # gap(s) identified + category per the spec-ambiguity-vs-builder-mistakes taxonomy
    fix.md         # what was changed, where, and re-run evidence
  iteration-2/
    ...
```

## Iteration log

| # | Date | Capability | Gap category | Fix location | Status |
|---|------|-----------|---------------|--------------|--------|
| 1 | 2026-04-23 | Scope-fit scorer | 1 (spec ambiguity) + 3 (S2 test expectation) | `build-loop/iteration-1/prompt.md` (§2.4, §5 step 3, §6.2); `tests/test_scorer.py` (S2) | closed — 24/24 tests pass |

---

## How to run iteration 1

1. Open a fresh Claude Code session in this folder.
2. Hand it `iteration-1/prompt.md` as the task description. **Do not** let it load the full spec pack — the prompt is deliberately self-contained so that gaps in the prompt are visible, not papered over by the pack.
3. Save Claude Code's output (code + commentary) to `iteration-1/output.md`.
4. Run the provided acceptance tests (see prompt §6). Record outcomes in `output.md`.
5. Identify ≥ 1 gap between ask and output. Classify per `spec-ambiguity-vs-builder-mistakes.md`. Write `diagnosis.md`.
6. Apply the fix **at the root cause**:
   - Category 1 (spec ambiguity) → edit `prompt.md` and/or `03-agent-spec.md` §3.1
   - Category 2 (builder misread) → re-prompt Claude Code highlighting the missed section
   - Category 3 (test problem) → fix acceptance test in `prompt.md §6`
   - Category 4 (design gap) → add the missing rule to `03-agent-spec.md`, `05-assumptions-and-unknowns.md`, and `prompt.md`
7. Re-run. Record in `fix.md`.
8. Update the log table above with date, gap category, fix location, status.
