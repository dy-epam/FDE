# 01 — Problem Statement & Success Metrics

> **Status:** Grounded in Discovery Session 1 (2026-04-21). Every non-trivial claim below cites either `[SCENARIO]` (given in the 5-line problem text) or `[Q-n]` / `[A-n]` (the discovery transcript and assumption log).

Read alongside:

- [`discovery/discovery-results.md`](./discovery/discovery-results.md) — the transcript cited below
- [`05-assumptions-and-unknowns.md`](./05-assumptions-and-unknowns.md) — load-bearing reasoning register

---

## 1. The business situation

A mid-tier academic journal in applied statistics. Canonical numbers from the scenario text:

| Metric | Value | Source |
|---|---|---|
| Submissions/year | ~1,400 | `[SCENARIO]` |
| Editor-in-chief | 1 person, 20% time | `[SCENARIO]` |
| Associate editors (AEs) | 3 | `[SCENARIO]` |
| Desk-rejection rate | ~55% | `[SCENARIO]` |
| Submissions reaching peer review | ~45% (~630/year) | derived from `[SCENARIO]` |
| Time-to-first-decision (T2FD) | ~11 weeks, median | `[SCENARIO]` + `[Q6]` |
| Peer-reviewer pool state | burning out; marginal papers reach them | `[SCENARIO]` |

Roles the agent interacts with (revealed by `[Q9]`):

- **Author** — submits via the journal's web submission system.
- **Managing editor** — first human touchpoint; light sanity check on files/cover letter/format; triggers the plagiarism screen; assigns one of three AEs by subject area. Owns the desk-reject letter template. Not in the original scenario text.
- **Associate editor** — reads the paper; writes a free-text recommendation into the "editor's-note" field of the submission system.
- **Editor-in-chief (EIC)** — batches sign-offs on weekends; occasionally flips an AE's call; signs every rejection letter under their name.
- **Peer reviewer** — receives a paper after EIC sign-off; this pool is the one burning out.

The two named failure modes that drive every design decision, in the EIC's words (`[Q1]`, `[Q3]`):

1. **False reject of a breakthrough paper.** Anchored in the EIC's memory of a paper they desk-rejected three years ago that was picked up elsewhere and won a best-paper prize. The EIC still keeps that email. *"I won't sign up to zero — zero is how you end up desk-rejecting the next prize-winning paper because you got nervous."*
2. **False accept of a fundamentally flawed paper reaching peer reviewers.** Anchored in a fabricated-dataset paper eighteen months ago; two peer reviewers spent ~20 hours before one of them spotted the fabrication. One of those two reviewers declined the EIC's next three invitations. *"That's the failure I'm trying to avoid repeating, and the one the board would hear about."*

These are not abstract risks. They are specific events that shape how the EIC talks about every decision boundary.

---

## 2. Problem statement — user perspective

### 2.1 Editor-in-chief

**Today.** Spends roughly every Saturday morning batch-processing AE recommendations. Occasionally flips — discussed by email. Gets an appeal by email (not through the system) roughly once per 15–20 desk rejections `[Q10]`. Personally remembers the prize-paper and the fabricated-dataset cases; reputational stakes live in their head, not in a metric.

**After.** Still reads every decision and signs every letter — the AI doesn't change the signature on the envelope. The change is: on Saturday, the weekly queue is shorter (AE endorsements have landed on weekdays, not accumulated), the rationale in front of them is structured rather than free-text-on-a-weekend, and the decision is "confirm or flip" with better visibility into the AI's reasoning. `[Q3]` picks this model unambiguously.

### 2.2 Associate editor

**Today.** Reads abstract + intro + methods on roughly a third of submissions; writes an unstructured recommendation into a note field whenever they get an hour. Variance across the three AEs is high — different note conventions, different day-of-week rhythms `[Q9]`.

**After.** Receives the paper already scored by the AI against the five rubrics `[Q7]`, with a rationale. Endorses, amends, or overrides within three working days `[Q6]`. Critical constraint: **the AE must not re-read the paper end-to-end**. If they do, we've added a step, not removed one `[Q6]`. Editor-voiced, load-bearing, validated in `04-validation-design.md` as an observable behaviour.

### 2.3 Managing editor

**Today.** First human touchpoint. Sanity-checks format, triggers plagiarism screen (publisher tool, likely iThenticate), assigns AE by subject area `[Q8]`, `[Q9]`.

**After.** Unchanged on the upstream side. Gains: the existing plagiarism report is consumed by the AI pre-read rather than re-run `[A7]`.

### 2.4 Peer reviewer

**Today.** Receiving too many marginal papers `[SCENARIO]`. The fabricated-dataset case cost two reviewers ~20 hours and burned one relationship `[Q1]`.

**After.** Receives fewer marginal papers — a direct consequence of the EIC's reduced false-accept rate (§4.1). Does not interact with the AI directly.

### 2.5 Author

**Today.** Waits ~11 weeks for first decision, a duration the scenario text names as a pain point. On rejection, receives a template-derived letter under the EIC's name.

**After.** Waits ~4 weeks for first decision (§4.2). Rejection letters carry the same human signature. Appeals path `[Q10]` unchanged in MVP.

### 2.6 Author of a rejected paper — the appeal case

**Today.** ~5–7% of rejected authors appeal by email; ~20–25% of those appeals win a reversal; **reversals are almost always on novelty or scope** `[Q10]`. The EIC calls this "where the desk step is weakest."

**After.** This audience is why the AI rationale must surface the paper's own claimed contribution prominently `[Q10]`. The reversal rate is an MVP-relevant quality signal (§4.1), not just an edge case.

---

## 3. Problem statement — business perspective

Why the journal pays for this, in descending order of importance (anchored by the EIC's own emphasis during `[Q1]`–`[Q3]`):

### 3.1 Reputation risk containment (primary)

The editor-in-chief's posture: the journal is "the place your community is visible"; reputational damage is the one thing the thin editorial budget cannot absorb `[SCENARIO]`, `[Q2]` persona. The concrete posture is **symmetric** — neither a zero-false-accept target nor a zero-false-reject target — and the defence is procedural: a named human signs every paper out `[Q3]`.

### 3.2 Peer-reviewer pool retention

The scenario flags burnout; `[Q5]` exposes that the journal does not measure it today. The business payoff of this project is not "AI speed" — it's whether the 12-month re-invitation rate `[Q5]` stops falling. Without this metric moving, the project is a throughput exercise dressed up as a pool-retention win.

### 3.3 Editor time and AE hygiene

EIC is at 20% time `[SCENARIO]`; AEs' real attention per paper is 40–90 minutes combined with EIC `[Q6]`. The design goal here is not "save editor hours" (the total is small). It is to convert **queue time** — currently most of the 11 weeks `[Q6]` — into review time, and to give AEs structured input instead of blank-field free-text.

### 3.4 Board-facing story the EIC can defend

The EIC has a board conversation for any recurring spend above a few thousand USD/year `[Q2]` persona. The story that works is "we halved time-to-first-decision with a named human on every letter, reusing our existing plagiarism contract" — not "we automated desk review." The MVP must map to that story, not to a larger narrative.

---

## 4. Success metrics

Every metric below is testable. Modal verbs replaced with "must" / "will" / "is". Every number carries a source. Unknowns are explicit and routed to `05-assumptions-and-unknowns.md`.

### 4.1 Decision-quality metrics

#### M1 — "Should-have-caught" false accepts

**Definition.** Peer reviewers flag a methodological problem or fabrication/plagiarism that the desk step should have caught, counted per calendar year.

**Baseline (inferred by EIC, `[Q1]`):** 8–10 methodological misses/year + 1–2 outright fabrication/plagiarism/year = **~10–12/year combined**.

**Target (MVP, +12 months):** ≤**2/year combined**. **Zero is explicitly refused** `[Q1]`.

**Measurement:** prospective tag on every peer-reviewer rejection where the stated reason is "desk should have caught this"; one signal per incident. Includes a back-tagging sweep for comparability.

**Linked assumption:** `A10`. The number shape is known; the exact target may shift by a factor of two after EIC consults AEs. Target stays `[Flagged for Validation]` on the number.

#### M2 — Agent–EIC blinded-agreement rate

**Definition.** On a held-out set of ~200 historical manuscripts, the EIC re-reviews blind to the system's recommendation. The metric is the percentage where the EIC's blinded decision matches the agent's recommendation.

**Baseline.** N/A — this is a gate, not a KPI moving from a baseline.

**Target (pre-launch gate):** ≥ 85% on non-appeal-reversal cases, ≥ 70% on appeal-reversal cases (the deliberately harder set, `A16`). The 85% figure is **not** the scenario's "90%" — that framing was ill-specified `[review.md §1]` and has been replaced with a specific protocol.

**Measurement:** one-off pre-launch gate on the labelled evaluation set. Repeated every 3 months post-launch as drift check.

**Linked assumption:** `A2`, `A16`. Both are `[Flagged for Validation]` — contingent on managing editor producing extractable data.

#### M3 — Appeal-reversal-detection recall

**Definition.** Of the 20–40 historical cases where an author appealed a desk rejection and the EIC reversed, the fraction where a retrospective run of the agent on the original submission flags the same concern the reversal cited.

**Baseline.** N/A — new metric.

**Target:** ≥ 60% recall on the reversal set. Chosen because a higher bar would be unrealistic (these are the exact cases the journal itself got wrong); lower would fail to address the prize-paper failure mode.

**Measurement:** one-off pre-launch + every 6 months on any new reversals.

**Linked assumption:** `A16`. `[Flagged for Validation]`.

#### M4 — Confidence calibration

**Definition.** Spearman correlation between agent-reported confidence and agent-EIC blinded agreement on the same evaluation set.

**Baseline.** N/A.

**Target:** ≥ 0.5 Spearman. This is a **monitoring-grade** metric, not a routing gate, because `[Q3]` removed all confidence-based routing `[A9]`.

**Measurement:** same run as M2.

**Linked assumption:** `A9`.

### 4.2 Throughput metrics

#### M5 — Time-to-first-decision (T2FD), median

**Definition.** Clock from author's submission timestamp in the web submission system to the first outbound communication (desk-reject letter OR peer-review invitation sent to first reviewer).

**Baseline:** ~11 weeks median `[Q6]`, but the tail shape is unknown.

**Target (MVP, +12 months):** **median ≤ 4 weeks**. 2 weeks is a stretch target; 4 weeks is what the EIC will commit to at the board `[Q6]`.

**Measurement:** submission-system timestamp diff, per paper, monthly rolling median + P90.

**Linked assumption:** `A5`. `[Known]` on the shape; the P90 tail is `[Flagged for Validation]`.

#### M6 — AI-phase SLA

**Definition.** Clock from paper's arrival in agent queue (post-managing-editor hand-off, `A15`) to AI recommendation landing on AE's desk.

**Baseline.** N/A — new capability.

**Target:** **≤ 2 working days** per paper, P95.

**Measurement:** agent-internal timestamp; per-paper, weekly P95.

**Linked assumption:** `A5`, `A15`.

#### M7 — AE-phase SLA

**Definition.** Clock from AI recommendation landing on AE's desk to AE endorsement/amendment/override logged in the system.

**Baseline.** Unmeasured today.

**Target:** **≤ 3 working days** per paper, P95.

**Measurement:** system timestamps, P95 weekly.

**Linked assumption:** `A5`.

#### M8 — AE re-read rate (load-bearing constraint, not a KPI)

**Definition.** Fraction of AE actions where the AE's endorsement text adds substantive new analysis (proxy: word count > threshold, and/or novel issues not in the AI rationale) — i.e. the AE re-read the paper rather than checked the AI's reading.

**Baseline.** N/A.

**Target:** ≤ **15%**. Rationale: EIC flagged that if the AE re-reads the paper end-to-end, "we've added a step, not removed one" `[Q6]`. This is the single make-or-break behaviour for the throughput story. Measuring it is harder than measuring it indirectly via M7; the spec design must make not-re-reading cheap.

**Measurement:** heuristic on AE-note deltas post-AI vs pre-AI baseline (requires baseline free-text notes; `A2`). Monthly.

**Linked assumption:** `A5`, `A14`.

### 4.3 Peer-reviewer-load metrics

#### M9 — 12-month peer-reviewer re-invitation acceptance rate

**Definition.** Of reviewers who completed one review in the trailing 12 months, the fraction who accept the next invitation within the following 12 months. EIC's preferred proxy `[Q5]`.

**Baseline.** EIC estimate **~35% acceptance today, vs ~50% five years ago** — self-flagged as "guess, would verify before quoting" `[Q5]`. Actual baseline requires data pull.

**Target (MVP, +12 months):** **trend reversal** — acceptance rate must not decline year-over-year, and on a pre-specified cohort (reviewers who handled MVP-era papers) it is higher than the journal average.

**Measurement:** system-level rolling 12-month cohort analysis, quarterly.

**Linked assumption:** `A11`. `[Flagged for Validation]` on the baseline number.

#### M10 — Marginal-paper reach into peer review

**Definition.** Fraction of papers reaching peer review that would have been filtered out by the MVP's decision logic applied retrospectively. Serves as the "fewer marginal papers reach reviewers" signal from the scenario text.

**Baseline.** N/A.

**Target:** ≥ **20% reduction** in papers where peer-reviewer consensus is "should have been desk-rejected" `[M1]` sub-signal. Number is a placeholder pending data.

**Measurement:** M1 subset, monthly.

**Linked assumption:** `A11`.

### 4.4 Cost metrics

#### M11 — Cost per manuscript (all-in)

**Definition.** Total LLM tokens + hosting + infra, amortised per manuscript processed. Plagiarism is **not** in this number — publisher pays `[A7]`.

**Baseline.** N/A.

**Target:** **≤ $3 per manuscript** processed. At ~1,400/year this caps annual run-rate at ~$4,200.

**Measurement:** monthly billing ÷ papers processed.

**Linked assumption:** `A8`.

#### M12 — Board-defensibility: annual recurring spend

**Definition.** Total annual recurring spend attributable to this system, including any vendor subscriptions and hosting.

**Baseline.** N/A.

**Target:** **< $5,000/year** in MVP. Matches the EIC's unspoken ceiling for "doesn't need a new board conversation every year" `[Q2]` persona.

**Measurement:** annual.

**Linked assumption:** `A8`.

---

## 5. Success metric hierarchy (what trumps what)

If two metrics conflict, this is the tie-break order. Grounded in Q1/Q3 — the EIC's repeatedly voiced priorities.

1. **M1** (false accepts) — reputation is the thing the journal cannot absorb losing.
2. **M3** (appeal-reversal recall) — this is where the prize-paper failure mode lives.
3. **M9** (reviewer re-invitation) — the actual business pain named in the scenario text.
4. **M5** (T2FD) — the visible, board-reportable headline.
5. **M2** (blinded agreement) — the gate on going live at all; once passed, not the steering metric.
6. **M11 / M12** (cost) — must stay inside caps, but not a driver.
7. **M6 / M7 / M8** (internal SLAs) — instrumentation for M5 and M9, not standalone goals.

In particular: **we will trade M5 speed for M1 safety**. The EIC explicitly rejected a fast lane `[Q3]`.

---

## 6. Out of scope (explicit)

In MVP, the agent does NOT:

- **Peer-review matching or peer review itself.** `[SCENARIO]` bounds desk-review only.
- **Author communication.** Every author-facing letter ships under the EIC's human signature `[Q3]`.
- **Plagiarism screening.** Publisher-owned and unchanged `[A7]`. The agent consumes the existing similarity report.
- **Inbox/email ingestion.** The managing editor remains the first touchpoint `[A15]`; the agent plugs in after AE assignment.
- **Language editing or copyediting.**
- **Statistical replication of the paper's results.**
- **Author-identity decisions.** Agent is blinded to author block at scoring time, regardless of whether the journal runs double-blind review for the downstream peer-review phase `[A13]`.
- **Appeal handling.** Appeals arrive by email outside the submission system `[Q10]` and remain a human workflow in MVP. Post-MVP, appeal-reversals feed the evaluation set (`M3`) but do not become an agent feature.
- **Replacing the submission system.** Agent integrates with the existing web system `[A12]`, `[A15]` — it does not become a system of record.

---

## 7. Honest note on what's load-bearing

A reviewer should know which of the numbers above are firmest and which are placeholders:

- **Firm (client-grounded):** target shape for M1 (≤2/year, zero refused); option (A) as the adoption model (drives M8 design); 4-week T2FD target (M5); re-invitation rate as the burnout proxy (M9); ~$3/paper ceiling (M11).
- **Placeholder (FDE-proposed, to be validated):** M2's 85% / 70% split; M3's 60% recall bar; M8's 15% re-read ceiling; M10's 20% reduction figure. These are FDE design proposals sized against what's typical for the task shape, not editor-voiced numbers. They move first if a reviewer challenges them.
- **Gated on data:** M9 baseline (`A11`), M2/M3 evaluation sets (`A2` + `A16`) — everything downstream of a managing-editor data probe.
