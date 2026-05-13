# Peer Review for Richa — Week 2 ATX Assessment

Reviewer: DY  
Scope: technical ATX deliverables in `Week2_Scenario6/peers/Richa Sang` reviewed against Week 2 references in `from Teams/Week2/references` (excluding summary files).

---

## Review Outcome (Drop-In Calibration)

This review is calibrated to the **Thursday Drop-In peer cross-review bar** (pre-Gate), not to final Gate 2 completeness.  
Richa's submission is tracking well, with strong structure and clear ATX logic, but needs targeted fixes in delegation boundaries and evidence calibration.

- Overall Drop-In readiness: **Good, with focused fixes needed**
- Specific gaps provided: **5** (minimum bar is 3)

---

## Drop-In Requirements Check

From Week 2 peer-cross-review guidance, feedback must include:
- at least 3 specific gaps + minimum-change fixes,
- delegation-archetype calibration comment,
- lived-work vs documented-process comment,
- at least 1 strength,
- one-sentence Gate-2 trajectory note.

This review now explicitly follows that structure.

---

## Specific Gaps (with minimum-change fixes)

### Gap 1 — Delegation boundary drift (highest priority)
- **Finding:** Agent autonomy includes actions that may be interpreted as clinical-impact decisions (e.g., blocking visit flow).
- **Why it matters:** Conflicts with the stated hard boundary "no clinical judgment by agent."
- **Files:** [`4-Agent-Purpose-Document.md`](./4-Agent-Purpose-Document.md)
- **Minimum-change fix:** Rewrite those lines as "agent flags + human approves before blocking/clinical-impact action."

### Gap 2 — Suitability gate not explicit in matrix
- **Finding:** Scoring is present, but pass/conditional/fail suitability gate is not clearly labeled per candidate.
- **Why it matters:** Reviewers cannot quickly verify whether low-fit use cases were filtered before prioritization.
- **Files:** [`2-Delegation-Suitability-Matrix.md`](./2-Delegation-Suitability-Matrix.md)
- **Minimum-change fix:** Add a `Gate result` column (`Pass/Conditional/Fail`) and one-line rationale per row.

### Gap 3 — Lived-work evidence needs tighter claim mapping
- **Finding:** Most lived-work usage is good, but at least one argument mixes evidence from a different stream.
- **Why it matters:** Weakens confidence in reasoning traceability.
- **Files:** [`1-Cognitive-Load-Map.md`](./1-Cognitive-Load-Map.md), [`3-Volume-Value-Analysis.md`](./3-Volume-Value-Analysis.md)
- **Minimum-change fix:** Add an `Evidence source` note under each top claim (artifact ID + what exactly it proves).

### Gap 4 — Risk classification conservative enough for safety-critical alerts
- **Finding:** Some medication/allergy decision paths look under-classified in risk language.
- **Why it matters:** Can lead to weaker escalation defaults.
- **Files:** [`2-Delegation-Suitability-Matrix.md`](./2-Delegation-Suitability-Matrix.md), [`4-Agent-Purpose-Document.md`](./4-Agent-Purpose-Document.md), [`5-System-Data-Inventory.md`](./5-System-Data-Inventory.md)
- **Minimum-change fix:** For severe allergy/interaction paths, set explicit `High risk + mandatory HITL`.

### Gap 5 — Assumption hygiene can be more explicit
- **Finding:** Assumptions exist, but some inferred system behavior is close to being stated as fact.
- **Why it matters:** In Week 2, assumption transparency is a key signal of FDE quality.
- **Files:** [`7-Claude-md.md`](./7-Claude-md.md), [`5-System-Data-Inventory.md`](./5-System-Data-Inventory.md), [`8-Buildability-Assessment.md`](./8-Buildability-Assessment.md)
- **Minimum-change fix:** Add one compact assumptions log section: assumption, confidence, and validation method.

---

## Delegation-Archetype Calibration Comment

Good calibration overall: the submission avoids the "everything fully agentic" anti-pattern.  
To strengthen it further, make the human-approval boundary explicit on all clinical-impact branches in the autonomy matrix.

---

## Lived Work vs Documented Process Comment

Strong point: the work is largely grounded in scenario artifacts (not SOP-only narrative), especially around exceptions and operational friction.  
Improvement: tighten one-to-one mapping from each key design claim to a concrete artifact to avoid cross-stream ambiguity.

---

## Key Strengths to Preserve

- Strong deliverable completeness and narrative flow.
- Good anti-pattern control (did not over-label flows as fully agentic).
- Detailed and practical agent specification (autonomy, escalation, fallback, compliance posture).
- Useful discovery questions tied to specific design tensions.

---

## Priority Remediation Plan (before final Gate prep)

### P0 (Do first)
1. Resolve autonomy-boundary conflict in clinical-impact actions.

### P1 (Methodology clarity)
2. Add explicit suitability gate status per candidate.
3. Add tighter evidence mapping and assumptions log.

### P2 (quality hardening)
4. Tighten risk language and mandatory HITL on safety-critical branches.

---

## One-Sentence Gate-2 Trajectory Note

As currently drafted, this submission is **tracking toward Gate 2 pass**, provided the delegation-boundary wording and evidence-traceability fixes are applied.

