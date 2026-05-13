# 05 - Assumptions and Unknowns

## Purpose

Track non-confirmed items that materially affect delegation boundaries, risk, and build sequencing.

## Assumptions log

| ID | Assumption | Confidence | Impact if wrong | Validation path | Owner |
|---|---|---|---|---|---|
| A-01 | Similarity threshold is advisory and supports justified human overrides | High | Over-automation risk in plagiarism/similarity decisions | Review policy text + historical override records | Editorial ops |
| A-02 | Novelty/method borderline cases are among top escalation drivers | Medium | Wrong boundary between agent support and human-only judgment | Tag 50 historical cases by escalation reason | EiC + AEs |
| A-03 | Informal AE rerouting is frequent enough to affect fairness and cycle time | Medium | Agent routing logic may be misaligned with lived workflow | Compare AE Tracker patterns vs ScholarOne assignments | Editorial ops + IT |
| A-04 | Author-facing wording is a meaningful risk-control mechanism | Medium | Under-specified HITL controls for outbound messaging | Review appeals/reversals linked to letter variants | EiC |
| A-05 | Crossref alone is insufficient for novelty determination in edge cases | Medium | Over-trust in deterministic novelty proxy | Backtest novelty decisions against reference-only evidence | AE leads |
| A-06 | Submission pressure is bursty and influences queue strategy | Low | Mis-prioritized build for latency controls | Pull monthly/weekly arrival and decision timeline data | Publisher IT |
| A-07 | Similarity overrides require a consistent evidence packet to remain defensible | Medium | Inconsistent override quality and audit risk | Define and test override packet template on historical flagged cases | EiC + AEs |
| A-08 | Writing-quality desk rejects are less frequent than writing-quality escalations | Low-Medium | Overfitting strict writing filters and false rejects | Label writing-quality outcomes in historical sample | Editorial ops |

## Confirmed unknowns (from latest discovery answers)

| ID | Unknown | Why it matters | Required evidence | Blocking level |
|---|---|---|---|---|
| U-01 | Exact ScholarOne API field/event dictionary is unavailable | Cannot build reliable process replay and transition analytics | Publisher IT API schema/export spec (events, timestamps, actors, transitions, assignment markers) | High |
| U-02 | Formal taxonomy for audit-grade vs short-note decisions is missing | Inconsistent rationale requirements and weak auditability | Current policy text or board guidance defining rationale tiers | High |
| U-03 | Formal AI-use, retention, and confidentiality policy set is unknown | Compliance and legal risk for agent processing | Publisher policy set + governance addendum | High |
| U-04 | AE Tracker sync policy (integrated vs controlled shadow) is not decided | Impacts architecture and workflow truth source | IT constraints + data ownership/compliance decision | Medium-High |
| U-05 | Board-approved false-accept/false-reject tolerance statement is absent | Cannot finalize risk gates and KPI acceptance criteria | Board minutes, risk appetite language, KPI template | High |
| U-06 | Written novelty threshold guidance for consistent AE/EiC use is missing | Weak consistency in borderline novelty outcomes | Policy text or agreed novelty rubric language | High |
| U-07 | Minimum evidence required for similarity override is not formally documented | Override decisions may be under-justified | Approved override protocol and evidence checklist | High |

## Validation queue (ordered)

1. Resolve `U-01` (ScholarOne schema) before event-based analytics design.
2. Resolve `U-03` (AI governance policy) before any production-grade data handling.
3. Resolve `U-02` (decision-note taxonomy) before rationale automation rollout.
4. Resolve `U-05` (risk tolerance statement) before autonomy expansion decisions.
5. Resolve `U-04` (AE Tracker operating model) before routing optimization build.
6. Resolve `U-06` (novelty threshold guidance) before novelty automation expansion.
7. Resolve `U-07` (similarity override protocol) before similarity override assistance scales.

## Interim operating defaults (until validated)

- Treat all borderline scope/method decisions as human-gated.
- Treat all borderline novelty/similarity decisions as human-gated.
- No autonomous author-facing output.
- No autonomous rerouting between AEs.
- Escalate when confidence is low or required policy text is missing.
