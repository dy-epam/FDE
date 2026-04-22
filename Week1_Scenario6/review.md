# Scenario 6 — Agentic Manuscript Review: Requirements Gap Analysis

FDE review of `Scenario6 requirements.md` against the Production Spec Checklist.
Purpose: identify every place the spec is not yet precise enough for an autonomous coding agent to build from.

---

## 1. Buildability / ambiguous language

- **The five review criteria are literal `TODO`s** (lines 32–36). Scope fit, Methodology adequacy, Novelty threshold, Plagiarism, Baseline quality have no rubric. This is the core of the product; cannot be left to the agent.
- **Score meaning is undefined.** `[1-5, 1]` never defines what each value means per criterion. Two runs will score the same paper differently.
- **Weights are all `1`.** If equal weighting is intended, say so; otherwise supply real weights. "Weighted Average" with equal weights is just a mean.
- **Plagiarism scale is inverted inconsistently.** Line 95 says "1 is high, 5 is low" for plagiarism, but the rule on line 100 ("any metric < 3 → Reject") would then reject *low*-plagiarism papers. Normalize the scale or carve plagiarism out of the generic rule.
- **Decision thresholds are incomplete.** Only two branches are specified (novelty=5 auto-approve; any metric <3 reject). The middle band (e.g., all 3–4) has no defined status.
- **Success criteria are not testable.**
  - "Accuracy ≥ 90%" — against what ground truth? Which editor when they disagree?
  - "Identifying breakthrough / fundamentally flawed papers" — no metric (precision/recall, target).
  - "Time-to-first-decision 11 → 2 weeks" — measured from which event to which event?
- **"Breakthrough case" rule is unsafe.** `Novelty = 5 → auto-approve, ignore all others` directly contradicts the editor-in-chief's fear of letting flawed papers through. A novelty-5 paper with plagiarism or unsound methodology slips through. Add a safeguard.
- Replace modal verbs ("should be at least 90%") with "must".

## 2. Entity precision (Manuscript)

- **No primary key / immutable ID.**
- **No data types / constraints** (Title max length? Accepted document formats — PDF/DOCX/LaTeX? Max file size? Encoding?).
- **Author is an attribute, not an entity.** One vs many authors? Required fields (name, email, affiliation, ORCID)? Corresponding author?
- **`Subject` is ambiguous** — subject area (for scope fit) or email subject? Free text or controlled taxonomy?
- **State machine is missing transitions** across the 9 statuses:
  - Can `AI: Rejected` transition to `Editor: In review` (override)?
  - What triggers `AI: Processing Error`; auto-retry vs manual queue?
  - Terminal states are not marked.
  - No transition on peer-review outcome (Accepted / Revise / Rejected).
- **Score attributes** listed twice (AI vs Editor) with no type, no `total_score` computed field, no storage for rationale.
- **Missing audit fields:** `created_by`, `updated_by`, `updated_at`, version history (authors resubmit).
- **Missing attributes the process implicitly needs:**
  - Submission channel / email metadata
  - Attachments (cover letter, supplementary data, figures)
  - Conflict-of-interest disclosures
  - Assigned editor
  - Decision letter / rejection reason code
  - Plagiarism report artifact
  - AI model version and prompt version (reproducibility)
- **No entities for: Editor, Peer Reviewer, Decision, Review, Rubric, AI Run/Attempt.**

## 3. Delegation boundaries

The editor-in-chief's two named failure modes (false reject of a breakthrough; false accept of junk) are about where the agent decides alone. The spec is silent on this.

- **Who confirms AI decisions?** Step 4 says "Desk-review by Editors" but unclear whether:
  - Editor confirms every AI decision (AI as advisor), or
  - AI auto-decides and editor spot-checks a sample, or
  - AI decides alone below a confidence threshold and escalates above.
- **No confidence / uncertainty score** emitted by the agent.
- **No escalation matrix.** Novelty-5 "breakthrough" almost certainly requires *mandatory* human confirmation — opposite of the current rule.
- **No override logging** when an editor reverses an AI decision (needed for model evaluation and audit).
- **No SLA split** of the 2-week target between AI time and editor time.
- **Open `TODO` markers** in the rubric section are explicit checklist fails.

## 4. Integration contracts

Zero integrations are specified; several are implied.

- **Email ingestion.** Which mailbox? IMAP / Microsoft Graph? Rules to identify a manuscript (subject pattern? first attachment?)? Multi-attachment, replies, forwards, spam?
- **Shared folder.** Which system (OneDrive / SharePoint / SMB)? Naming conventions? Other writers?
- **Shared Excel.** Path, schema, concurrency model (how do we avoid the AI corrupting simultaneous editor edits). Keep Excel or replace with a DB/app?
- **LLM provider.** Model, API, credentials storage, context window, per-manuscript token/cost budget, rate limits, timeouts, retry on 5xx/429.
- **Plagiarism tool.** iThenticate / Turnitin / Copyleaks? In scope for the AI or an upstream input? I/O format? Cost?
- **Outbound email** (rejection / acceptance): sender address, templates, sign-off, bounce handling.
- **Peer-review handoff.** Which system; how do we signal `In Peer Review`?
- **No fallback behavior** documented for any of the above.

## 5. Validation design

- **No happy-path walk-through** with a concrete manuscript example.
- **No edge cases** specified. At minimum:
  - Non-English or mixed-language manuscript
  - Corrupted / password-protected PDF, image-only scans, LaTeX source only
  - Very long manuscripts (token-limit overflow)
  - Author resubmits a previously-rejected paper (duplicate detection)
  - Valid science but out-of-scope (scope fit 1, methodology 5)
  - Anonymous / double-blind submissions
  - Withdrawal mid-review
  - Conflict of interest (author is an editor)
  - Prompt injection in manuscript text
- **No failure-mode recovery.** `AI: Processing Error` is listed with no cause list, no retry policy, no notification path, no manual escape hatch.
- **No concurrency rules** for the shared Excel and simultaneous AI + editor edits.
- **No evaluation plan** for the 90% target (gold set, labeling protocol, acceptance test).

## 6. Assumptions register

File contains only a single line and a footnote. Real assumptions that need explicit `Why it matters / What breaks if wrong / Status`:

- A1: Historical labeled data exists for training/evaluation (~1,400/year × N years).
- A2: Editors accept reading AI rationale rather than redoing review from scratch.
- A3: Legal basis exists to send manuscript content to a third-party LLM (author IP / confidentiality).
- A4: Budget covers per-manuscript LLM + plagiarism-tool cost.
- A5: Journal scope (applied statistics) is well-defined enough to check scope fit algorithmically.
- A6: All submissions are text manuscripts (no datasets, no code-only submissions).

## 7. Economics

- **No cost model per manuscript.** An LLM pipeline over a 30-page manuscript + plagiarism check is non-trivial. At 1,400/year, annual cost must be bounded.
- **No token / context strategy.** Chunking? RAG? Whole-document? For novelty, do we retrieve prior art?
- **No batch / cache strategy** (e.g., cached embeddings of the journal corpus for scope-fit).
- **No circuit breaker** (stop if cost > threshold).

## 8. Governance, compliance, security

Critical for an academic journal; entirely missing.

- **Confidentiality.** Pre-publication manuscripts are confidential. Can content be sent to a US commercial LLM? Policy needed; possibly on-prem / private-tenant model.
- **PII / GDPR.** Authors are identifiable; data residency and deletion rights apply.
- **Audit trail.** Every AI decision must log: model version, prompt version, input hash, rubric scores, rationale, timestamp, confidence. Immutable and retained.
- **Bias / quality monitoring.** Dashboard for false-reject rate, AI-vs-editor agreement, drift, demographics of rejected authors (bias audit).
- **Explainability.** The author rejection email must carry a defensible reason — who authors it, AI or editor? What wording is auto vs reviewed?
- **Non-repudiation / appeals.** Author appeal path for AI-driven rejections.
- **KPI for peer-reviewer load** (stated business goal) is not defined.

## 9. Process gaps

- Step 1 says "(Editor) Receiving a Manuscript from Author" but current-state says authors email directly. Is the editor still the receiver, or does the AI ingest email?
- Step 2 "(Editor) Uploading for Document review" contradicts an automated pipeline — should be system-triggered.
- Step 4.2 is truncated: `set status to ` (line 104) — missing target state (`Editor: Rejected`? `Closed`?).
- Step 5 "Peer-review" is a placeholder.
- `2. Measure` is a dangling header — this is where KPIs/dashboards should live.

## 10. Typos / tidy-up

`descibes`, `preudo-discovery`, `syncronyze`, `Assiciate`, `Plagitarism` (recurring), `Claculate`, `time-to-dist-decision` (line 23 — assumed `time-to-first-decision`), `Breakthough`, `successgfully`, `reavaluated`.

---

## Recommended next steps

1. **Fill the five rubrics** (lines 32–36) with the editors — biggest single unknown and the core IP.
2. **Redesign the decision logic** to eliminate the "novelty=5 auto-approve" loophole; introduce confidence threshold + HITL gate.
3. **Pick a confirmation model** (AI-advises vs AI-decides-then-spot-check) and allocate the 2-week SLA across AI and editors.
4. **Write the Manuscript state machine** explicitly; add entities for Editor, Review, Rubric, AIRun, Decision.
5. **Decide the integration stack** (email ingestion, LLM vendor, plagiarism tool, notifications, system of record — keep Excel or replace?).
6. **Draft the evaluation plan** for the 90% / 2-week targets using a labeled gold set from historical decisions.
7. **Assumptions register + confidentiality / IP legal review** before any LLM call touches manuscript text.
8. **Resolve every `TODO` in the spec** — per the checklist, any open `TODO` is an automatic fail.