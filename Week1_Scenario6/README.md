# Scenario 6 — Agentic Manuscript Desk-Review

**Author:** FDE Denis Yakovlev
**Week:** Week 1 — AI-Native Specification
**Scenario pool entry:** Scenario 6 (Academic Journal Desk-Review Triage)
**Status:** Gate-1 draft — post-discovery-session-1 (2026-04-21)

---

## One-paragraph solution summary

A mid-tier applied-statistics journal receives ~1,400 submissions/year; current median time-to-first-decision is ~11 weeks and the peer-reviewer pool is burning out. This pack specifies an **agentic desk-review assistant** that, for every manuscript reaching an associate editor's queue, produces a structured recommendation — five rubric scores (scope fit, methodology adequacy, novelty threshold, plagiarism, baseline quality) with specific evidence citations, a confidence tier, and one of four recommended actions. The agent is **always advisory**: an associate editor endorses or amends within 3 working days, and the editor-in-chief signs every paper on the weekend batch. The editor-in-chief explicitly rejected any fast-lane or autonomous-decision model `[discovery Q3]` on the grounds that the false-reject cost on a borderline paper is reputationally asymmetric — the "prize paper" failure mode drives every boundary. The design target is **≤ 2 should-have-caught false accepts/year** (from ~10–12 today) and **median T2FD ≤ 4 weeks** `[discovery Q1, Q6]`.

---

## Documents in this pack

Read in order.

| # | File | Purpose |
|---|---|---|
| 0 | `README.md` (this file) | Index + one-paragraph summary + how to navigate |
| 1 | [`01-problem-statement.md`](./01-problem-statement.md) | Problem statement & measurable success metrics (user + business view), grounded in discovery numbers |
| 2 | [`02-delegation-analysis.md`](./02-delegation-analysis.md) | Where the agent acts alone, where it logs, where a named human signs — and **why**, per step of the real process |
| 3 | [`03-agent-spec.md`](./03-agent-spec.md) | Agent specification: entities, state machines, rubrics, rule table, integrations, governance |
| 4 | [`04-validation-design.md`](./04-validation-design.md) | Happy path, 13 edge cases, 7 failure modes, delegation-boundary test, evaluation plan |
| 5 | [`05-assumptions-and-unknowns.md`](./05-assumptions-and-unknowns.md) | 16-row assumption log with pre-discovery hypothesis + post-discovery finding — the reasoning audit trail |
| — | [`CLAUDE.md`](./CLAUDE.md) | Project constitution for Claude Code (Tier 3) — the compressed operating frame |
| — | [`discovery/`](./discovery/) | Simulated client discovery: prompt + results transcript |
| — | [`build-loop/`](./build-loop/) | Closed build-loop records: prompt → output → diagnosis → fix |

## What is ground truth vs what is FDE assumption

Only the **5-line scenario text** (`Scenario6 requirements.md` lines 7–11) was handed to the FDE as client input. Everything else in `Scenario6 requirements.md` — the "current solution description," the "desk-review methodology" block, the role list, the artefact model, the TO-BE process — was drafted by the FDE before any client contact and is **assumptions, not facts**. Those assumptions are now tracked in `05-assumptions-and-unknowns.md` and most were probed in the simulated discovery session in `discovery/`. Treat pre-discovery content in `Scenario6 requirements.md` as an FDE first-pass draft, not as requirements.

Reference (not part of the Gate-1 submission):

- [`Scenario6 requirements.md`](./Scenario6%20requirements.md) — FDE first-draft requirements (pre-discovery; kept for traceability)
- [`review.md`](./review.md) — gap analysis of the first draft against the production-spec checklist
- [`discovery/discovery-session-prompt.md`](./discovery/discovery-session-prompt.md) — the prompt that launched the simulated client interview
- [`discovery/discovery-results.md`](./discovery/discovery-results.md) — transcript + structured extraction produced by that session

---

## How this pack maps to Gate 1 deliverables

Per `README-Participants-Intro-Week1.md` §Gate 1 — what you'll hand in:

| Gate 1 deliverable | File(s) in this pack |
|---|---|
| 1. Problem statement & success metrics | `01-problem-statement.md` |
| 2. Delegation analysis | `02-delegation-analysis.md` |
| 3. Agent specification | `03-agent-spec.md` + `CLAUDE.md` |
| 4. Validation design | `04-validation-design.md` |
| 5. Assumptions & unknowns | `05-assumptions-and-unknowns.md` |

Week 1 practice scenario deliverables (per `README-Participants-Week1-Scenarios.md` §How to work with your chosen scenario) map 1:1 to the same five files, plus the closed build loop in `build-loop/`.

---

## Reading order for a reviewer in a hurry

**15-minute review budget:**

1. `README.md` §What is ground truth vs FDE assumption (1 min)
2. `05-assumptions-and-unknowns.md` §Post-discovery assumption ledger — one at-a-glance table (2 min)
3. `01-problem-statement.md` §4 Success metrics + §5 Hierarchy (3 min)
4. `02-delegation-analysis.md` §2 The process map + §3 Why each boundary (4 min)
5. `03-agent-spec.md` §3 Rubrics + §3.6 Aggregation rule + §9 What agent must NOT do (3 min)
6. `04-validation-design.md` §4 Delegation-boundary test (2 min)

**What to pushback on (signposted by the pack itself):**

- `05` §"Honest note on what a reviewer should challenge" and §"Simulation-honesty flags" call out the four places the pack is most brittle.
- `01` §7 "Honest note on what's load-bearing" separates editor-grounded numbers from FDE placeholders.
- `04` §8 "What this pack does NOT validate" lists the limits of a simulated-discovery artefact.

---

## Production-spec-checklist self-audit

Mapped to `production-spec-checklist.md` sections:

| Checklist section | Where it lives | Self-audit |
|---|---|---|
| Buildability | `03` §3.6 rule table, `CLAUDE.md` §Validation Rules | Modal verbs removed; every rule is a testable clause with numeric thresholds |
| Entity Precision | `03` §2, `CLAUDE.md` §Core Entities | 9 entities with full attributes, state machine on Manuscript, immutability rules on AIRun + Decision, cascading + FK constraints explicit |
| Delegation Boundaries | `02` entire file | 10-row table labelled with [Agent Alone] / [Agent + Log] / [Agent + Review] / [Human] + explicit "why not further-automated" per row |
| Integration Contracts | `03` §6, `CLAUDE.md` §Integration Constraints | 6 integrations with endpoint, auth, timeout, retry, rate limit, fallback. Two remain `[TODO — session 2]`: LLM vendor selection (gated on `A1`) and submission-system webhook availability (`A15`) — both tracked in `05` as `[Flagged for Validation]` rather than open TODOs in the spec body |
| Validation Design | `04` entire file | 1 happy path + 13 edge cases + 7 failure modes + 1 delegation-boundary test + concurrency table + evaluation plan |
| Assumptions Register | `05` entire file | 16 rows, pre- + post-discovery, cross-referenced to every spec section, with a §Simulation-honesty note and §Reviewer-challenge note |
| Economics | `03` §7, `01` §4.4 (M11/M12) | Per-op cost tier table; $5/paper + $40/day + $400/month circuit breakers; $3/paper target against `M11` |
| Governance | `03` §8, `CLAUDE.md` §What Agent Should NOT Do | Audit trail (7-year retention), bias/drift monitoring (3 named alerts), non-repudiation (EIC signature on every Decision), confidentiality gated on `A1` with named redaction step `A13` |

**Final pass/fail against the checklist:** no open `[TODO]` inside the spec body; all flagged items route to `05-assumptions-and-unknowns.md` with named session-2 actions. The two integration `[TODO]`s are explicitly labelled as session-2 work with a described fallback, which the checklist permits under §Delegation Boundaries §checklist item on "Ambiguity in scope is flagged during drafting."
