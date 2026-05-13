# MedFlex Discovery Synthesis
**Source:** Role-play interview with Marcus Reyes (CEO), 2026-05-12  
**Participants:** FDE squad (Benoit, Alexandra, Ekaterina, Rajpriya, Tamas, Giuseppe, Natalia, Pavel, Vadzim, Krzysztof, Chris)  
**Scope:** Gate 3 Thursday synthesis — feeds Deliverables #1, #2, #3

---

## 1. Confirmed Operational Facts

| Fact | Source / Confidence |
|---|---|
| 8 coordinators handle all shift matching | Marcus, confirmed |
| ~120 matching decisions / coordinator / day | Marcus, confirmed |
| Average time-to-fill: ~4 hours (queue-dependent, occasionally longer) | Marcus, confirmed |
| Mismatch rate: 7% — hospital-flagged rejections | Marcus, confirmed |
| No-show rate: 12% | Marcus, confirmed |
| MedFlex learns of no-shows from hospital call, not proactively | Marcus, confirmed |
| All inbound requests (email / portal / phone) land in ServiceNow | Marcus, confirmed |
| ServiceNow stores requests as raw free text; used primarily for queue management | Marcus, confirmed |
| Hospital shift requests are free-text, not structured | Marcus, confirmed |
| Nurse profiles in a database (separate from availability record) | Marcus, confirmed |
| Nurse availability is self-managed by nurses; no known gaps today | Marcus, confirmed |
| Credential validity is visible on the nurse profile card | Marcus, confirmed |
| Nurses are notified of assignments via SMS or email (preference-based) | Marcus, confirmed |
| Nurse confirmation is **passive** — silence = accepted | Marcus, confirmed |
| Nurses must call in to cancel; deadline is 24 hours before shift | Marcus, confirmed |
| Typical notification lead time: 2–3 days before shift | Marcus, confirmed |
| MedFlex submits same nurse to **multiple hospitals simultaneously**; first confirmation wins | Marcus, confirmed |
| Compliance / credential re-verification is done by a legally obligated separate team on a regulated schedule | Marcus, confirmed |
| Revenue today: ~$14M; target: $200M in 2 years | Marcus, confirmed |
| 8-week engagement scope for initial delivery | Marcus, confirmed |

---

## 2. Contradictions Caught

### C1 — Mismatch rate is two different failure types conflated into one number

**Marcus said (early):** "7% mismatch is hospital-flagged rejection due to credential mismatch."  
**Marcus said (later):** Hospitals also reject nurses based on past nurse-hospital experience and feedback scores, not only credentials. "We have a quality score. Trust me, it's reliable."

**Significance:** The 7% figure is not a pure credential-mismatch signal. It blends:
- Preventable failures — wrong credential class for facility type (addressable by automated credential matching)
- Preference failures — hospital dislikes the specific nurse based on history (requires quality/feedback scoring)

These require different agent capabilities. A single "mismatch rate" success metric is insufficient — the architecture needs to target both separately and reduction in each must be tracked distinctly.

---

### C2 — Compliance is "separate and not an issue" vs. coordinators actively check credential validity per assignment

**Marcus said (early):** "Compliance is a separate team. I'm not looking to optimise that. It's not an issue."  
**Marcus said (later):** "We cannot offer a person if we know that on their assignment date the certificate is invalidated." Credential validity is visible on the nurse profile card. Coordinator checks it as part of matching.

**Significance:** Compliance is *partially* a coordinator-time task — real-time credential validity lookups at match time. It is not invisible to the matching workflow. Any matching agent must include a credential-validity gate as a matching condition (not a separate workflow). Marcus's dismissal of "compliance" refers to onboarding + re-verification scheduling — not to the per-match validity check. These are two separate processes; the second is squarely in scope.

---

### C3 — Nurse availability is "no problem / self-managed" vs. 12% no-show rate driven partly by passive confirmation

**Marcus said (early):** "Nurses manage their own availability. No problem there."  
**Marcus said (later):** 12% no-show rate. MedFlex finds out when the hospital calls. Confirmation is passive (silence = accepted). Same nurse may be simultaneously submitted by another agency and accept the competing offer.

**Significance:** The availability data is stale by design — nurses don't explicitly confirm assignments and may not see the notification. The no-show problem is partially a data-currency problem, not just a nurse reliability problem. An agentic solution that matches on availability without addressing the confirmation gap will inherit the same 12% no-show rate. Active confirmation (or confirmation-within-window logic) is architecturally relevant.

---

## 3. Open Questions (Not Resolved in Session)

| Question | Deferred To | Why It Matters for Architecture |
|---|---|---|
| Exact coordinator workflow steps and undocumented matching heuristics | Kim (senior coordinator) | Tacit knowledge that the matching agent must encode or learn |
| ServiceNow API / integration access method | Aaron (IT) | Determines intake parsing strategy (API vs. email polling vs. webhook) |
| State regulatory database API vs. manual portal access | Aaron (IT) / Linda (compliance) | Determines whether credential-validity check can be automated or stays manual-assist |
| Specific credential classes required per hospital type / specialty | Linda (compliance) | Matching agent needs a credential-requirement taxonomy |
| Exact legal cadence for credential re-verification by state | Linda (compliance) | Determines how stale the credential record can be at match time |
| How the internal nurse-hospital quality score is computed and stored | Kim / IT | Required if quality-informed matching is in scope |
| Financial impact of no-shows (beyond "occasional discount") | Marcus deflected | Needed to size the ROI case for no-show reduction investment |
| Whether active nurse confirmation (reply-required) is technically feasible with current notification system | Aaron (IT) | Key design decision for no-show mitigation |
| Human-in-the-loop confidence threshold (Marcus deferred to FDE) | Marcus / FDE decision | Required for Deliverable #4 capability spec |

---

## 4. Prior AI Failure Analysis

### Failure 1 — Hospital-facing chatbot
- **Why it failed:** Hospitals work with multiple agencies; agency-specific chatbots are not competitive. Hospitals prefer existing channels (primarily email). The channel was wrong before accuracy mattered.
- **Design implication:** Do not change hospital submission channels. Our system is an internal-facing processing layer, not a hospital-facing interface.

### Failure 2 — Nurse recommendation engine
- **Why it failed:** Two factors combined — (a) technical accuracy gaps, (b) insufficient staff training + staff fear of job displacement.
- **Design implication:** (a) Matching accuracy must be measurable and validated before full deployment. (b) Change management is a delivery risk: coordinators need to be positioned as supervisors of the agent, not replaced by it. Marcus acknowledged this remains a concern.

---

## 5. Marcus's Risk Posture and Priorities

- **Automation appetite:** Wants maximum automation — "My goal is to automate as much as possible."
- **Specific skepticisms:** (1) Matching accuracy of the agent. (2) Staff adoption / resistance repeat of prior failures.
- **On human-in-the-loop:** Open to it if FDE presents a consequences framework with confidence thresholds. Did not specify a threshold himself.
- **On compliance:** Explicitly out of scope for the engagement MVP. However, per C2 above, per-match credential validity check is implicitly in scope as a gate condition.
- **On timeline:** Wants ROI to begin within 8 weeks. Framing: "Tell me what's the best I can get in 8 weeks."
- **On coordinators:** Expects same headcount to handle more volume. Not planning layoffs — planning growth absorption.
- **On data quality:** Did not raise data quality as a risk. Assumes database is accurate (nurse profiles, credentials, availability). This assumption needs validation with Kim/Aaron.

---

## 6. Architectural Signals

### Primary bottleneck: intake parsing + multi-criteria matching
Coordinator time is dominated by: parsing free-text requests → searching for available nurses with matching credentials → checking credential validity → submitting to hospital. This is the primary automation target.

### ServiceNow as integration seam
All requests converge in ServiceNow. It is the natural point for agent intake. Data quality caveat: records are raw free text, not structured. Parsing / entity extraction is a required upstream step.

### Dual-failure no-show problem
No-shows have two root causes that need separate treatment:
1. Passive confirmation → nurse unaware / forgot. Mitigable with active confirmation request + timeout escalation.
2. Nurse accepted competing agency offer. Harder to prevent; predictable via nurse's no-show history score.

### Simultaneous multi-hospital nurse submission — concurrency challenge
The same nurse can be in-flight for multiple hospitals simultaneously. Any agentic matching system must handle: (a) reservation state tracking per nurse per open submission, (b) withdrawal from other submissions when one hospital confirms.

### Tacit coordinator knowledge
Senior coordinators (10+ years) hold implicit matching heuristics — hospital specialization affinity, nurse reliability patterns. This knowledge is undocumented. The agent will initially miss this signal. Architecture should allow quality feedback loops that capture outcomes and refine matching over time.

### Credential validity as a matching gate, not a separate workflow
Contrary to Marcus's framing, credential validity is checked per match (visible on nurse profile card). The agent must include a validity-at-shift-date check as a hard filter, not a recommendation. This is not optional.

### Nurse preference + hospital preference as secondary ranking signal
After credential and availability filters, preferences determine ranking. Both nurse preferences and hospital preferences are currently manual and stored in the database. These are secondary sort keys, not hard constraints.

---

## 7. Success Metrics (Draft)

| Metric | Current | Target | Owner |
|---|---|---|---|
| Time-to-fill | 4.2 hours avg | < 1 hour | Agent throughput |
| Mismatch rate (credential) | 7% (mixed) | < 2% | Agent credential gate |
| Mismatch rate (preference) | 7% (mixed) | < 4% | Quality scoring model |
| No-show rate | 12% | < 6% | Active confirmation + history scoring |
| Coordinator decisions / day supported by agent | 120 | 1,000+ (no headcount increase) | Agent throughput |
| Time to onboard new coordinator | Weeks (training-heavy) | Days (agent handles complex matching) | Agent capability |
| Revenue | $14M | Path to $200M in 24 months | Business outcome |

---

## 8. Scope Signals (for Deliverable #2)

**In scope for 8-week MVP (confirmed by Marcus):**
- Shift request intake parsing (free text → structured)
- Nurse–shift matching (credentials × availability × proximity × preferences)
- Per-match credential validity gate
- Hospital submission (automated proposal)
- Nurse notification (SMS/email, existing channels)
- No-show risk scoring (using historical data)

**Boundary items — deferred / out of scope (to be named explicitly in D#2):**
- Hospital-facing submission portal or chatbot (out of scope per pack §3 and confirmed by prior chatbot failure)
- Nurse-facing mobile app (out of scope per pack §3)
- Credential onboarding / background check pipeline (separate team, separate process — not coordinator workflow)
- Compliance re-verification scheduling (legal team, separate cadence)
- Pricing / margin optimisation (explicitly out per pack §3)
- Nurse continuing-education renewal (explicitly out per pack §3)
- Quality score model training from scratch (data dependency — use existing score as input signal; model improvement is Phase 2)
