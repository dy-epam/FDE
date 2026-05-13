# Closed Build-Loop Log

Per `README-Participants-Week2.md` §The closed build loop, this week's loop uses the **Agent Purpose Document** as the build input (not a traditional capability spec). The loop is otherwise identical to Week 1.

The loop:

1. Hand the Agent Purpose Document to Claude Code — let it build from it alone
2. Review three outputs: what it built, what questions it asked (gaps), what it said it couldn't build (delegation boundary or blockers)
3. Diagnose each gap using `spec-ambiguity-vs-builder-mistakes.md` plus the Week 2 addition: **Category 5 — Delegation Boundary Gap** (builder cannot determine autonomy level from the document alone)
4. Apply the fix at root cause — good revisions touch the **autonomy matrix** or **escalation triggers**, not just the purpose statement
5. Re-run and verify the fix actually closed the gap

---

## Target capability for iteration 1

**Apex ETA Lookup Agent — full Wave 1 pipeline** (A1–A5, A8, A9) built from `04-agent-purpose-document.md` alone.

Picked because:
- Wave 1 activities (A1–A5, A8, A9) are the primary gate between discovery blockers and production value
- A5 approval gate is the most consequential delegation boundary — the "Approved to send: YES/NO" non-nullable field is a hard constraint that must be validated
- A4 classification logic (STANDARD / EXCEPTION) and the ET-04 keyword scan are testable without any live system access
- Wave 2 (A6/A7 GPS) is gated on discovery Q1 — stub pattern confirms the architecture is ready to receive the real implementation once unblocked

Planned iteration 2: build against real Salesforce CRM field schema once Discovery Q1 and CRM access review are complete; replace `FixtureCrmClient` with `SalesforceCrmClient`; validate A4 exception_flags taxonomy against live delivery_status values.

---

## Folder layout

Each iteration lives in its own folder:

```
build-loop/
  README.md           ← this file — iteration log
  iteration-1/
    prompt.md         # the Agent Purpose Document handed to Claude Code (self-contained)
    output.md         # what Claude Code produced (deliverables, test results, ambiguities)
    diagnosis.md      # gaps identified + category per spec-ambiguity-vs-builder-mistakes taxonomy
    fix.md            # changes made, where, and re-run evidence
  iteration-2/
    ...
```

---

## Iteration log

| # | Date | Build input | Gaps found | Gap categories | Fix location | Status |
|---|------|------------|------------|----------------|--------------|--------|
| 1 | 2026-05-06 | `04-agent-purpose-document.md` (Wave 1 full pipeline) | 6 gaps: order format, match_confidence formula, exception_flags taxonomy, PENDING_GPS Wave 1 handling, A8 routing target, A7 algorithm | 1×Spec Ambiguity (×3), 4×Design Gap (×2), 5×Delegation Boundary Gap (×1) | APD §3 A1–A4, A7–A8 output definitions; §5 A4 autonomy row | closed — 88/88 tests pass |

---

## How to run an iteration

1. Open a fresh Claude Code session in this folder.
2. Hand it `iteration-N/prompt.md` as the task description. **Do not** let it load any other spec files — the prompt is deliberately self-contained so that gaps in the document are visible, not papered over by supplementary files.
3. Save Claude Code's output (code + commentary) to `iteration-N/output.md`.
4. Run the provided tests. Record results in `output.md`.
5. Identify gaps. Classify per `spec-ambiguity-vs-builder-mistakes.md` + Category 5 (Week 2 delegation boundary). Write `diagnosis.md`.
6. Apply the fix **at root cause**:
   - Category 1 (spec ambiguity) → edit the APD field definition or output contract
   - Category 2 (builder misread) → re-prompt Claude Code with the section highlighted
   - Category 3 (test problem) → fix the test expectation to match the stated algorithm
   - Category 4 (design gap) → add the missing rule or algorithm to the APD
   - Category 5 (delegation boundary gap) → revise the autonomy matrix row or escalation trigger
7. Re-run. Record in `fix.md`.
8. Update the iteration log table above with date, gap summary, category, fix location, status.
