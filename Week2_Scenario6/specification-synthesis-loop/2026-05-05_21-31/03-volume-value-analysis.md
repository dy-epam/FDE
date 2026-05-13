# 03 — Volume × Value Analysis
# Scenario 6: JASI Academic Journal Desk-Review Triage

> Status: Specification v1.0 — 2026-05-05
> Source material: enriched_scenarios.md (Scenario 6), discovery-session-result.md, 01-cognitive-load-map.md
> Author: ATX Stage 3 synthesis

---

## 1. Work Streams and Scoring Assumptions

### Work streams under analysis

| ID | Stream name | Annual volume (submissions) | Avg time/case |
|----|-------------|----------------------------|---------------|
| S1 | Scope/Fit Screening | ~1,400 | ~10 min |
| S2 | Methodology Adequacy Check | ~1,400 | ~25 min |
| S3 | Novelty Assessment | ~1,400 | ~20 min |
| S4 | Plagiarism + Writing Quality Screen | ~1,400 | ~10 min |

### Weighting model

| Dimension | Weight | Rationale |
|-----------|--------|-----------|
| Volume signal | 0.40 | Volume drives the raw size of the automation opportunity (time saved at scale) |
| Value signal | 0.40 | Value captures the quality improvement and risk-reduction benefit — the real strategic case for automation |
| Feasibility signal | 0.20 | Feasibility is a build-time constraint, not a permanent ceiling; lower weight because blockers can be resolved through discovery actions |

**Weighted score formula:** `(Volume × 0.4) + (Value × 0.4) + (Feasibility × 0.2)`

### Scoring definitions

**Volume signal (1–5):** Reflects raw case count, time-per-case, and total editorial burden this stream places on the team. Since all four streams process ~1,400 submissions/year, raw volume is identical. Differentiation applies where time-per-case is higher (more burden per unit = higher volume signal value). All four streams are therefore scored 5/5 on raw count. The time-per-case difference creates a secondary burden weighting but does not override the equal-volume baseline in this scenario.

**Value signal (1–5):** Reflects the quality of the editorial decision improved by agent support, the risk reduced if the human makes a better-informed judgment, and the intensity of cognitive demand that agent assistance could relieve. Higher-judgment streams (novelty, methodology adequacy) have higher value signals than more mechanical ones (scope/fit keyword check, similarity score retrieval).

**Feasibility signal (1–5):** Reflects the practical buildability of agent support given current data availability, system integration status, policy clarity, and exception rate. Deterministic streams with confirmed data access score highest. Judgment-intensive streams with unresolved policy dependencies score lowest.

---

## 2. Comparative Scoring Table

| Stream | Volume signal (1–5) | Value signal (1–5) | Feasibility signal (1–5) | Weighted score | Attention-Value (V×Val) | Confidence | Notes |
|--------|-------------------:|-------------------:|-------------------------:|---------------:|------------------------:|------------|-------|
| S1 — Scope/Fit Screening | 5 | 2.5 | 4.5 | 3.90 | 12.5 | Medium | Volume equal across all streams. Value is medium-low: scope decisions are mostly deterministic with a ~10% gray-zone rate; human involvement remains for borderline cases regardless. Feasibility high: metadata-driven, no full-text analysis required. [INFERRED] |
| S2 — Methodology Adequacy Check | 5 | 4.0 | 3.0 | 4.20 | 20.0 | Medium | Value is high: 25 min/case, expert judgment required, significant inter-AE variance risk (BP-4). Feasibility medium: full-text analysis required (ScholarOne access needed), no confirmed methodology rubric (blocked pending U-01 + policy decision). [INFERRED] |
| S3 — Novelty Assessment | 5 | 4.5 | 2.0 | 4.30 | 22.5 | Medium | Value is highest: 20 min/case, most judgment-intensive, EiC involvement required on borderline cases (BP-5, BP-3), author-relationship risk at stake. Feasibility lowest: requires policy clarification on novelty language (U-02, U-05), no approved threshold language confirmed, Crossref insufficient alone. [SCENARIO/INFERRED] |
| S4 — Similarity + Writing Quality Screen | 5 | 2.5 | 4.5 | 3.90 | 12.5 | Medium-High | Volume equal. Value is medium-low for similarity (iThenticate integration already does the heavy lifting); writing quality sub-check is softer judgment but lower stakes than novelty. Feasibility high: iThenticate integrated, similarity score retrieval is technically straightforward; override packaging is structured. [SCENARIO] |

**Tiebreaker note (S1 vs S4):** Both score 3.90. S4 has marginally higher confidence (iThenticate integration confirmed; similarity threshold advisory vs. scope taxonomy existence unconfirmed). For Wave 1 priority, S4 is the preferred quick-win companion to S1.

---

## 3. Priority Decision

### Primary target stream: S3 — Novelty Assessment

**Weighted score: 4.30 | Attention-Value: 22.5 | Value signal: 4.5/5**

S3 wins on the combined Volume × Value attention-value score (22.5) and has the highest single-dimension value signal (4.5). The strategic case is clear: novelty assessment is where reviewer-pool protection risk is highest (false accepts waste scarce peer reviewers), where EiC time is most consumed (borderline rejects require personal rewrites per artefact 6.3), and where the evidence-assembly support gap is most acute. Publisher mandate — "Speed matters, but reputation matters more. Your peer reviewers are your scarcest resource" — maps directly onto S3 value: better-supported novelty evidence reduces false accepts.

### Runner-up: S2 — Methodology Adequacy Check

**Weighted score: 4.20 | Attention-Value: 20.0 | Value signal: 4.0/5**

S2 is the strongest runner-up: higher feasibility than S3 (3.0 vs 2.0) and only marginally lower value signal (4.0 vs 4.5). S2 is the preferred Wave 2 build target because: (a) full-text structured extraction developed for S3 is directly reusable for S2 methodology checks; (b) a confirmed methodology checklist (pending policy discovery) would raise S2 feasibility to ~4.0, closing the gap significantly.

### Why S3 wins vs S2 despite lower feasibility

The feasibility gap (S3: 2.0 vs S2: 3.0) reflects build-time blockers, not permanent ceiling. The blockers for S3 (U-01 ScholarOne schema, U-02 decision taxonomy, U-05 risk tolerance statement) are all resolvable through the discovery actions in file 06. Once resolved, S3 feasibility rises to ~3.5 (Crossref coverage is partial; novelty will always require human judgment). The value uplift from agent-assisted S3 evidence packaging exceeds the value uplift from S2 because S3 has more EiC/AE judgment burden per case (BP-5, BP-3, BP-7 all originate in S3), and the reviewer-scarcity constraint makes S3 error cost uniquely high.

### Why Wave 1 build starts with S1 + S4 rather than S3

Despite S3 being the primary value target, the Wave 1 build correctly starts with S1 and S4. The logic:

1. **Discovery blockers:** S3 cannot be safely built until U-01 (ScholarOne schema), U-02 (audit taxonomy), U-03 (AI governance policy), and U-05 (risk tolerance) are resolved. Building against unknown schema and without approved novelty threshold language risks building the wrong thing.
2. **Infrastructure prerequisite:** S1 and S4 build the intake normalization, ScholarOne read/write patterns, and iThenticate integration that S3 also depends on. Wave 1 proves the integration architecture at lower risk.
3. **Quick win / trust building:** S1+S4 deliver visible throughput improvement (completeness checks, similarity evidence packaging) that builds Eleanor's confidence in the agent approach before the higher-stakes S3 build begins.
4. **Risk management:** Starting with S3 without the discovery actions resolved would mean building on assumed policy and assumed schema — both high-probability wrong assumptions that would require expensive rework.

---

## 4. Sensitivity Check

### If volume assumptions are wrong

- **Scenario:** Actual desk-review volume is lower than 1,400/yr (e.g., 900/yr during low-submission periods), or streams are not all full-funnel (some submissions skip S2/S3 after early S1 desk-reject).
- **Impact on scoring:** Volume signal would differentiate between streams if S1 desk-rejects ~45% before S2/S3 run. In that case, S2 and S3 effective volume would be ~770/yr (only the non-S1-rejected submissions). Volume signal drops to ~3.5/5 for S2/S3.
- **Impact on priority:** S3 remains primary target — value signal (4.5) and AV score still lead even at lower effective volume. The relative ranking is unchanged; the absolute time-saving estimate decreases.
- **Mitigation:** Confirm actual funnel topology with Eleanor in discovery (are streams parallel or serial?). [INFERRED — current model assumes parallel / full-funnel]

### If value assumptions are wrong

- **Scenario:** Novelty assessment is actually more deterministic than assumed — e.g., a formal novelty rubric exists (undiscovered) and AE agreement rates are high.
- **Impact on scoring:** S3 value signal drops from 4.5 to perhaps 3.0. Weighted score drops from 4.30 to 4.00. S2 (4.20) becomes primary target.
- **Impact on priority:** Priority flips to S2 as primary target. S3 feasibility would also rise if the rubric exists, making it a strong Wave 1 candidate.
- **Mitigation:** Discovery Q3 explicitly asks for approved novelty threshold language. If a rubric is confirmed, rerun scoring before Wave 1 build decision.

### If feasibility assumptions are wrong

- **Scenario (downside):** ScholarOne API is more restricted than expected — read-only with no write access; Crossref coverage is too thin for S3 reference verification; AI governance policy prohibits any agent-generated content in editorial records.
- **Impact on scoring:** S3 feasibility drops from 2.0 to 1.0; S2 drops from 3.0 to 2.0; S1 and S4 also affected (3.0 each). All weighted scores decline. No stream scores above 3.5.
- **Impact on priority:** If feasibility drops uniformly, the relative ranking is unchanged but the business case for the whole pilot weakens. Discovery actions become gate-critical.
- **Scenario (upside):** Publisher confirms ScholarOne API is comprehensive; iThenticate export is programmable; no AI governance restriction.
- **Impact on scoring:** S3 feasibility rises to 3.0; all weighted scores rise. The case for starting S3 in Wave 1 alongside S1+S4 strengthens.
- **Mitigation:** Discovery questions Q1, Q4, Q5 directly address feasibility blockers. Complete those before finalizing wave sequencing.

---

## 5. Risks of Wrong Target Choice and Mitigation

| Risk | Description | Probability | Impact | Mitigation |
|------|-------------|-------------|--------|-----------|
| R1: Build S3 too early | Start S3 build before U-01/U-02/U-05 resolved; agent built against wrong schema or policy → expensive rework | High if discovery skipped | High | Gate S3 build on explicit confirmation of ScholarOne schema + approved novelty language + AI governance status. S1+S4 first. |
| R2: Under-invest in S3 | Treat S1+S4 as permanent scope; S3 never gets built; reviewer-pool protection benefit never realized | Medium | High (strategic miss) | Set formal go/no-go milestone for S3 Wave 2 build after Wave 1 delivers and discovery resolves blockers. |
| R3: Mis-scope S3 value | Overestimate value uplift because novelty is more discretionary than evidence suggests; build proves low adoption | Medium | Medium | Confirm novelty case exception rate with Eleanor (discovery Q9). If >25% exception rate, feasibility score must be revised. |
| R4: Skip S2 | Focus on S3; S2 methodology burden left unaddressed; AE time still consumed on borderline checks | Medium | Medium | S2 is explicit Wave 2 target. Timeline must be communicated to Eleanor in scope document. |
| R5: Over-automate similarity override | Treat iThenticate threshold as hard gate; agent auto-denies papers with >15% similarity; legitimate reuse papers desk-rejected | Low (if design followed) | High (author harm, precedent damage) | Design C-08/C-09 as evidence packaging + human authorization only. Hard gate logic is explicitly prohibited per design constraints. |

---

## 6. Handoff to Agent Purpose Document (File 04)

### Scope anchor

**Primary target stream for Agent Purpose Document:** S3 — Novelty Assessment

**Agent name:** JASI Novelty Evidence Agent

**Primary mission:** Assemble structured evidence to support AE/EiC novelty judgment — not to make the novelty determination.

### Boundary constraints

1. Agent purpose is scoped to S3 (Novelty Assessment). S1 and S4 are Wave 1 builds; S2 is Wave 2. The Novelty Evidence Agent design must not bleed into methodology adequacy logic (S2) or assume S2 outcomes are available as inputs.
2. The agent's output is an evidence pack delivered to a human decision-maker. The evidence pack must contain structured extraction of claims, prior-work proximity signals, and pattern flags — never a novelty verdict.
3. All KPIs in file 04 must be measurable without assuming ScholarOne schema is confirmed; baseline metrics should be drawn from estimated current-state and refined once U-01 is resolved.
4. Feasibility rating of 2.0 for S3 means file 04's buildability split must classify a substantial portion of planned activities as "blocked pending clarification" — this is not a design failure, it is an honest reflection of discovery state.
5. Risk tolerance thresholds (KPI targets, escalation triggers) in file 04 must remain open / provisional until U-05 (board risk tolerance statement) is resolved.
