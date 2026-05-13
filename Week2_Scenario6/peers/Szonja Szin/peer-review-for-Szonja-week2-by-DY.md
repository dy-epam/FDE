# Peer Review for Szonja (Week 2 Drop-In) — by DY

## Submission Reviewed

- `claude-cognitive-load-map.md`
- `delegation-suitability-matrix-permit.md`
- `agent-purpose-document-permit-triage.md`
- `main-claude.md` (as governing context)

## One-Sentence Calibration Note

This submission is tracking toward a Gate 2 pass because ATX thinking quality is strong, but it still needs a few boundary/consistency fixes to avoid delegation drift and build ambiguity.

## Strength to Preserve

The lived-work quality is excellent: you consistently capture where real work departs from SOP (legibility judgment, stale valuation handling, enforcement-history ambiguity), which is exactly what Week 2 is testing.
- **Evidence links:**
  - [`claude-cognitive-load-map.md`](./claude-cognitive-load-map.md)
  - [`main-claude.md`](./main-claude.md)

## Required Drop-In Feedback (Gaps + Minimum-Change Fixes)

### Gap 1 (High): Enum/model inconsistency in autonomy logic

- **Where:** `agent-purpose-document-permit-triage.md` vs `main-claude.md`.
- **Issue:** APD sets `TRIAGE_CATEGORY = NEEDS_HUMAN_REVIEW`, while `main-claude.md` defines `TRIAGE_CATEGORY` as only `ROUTINE`, `DEFICIENT`, `COMPLEX_SENIOR`.
- **Why it matters:** This creates a hard implementation contradiction in decision routing.
- **Minimum-change fix:** Keep `TRIAGE_CATEGORY` as 3 values; represent low-confidence handling via `agent_recommendation = NEEDS_HUMAN_REVIEW` plus status/escalation path, then update APD wording accordingly.
- **Evidence links:**
  - [`agent-purpose-document-permit-triage.md`](./agent-purpose-document-permit-triage.md)
  - [`main-claude.md`](./main-claude.md)

### Gap 2 (High): Delegation calibration needs one clearer anti-drift rule

- **Where:** Boundaries across B-01/B-03/B-15 logic in `delegation-suitability-matrix-permit.md` and APD.
- **Issue:** Human-only judgments are identified, but synthesis wording can still be read as agent deciding on top of unresolved human-only checks.
- **Why it matters:** This is the exact Week 2 anti-pattern risk (boundary drift to implicit full autonomy).
- **Minimum-change fix:** Add one explicit rule in APD and matrix: "If any blocked human-only signal is unresolved, agent may not finalize triage category; it may only escalate with evidence."
- **Evidence links:**
  - [`delegation-suitability-matrix-permit.md`](./delegation-suitability-matrix-permit.md)
  - [`agent-purpose-document-permit-triage.md`](./agent-purpose-document-permit-triage.md)
  - [`from Teams/Week2/README-Participants-Week2.md`](../../../from%20Teams/Week2/README-Participants-Week2.md)

### Gap 3 (Medium): Evidence requirements for confidence triggers are under-specified

- **Where:** Probabilistic triggers section in APD.
- **Issue:** Thresholds are good, but reviewer cannot always tell what evidence packet must accompany each low-confidence flag.
- **Why it matters:** Weak evidence packet design increases subjective override variance and reduces audit clarity.
- **Minimum-change fix:** For PT-1 to PT-5, add one required output line each (top evidence factors, conflicting signals, and required human decision input).
- **Evidence links:**
  - [`agent-purpose-document-permit-triage.md`](./agent-purpose-document-permit-triage.md)

### Gap 4 (Medium): Lived-work signal is strong, but discovery closure loop is implicit

- **Where:** Cognitive map and APD set assumptions/mitigations, but explicit "what still must be elicited from stakeholder" list is not standalone.
- **Why it matters:** In Drop-In review, this can look complete while still hiding unresolved assumptions.
- **Minimum-change fix:** Add a short "Discovery Questions to close design-critical unknowns" section (5-8 questions) at the end of APD or as a small companion file.
- **Evidence links:**
  - [`claude-cognitive-load-map.md`](./claude-cognitive-load-map.md)
  - [`agent-purpose-document-permit-triage.md`](./agent-purpose-document-permit-triage.md)
  - [`from Teams/Week2/README-Participants-Week2.md`](../../../from%20Teams/Week2/README-Participants-Week2.md)

## Delegation-Archetype Calibration Comment (Required)

Your archetype calibration is mostly strong and clearly not "everything fully agentic." In particular, A-08, B-03, B-11, and final decision ownership are correctly bounded as human-gated. The only remaining calibration risk is synthesis spillover: ensure blocked human-only checks cannot be bypassed by downstream agent synthesis language.

## Lived-Work vs Documented-Process Comment (Required)

This is a strong point in your submission: the cognitive map reflects lived operations, not just formal process, especially around legibility ambiguity, stale batch valuation data, and practical conflict-resolution uncertainty. Keep this style; it is high-signal for ATX quality.

## Practical Revision Order (Fast)

1. Fix enum consistency (`NEEDS_HUMAN_REVIEW` handling).
2. Add one anti-drift rule preventing synthesis over unresolved human-only checks.
3. Add required evidence packet fields for PT triggers.
4. Add compact discovery-closure question list.
