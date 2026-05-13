# Iteration 1 — Diagnosis

> Categories used (Week 1 taxonomy + Week 2 addition):
> - **1 — Spec Ambiguity:** the document gives an incomplete or inconsistent definition
> - **2 — Builder Misread:** builder misinterpreted a clear instruction
> - **3 — Test Problem:** test expectation diverges from the stated algorithm
> - **4 — Design Gap:** the document is silent on something that requires a design decision
> - **5 — Delegation Boundary Gap** (Week 2): builder cannot determine whether a step should be fully agentic, agent-led, or human-led from the document alone

---

## Gap 1 — `match_confidence` scale undefined for A2 output

- **What was asked:** A2 outputs an "enriched reference list" with a `match_confidence` field.
- **What got built:** `match_confidence` typed as `float`; `CROSSREF_SCORE_THRESHOLD = 0.35` assumed based on builder judgment, labelled as an assumption in source. Documented in `output.md` A1.
- **Evidence:** APD §3 A2 output column says `match_confidence` without defining range, thresholds, or calculation method. No §5 or §8 entry clarifies it.
- **Category:** 1 — Spec Ambiguity
- **Root cause:** The APD names the output field but treats the scoring contract as implied. Without a defined scale, any downstream comparison (E1 "20% fail" trigger, K5 "≥80% match rate") is ambiguous — what constitutes a "failed" match?
- **Fix location:** APD §3 A2 (output definition); add: match_confidence range 0.0–1.0, threshold for "matched" vs "unmatched" (suggest ≥0.5 for DOI match, ≥0.35 for title match), and whether the E1 trigger counts all matches below the threshold.

---

## Gap 2 — SMALL_DELTA_RISK threshold value absent

- **What was asked:** A5 triggers "when proximity_score_raw exceeds a deterministic threshold."
- **What got built:** `NoveltyFlagGenerator` stubbed entirely — not because of A1 dependency alone, but because the threshold cannot be coded without a number. Documented in `output.md` A2.
- **Evidence:** APD §3 A5 says "deterministic threshold" but never gives the value. The word "deterministic" implies a fixed number exists; the document just doesn't state it.
- **Category:** 1 — Spec Ambiguity
- **Root cause:** The APD describes the _mechanism_ (threshold comparison) but omits the _parameter_ (the threshold value). A builder cannot write a deterministic trigger without a number. This gap also makes K4 (SMALL_DELTA_RISK precision monitoring) unmeasurable until the threshold is set.
- **Fix location:** APD §3 A5 — add: "proximity_score_raw ≥ [X] triggers SMALL_DELTA_RISK." The exact value requires editorial calibration (Discovery Q3/Q6), but a provisional value should be stated with a flag that it is provisional.

---

## Gap 3 — OPTICS_RISK_VENUE trigger conditions: "high overlap" and "same venue" undefined

- **What was asked:** A6 triggers "when cited work is from same venue/year and claim overlap is high."
- **What got built:** `NoveltyFlagGenerator` stubbed. Two separate undefined terms in a single trigger condition. Documented in `output.md` A3 and A4.
- **Evidence:** APD §3 A6 uses "high" without a threshold and "same venue" without a definition (ISSN match? string match? publisher match?).
- **Category:** 1 — Spec Ambiguity (two sub-ambiguities in one trigger)
- **Root cause:** The APD describes the editorial intuition ("looks like they published this already in the same venue") but does not translate it into executable conditions. Because A6 is the trigger for EiC escalation (E3), the threshold is consequential — a too-low threshold will flood EiC with false escalations.
- **Fix location:** APD §3 A6 — define: (a) "high overlap" as `proximity_score_raw ≥ [Y]`; (b) "same venue" as `reference.journal == cited_work.journal` (case-insensitive ISSN or short-name match); (c) "same year" as `|reference.year - cited_work.year| ≤ 1`.

---

## Gap 4 — `proximity_score_raw` algorithm undefined

- **What was asked:** A3 builds a proximity map with `proximity_score_raw` for each claim-reference pair.
- **What got built:** `ProximityMapBuilder` stubbed; `ProximityEntry.proximity_score_raw` typed `float` with no bounds. Documented in `output.md` A5.
- **Evidence:** APD §3 A3 output column names `proximity_score_raw` and `overlap_type` without specifying the algorithm, input representation, or normalisation range. A3 is the core value-generating activity — its absence leaves A5 and A6 permanently stubbed even if A1 were resolved.
- **Category:** 4 — Design Gap
- **Root cause:** The APD correctly identifies A3 as blocked pending A1, but this diagnosis reveals a secondary gap: even if A1 were unblocked, a builder still could not implement A3 from this document alone. The algorithm choice (keyword overlap, embedding similarity, citation graph) is a design decision the APD defers without flagging it as a decision.
- **Fix location:** APD §3 A3 — add a sub-section: "Proximity scoring algorithm (iteration 1 candidate): [specify algorithm]. Range: [0.0, 1.0]. Reference implementation: [e.g., TF-IDF keyword overlap or cosine similarity over title+abstract embeddings]." This can be marked provisional pending editorial calibration.

---

## Gap 5 — Audit log write destination and immutability mechanism

- **What was asked:** A9 logs an immutable audit record after human decision.
- **What got built:** `AuditLogStore` Protocol with `InMemoryAuditLogStore` for tests. Production implementation not built. Documented in `output.md` A6.
- **Evidence:** APD §8 says "A9 audit trail write destination undefined" and marks it as blocked. However, the APD also says "immutable post-write; any correction requires EiC authorization" — this is a governance requirement with real technical implications (append-only file? DB with no UPDATE? WORM storage?). No target system type is stated.
- **Category:** 4 — Design Gap
- **Root cause:** The APD correctly flags the gap but treats it as a discovery question. For the build, even a provisional candidate (JSONL append-only file, for instance) would have allowed a working implementation instead of a Protocol stub. The immutability claim is a governance requirement that needs to be grounded in a concrete mechanism.
- **Fix location:** APD §8 A9 row — add: "Interim implementation: append-only JSONL file at a configurable path (no deletes, no overwrites). Long-term target to be confirmed in discovery. Immutability enforced at application level by never calling delete/update; audit log reconciliation job checks record count daily."

---

## Gap 6 — Workflow orchestration / event trigger schema absent

- **What was asked (implied):** The APD describes triggers for each activity ("Submission enters S3 queue," "AE records decision") as if a workflow layer exists.
- **What got built:** No event listener, no orchestration layer. Documented in `output.md` A7 and G3.
- **Evidence:** APD §3 trigger column specifies ScholarOne workflow state events for A1 and A9 but the document contains no information about the event format, polling mechanism, or pub/sub topology. No §5-equivalent contract for the trigger layer.
- **Category:** 4 — Design Gap (Week 2 variant: this is also a delegation boundary gap — the APD does not specify whether the agent is push-triggered, pull-triggered, or manually invoked)
- **Root cause:** The activity catalog specifies _what_ triggers each activity but not _how_ the agent learns about the trigger. This is normal for a purpose document but creates a build gap: the agent cannot run end-to-end without a defined invocation interface.
- **Fix location:** APD §3 — add a "Trigger mechanism" row or a §9 Integration Interface section specifying: (a) how A1 is invoked (webhook from ScholarOne? scheduled poll? manual CLI call?); (b) how A9 trigger is received. Even "manual invocation via CLI for iteration 1" closes this gap.

---

## Gap 7 — A8 rationale template language stubs entirely absent

- **What was asked:** A8 generates a draft rationale template with "approved language stubs for common patterns."
- **What got built:** `RationaleTemplateGenerator` stubbed; `RationaleTemplate.language_stubs: list[str]` initialised empty. Documented in `output.md` A6.
- **Evidence:** APD §3 A8 says "approved language stubs for common patterns (small-delta, restatement, genuine contribution)" but nowhere in the document are these stubs defined, sourced, or even described in skeleton form. The APD also correctly notes A8 is blocked on AI governance policy (U-03).
- **Category:** 5 — Delegation Boundary Gap (Week 2 specific)
- **Root cause:** The APD identifies A8 as "Proposes + Human Approves" but does not resolve whether _any_ of the draft text can be AI-generated (even as fill-in-the-blank stubs with placeholders). This ambiguity means a builder cannot distinguish "the agent writes [CLAIM_1 restates PRIOR_2 — AE to confirm]" from "the agent leaves a blank with a label." The delegation boundary between AI-generated scaffolding and human authorship is undrawn.
- **Fix location:** APD §3 A8 autonomy matrix row — add: "Permitted agent output in rationale template: structural scaffolding only (section headers, blank fields, pre-populated flag IDs from A4/A5/A6). No natural-language prose generated by agent until AI governance policy confirmed (U-03). Template structure defined as [provide skeleton here]."

---

## Summary

| Category | Count | Gaps |
|---|---|---|
| 1 — Spec Ambiguity | 3 | Gap 1 (match_confidence scale), Gap 2 (SMALL_DELTA_RISK threshold), Gap 3 (OPTICS_RISK_VENUE conditions) |
| 2 — Builder Misread | 0 | — |
| 3 — Test Problem | 0 | — |
| 4 — Design Gap | 3 | Gap 4 (proximity algorithm), Gap 5 (audit log destination), Gap 6 (workflow orchestration) |
| 5 — Delegation Boundary Gap | 1 | Gap 7 (A8 language stubs — where does agent scaffolding end and human authorship begin?) |

**Key finding:** The APD contains zero Category 2 or 3 issues — the builder read it faithfully and tests match the stated behavior. All gaps are either spec ambiguities (missing parameter values for stated mechanisms) or design gaps (silent on algorithm choices and the trigger interface). The single delegation boundary gap (A8) is the Week 2 anti-pattern the build loop is designed to expose: the autonomy matrix says "Proposes + Human Approves" but does not define what the agent is permitted to *propose*, leaving the builder unable to distinguish an AI-drafted sentence from a structural placeholder.
