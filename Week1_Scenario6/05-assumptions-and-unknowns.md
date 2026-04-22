# 05 — Assumptions & Unknowns

> **Status as of 2026-04-21.**

This file contains only the **current** assumptions and unknowns that are still load-bearing for the pack. Each row is the latest state after `discovery/discovery-results.md`.

---

## Legend

- `[Known]` — sufficiently clarified for current design decisions
- `[Assumed]` — accepted working assumption, monitor in build/validation
- `[Flagged for Validation]` — unresolved and must be validated in next touchpoint
- `Applicability` — where the assumption is load-bearing:
  - `TEST_BUILD` — needed for prototype/build-loop work
  - `PRODUCTION` — required before real deployment
  - `BOTH` — impacts both test build and production

---

## Current Ledger (A1–A16)

| ID | Assumption / Unknown | Current status | Applicability | Confidence | Source |
|---|---|---|---|---|---|
| A1 | Third-party LLM use is legally approvable for confidential manuscripts | `[Flagged for Validation]` | `PRODUCTION` | medium | Q2 |
| A2 | Historical data quality is sufficient for evaluation set | `[Flagged for Validation]` | `PRODUCTION` | low-medium | Q4, Q9 |
| A3 | Scope-fit can be grounded on journal corpus + grey-band handling | `[Assumed]` | `TEST_BUILD` | medium-high | Q7 |
| A4 | Adoption model is AI-advisory with human sign-off on every paper (option A) | `[Known]` | `BOTH` | high | Q3 |
| A5 | Primary T2FD target is 4 weeks; AE must not re-read full paper | `[Known]` | `BOTH` | medium-high | Q6 |
| A6 | Reviewed artifact is text manuscript (no code/dataset-first review path) | `[Assumed]` | `TEST_BUILD` | medium-high | Q9 (indirect) |
| A7 | Plagiarism is publisher-owned; agent consumes existing report | `[Known]` | `BOTH` | medium-high | Q8, Q9 |
| A8 | Run-rate budget ceiling is low single-digit USD per paper | `[Assumed]` | `BOTH` | medium | indirect |
| A9 | Confidence calibration is monitoring signal, not routing gate | `[Assumed]` | `BOTH` | medium | Q3 |
| A10 | False-accept target shape is known (<=1-2/year), exact number still unstable | `[Flagged for Validation]` | `BOTH` | high on shape / medium on number | Q1 |
| A11 | Burnout KPI should use 12-month re-invitation rate; baseline unknown | `[Flagged for Validation]` | `PRODUCTION` | medium-high on metric / low on baseline | Q5 |
| A12 | System of record is web submission system (not Excel) | `[Known]` | `BOTH` | medium | Q9 |
| A13 | Author identity must be blinded during scoring to avoid senior-author bias pattern | `[Flagged for Validation]` | `BOTH` | medium | Q11 |
| A14 | AE-EIC disagreement flow must prevent AI becoming default tiebreaker | `[Flagged for Validation]` | `BOTH` | medium | Q11 |
| A15 | Managing editor is first-class role; integration point still unclear | `[Flagged for Validation]` | `PRODUCTION` | high on role / low on integration | Q9 |
| A16 | Appeal-reversals are high-signal supplemental evaluation set | `[Flagged for Validation]` | `PRODUCTION` | medium | Q10 |

---

## Active Rows (details)

### A1 — Confidentiality and legal approval chain

- **Why it matters:** unlocks `03-agent-spec.md` integrations/governance.
- **Current understanding:** approval chain is `publisher legal -> editorial board -> AE notification`; EIC is not final approver.
- **What breaks if wrong:** vendor/API approach blocked; fallback is on-prem or heavy redaction workflow.
- **Next validation:** legal-counsel style session with concrete vendor contract terms.
- **Owner:** FDE + legal stakeholder.

### A2 — Historical labels and extractability

- **Why it matters:** pre-launch evaluation gates depend on labeled historical cases.
- **Current understanding:** system of record is web platform; likely 200 decisions extractable, structured rationale quality uncertain (free-text spread across notes/letters/email).
- **What breaks if wrong:** cannot run planned agreement tests as written.
- **Next validation:** managing-editor data probe (sample pull + field quality check).
- **Owner:** FDE + managing editor.

### A3 — Scope-fit definability

- **Why it matters:** core rubric behavior in agent and build-loop iteration 1.
- **Current understanding:** editor gave concrete pass/fail anchors and confirmed broad grey middle.
- **What breaks if wrong:** scope scorer becomes arbitrary and hard to defend.
- **Next validation:** monitor disagreement clusters in grey-band cases.
- **Owner:** FDE.

### A4 — Human sign-off model

- **Why it matters:** delegation boundaries.
- **Current understanding:** option (A) confirmed; no fast lane/autonomous finalization.
- **What breaks if wrong:** full delegation model must be redesigned.
- **Next validation:** second-session sanity check on edge split (borderline vs clear cases).
- **Owner:** FDE + EIC.

### A5 — SLA framing (4-week target)

- **Why it matters:** primary success metric and operating rhythm.
- **Current understanding:** 4 weeks is accepted target; 8-9 working days operational path if AE does not re-read from scratch.
- **What breaks if wrong:** throughput KPI and value story collapse.
- **Next validation:** AE behavior in pilot (re-read rate).
- **Owner:** FDE + editorial team.

### A6 — Artifact scope (text-first manuscripts)

- **Why it matters:** defines what MVP can evaluate.
- **Current understanding:** indirect evidence supports text-first workflow; no explicit confirmation yet.
- **What breaks if wrong:** methodology rubric scope too narrow.
- **Next validation:** explicit session-2 question on supplementary artifacts and registered reports.
- **Owner:** FDE.

### A7 — Plagiarism integration mode

- **Why it matters:** cost/integration simplification.
- **Current understanding:** plagiarism already run by publisher (likely iThenticate) before AE review in most cases.
- **What breaks if wrong:** need to build and pay for plagiarism workflow.
- **Next validation:** exact trigger and exceptions on resubmissions.
- **Owner:** FDE + managing editor.

### A8 — Cost envelope

- **Why it matters:** economics alignment.
- **Current understanding:** implied acceptable envelope is a few thousand USD/year, roughly low single-digit USD/paper.
- **What breaks if wrong:** board-level budget risk.
- **Next validation:** real token-cost from build-loop and pilot runs.
- **Owner:** FDE.

### A9 — Confidence usage

- **Why it matters:** determines whether calibration is mission-critical or monitoring-only.
- **Current understanding:** confidence is not routing gate under option (A); remains useful for UX and monitoring.
- **What breaks if wrong:** if confidence is repurposed for routing later, calibration requirements must tighten.
- **Next validation:** calibration check in evaluation plan.
- **Owner:** FDE.

### A10 — False-accept / false-reject KPI boundary

- **Why it matters:** quality target framing.
- **Current understanding:** shape is clear (non-zero acceptable, zero explicitly rejected); exact annual number may shift after AE discussion. False-reject baseline remains unmeasured.
- **What breaks if wrong:** KPI section loses credibility or becomes unmeasurable.
- **Next validation:** calibrate number with AE+EIC and define proxy for false-reject side.
- **Owner:** FDE + EIC.

### A11 — Burnout KPI baseline

- **Why it matters:** business outcome linkage.
- **Current understanding:** selected KPI is 12-month re-invitation rate; current baseline values are rough estimates only.
- **What breaks if wrong:** cannot prove effect on reviewer-pool health.
- **Next validation:** data extraction of invitation/acceptance cohorts.
- **Owner:** FDE + managing editor.

### A12 — System of record

- **Why it matters:** all integration contracts.
- **Current understanding:** web submission system is authoritative; Excel path dropped.
- **What breaks if wrong:** integration architecture mismatch.
- **Next validation:** confirm API/webhook/export capabilities.
- **Owner:** FDE.

### A13 — Senior-author asymmetry control

- **Why it matters:** fairness and reputation risk.
- **Current understanding:** best design is blinded scoring + identity shown only at sign-off.
- **What breaks if wrong:** visible bias pattern in overrides.
- **Next validation:** EIC sanity check + monitoring spec (override-rate by seniority proxy).
- **Owner:** FDE.

### A14 — AE-EIC disagreement UX guardrail

- **Why it matters:** prevents silent policy drift toward AI-following.
- **Current understanding:** AI rationale should be collapsed by default in disagreement flow.
- **What breaks if wrong:** AI becomes de facto tiebreaker without explicit policy decision.
- **Next validation:** session with EIC + AE and post-launch convergence metric.
- **Owner:** FDE + EIC + AE.

### A15 — Managing-editor integration point

- **Why it matters:** determines ingestion architecture.
- **Current understanding:** role existence is confirmed; canonical ingestion event is `ae_assigned`. Runtime mode (webhook availability vs polling fallback) remains environment-dependent.
- **What breaks if wrong:** if webhook mode is unavailable and polling fallback is not correctly configured, manuscripts can be delayed entering `AIRun`.
- **Next validation:** confirm webhook registration/API support for `ae_assigned` and verify polling fallback parity.
- **Owner:** FDE + managing editor.

### A16 — Appeal-reversal supplemental dataset

- **Why it matters:** captures historically known judgment misses (especially novelty/scope).
- **Current understanding:** strong idea, but extractability/volume still unconfirmed.
- **What breaks if wrong:** evaluation plan loses high-signal subset and must rely on noisier historical labels.
- **Next validation:** pull sample and count extractable reversal cases (target 20-40).
- **Owner:** FDE + managing editor.

---

## Next Validation Priorities

1. **A2 + A16:** data probe with managing editor (extractability and label quality).
2. **A15:** integration contract on hand-off event (`ae_assigned` webhook/API/polling fallback).
3. **A1:** legal path for vendor contract terms (no training, retention, jurisdiction).
4. **A13 + A14:** UX and governance validation with EIC + at least one AE.
5. **A10 + A11:** finalize measurable KPI baselines where journal currently lacks instrumentation.

---

## Cross-reference Index

| Assumption | Referenced by |
|---|---|
| A1 | `03-agent-spec.md` §6.3, §8 ; `CLAUDE.md` §Integration Constraints |
| A2 | `04-validation-design.md` §7 ; `01-problem-statement.md` §4.1 |
| A3 | `03-agent-spec.md` §3.1 ; `build-loop/README.md` |
| A4 | `02-delegation-analysis.md` §3, §5 |
| A5 | `01-problem-statement.md` §4.2 ; `02-delegation-analysis.md` SLAs |
| A6 | `03-agent-spec.md` §2.1 |
| A7 | `03-agent-spec.md` §6.4 |
| A8 | `03-agent-spec.md` §7 ; `01-problem-statement.md` §4.4 |
| A9 | `02-delegation-analysis.md` §3 ; `04-validation-design.md` §7.3 |
| A10 | `01-problem-statement.md` §4.1 ; `02-delegation-analysis.md` risk boundaries |
| A11 | `01-problem-statement.md` §4.3 |
| A12 | `03-agent-spec.md` §6.2 |
| A13 | `03-agent-spec.md` §3.3, §8 ; `04-validation-design.md` bias tests |
| A14 | `02-delegation-analysis.md` §3 ; `04-validation-design.md` disagreement tests |
| A15 | `03-agent-spec.md` §2, §5 |
| A16 | `04-validation-design.md` §7 |
