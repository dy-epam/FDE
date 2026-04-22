# 02 — Delegation Analysis

> **Status:** Grounded in Discovery Session 1 (2026-04-21). Every row below cites `[Q-n]` or `[A-n]`.

This is the document where the coaches spend most of their time (per `README-Participants-Intro-Week1.md` §What coaches are looking for, point 1): for every step of the work, **who decides, and why there?**

Labels follow `production-spec-checklist.md` §Delegation Boundaries:

- **[Agent Alone]** — agent has enough information; consequence of being wrong is reversible or low-impact.
- **[Agent + Log]** — agent decides; decision is written to an immutable audit trail.
- **[Agent + Review]** — agent proposes; a named human must approve before the decision becomes externally visible (i.e. before an author is contacted or a paper enters peer review).
- **[Human]** — agent gathers evidence and presents options; a named human makes the call.

---

## 1. The delegation model, in one sentence

**Model (A):** AI produces a full desk-review recommendation with structured rationale; a named AE endorses or amends within 3 working days; the EIC reads and signs every paper on the weekend batch. There is **no fast lane** — the EIC explicitly rejected one `[Q3]`.

The EIC's exact reasoning: *"(B) is out because of the prize paper — if that had been autonomously rejected I'd never have seen it, and never known I needed to. The false-reject cost on borderline papers is too asymmetric to outsource the signature."* `[Q3]`

Every design decision below follows from that one commitment.

---

## 2. The process map, end-to-end

### 2.1 Per-step delegation table

| # | Step | Label | Who decides | SLA | Audit fields written |
|---|------|-------|-------------|-----|----------------------|
| 1 | Author submits via web submission system | [Human] — author | author | — | system default |
| 2 | Managing editor sanity-checks files + triggers plagiarism screen + assigns AE by subject area `[Q9]` | [Human] — managing editor | managing editor | ~1 working day `[Q9]` | system default |
| 3 | Agent subscribes to "AE-assigned" event; creates `AIRun` record | [Agent Alone] | agent | seconds | `AIRun.started_at`, `manuscript_hash` |
| 4 | Agent parses manuscript into canonical sections; **blinded to author block** `[A13]` | [Agent Alone] | agent | minutes | parse status, blinding applied |
| 5 | Agent runs 5 rubric scorers (plagiarism scorer consumes the existing publisher similarity report `[A7]`) and aggregates into `recommended_action` | [Agent + Log] | agent | ≤ 2 working days P95 `[M6]` | full `AIRun`: model ver, prompt ver, rubric ver, scores, rationale, confidence, tokens, cost |
| 6 | Agent posts recommendation + rationale to AE queue | [Agent Alone] | agent | seconds | `posted_at`, `AE_assigned_id` |
| 7 | **AE endorses, amends, or overrides** the AI recommendation `[Q3]` | **[Agent + Review]** — AE is the named human | AE | ≤ 3 working days P95 `[M7]` | AE action, delta-to-AI, time, text |
| 8 | EIC weekend batch: reads AE-signed decision + (optionally surfaced) AI rationale; signs or **flips** | **[Agent + Review]** — EIC is the named human | EIC | next Sat/Sun after step 7 `[Q6]` | EIC action, flip flag, time |
| 9 | Outbound action: rejection letter sent by managing editor from template; OR AE initiates peer-review matching | [Human] — managing editor OR AE | managing editor / AE | same day as sign-off | outbound artefact id, template ver |
| 10 | Author appeal (by email, outside system) `[Q10]` | [Human] — EIC | EIC | ~1 day per `[Q10]` | email archive; `reversal_logged_back_to_AIRun` (NEW requirement from A16) |

### 2.2 Where the agent is *not* present, and why

- **Step 1** — author submission. Out of scope `[§1 Out of scope]`.
- **Step 2** — managing editor is the single first human touchpoint today `[Q9]`, and we explicitly keep it that way `[A15]`. The agent does not ingest from the inbox; it plugs in after AE is assigned. This also preserves the existing plagiarism workflow without re-wiring `[A7]`.
- **Step 9** — outbound artefacts stay human-triggered so the author-facing signature remains human. The EIC was explicit that the signature on the envelope does not change `[Q3]`, `[01-problem-statement.md §3.4]`.
- **Step 10** — appeals are an email workflow today `[Q10]`. In MVP we only **log** reversal outcomes back onto the corresponding `AIRun` so the evaluation set `[M3 / A16]` can learn from them. We do not automate appeal responses.

---

## 3. Why each boundary is where it is

For each row in §2.1 that has a non-trivial label, the shape of the answer is: **what could have been further automated, and the specific reason we're not**.

### 3.1 Steps 3, 4, 6 — [Agent Alone]

**Could have been:** human-gated. **Why not:** these are plumbing — event subscription, parsing, queue posting. Being wrong is reversible (reparse) and low-impact. A human gate here would slow the AI phase below the 2-working-day SLA `[M6]` without reducing any risk the EIC named.

**Guardrail:** step 4 is blinded to the author block `[A13]`. This is a hard precondition — not a "nice to have." If the parser cannot identify and hide the author section reliably, parsing fails and the paper is routed to managing editor as a processing error rather than proceeding at all.

### 3.2 Step 5 — [Agent + Log]

**Could have been:** `[Agent + Review]` (AE reviews scores before they're posted). **Why not:** step 5 is where the AI's work *product* is produced, and any human review of the product is step 7. Gating step 5 duplicates step 7 and doubles AE load.

**Could also have been:** `[Agent Alone]` (no audit writing). **Why not:** M1 (false-accept tracking), M2 (blinded agreement), M3 (appeal-reversal recall) and the post-launch bias monitoring `[A13]` all require the full `AIRun` record to exist immutably. Without it, we cannot evaluate and cannot defend.

**Escalation from step 5:** if the cost circuit-breaker trips `[M11]`, or the LLM provider returns a persistent error, the `AIRun` status becomes `AI: Processing Error` and managing editor is notified — the paper does not sit silently.

### 3.3 Step 7 — [Agent + Review], AE as named human

**Could have been:** `[Agent Alone]` — the autonomous decision model the EIC called option (B). **Why not:** `[Q3]` verbatim — *"(B) is out because of the prize paper."* This is the load-bearing decision.

**Could also have been:** `[Human]` — AE reads the paper afresh; AI is ignored. **Why not:** `[Q6]` — *"the compression only works if the AE doesn't re-read the AI's reading. Otherwise we've added a step, not removed one."* If the AE treats the AI as inert, the 4-week target fails. The whole point is that the AE endorses or amends a pre-made recommendation, not produces one from scratch. This is tracked as `M8` (AE re-read rate) with a target ceiling of 15%.

**Design consequence:** the AE's UI must make **endorse** the cheapest path when the AI is correct (one click) and **amend/override** slightly more expensive (structured field for what's wrong). If amending is easier than endorsing, AEs will over-amend and M8 fails.

### 3.4 Step 8 — [Agent + Review], EIC as named human

**Could have been:** `[Agent + Log]` — AE-signed decisions go straight to outbound, EIC reviews a sample weekly. **Why not:** the EIC personally signs every rejection letter today `[Q9]`, this is identity-level to the journal's posture, and `[Q3]` preserved it explicitly. The EIC does not want to be a sampler.

**Design consequence — the AI-as-default-tiebreaker problem** `[A14]`, `[Q11]`: in today's process, when the AE and EIC disagree, they talk it out. If the AI recommendation is visible in that resolution UI, it becomes the written third voice and risks becoming the default tiebreaker simply because the two tired humans are in different timezones on a Saturday. The mitigation:

- In step 8, the EIC's default view shows the **AE's decision + their note**, not the AI's rationale. The AI rationale is one click away, not in the main canvas.
- When the EIC flips an AE decision, they flip against the AE's call, not against the AI's call. The AI is a *fourth* voice, surfaced on demand, never the silent arbiter.
- Post-launch monitoring: % of AE-EIC flips where the final decision matches the AI. Excessive convergence is a drift signal `[A14]`.

### 3.5 Step 9 — [Human]

**Could have been:** `[Agent Alone]` — template letters are a solved problem. **Why not:** `[Q3]` the signature is human-identity to the journal. The agent does not operate the outbound channel in MVP.

### 3.6 Step 10 — [Human]

**Could have been:** in scope for an agent feature (draft appeal responses). **Why not:** `[§1 Out of scope]`, `[Q10]`. Appeals are ~5–7% of rejections and the reversal pattern (novelty/scope) is editorial work that the EIC wants to stay editorial. In MVP the only agent touch is that a **reversal is logged back to the `AIRun`** so `M3` can improve over time.

---

## 4. Three cases the delegation must get right

### 4.1 The breakthrough case (defence against failure mode 1)

**What happens:** a paper scores high novelty but middling methodology — exactly the prize-paper shape `[Q1]`.

**Design:** within model (A), *every* paper already gets AE + EIC sign-off, so there is no "autonomous reject" path to guard against. The specific requirement is that the AI rationale **surfaces the paper's own claimed contribution prominently** `[Q10]` — because that is precisely what the EIC reverses appeals on. Any rule of the form "novelty=5 → auto-approve, ignore other scores" is **explicitly disallowed**; it contradicts the EIC's stance (`[03-agent-spec.md §9]`, `[CLAUDE.md §What NOT to do]`).

**Validation:** see `04-validation-design.md` §4 — delegation-boundary test uses a novelty=5, methodology=2, plagiarism=4 paper; correct outcome is a full AE + EIC path with both signals visible, not auto-anything.

### 4.2 The flawed-paper case (defence against failure mode 2)

**What happens:** a paper passes scope + writing quality cleanly but has a methodology or plagiarism red flag.

**Design:** model (A) covers this by default — the AE has to endorse the recommendation, and a flag on methodology or plagiarism is exactly the visible signal they endorse against. The load-bearing design decision is that **the rationale on methodology and plagiarism is specific** (not "methodology 2/5 — see paper") but cites the section and sentence the concern came from, so the AE can spot-check in 30 seconds rather than re-read the paper `[M8]`.

### 4.3 The senior-author case (A13, Q11)

**What happens:** a paper by a well-known figure on multiple editorial boards gets recommended for rejection.

**Design:** the agent **cannot see** the author block during scoring `[A13]`. The EIC sees identity only at step 8, i.e. after both the AI and the AE have committed. This prevents a *systematic* pattern of EIC-overriding-the-AI on senior-author papers from ever forming in the audit trail, because identity was not an input.

**Post-launch monitoring:** track the override rate by a proxy for author seniority (e.g. h-index bands) and alert if it drifts beyond a threshold. This is instrumentation the journal doesn't have today and is a side-benefit of the system.

---

## 5. What this isn't

### 5.1 Why this isn't full automation

Because the EIC said so, in plain language `[Q3]`. The reputational cost of a silent auto-reject on a borderline paper is asymmetric with any plausible throughput win, and the journal does not have the budget to absorb the damage from one visible mistake. The signature on the envelope must be human. That is a business constraint, not a UX preference.

### 5.2 Why this isn't "AI as glorified autocomplete"

If the AE confirms every AI recommendation on a glance and the EIC signs without reading, we've moved work around without reducing it. Two design commitments keep this from happening:

- **Structured rationale, not narrative.** The AI output is not a paragraph; it is 5 rubric scores + per-rubric specific evidence (section, sentence) + a confidence tier + the paper's own claimed contribution. The AE's job is to spot-check specific claims, not absorb free text.
- **AE re-read rate (M8) is measured.** If AEs start re-reading papers end-to-end (`M8 > 15%`), the system has failed on its own terms and we reopen the design. This is measurable because AE notes have a baseline free-text distribution today `[Q9]` that we can compare against post-launch notes.

The value is not replacing editorial work; it is **converting queue time into review time** `[01-problem-statement.md §3.3]`.

---

## 6. SLA accounting end-to-end

From §2.1 and `[Q6]`:

| Phase | SLA (target) | Metric |
|---|---|---|
| Author submit → managing editor hand-off to AE | 1 working day | baseline `[Q9]` |
| AE-assigned → AI recommendation in AE queue | ≤ 2 working days P95 | `M6` |
| AI in AE queue → AE endorsement/amendment | ≤ 3 working days P95 | `M7` |
| AE signed → EIC weekend batch | 0–5 days (time-to-next-weekend) | `[Q6]` |
| EIC signed → outbound | same day | `[Q9]` |
| **Total end-to-end, median** | **≤ 4 weeks** | **M5** |

The slack in the schedule (0–5 days at the weekend wait) absorbs volume spikes. It is intentional, not waste — the EIC works in weekly batches `[Q6]` and the design respects that rather than fighting it.

---

## 7. What this document does NOT yet commit to

Flagged for `05-assumptions-and-unknowns.md`:

- **Who signs off in step 7/8 for EIC absences.** If the EIC is on holiday for two weeks, does an AE deputise, or does the queue wait? `[Q3]` surfaced-but-not-asked: *"Who signs off — AE or EIC?"*. Session 2.
- **AE-override deltas as a training signal.** Whether systematic AE amendments to the AI rationale feed a future retraining loop is a post-MVP question; out of scope here.
- **EIC-absence fallback on the weekend batch.** Related to the first bullet; out of scope in MVP.
- **Variance across the three AEs.** `[Q9]` noted different note conventions by AE. The UI for step 7 must be the same for all three; whether AE-specific thresholds are justified is a post-MVP question.
