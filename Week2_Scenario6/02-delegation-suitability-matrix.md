# 02 - Delegation Suitability Matrix

## Decision scale

- `High delegation fit`: agent-led with human oversight.
- `Medium delegation fit`: human-led with agent support.
- `Low delegation fit`: human-only decision authority.

## Matrix (all 4 streams)

| Task cluster | Input structure | Determinism | Exception pressure | Risk if wrong | Delegation fit | Required gate |
|---|---|---|---|---|---|---|
| Scope metadata completeness check | High | High | Low | Low-Med | High | Agent flags; AE reviews exceptions |
| Initial in-scope/out-of-scope edge check | Medium | Medium-High | Medium | Medium | Medium | AE confirms all rejects |
| Borderline scope interpretation | Medium-Low | Low | High | High | Low | Mandatory EiC/AE escalation |
| Methodological red-flag detection (explicit failures) | Medium | Medium | Medium | High | Medium | AE sign-off required |
| Borderline adequacy assessment | Low-Medium | Low | High | High | Low | Mandatory AE + optional EiC review |
| Novelty evidence extraction and prior-work map | Medium | Medium | Medium | Medium-High | Medium | AE reviews evidence packet |
| Borderline novelty adjudication | Low | Low | High | High | Low | Mandatory AE + EiC escalation |
| Similarity threshold interpretation with context | Medium | Low-Medium | High | High | Low-Medium | Mandatory human review on threshold breaches |
| Clear plagiarism-risk pattern detection | Medium-High | Medium-High | Medium | High | Medium | AE sign-off required |
| Writing-quality triage (reviewer readability baseline) | Medium | Medium | Medium | Medium | Medium | AE confirms reject-level writing decisions |
| Similarity override rationale drafting | Medium | Medium | Medium-High | High | Medium | Named human approval for override decisions |
| Rationale draft for scope/method decision | Medium | Medium | Medium | Medium-High | Medium | Named human approval before outbound use |
| Queue prioritization recommendation | Medium | Medium | Medium | Medium | Medium | Human approves priority policy |

## Deterministic vs judgment-heavy boundary

### Deterministic-leaning zone
- Completeness/format checks.
- Clear-signal in-scope or out-of-scope cases.
- Explicit methodological disqualifiers with documented policy criteria.

### Judgment-heavy zone
- Borderline fit cases requiring editorial interpretation.
- Borderline methodology adequacy with mixed evidence.
- Borderline novelty where context and optics complicate substance-only calls.
- Similarity threshold exceptions requiring contextual legitimacy interpretation.
- Cases where operational load balancing changes routing decisions.

## Escalation gates

1. **Scope gate:** ambiguous fit or fairness-sensitive reroute -> escalate.
2. **Method gate:** low-confidence adequacy judgment -> escalate.
3. **Novelty gate:** borderline novelty or AE/EiC disagreement -> escalate.
4. **Similarity gate:** threshold breach or override candidate -> escalate.
5. **Rationale gate:** high-risk desk reject/override requires fuller rationale and named approval.
6. **Policy gate:** if policy text is missing/ambiguous, no autonomous action.

## Archetype mapping

- `Human-led + Automation support`
  - Deterministic screening micro-tasks.
- `Human-led + Agent support`
  - Evidence extraction and rationale drafting in borderline contexts.
- `Agent-led + Human oversight`
  - Narrow, reversible, deterministic pre-checks only.
- `Human only`
  - Final desk-reject/forward decisions in borderline or policy-sensitive cases.

## 20% exception rule (codifiability safeguard)

- If stream-level exception rate exceeds 20%, that stream is treated as non-fully-codifiable.
- Operating rule in that case:
  - agent provides recommendation + uncertainty,
  - mandatory escalation path remains active,
  - no autonomy expansion until exception causes are reduced or policy clarifies criteria.

## ATX suitability gate — per stream

Per ATX scoring reference: pass requires at least Medium on Input Structure, Decision Determinism, and Tool Coverage; no hard block on Risk/Compliance. Results below are for the stream as a whole (individual task clusters vary — see matrix above).

| Stream | Input Structure | Decision Determinism | Tool Coverage | Exception Rate | Compliance Risk | Gate result |
|--------|----------------|---------------------|---------------|----------------|-----------------|-------------|
| Scope/Fit screening | M | M | M | M | M | **Conditional Pass** |
| Methodology adequacy check | M | L–M | M | H | H | **Conditional Pass** (borderline tasks require HITL by design) |
| Novelty assessment | L–M | L | L–M | H | H | **Conditional Pass** (agent-support only; full autonomy fails gate) |
| Similarity + writing quality | M–H | L–M | M–H | H | H | **Conditional Pass** (iThenticate available; interpretation tasks require HITL) |

**Interpretation:** All four streams pass for an **agent-support role**. None pass for a **fully autonomous agent** role — the combination of Low Decision Determinism and High Compliance Risk in borderline tasks disqualifies autonomous final decisions in all streams.

---

## Volume × Value scoring — per stream

Scores per ATX Use Case Scoring Reference, Step 2. Volume reflects decisions requiring agent involvement (not raw manuscript count); Non-Determinism reflects the reasoning burden per case.

| Stream | Execution Frequency (1–5) | Non-Deterministic Decision Effort (1–5) | Agentic Value Score (V × N) | Threshold band |
|--------|--------------------------|----------------------------------------|----------------------------|----------------|
| Scope/Fit screening | 3 | 3 | **9** | Consider agentic — validate TCO |
| Methodology adequacy check | 3 | 4 | **12** | Consider agentic — validate TCO |
| Novelty assessment | 3 | 5 | **15** | Strong agentic candidate |
| Similarity + writing quality | 3 | 3 | **9** | Consider agentic — validate TCO |

**Volume score rationale (score 3 — Regular, ~10–50/day):** Based on discovery data point (Volume 5/5 on 5-point ATX draft scale interpreted as high relative to a single journal; mapped conservatively to score 3 on absolute scale for a single journal receiving ~300–500 submissions/year; score would rise to 4–5 if analysis covers publisher-group volume across multiple journals).

**Primary agentic target by score:** Novelty Assessment (AV 15) — highest reasoning value. However, novelty also has the lowest Decision Determinism and highest Compliance Risk, meaning agent support rather than agent-led is the safe operating mode. See `04-volume-value-analysis.md` for full prioritisation rationale including feasibility gate.

---

## Dependencies for final calibration

- ScholarOne event schema for measurable exception routing.
- Board-approved risk language for false-accept/false-reject trade-off.
- Decision-note taxonomy (audit-grade vs short-note).
