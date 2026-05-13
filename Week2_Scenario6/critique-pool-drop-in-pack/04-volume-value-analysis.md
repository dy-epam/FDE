# 04 - Volume × Value Analysis

## Purpose

Plot the four desk-review work streams against the ATX Volume × Value grid to identify the primary agentic target, justify sequencing, and provide a preliminary economics sense-check.

## Step 1 — Suitability gate per stream

Pass criteria (ATX scoring reference): at least Medium on Input Structure, Decision Determinism, and Tool Coverage; no hard block on Risk/Compliance.

```
Use Case: Scope/Fit Screening
Process: JASI Desk Review — Stream 1
Volume: ~300–500 submissions/year (~2–4/working day for single journal;
        10–20/day for publisher group — assumption A-06)

Suitability gate:
  Input structure:       M   (metadata structured; manuscript body semi-structured)
  Decision determinism:  M   (clear-edge cases rule-based; borderline = judgment)
  Tool coverage:         M   (ScholarOne API available; scope policy retrievable)
  Exception rate:        M   (borderline scope cases moderate; historical rate TBC)
  Compliance risk:       M   (reversible at desk stage; wrong rejects carry fairness risk)
  Gate result:           Conditional Pass
```

```
Use Case: Methodology Adequacy Check
Process: JASI Desk Review — Stream 2
Volume: Subset of Scope/Fit passers (~60–80% of intake)

Suitability gate:
  Input structure:       M   (methods section semi-structured; design choices vary)
  Decision determinism:  L–M (explicit red flags codifiable; nuanced adequacy = judgment)
  Tool coverage:         M   (ScholarOne manuscript accessible; Crossref available)
  Exception rate:        H   (borderline adequacy with mixed evidence is frequent)
  Compliance risk:       H   (wrong adequacy decision affects publication record)
  Gate result:           Conditional Pass (borderline tasks require mandatory HITL)
```

```
Use Case: Novelty Assessment
Process: JASI Desk Review — Stream 3
Volume: Subset of Methodology passers (~50–70% of intake)

Suitability gate:
  Input structure:       L–M (contribution claims narrative; no structured novelty field)
  Decision determinism:  L   (no deterministic novelty threshold exists in policy)
  Tool coverage:         L–M (Crossref partial; no authoritative novelty-check API)
  Exception rate:        H   (borderline novelty is the most frequent escalation driver)
  Compliance risk:       H   (wrong novelty reject may affect author relationships and journal reputation)
  Gate result:           Conditional Pass — agent-support role only;
                         full autonomy fails gate on Decision Determinism and Tool Coverage
```

```
Use Case: Similarity + Writing Quality Screen
Process: JASI Desk Review — Stream 4
Volume: All submissions receive iThenticate (~same as Stream 1)

Suitability gate:
  Input structure:       M–H (iThenticate output structured; manuscript text semi-structured)
  Decision determinism:  L–M (threshold numeric; interpretation of legitimacy = judgment)
  Tool coverage:         M–H (iThenticate API; ScholarOne; Crossref)
  Exception rate:        H   (threshold overrides with legitimate reuse are common)
  Compliance risk:       H   (plagiarism/misconduct implications if wrong)
  Gate result:           Conditional Pass (iThenticate tasks partially agentic;
                         threshold-breach interpretation requires HITL)
```

---

## Step 2 — Volume × Value scoring

Per ATX scoring reference:
- Execution Frequency (Volume): 1–5 scale.
- Non-Deterministic Decision Effort (Value): 1–5 scale.
- Agentic Value Score = V × N (1–25).

**Volume score basis:** Single-journal mode = score 2 (several/day); publisher-group mode = score 3–4. Scored at 3 here (Regular: ~10–50/day across journal group), consistent with discovery Volume signal of 5/5 on relative scale interpreted as high within academic publishing context. See assumption A-06 for volume sensitivity.

| Stream | Execution Frequency | Rationale | Non-Deterministic Effort | Rationale | AV Score | Threshold band |
|--------|--------------------|-----------|--------------------------|-----------|---------:|----------------|
| Scope/Fit screening | 3 | All submissions; ~10–25/day across group | 3 | Core path rule-based; ~30–40% borderline need interpretation | **9** | Consider agentic — validate TCO |
| Methodology adequacy | 3 | Subset of intake; ~7–20/day | 4 | Follows patterns but requires contextual adaptation; exception handling significant | **12** | Consider agentic — validate TCO |
| Novelty assessment | 3 | Smaller subset; ~5–15/day | 5 | Synthesis of multiple sources; policy interpretation; editorial judgment | **15** | Strong agentic candidate |
| Similarity + writing | 3 | All submissions for iThenticate; ~10–25/day | 3 | Threshold numeric; legitimate-reuse interpretation needs contextual reasoning | **9** | Consider agentic — validate TCO |

---

## Step 3 — Volume × Value quadrant placement

```
Non-Deterministic Effort
5 │                        ● Novelty (AV 15)
  │
4 │         ● Methodology (AV 12)
  │
3 │ ● Scope/Fit (AV 9)     ● Similarity+Writing (AV 9)
  │
2 │
  │
1 │
  └──────────────────────────────────────────
    1       2       3       4       5
                    Execution Frequency (Volume)
```

**Top-right zone (primary agentic targets):** Novelty (AV 15) — highest reasoning value, scored as strong candidate.

**Middle zone (consider with TCO validation):** Methodology (AV 12), Scope/Fit (AV 9), Similarity+Writing (AV 9).

**Primary agentic target:** Novelty Assessment — highest AV score (15). However, Novelty also has the **lowest suitability** (Decision Determinism: Low, Tool Coverage: Low–Medium), meaning the agent operates in evidence-gathering and rationale-drafting mode, not decision-making mode. This is the correct interpretation: high value precisely because the judgment is hard and AE time is most costly here.

**Practical Wave 1 starting point:** Scope/Fit + Similarity+Writing — better suitability gate scores (more of the work is codifiable), lower compliance risk than Novelty, high volume, and shared tooling (ScholarOne + iThenticate) builds integrations reused across all streams.

---

## Step 4 — Preliminary economics sense-check

Assumptions (to be validated — see `05-assumptions-and-unknowns.md` A-06):

```
Baseline cost per desk-review case (human AE time):
  AE time per manuscript (desk review):    ~25 min
  Fully loaded AE cost:                    ~€90/hr (academic, part-time editorial role)
  Baseline cost per case:                  25 min × €90/hr = €37.50/case

Annual baseline (single journal, 400 desk reviews/year):
  400 × €37.50 = €15,000/year
  (Publisher group with 5 journals: ~€75,000/year)

Agent cost model (estimated, pre-calibration):
  Input tokens per case:                   ~8,000 (manuscript abstract + methods + claims + iThenticate)
  Output tokens per case:                  ~1,500 (structured memos, confidence labels)
  Model:                                   Claude Sonnet (mid-tier)
  Token cost estimate:                     ~€0.05 per case (at mid-tier pricing)
  Tool calls per case (API):               ~4–6 (ScholarOne fetch, Crossref, iThenticate)
  Tool call cost:                          ~€0.02 per case
  HITL cost (100% human review in v1):     Not a net saving in v1; saving is in prep time reduction
  Estimated agent infrastructure:          ~€0.05 per case
  Total agent cost per case:               ~€0.12

  Note: Agent cost is negligible relative to human baseline (€0.12 vs €37.50).
  Value is captured through time savings, not cost elimination.

Time saving estimate (AE prep time reduction):
  If agent reduces AE active review time by 40% on non-borderline cases
  and borderline rate is ~35%:
    Non-borderline (65%) × 40% time saving × €37.50 = €9.75 saving/case
    Borderline (35%) × 10% saving × €37.50 = €1.31 saving/case
  Blended saving per case: ~€11.06/case

Annual saving (single journal, 400 cases):
  400 × €11.06 = €4,424/year
  Publisher group (5 journals, 2,000 cases): €22,120/year

Estimated build cost:
  Phase 0–2 (policy closure + data model + Scope/Fit module): ~€30,000
  Full build (Phases 0–7): ~€80,000–120,000

Payback period (publisher group):
  €100,000 build ÷ €22,120/year saving = ~4.5 years

Year 1 ROI (publisher group, single year):
  (€22,120 - €100,000) / €100,000 = -78% (Year 1 negative)

3-year ROI (publisher group):
  (€22,120 × 3 - €100,000) / €100,000 = -33% (still negative)
```

**Economics interpretation:** Pure cost-reduction ROI does not close at current estimates for a single journal. The case depends on:
1. **Scale:** publisher-group deployment across 10+ journals narrows payback to ~2 years.
2. **Quality premium:** reduction in high-impact review errors (false accepts with flawed methodology; false rejects of strong papers) has reputational and subscription-revenue value not captured in the cost model.
3. **AE throughput:** if agent support enables AEs to process 30–40% more submissions without quality loss, volume-driven value improves significantly.
4. **Compounding:** ScholarOne and iThenticate integrations built here reuse across other journal-operations agents (e.g., peer-reviewer matching, editorial board analytics).

**Economic gate:** Proceed to pilot on quality and throughput value basis. Revisit pure cost ROI at publisher-group scale (U-01 through U-07 closures required first).

---

## Step 5 — Feasibility scoring

| Factor | Stream 1: Scope/Fit | Stream 2: Methodology | Stream 3: Novelty | Stream 4: Similarity |
|--------|---------------------|-----------------------|-------------------|----------------------|
| Data availability | 3 | 3 | 2 | 4 |
| System integration feasibility | 3 | 3 | 3 | 4 |
| Compliance risk | 3 | 2 | 2 | 2 |
| Context stability | 4 | 3 | 3 | 4 |
| Organisational readiness | 3 | 3 | 2 | 3 |
| TCO viability | 3 | 3 | 3 | 3 |
| **Total (max 30)** | **19** | **17** | **15** | **20** |

**Scores 1–5 where 5 = fully favourable.**

**Feasibility interpretation:**
- Similarity + Writing Quality (20/30): highest feasibility. iThenticate is structured, schema is stable, tool is already in use. Best candidate for Wave 1 build alongside Scope/Fit.
- Scope/Fit (19/30): second highest. Clear policy boundaries make scope codifiable. AE Tracker uncertainty is the main gap.
- Methodology (17/30): moderate feasibility. Compliance risk higher due to publication-record consequences. Data availability depends on U-01.
- Novelty (15/30): lowest feasibility despite highest AV score. Low data availability for authoritative novelty check; organizational readiness is weakest here (AEs most protective of novelty judgment).

---

## Step 6 — Wave sequencing

| Wave | Streams included | Rationale | Target payback | Key integrations built |
|------|-----------------|-----------|----------------|----------------------|
| **Wave 1** | Scope/Fit + Similarity+Writing | Highest feasibility, shared tooling (ScholarOne + iThenticate), lower compliance risk relative to Novelty/Methodology, builds reusable integrations | ≤ 18 months (quality+throughput basis) | ScholarOne read API, iThenticate API, scope policy RAG, audit log |
| **Wave 2** | Methodology adequacy | Inherits ScholarOne + audit log from Wave 1; higher compliance risk so deferred | 12–18 months from Wave 2 start | Crossref integration, methodology evidence extractor |
| **Wave 3** | Novelty assessment | Highest value but lowest feasibility; requires novelty policy (U-06), organizational trust built from Wave 1–2 success, Crossref matured from Wave 2 | 18–24 months from Wave 3 start | Novelty rubric RAG, prior-work evidence map |

**Primary target recommendation:** Begin with **Wave 1 (Scope/Fit + Similarity+Writing)** to build foundational integrations, establish governance confidence, and demonstrate measurable AE time reduction on the most codifiable work. This funds and de-risks the higher-value but higher-risk Novelty stream.
