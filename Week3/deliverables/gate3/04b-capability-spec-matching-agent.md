# D4b — Capability Specification: Matching Agent
# MedFlex Agentic System — Gate 3

> Status: Gate 3 submission — 2026-05-13
> Author: Denis Yakovlev
> Glossary: see glossary.md (all domain terms referenced below are defined there)
> Architecture source: 03-architecture.md (Agent 2 definition, Decisions D1/D2/D3)
> Cross-reference: D4a input contract (04a-capability-spec-intake-parser.md Section 4) defines the shift record this agent receives. The shift record schema here must match D4a Section 4 exactly — no additions or removals.

---

## 1. Purpose

The Matching Agent ranks a pre-filtered pool of nurse candidates against a parsed shift record, produces a confidence-scored ranked list with per-candidate reasoning traces, and routes that list to either the coordinator review queue or (in Phase 1, pilot slice only) the Submission Service for automated submission.

The Matching Agent is an LLM agent because the matching decision is not reducible to a fixed formula. Three categories of reasoning cannot be implemented in deterministic code:

- **D1 — Quality-risk trade-off with temporal patterns:** A nurse's aggregate quality score is high, but a coordinator-visible pattern exists — e.g., repeated late arrivals on a specific day-hospital combination. A weighted score ranks her first; a reasoning agent should identify the pattern and potentially rank a more reliable nurse ahead of her for this specific context.
- **D2 — Tacit preference interpretation from free-text coordinator notes:** Coordinator notes on nurse profiles contain informal, non-structured preference signals ("OR team doesn't like her pace", "Hospital B prefers Epic Rover familiarity"). These signals change candidate ranking but cannot be expressed as structured database queries.
- **D3 — Cross-request priority arbitration under concurrency:** The same top-ranked nurse appears in two simultaneous matching requests for different hospitals. Allocating her to one hospital leaves the other with a weaker match. The decision of which hospital's need is more urgent — based on relationship history, rejection frequency, and contract value — requires reasoning over context that is not pre-computed as a queryable field.

The Matching Agent does not:
- Check credential validity (this is the Credential Validity Filter, upstream)
- Format or send proposals (this is the Submission Service, downstream)
- Manage nurse reservation state (this is the Concurrency State Machine, downstream)
- Re-parse text (this is the Intake Parser, upstream)

---

## 2. Trigger

The Matching Agent is invoked when all three of the following conditions are true:

1. The Intake Parser has produced a shift record with `parse_status = PARSE_COMPLETE` (i.e., `parse_confidence >= 0.70` on all required fields).
2. The Credential Validity Filter has run and produced a non-empty pre-filtered candidate pool for that shift record.
3. The shift record's `shift_id` does not already have an open, non-expired matching request in progress (idempotency check).

If condition 2 produces an empty candidate pool (zero nurses pass the credential validity filter), the Matching Agent is not invoked. The Escalation Queue receives a MATCH_NO_CANDIDATES escalation directly from the Credential Validity Filter.

The Matching Agent is also re-invoked (as a new matching request) in the following reactive scenarios:
- **H1 Hospital rejection:** Hospital rejects the submitted proposal. Matching Agent re-invoked with the rejected nurse added to the `excluded_nurse_ids` list.
- **Nurse withdrawal:** Concurrency State Machine transitions a nurse from IN_FLIGHT to WITHDRAWN for this hospital (because she was CONFIRMED elsewhere). The next-ranked candidate in the original ranking is promoted to top position, and the match record is re-evaluated. If promoting the next candidate does not change the reasoning trace significantly, re-invocation is not needed — the Concurrency State Machine promotes from the existing ranked list. Re-invocation is triggered only if the candidate pool has changed (e.g., new nurses became available since original match) or if the original match produced fewer than 3 ranked candidates.
- **No-show alert:** Hospital reports a no-show. Concurrency State Machine marks the shift as OPEN. Matching Agent re-invoked as a new URGENT request.

---

## 3. Input Contract

### 3.1 Shift Record

The Matching Agent receives the shift record exactly as defined in D4a Section 4. All fields from that schema are available. The fields the Matching Agent primarily uses for ranking are:

- `hospital_id` — used to retrieve hospital preference data and coordinator notes
- `shift_date`, `shift_start_time`, `shift_duration_hours` — used to verify nurse availability on the specific date/time window
- `required_credential_classes` — used to confirm credentials against the pre-filtered pool (all nurses in the pool already passed the hard filter; the agent uses this field to weight credential depth in ranking)
- `specialty` — used to score specialty affinity
- `priority_flag` — `URGENT` shifts are processed with elevated ranking weight on reliability (no-show risk is a stronger disqualifier for URGENT shifts; see Section 5.3)
- `parse_confidence` — used as a meta-signal: lower parse_confidence records carry more inherent ambiguity; the agent notes this in its reasoning trace and may adjust its own confidence downward for low-confidence parse records

### 3.2 Pre-Filtered Candidate List

The Credential Validity Filter produces this list before the Matching Agent is invoked. The Matching Agent must not modify the filter outcome (i.e., it must not add back nurses who failed the credential validity check).

Each candidate in the list contains:

| Field | Type | Required | Description |
|---|---|---|---|
| `nurse_id` | string, UUID | Required | Unique nurse identifier in the MedFlex nurse database. |
| `credential_classes_valid` | array of strings | Required | The credential classes this nurse holds that are valid on `shift_date`. Produced by the Credential Validity Filter. These are all the nurse's valid credentials, not only the ones required for the shift. |
| `availability_confirmed` | boolean | Required | `true` if the nurse's availability record shows no conflicts for the shift window (shift_date, shift_start_time, shift_duration_hours). Nurses with `availability_confirmed = false` must NOT be ranked — they are passed to the Matching Agent for context only (so the agent can note that a highly preferred nurse was unavailable). |
| `proximity_km` | float | Required | Distance in kilometers between the nurse's registered home address and the hospital. Computed by the Credential Validity Filter. |
| `nurse_tier` | enum: `TIER_1`, `TIER_2`, `TIER_3` | Required | Computed by the Credential Validity Filter from the nurse's quality_score and no_show_history per the tier thresholds in the Glossary Section 3. |

### 3.3 Nurse Profile Data (Retrieved by Matching Agent)

For each candidate in the pre-filtered pool with `availability_confirmed = true`, the Matching Agent retrieves the full nurse profile:

| Field | Type | Description |
|---|---|---|
| `quality_score_at_hospital` | float, 0.0–5.0 | Quality score for this nurse at this specific `hospital_id`. May be null if nurse has no prior placements at this hospital. If null, use `quality_score_global` as a fallback. |
| `quality_score_global` | float, 0.0–5.0 | Average quality score across all hospitals where the nurse has been placed. Used when `quality_score_at_hospital` is null. |
| `placement_count_at_hospital` | integer | Number of prior placements at this specific hospital. Used to weight the reliability of `quality_score_at_hospital`. |
| `no_show_history` | object | Contains: `total_placements` (int), `no_show_count` (int), `late_arrival_count` (int, > 30 minutes), `incidents` (array of objects: `{incident_date, hospital_id, type: NO_SHOW | LATE_ARRIVAL, minutes_late: int or null}`). |
| `hospital_preferences` | array of objects | Nurse's stated preferences: `{hospital_id, preference_level: PREFERRED | NEUTRAL | AVOID}`. If `hospital_id` matches the shift's `hospital_id` and `preference_level = AVOID`, the nurse may still be ranked but the reasoning trace must note the preference conflict. |
| `specialty_preferences` | array of strings | Specialties the nurse prefers to work. Used as a secondary ranking signal. |
| `coordinator_notes` | string, max 4000 chars | Free-text notes written by MedFlex coordinators about this nurse. Parsed by the Matching Agent for preference signals (D2 decision). May be null. |
| `hospital_coordinator_notes` | string, max 4000 chars | Free-text notes written by MedFlex coordinators specifically about this nurse's fit at this `hospital_id`. Distinct from `coordinator_notes` (which is global). May be null. Parsed by the Matching Agent for D2 decision — this is the primary source for hospital-specific preference signals. |
| `notification_preference` | enum: `SMS`, `EMAIL` | How the nurse prefers to receive assignment notifications. Passed through to the output record for the Submission Service. |

### 3.4 Hospital Profile Data (Retrieved by Matching Agent)

| Field | Type | Description |
|---|---|---|
| `hospital_tier` | enum: `TIER_A`, `TIER_B`, `TIER_C` | Hospital's commercial priority tier. Used in D3 arbitration (cross-request priority). TIER_A = highest-value contract relationship. |
| `hospital_preferred_nurses` | array of objects | `{nurse_id, preference_level: PREFERRED | NEUTRAL | FLAGGED}`. FLAGGED = hospital has indicated this nurse should not be sent again (regardless of quality score). FLAGGED is a hard disqualifier — the Matching Agent must not rank a FLAGGED nurse as a proposal candidate. It removes FLAGGED nurses from the ranked output entirely and notes their exclusion in the reasoning trace. |
| `hospital_notes` | string, max 4000 chars | Hospital-specific coordinator notes not tied to a specific nurse (e.g., "This hospital requires nurses to complete Epic Rover orientation on first visit — note in proposal", "Nurse pool for Unit 4B is well-known to the charge nurse; prefer nurses with prior Unit 4B placements"). Parsed for contextual signals that affect ranking weights. |
| `recent_rejection_count_30d` | integer | Number of MedFlex proposals rejected by this hospital in the last 30 days. Used in D3 arbitration. High rejection count signals a strained relationship. |

### 3.5 Open Reservation State (Retrieved from Concurrency State Machine)

For each nurse in the available candidate pool, the Matching Agent retrieves:

| Field | Type | Description |
|---|---|---|
| `reservation_state` | enum: `AVAILABLE`, `IN_FLIGHT` | The nurse's current reservation state. CONFIRMED and WITHDRAWN nurses are excluded before reaching the Matching Agent (the Credential Validity Filter removes them if their CONFIRMED shift overlaps with the requested shift window). |
| `in_flight_for_hospitals` | array of strings | If `reservation_state = IN_FLIGHT`, this lists the `hospital_id` values for which the nurse is currently in-flight. Used in D3 reasoning. |

---

## 4. Output Contract — Match Record Schema

### 4.1 Top-Level Match Record

| Field | Type | Required | Constraints | Description | Example |
|---|---|---|---|---|---|
| `match_id` | string, UUID v4 | Required | Generated by Matching Agent on creation. Immutable. | Unique identifier for this matching run. | `"match-9a8b7c6d-..."` |
| `shift_id` | string | Required | Must match the `shift_id` of the input shift record. | Links this match record to the shift being filled. | `"shift-8f3a2c1d-..."` |
| `hospital_id` | string | Required | Copied from shift record. | The hospital for which candidates are being ranked. | `"HOSP-042"` |
| `ranked_candidates` | array of CandidateRanking objects | Required | Length >= 1. Ordered by rank (index 0 = top-ranked candidate). Maximum 5 candidates in the ranked list. If fewer than 5 candidates are available, include all. | The ranked candidate list. See Section 4.2 for CandidateRanking schema. | See Section 4.2 |
| `excluded_nurses` | array of ExcludedNurse objects | Required | May be empty. Lists nurses in the pre-filtered pool who were excluded from the ranked list, with the reason. | Nurses present in the pre-filtered pool but excluded from ranking (FLAGGED status, AVOID preference, availability false, etc.). Used for coordinator transparency. | See Section 4.3 |
| `overall_match_confidence` | float | Required | Range: 0.00–1.00, two decimal places. Computed from the top-ranked candidate's confidence score, adjusted for concurrency exposure (see Section 6). | Confidence in the overall match result. Routing decision is based on this value vs. `match_confidence_threshold`. | `0.88` |
| `match_status` | enum: `MATCH_PROPOSED`, `MATCH_LOW_CONFIDENCE`, `MATCH_NO_CANDIDATES`, `MATCH_CONCURRENT_CONFLICT` | Required | Set at completion. See Glossary Section 5.2 for definitions. | Outcome status for routing. | `"MATCH_PROPOSED"` |
| `d3_arbitration_applied` | boolean | Required | `true` if D3 cross-request priority arbitration reasoning was triggered during this match run (i.e., the top candidate was also the top match for another concurrent open request). | Flags records where D3 reasoning influenced the outcome. Used for coordinator transparency and audit. | `false` |
| `d3_arbitration_notes` | string, max 500 chars or null | Optional | Required if `d3_arbitration_applied = true`. Explanation of the D3 arbitration decision. | Summary of which competing request was deprioritized and why. | `null` |
| `match_input_parse_confidence` | float | Required | Copied from shift record's `parse_confidence`. | Records the quality of the upstream parse; low parse_confidence may reduce overall_match_confidence. | `0.95` |
| `excluded_nurse_ids` | array of strings | Required | List of nurse_ids that must be excluded from this match run (e.g., previously rejected nurses). Populated by the caller (re-invocation scenario). Empty for initial invocations. | Hard exclusion list for this specific match run. | `[]` |
| `matched_at` | ISO 8601 timestamp, UTC | Required | Set at completion. Immutable. | Timestamp when matching completed. | `"2026-05-12T14:04:10Z"` |
| `phase` | enum: `PHASE_0`, `PHASE_1` | Required | Set by the system based on the current deployment phase flag. | Determines whether the output is routed to coordinator review queue (PHASE_0) or confidence-threshold routing (PHASE_1). | `"PHASE_0"` |

### 4.2 CandidateRanking Schema

Each element in `ranked_candidates` array:

| Field | Type | Required | Constraints | Description | Example |
|---|---|---|---|---|---|
| `rank` | integer | Required | 1-based. Rank 1 = top candidate. | Position in the ranked list. | `1` |
| `nurse_id` | string | Required | | Nurse being ranked. | `"nurse-00291"` |
| `availability_confirmed` | boolean | Required | Must be `true` for all candidates in ranked_candidates. Nurses with `availability_confirmed = false` must not appear in ranked_candidates. | Confirms nurse is available for this shift window. | `true` |
| `reservation_state` | enum: `AVAILABLE`, `IN_FLIGHT` | Required | | Current reservation state from the Concurrency State Machine. | `"AVAILABLE"` |
| `in_flight_for_hospitals` | array of strings | Required | Empty array if `reservation_state = AVAILABLE`. | Hospitals for which nurse is currently in-flight. | `[]` |
| `proximity_km` | float | Required | From pre-filtered candidate data. | Distance to hospital in kilometers. | `12.4` |
| `proximity_score` | float | Required | Range: 0.00–1.00. Computed from proximity_km using the proximity scoring formula (Section 5.2). | Normalized proximity score for ranking. | `0.87` |
| `quality_score` | float | Required | Range: 0.00–5.00. Use `quality_score_at_hospital` if available; otherwise `quality_score_global`. | Quality score used for ranking (hospital-specific if available). | `4.3` |
| `quality_score_source` | enum: `HOSPITAL_SPECIFIC`, `GLOBAL`, `NO_HISTORY` | Required | `NO_HISTORY` when nurse has zero prior placements and no quality score is available; quality_score is set to the system default (3.0) in this case. [ASSUMED default — confirm with Kim] | Indicates which quality score was used. | `"HOSPITAL_SPECIFIC"` |
| `no_show_risk_score` | float | Required | Range: 0.00–1.00. 0.00 = no no-show risk; 1.00 = maximum risk. Computed from no_show_history (Section 5.4). | No-show risk score for this nurse. | `0.08` |
| `no_show_risk_flag` | boolean | Required | `true` if `no_show_risk_score >= 0.35`. [ASSUMED threshold — calibrate with Kim, Phase 0] | Flags nurse as elevated no-show risk. | `false` |
| `preference_alignment_score` | float | Required | Range: 0.00–1.00. Computed from nurse hospital_preferences, specialty_preferences, and hospital's hospital_preferred_nurses data (Section 5.5). | Combined preference alignment between nurse and hospital. | `0.91` |
| `d1_temporal_pattern_detected` | boolean | Required | `true` if D1 reasoning detected a temporal pattern (e.g., repeated late arrivals on Fridays, repeated no-shows at this hospital on specific shift types) that differs from the nurse's aggregate score. | Flags whether D1 reasoning materially influenced this candidate's ranking. | `false` |
| `d1_temporal_pattern_notes` | string, max 300 chars or null | Optional | Required if `d1_temporal_pattern_detected = true`. | Description of the temporal pattern detected. | `null` |
| `d2_note_signal_detected` | boolean | Required | `true` if D2 reasoning found a signal in `coordinator_notes` or `hospital_coordinator_notes` that influenced this candidate's ranking. | Flags whether coordinator note parsing influenced this ranking. | `false` |
| `d2_note_signal_summary` | string, max 200 chars or null | Optional | Required if `d2_note_signal_detected = true`. Must be a concise summary of the note signal — quote the relevant text if it is <= 100 characters; paraphrase if longer. | Summary of the coordinator note signal. | `null` |
| `overall_candidate_score` | float | Required | Range: 0.00–1.00. Weighted composite of proximity_score, quality_score (normalized), no_show_risk_score (inverted), preference_alignment_score, and contextual adjustments from D1/D2. Formula: see Section 5.6. | Overall composite score used to determine ranking order. | `0.84` |
| `candidate_confidence` | float | Required | Range: 0.00–1.00. The agent's confidence that this candidate is the correct choice at this rank position, given the available information. Distinct from `overall_candidate_score`. A high-scoring nurse can have low candidate_confidence if the ranking dimensions are uncertain (e.g., quality score based on sparse data). | Confidence in this candidate's placement at this rank. | `0.88` |
| `reasoning_trace` | string, max 200 chars | Required | Human-readable justification for this candidate's rank position. Must be specific — reference actual scores or note signals, not generic descriptions. | Reasoning for why this nurse is ranked at this position. | `"Tier 1, ACLS/BLS valid, 4.3 quality at HOSP-042 (12 placements), 0 no-shows, preferred by hospital."` |
| `notification_preference` | enum: `SMS`, `EMAIL` | Required | Copied from nurse profile. | Passed through for the Submission Service to use when notifying the nurse. | `"SMS"` |

### 4.3 ExcludedNurse Schema

Each element in `excluded_nurses` array:

| Field | Type | Required | Description | Example |
|---|---|---|---|---|
| `nurse_id` | string | Required | The excluded nurse's ID. | `"nurse-00412"` |
| `exclusion_reason` | enum: `HOSPITAL_FLAGGED`, `EXPLICIT_EXCLUSION`, `UNAVAILABLE`, `AVOID_PREFERENCE` | Required | `HOSPITAL_FLAGGED` = hospital's `hospital_preferred_nurses` marks this nurse as FLAGGED. `EXPLICIT_EXCLUSION` = nurse_id is in `excluded_nurse_ids` input list (e.g., previously rejected). `UNAVAILABLE` = `availability_confirmed = false`. `AVOID_PREFERENCE` = nurse has AVOID preference for this hospital. | `"HOSPITAL_FLAGGED"` |
| `exclusion_note` | string, max 200 chars or null | Optional | Provided only for `HOSPITAL_FLAGGED` — quotes or paraphrases the hospital-side note. For other exclusion reasons, null. | `"Hospital note: 'OR team doesn't like her pace'"` |

---

## 5. Ranking Dimensions and Scoring

### 5.1 Dimension Overview and Weights

The Matching Agent does not apply a fixed global weight vector. Weights are context-sensitive: the agent reasons about which dimensions are most important for the specific shift context and adjusts accordingly. The table below defines the baseline weights and the conditions under which each weight is increased or decreased.

| Dimension | Baseline Weight | Condition for Weight Increase | Condition for Weight Decrease |
|---|---|---|---|
| Credential depth | 0.20 | Specialty is OR, CVICU, PICU, NICU, or CRNA (high-specialization) — credential precision matters more | General med-surg shift with only RN/BLS required — minimal differentiation |
| Quality score (hospital-specific) | 0.25 | Hospital has rich preference history (`placement_count_at_hospital >= 5`); hospital tier is TIER_A | Nurse has < 2 placements at this hospital (`quality_score_source = NO_HISTORY` or `GLOBAL`) — quality signal is weak |
| No-show risk | 0.20 | `priority_flag = URGENT`; shift is on a Friday or weekend; hospital's `recent_rejection_count_30d >= 3` (relationship strained — another no-show is high-impact) | Nurse is Tier 1 with zero no-show incidents in 24 months — risk signal is negligible |
| Proximity | 0.15 | `priority_flag = URGENT` (closer nurses can arrive faster) | Rural hospital where most nurses are 30+ km away — proximity range is compressed |
| Preference alignment | 0.15 | Hospital has well-documented preferences in `hospital_preferred_nurses`; nurse has explicit PREFERRED flag for this hospital | New hospital with sparse preference data; new nurse with no expressed preferences |
| Reservation state exposure | 0.05 | Nurse is IN_FLIGHT for 2+ hospitals simultaneously — high withdrawal risk if she is confirmed elsewhere before this hospital responds | Nurse is AVAILABLE with no open IN_FLIGHT reservations |

The weight adjustments are applied by the LLM reasoning step. The agent must justify any material weight adjustment (> 0.05 shift from baseline) in the `reasoning_trace` or `d1_temporal_pattern_notes`.

### 5.2 Proximity Score Formula

```
proximity_score = max(0.0, 1.0 - (proximity_km / max_proximity_km))
```

Where `max_proximity_km` is retrieved from the hospital's profile. If not set, default `max_proximity_km = 80.0` km. [ASSUMED default — confirm with Kim]

A nurse at 0 km from the hospital receives proximity_score = 1.00. A nurse at exactly max_proximity_km receives proximity_score = 0.00. Nurses beyond max_proximity_km are excluded by the Credential Validity Filter before reaching the Matching Agent.

### 5.3 No-Show Risk Score Formula

```
base_rate = no_show_count / max(total_placements, 1)
recency_weight = sum(1.0 / (1 + days_since_incident / 90) for each incident in last 24 months)
hospital_specific_rate = no_show_count_at_this_hospital / max(placement_count_at_hospital, 1)

no_show_risk_score = clamp(
  (0.50 * base_rate) + (0.30 * recency_weight / 5.0) + (0.20 * hospital_specific_rate),
  0.00,
  1.00
)
```

Additional adjustment: if `priority_flag = URGENT`, no_show_risk_score is multiplied by 1.25 (capped at 1.00) to amplify the risk signal for time-critical shifts.

For nurses with `quality_score_source = NO_HISTORY` (new to MedFlex), `no_show_risk_score = 0.15` (neutral-low default). [ASSUMED default — calibrate with Kim, Phase 0]

### 5.4 D1 Decision — Quality-Risk Trade-off with Temporal Patterns

D1 reasoning is triggered when:
- A nurse's `quality_score_at_hospital >= 4.0` (high quality) AND
- The nurse has at least 2 no_show or late_arrival incidents in the last 12 months AND
- At least one incident occurred at this specific `hospital_id` OR on the same `shift_type` (DAY/EVENING/NIGHT) as the current shift

When D1 reasoning is triggered, the agent must:
1. Examine the incident timestamps for temporal patterns: same day-of-week, same shift_type, same hospital_id.
2. Evaluate whether the pattern is systematic (3+ incidents matching the same pattern) or incidental (1–2 incidents with no pattern).
3. If systematic: apply a ranking penalty of 0.10–0.25 to `overall_candidate_score` (magnitude depends on incident recency and count) AND set `d1_temporal_pattern_detected = true` with notes.
4. If incidental: no penalty; note the incidents in `reasoning_trace` for coordinator transparency.

The agent must never silently exclude a high-quality nurse due to a D1 pattern. The nurse must remain in the ranked list (potentially at a lower position) with the pattern documented. Final exclusion is the coordinator's decision.

### 5.5 D2 Decision — Coordinator Note Parsing

D2 reasoning is applied when `coordinator_notes` or `hospital_coordinator_notes` is non-null.

**Positive signals the agent must detect and act on:**
- "Good fit for [this hospital]", "hospital staff likes her", "preferred by charge nurse" → increases preference_alignment_score by 0.10–0.20.
- "Knows Epic Rover / specific EMR" when hospital_notes mentions that EMR as a preference → increases preference_alignment_score by 0.10.
- "Reliable for night shifts", "always on time at [hospital]" → decreases no_show_risk_score by 0.05–0.10.

**Negative signals the agent must detect and act on:**
- "Hospital [X] doesn't want her back", "OR team doesn't like her pace", "do not send to [hospital]" — language indicating hospital discomfort with this nurse at this hospital → this is treated as functionally equivalent to HOSPITAL_FLAGGED status IF the note specifically names this hospital_id (or a recognizable synonym in the hospital taxonomy). The nurse is moved to `excluded_nurses` with `exclusion_reason = HOSPITAL_FLAGGED` and `exclusion_note` quoting the relevant text.
- "Hospital staff said she's slow", "complained about attitude" (without explicit exclusion language) → decreases preference_alignment_score by 0.10–0.20, does NOT exclude the nurse; notes the signal.
- "Picky about units — confirm before submitting" → sets `d2_note_signal_detected = true`; coordinator receives a note that this nurse should be contacted before submission.

**D2 signal confidence:** If the note text is ambiguous (hospital name not explicitly mentioned, or language is unclear — "doesn't work well here" without specifying which hospital), the agent applies a partial penalty (0.05–0.10 to preference_alignment_score) and sets `d2_note_signal_detected = true` with the ambiguous text quoted in `d2_note_signal_summary`. It does not treat an ambiguous note as a hard exclusion.

**Character limit:** The agent processes up to 4000 characters of coordinator_notes per nurse. Notes exceeding this limit are truncated at 4000 characters; the `reasoning_notes` field on the match record notes if truncation occurred.

### 5.6 Overall Candidate Score Formula

```
overall_candidate_score = clamp(
  (W_credential * credential_depth_score) +
  (W_quality * normalize(quality_score, 0.0, 5.0)) +
  (W_noshowrisk * (1.0 - no_show_risk_score)) +
  (W_proximity * proximity_score) +
  (W_preference * preference_alignment_score) +
  (W_reservation * (1.0 - reservation_exposure_score)) +
  d1_adjustment +
  d2_adjustment,
  0.00,
  1.00
)
```

Where:
- `normalize(quality_score, 0.0, 5.0)` = `quality_score / 5.0`
- `W_credential`, `W_quality`, `W_noshowrisk`, `W_proximity`, `W_preference`, `W_reservation` are the context-sensitive weights from Section 5.1 (must sum to 1.0 after adjustment)
- `d1_adjustment` = penalty from Section 5.4 (negative value, 0.00 if D1 not triggered)
- `d2_adjustment` = adjustment from Section 5.5 (positive or negative)
- `reservation_exposure_score` = `len(in_flight_for_hospitals) / 5.0` (capped at 1.00) — a nurse in-flight for 5+ hospitals has maximum reservation exposure

### 5.7 D3 Decision — Cross-Request Priority Arbitration

D3 reasoning is triggered when:
- The Matching Agent is processing two or more concurrent open matching requests (different shift_ids), AND
- The same nurse (nurse_id) is the top-ranked candidate in two or more of those requests simultaneously

When D3 is triggered:

1. The Matching Agent examines the competing requests and their shift records.
2. For each competing request, the agent evaluates: `hospital_tier`, `recent_rejection_count_30d` (relationship strain signal), `priority_flag` (Urgent vs. Standard), and `shift_date` (sooner shifts have higher urgency for nurse scheduling purposes).
3. The agent allocates the nurse to the higher-priority request using the following precedence rules, applied in order:
   - Rule 1: URGENT overrides STANDARD. If one request is URGENT, allocate the nurse there.
   - Rule 2: If both are STANDARD (or both URGENT), allocate to the TIER_A hospital over TIER_B or TIER_C.
   - Rule 3: If both hospitals are the same tier, allocate to the hospital with the higher `recent_rejection_count_30d` (the more strained relationship needs the better nurse more).
   - Rule 4: If all prior rules produce a tie, allocate to the request with the earlier `shift_date`.
4. For the deprioritized request: the agent promotes the second-ranked candidate to the top position and re-evaluates the ranked list for that request. The agent sets `d3_arbitration_applied = true` on both match records and documents the arbitration in `d3_arbitration_notes`.
5. If the second-ranked candidate for the deprioritized request has `overall_candidate_score < 0.60`, the agent sets `match_status = MATCH_LOW_CONFIDENCE` and escalates to coordinator regardless of overall_match_confidence. [ASSUMED threshold — confirm with Kim]

**D3 concurrency detection:** The Matching Agent must query the open matching requests store at the time it begins ranking. If a new request arrives and creates a D3 conflict while a ranking run is already in progress, the in-progress run completes; D3 re-evaluation is triggered as a new matching request after the original run finishes. The Concurrency State Machine's reservation state provides the arbitration ground truth — D3 reasoning must read the current state, not a cached state.

---

## 6. Confidence Scoring

### 6.1 Candidate Confidence Computation

`candidate_confidence` for the top-ranked candidate (rank = 1) is computed as:

```
base_confidence = overall_candidate_score

signal_quality_penalty = sum of:
  - 0.05 if quality_score_source = GLOBAL (hospital-specific score unavailable)
  - 0.08 if quality_score_source = NO_HISTORY (new nurse; no quality signal)
  - 0.05 if placement_count_at_hospital < 3 (sparse hospital-specific history)
  - 0.05 if d1_temporal_pattern_detected = true (quality signal partially contradicted)
  - 0.03 if d2_note_signal_detected = true AND note is ambiguous

input_quality_penalty = max(0.0, (0.70 - match_input_parse_confidence) * 0.5)
  // Penalty only applied when upstream parse_confidence < 0.70 (should not normally reach this agent; included as a guard)

candidate_confidence = clamp(
  base_confidence - signal_quality_penalty - input_quality_penalty,
  0.00,
  1.00
)
```

### 6.2 Overall Match Confidence

```
overall_match_confidence = candidate_confidence (of rank-1 candidate)

concurrency_adjustment = -0.05 * len(in_flight_for_hospitals of rank-1 candidate)
  // Each hospital the top candidate is already in-flight for reduces confidence

overall_match_confidence = clamp(
  overall_match_confidence + concurrency_adjustment,
  0.00,
  1.00
)
```

### 6.3 Routing Thresholds

| Condition | Route To | Phase |
|---|---|---|
| `overall_match_confidence >= match_confidence_threshold` AND `match_status = MATCH_PROPOSED` | Submission Service (auto-submit) | Phase 1 pilot slice only |
| `overall_match_confidence >= match_confidence_threshold` AND `match_status = MATCH_PROPOSED` | Coordinator review queue | Phase 0 (all cases) |
| `overall_match_confidence < match_confidence_threshold` OR `match_status = MATCH_LOW_CONFIDENCE` | Coordinator review queue (L2 Escalation) | Phase 0 and Phase 1 |
| `match_status = MATCH_NO_CANDIDATES` | Escalation Queue (L3) | Both phases |
| `no_show_risk_flag = true` on rank-1 candidate | Coordinator review queue (forced, regardless of confidence) | Both phases |

`match_confidence_threshold` placeholder value: 0.70. [ASSUMED — calibrate in Phase 0 with minimum 100 reviewed decisions; present to Marcus for sign-off per ADR-01 before Phase 1 activation]

---

## 7. Concurrency Contract

The Matching Agent interacts with the Concurrency State Machine at two points:

### 7.1 At Start of Ranking Run

Before the agent begins ranking, it reads the current reservation state for all candidate nurses. A nurse's state at this point is the ground truth for the ranking run.

### 7.2 Mid-Ranking State Change

If the Concurrency State Machine transitions a nurse from IN_FLIGHT to CONFIRMED for another hospital while a ranking run is in progress for this nurse:

- The match record is completed with the candidate's state as it was read at the start of the run.
- Before the match record is submitted to the coordinator queue or Submission Service, the Matching Agent performs a final state check on the top-ranked candidate.
- If the top-ranked candidate has been CONFIRMED elsewhere since the ranking run started:
  - Promote rank-2 candidate to rank-1.
  - Re-evaluate `overall_match_confidence` based on the promoted candidate.
  - Set `match_status = MATCH_CONCURRENT_CONFLICT` if this is the first promotion; this status is informational and does not change routing (match still proceeds with the promoted candidate).
  - If the promoted candidate has `no_show_risk_flag = true` or `overall_match_confidence < match_confidence_threshold`, escalate to coordinator.

### 7.3 Post-Submission State Transition

After the Submission Service sends a proposal to the hospital:

- The Concurrency State Machine registers the top-ranked candidate as IN_FLIGHT for this hospital.
- The Matching Agent does not manage this state transition — it is the Concurrency State Machine's responsibility.
- If the hospital confirms: the Concurrency State Machine transitions the nurse to CONFIRMED and withdraws from all other hospitals. The Matching Agent receives a re-invocation signal for any hospital from which the nurse was WITHDRAWN.

### 7.4 Stale State Guard

The match record's `matched_at` timestamp is compared to the Concurrency State Machine's most recent state update for the top-ranked candidate. If the state was updated after `matched_at` (indicating the ranking was based on state that changed), the system must re-validate before proceeding to submission. This check is performed by the Submission Service, not the Matching Agent.

---

## 8. Escalation Triggers

| Trigger | Condition | Action | Escalation Level |
|---|---|---|---|
| Low match confidence | `overall_match_confidence < match_confidence_threshold` | L2 Match Escalation. Coordinator receives full ranked list with all reasoning traces. SLA: 15 min for URGENT, 60 min for STANDARD. | L2 |
| No-show risk flag on top candidate | `no_show_risk_flag = true` on rank-1 candidate regardless of confidence | L2 Match Escalation. Coordinator reviews explicitly. The no-show flag must be visible on the review UI. | L2 |
| No qualifying candidates | `len(ranked_candidates) = 0` after all exclusions | L3 Escalation. Coordinator handles manually. Match record emitted with `match_status = MATCH_NO_CANDIDATES`. | L3 |
| D3 arbitration with weak second candidate | `d3_arbitration_applied = true` AND second-ranked candidate overall_candidate_score < 0.60 | L2 Escalation for the deprioritized request. | L2 |
| Hospital FLAGGED all available candidates | All pre-filtered candidates are HOSPITAL_FLAGGED | L3 Escalation. All candidates appear in `excluded_nurses`. Coordinator must contact hospital to clarify acceptable nurses. | L3 |
| LLM invocation failure | LLM API error or timeout | Retry once after 5 seconds. If second attempt fails: L5 System Error. IT notified. Shift held. | L5 |
| Upstream parse_confidence low | `match_input_parse_confidence < 0.70` (shift record was not supposed to reach this agent — indicates pipeline error) | Log warning. Add `input_quality_penalty` to confidence calculation (see Section 6.1). If `overall_match_confidence` falls below threshold, escalate to coordinator with note that upstream parse was low-confidence. | L2 (if confidence falls below threshold) |

### 8.1 Escalation Queue Entry Schema (Match Escalations)

```json
{
  "escalation_id": "string (UUID)",
  "escalation_level": "L2 | L3",
  "escalation_type": "MATCH_LOW_CONFIDENCE | MATCH_NO_CANDIDATES | NOSHOWRISK_FLAG | D3_WEAK_SECOND",
  "match_id": "string",
  "shift_id": "string",
  "hospital_id": "string",
  "shift_date": "YYYY-MM-DD",
  "priority_flag": "URGENT | STANDARD",
  "overall_match_confidence": "float",
  "top_candidate_nurse_id": "string or null",
  "no_show_risk_flag": "boolean",
  "ranked_candidates": "[full ranked_candidates array — pre-populated for coordinator review]",
  "escalated_at": "ISO 8601 UTC timestamp",
  "sla_due_by": "ISO 8601 UTC timestamp"
}
```

---

## 9. Error Handling

| Failure Mode | Detection | Immediate Action | Recovery |
|---|---|---|---|
| Nurse database read failure | HTTP 5xx or timeout on nurse profile retrieval | Log error. Retry with exponential backoff: 5s, 15s, 30s. If all fail: proceed without the nurse profile (exclude that candidate from ranked_candidates; add to excluded_nurses with `exclusion_reason = UNAVAILABLE`). | If majority of candidates fail profile retrieval, escalate L5. IT notified. |
| Hospital profile read failure | HTTP 5xx or timeout on hospital profile retrieval | Log warning. Proceed with reduced context: no hospital tier, no hospital notes, no preferred_nurses data. Apply a 0.10 penalty to overall_match_confidence. Note the data gap in reasoning trace. | No automatic recovery. Coordinator review required for any match produced without hospital profile. |
| Concurrency State Machine unavailable | HTTP 5xx or timeout on reservation state query | Do not proceed with match run. Retry twice (5s intervals). If unavailable after 3 attempts: hold the shift record, raise L5 escalation. Do not produce a match record with stale or unknown reservation state. | IT notified. Match reprocesses automatically when state machine recovers. |
| LLM returns ranking that violates exclusion rules | Post-processing validation: ranked_candidates contains a nurse_id that should be in excluded_nurses (HOSPITAL_FLAGGED or EXPLICIT_EXCLUSION) | Remove the improperly included nurse from ranked_candidates. Add to excluded_nurses. Recompute ranks. Log a LLM_CONSTRAINT_VIOLATION event. If more than 3 violations occur in a 24-hour window, automated alert to FDE for prompt engineering review. | Constraint violation is corrected in post-processing. The match record is valid. The violation event is logged separately. |
| All candidates IN_FLIGHT for other hospitals | All available nurses have `reservation_state = IN_FLIGHT` | Produce match record with all candidates listed and their in-flight status documented. Set `d3_arbitration_applied = true`. Escalate L2 — coordinator decides whether to wait for withdrawals or seek additional candidates. | Coordinator may decide to proceed with IN_FLIGHT candidate (risky) or wait. System monitors for WITHDRAWN events and automatically re-triggers match if a withdrawal occurs. |
| No available candidates at all | Pre-filtered pool is empty or all `availability_confirmed = false` | Emit match record with `match_status = MATCH_NO_CANDIDATES` and empty `ranked_candidates`. L3 escalation. | Coordinator handles manually. |
| Input shift record is malformed | Required field missing or type mismatch on shift record received | Reject the matching request. Log schema validation error with shift_id. L5 escalation. Do not produce a match record. | Intake Parser is investigated for the schema violation. |

---

## 10. Worked Examples

### Example 1 — Standard High-Confidence Match (Routine Med-Surg RN)

**Input shift record:** HOSP-042, med-surg, DAY shift, 07:00–15:00, required: [RN, BLS], STANDARD priority.

**Pre-filtered candidate pool:** 14 nurses. All have valid RN and BLS. All availability_confirmed = true.

**Top-ranked candidate after scoring:**
- Nurse-00291: TIER_1, quality_score_at_hospital = 4.5 (18 placements), no_show_count = 0, proximity_km = 8.2, hospital preference = PREFERRED (in hospital_preferred_nurses), reservation_state = AVAILABLE.
- No coordinator notes for this nurse.
- D1: not triggered (no late arrival pattern).
- D2: not triggered (no coordinator note signal).
- overall_candidate_score: 0.91 (weighted composite with high quality, zero risk, preferred status, close proximity).
- candidate_confidence: 0.91 (no signal quality penalties).

**Match record output (excerpt):**
```json
{
  "match_id": "match-AA1B2C3D...",
  "shift_id": "shift-8f3a2c1d...",
  "overall_match_confidence": 0.91,
  "match_status": "MATCH_PROPOSED",
  "d3_arbitration_applied": false,
  "ranked_candidates": [
    {
      "rank": 1,
      "nurse_id": "nurse-00291",
      "availability_confirmed": true,
      "reservation_state": "AVAILABLE",
      "proximity_score": 0.90,
      "quality_score": 4.5,
      "quality_score_source": "HOSPITAL_SPECIFIC",
      "no_show_risk_score": 0.00,
      "no_show_risk_flag": false,
      "preference_alignment_score": 0.95,
      "d1_temporal_pattern_detected": false,
      "d2_note_signal_detected": false,
      "overall_candidate_score": 0.91,
      "candidate_confidence": 0.91,
      "reasoning_trace": "Tier 1. 4.5 quality at HOSP-042 (18 placements). 0 no-shows. PREFERRED by hospital. 8.2km. Strong clear match."
    }
  ]
}
```

**Routing:** PHASE_0 → Coordinator review queue, Green class. Expected coordinator review time: 30–60 seconds.

---

### Example 2 — Coordinator Note Flags a Nurse (D2 Decision)

**Input shift record:** HOSP-017, OR, DAY shift, 07:00–15:00, required: [RN, CNOR, BLS], STANDARD priority.

**Pre-filtered candidate pool:** 6 nurses with valid CNOR. 

**Candidate analysis:**
- Nurse-00412 (Tier 1, quality_score_at_hospital = 4.7, 9 placements at HOSP-017, proximity 14km, AVAILABLE).
  - `hospital_coordinator_notes`: "OR team doesn't like her pace — avoid sending to HOSP-017 OR. Charge nurse Barb has complained twice."
  - D2 triggered: note explicitly names HOSP-017 OR and uses "avoid sending" language. This is treated as functionally equivalent to HOSPITAL_FLAGGED.
  - Nurse-00412 moved to `excluded_nurses` with `exclusion_reason = HOSPITAL_FLAGGED`, `exclusion_note = "Hospital note: 'OR team doesn't like her pace — avoid sending to HOSP-017 OR.'"`.

- Nurse-00155 (Tier 1, quality_score_at_hospital = 4.2, 6 placements at HOSP-017, proximity 21km, AVAILABLE).
  - No negative notes.
  - overall_candidate_score: 0.83. candidate_confidence: 0.83.

**Match record output (excerpt):**
```json
{
  "overall_match_confidence": 0.83,
  "match_status": "MATCH_PROPOSED",
  "ranked_candidates": [
    {
      "rank": 1,
      "nurse_id": "nurse-00155",
      "overall_candidate_score": 0.83,
      "candidate_confidence": 0.83,
      "reasoning_trace": "Tier 1. 4.2 quality at HOSP-017 (6 placements). 0 no-shows. 21km. Top-ranked after Nurse-00412 excluded via coordinator note."
    }
  ],
  "excluded_nurses": [
    {
      "nurse_id": "nurse-00412",
      "exclusion_reason": "HOSPITAL_FLAGGED",
      "exclusion_note": "Hospital note: 'OR team doesn't like her pace — avoid sending to HOSP-017 OR.'"
    }
  ]
}
```

**Routing:** PHASE_0 → Coordinator review queue, Yellow class (confidence 0.83 is above threshold but coordinator should verify Nurse-00155 is the right choice and note the exclusion). Expected coordinator review: 3–5 minutes.

---

### Example 3 — Concurrent Request Competition (Same Nurse, Two Hospitals)

**Context:** Two open matching requests are running simultaneously.
- Request A: HOSP-008 (TIER_A), med-surg, STANDARD, shift_date = 2026-05-15.
- Request B: HOSP-031 (TIER_A), ICU, URGENT, shift_date = 2026-05-14.

**Both requests rank Nurse-00500 first:**
- Nurse-00500: Tier 1, ACLS/BLS valid, excellent scores at both hospitals. AVAILABLE.

**D3 triggered:** Nurse-00500 is top-ranked for both requests.

**D3 arbitration:**
- Rule 1: Request B is URGENT; Request A is STANDARD. Nurse-00500 allocated to Request B.
- Request A: Nurse-00500 demoted. Second-ranked candidate for Request A is Nurse-00612 (Tier 2, overall_candidate_score = 0.71).
- Nurse-00612 overall_candidate_score = 0.71 >= 0.60 (D3 threshold). Request A proceeds with Nurse-00612 as rank-1.

**Match record for Request A (excerpt):**
```json
{
  "shift_id": "shift-REQAAA...",
  "hospital_id": "HOSP-008",
  "overall_match_confidence": 0.71,
  "match_status": "MATCH_PROPOSED",
  "d3_arbitration_applied": true,
  "d3_arbitration_notes": "Nurse-00500 (original rank-1) reallocated to HOSP-031 (URGENT Request B). Rule 1: URGENT overrides STANDARD. Nurse-00612 promoted to rank-1 for this request (score: 0.71).",
  "ranked_candidates": [
    {
      "rank": 1,
      "nurse_id": "nurse-00612",
      "overall_candidate_score": 0.71,
      "candidate_confidence": 0.71,
      "reasoning_trace": "Tier 2. Promoted after D3 arbitration. 3.8 quality at HOSP-008 (4 placements). 1 no-show 18 months ago. 31km. Best available after reallocation."
    }
  ]
}
```

**Match record for Request B (excerpt):**
```json
{
  "shift_id": "shift-REQBBB...",
  "hospital_id": "HOSP-031",
  "overall_match_confidence": 0.89,
  "match_status": "MATCH_PROPOSED",
  "d3_arbitration_applied": true,
  "d3_arbitration_notes": "Nurse-00500 allocated here over HOSP-008 Request A (URGENT priority; Rule 1 applied).",
  "ranked_candidates": [
    {
      "rank": 1,
      "nurse_id": "nurse-00500",
      "overall_candidate_score": 0.89,
      "candidate_confidence": 0.89,
      "reasoning_trace": "Tier 1. 4.6 quality at HOSP-031 (11 placements). 0 no-shows. PREFERRED. 9km. Allocated via D3 due to URGENT priority."
    }
  ]
}
```

**Routing:** Request A → Coordinator review queue, Yellow class (confidence 0.71; D3 flag visible). Request B → coordinator queue (PHASE_0) or auto-submit (PHASE_1), Green class.

---

### Example 4 — Quality-Risk Temporal Pattern (D1 Decision)

**Input shift record:** HOSP-042, ICU, NIGHT shift (Friday, 19:00–07:00), required: [RN, ACLS, BLS], STANDARD priority.

**Candidate analysis:**
- Nurse-00811: Tier 1, quality_score_at_hospital = 4.6 (15 placements at HOSP-042), proximity 6km, AVAILABLE.
  - `no_show_history` at HOSP-042: 3 late arrivals in last 12 months. Incident dates: 2025-10-18 (Friday, NIGHT, 42 minutes late), 2025-12-05 (Friday, NIGHT, 38 minutes late), 2026-02-14 (Friday, NIGHT, 55 minutes late).
  - D1 triggered: quality_score_at_hospital >= 4.0, and there are 3+ late arrival incidents, all on Friday NIGHT shifts at HOSP-042. This is a systematic temporal pattern (same day-of-week, same shift_type, same hospital).
  - D1 penalty applied: 3 incidents, all recent (within 12 months), same pattern. Penalty = 0.18.
  - overall_candidate_score before D1: 0.88. After D1 penalty: 0.70.
  - `d1_temporal_pattern_detected = true`.
  - `d1_temporal_pattern_notes`: "3 late arrivals (38–55 min) on Friday night shifts at HOSP-042 in last 12 months (Oct 2025, Dec 2025, Feb 2026). Pattern is systematic. Penalty applied despite high aggregate quality score."

- Nurse-00302: Tier 2, quality_score_at_hospital = 3.9 (7 placements at HOSP-042), proximity 18km, AVAILABLE, no no-shows, no late arrivals.
  - No D1 pattern. No D2 signals.
  - overall_candidate_score: 0.74.

**Ranking outcome:** Nurse-00302 ranked 1st (0.74) over Nurse-00811 (0.70 after D1 penalty).

**Match record (excerpt):**
```json
{
  "overall_match_confidence": 0.72,
  "match_status": "MATCH_PROPOSED",
  "ranked_candidates": [
    {
      "rank": 1,
      "nurse_id": "nurse-00302",
      "overall_candidate_score": 0.74,
      "candidate_confidence": 0.72,
      "d1_temporal_pattern_detected": false,
      "reasoning_trace": "Tier 2. 3.9 quality at HOSP-042 (7 placements). 0 no-shows, 0 late arrivals. 18km. Ranked first: Nurse-00811 D1-penalized for Friday-night pattern."
    },
    {
      "rank": 2,
      "nurse_id": "nurse-00811",
      "overall_candidate_score": 0.70,
      "candidate_confidence": 0.70,
      "d1_temporal_pattern_detected": true,
      "d1_temporal_pattern_notes": "3 late arrivals (38–55 min) on Friday night shifts at HOSP-042 in last 12 months. Penalty 0.18 applied to score.",
      "reasoning_trace": "Tier 1, 4.6 quality at HOSP-042. Ranked 2nd: D1 pattern — 3 late arrivals on Friday nights at this hospital."
    }
  ]
}
```

**Routing:** PHASE_0 → Coordinator review queue, Yellow class. Coordinator sees the D1 flag and Nurse-00811's temporal pattern explicitly. They can override and select Nurse-00811 if they disagree — the override is logged.

---

## 11. Non-Goals

| Non-Goal | Rationale |
|---|---|
| Checking credential expiry dates | The Credential Validity Filter does this before the Matching Agent is invoked. The Matching Agent trusts the pre-filtered pool. |
| Parsing free-text shift requests | The Intake Parser (D4a) does this. The Matching Agent receives a structured shift record. |
| Formatting and sending hospital proposals | The Submission Service does this. The Matching Agent produces a ranked list; proposal formatting is downstream. |
| Managing nurse reservation state | The Concurrency State Machine does this. The Matching Agent reads reservation state; it does not write it. |
| Collecting or updating nurse availability data | The Matching Agent reads availability from the nurse profile. Updating availability is the nurse's responsibility via the existing availability system. |
| Scoring quality model from scratch | The existing quality score is used as an input signal. The Matching Agent does not re-train or re-compute the quality model. |
| Pricing or margin optimization | The Matching Agent ranks on qualifications, fit, and reliability. Financial data is not in scope for matching decisions. |
| Managing hospital contract relationships | The Matching Agent uses `hospital_tier` and `recent_rejection_count_30d` as signals but does not manage commercial relationships. |
| Training on coordinator override data | Phase 0 override data is collected by the system but used by FDE for periodic prompt tuning — not by the Matching Agent at runtime. Online learning is not in scope for Phase 0/1. |

---

## 12. Performance Requirements

| Requirement | Target | Measurement | Notes |
|---|---|---|---|
| Matching latency (p50) | <= 6 seconds from shift record received to match record emitted | Timestamp: credential filter output → `matched_at`. Per-record in system log. | LLM reasoning for D1/D2/D3 is the dominant latency component. |
| Matching latency (p95) | <= 15 seconds | Same as above, p95 over rolling 24-hour window. | Includes D3 arbitration for concurrent requests. |
| Matching latency (p99) | <= 30 seconds | Same as above. | Outliers include large candidate pools with multiple D1/D2/D3 triggers. |
| End-to-end pipeline latency (p50) | <= 10 seconds (parse + filter + match combined) | Timestamp: `submitted_at` → `matched_at`. Measures the AR-2 compliance window. | AR-2 requires first qualified proposal within 10 minutes. This p50 target ensures the agent pipeline contributes < 10 seconds of that window, leaving adequate time for submission and notification. |
| Coordinator override rate | < 5% on Green-class cases (rank-1 candidate confirmed without reorder) | Measured over rolling 100-decision window. Phase 0-to-Phase 1 transition gate. | Per architecture ADR-01. |
| Match accuracy — no critical errors | Zero instances of: (a) a nurse with an expired credential in ranked_candidates, (b) a HOSPITAL_FLAGGED nurse in ranked_candidates | Verified in post-processing constraint check (Section 9). Any violation is an L5 event. | Hard requirement. Not a target — a constraint. |
| Concurrency conflict re-evaluation time | <= 2 seconds for state check and ranked list promotion after CONFIRMED event received | Timestamp: CONFIRMED event received → updated match record available. | Promotion from ranked list is deterministic (no LLM); 2 seconds is achievable. |
| Throughput | >= 50 concurrent matching runs without throughput degradation | Load test: submit 50 shift records simultaneously; all match records produced within p95 latency target. | Matches the peak pilot slice volume (50–100/day; burst scenario assumes clustered morning submissions). |

---

## 13. Assumptions Register

| ID | Assumption | Confidence | Design Dependency | What Breaks if Wrong | Validation Owner | Deadline |
|---|---|---|---|---|---|---|
| B1 | Quality score is per nurse-hospital pair and is reliable for ranking | Medium | D1 reasoning and the quality dimension depend on this; if the score is computed on very sparse data or is stale, D1 decisions are unreliable | Matching quality degrades; Tier 1/2/3 classification may be incorrect | Kim (validate against historical outcomes) | Week 1 |
| B2 | No-show history is stored per nurse per hospital with timestamps | High | D1 temporal pattern detection requires timestamped incidents by hospital and shift type | D1 temporal pattern detection falls back to aggregate rate only; Friday-night pattern example in Example 4 would not be detectable | Aaron (confirm schema) | Week 1 |
| B3 | Coordinator notes are stored as a text field on the nurse profile or as a hospital-specific annotation | Medium | D2 reasoning requires access to these notes | D2 reasoning cannot be applied; hospital tacit preference signals are invisible to the agent | Aaron (confirm schema) | Week 1 |
| B4 | Hospital profile contains `hospital_tier` and `recent_rejection_count_30d` as queryable fields | Low | D3 arbitration rule 2 and rule 3 depend on these fields | D3 arbitration defaults to Rule 4 (earlier shift_date) when tier and rejection count are unavailable — less optimal but not broken | Aaron (confirm schema) | Week 1 |
| B5 | match_confidence_threshold of 0.70 is the correct starting value | Low | All routing decisions in Phase 1 depend on this value | Too high: excessive escalations. Too low: low-quality matches auto-submitted. | Kim (Phase 0 calibration) + Marcus (sign-off per ADR-01) | Phase 0, after 100 reviewed decisions |
| B6 | New nurses with no placement history should receive a default quality score of 3.0 | Medium | NO_HISTORY branch in quality_score_source logic | New nurses systematically ranked too high (3.0 too generous) or too low (3.0 too low) | Kim | Week 1 |
| B7 | No-show risk threshold of 0.35 is the correct trigger for no_show_risk_flag | Medium | Determines which candidates are forced to coordinator review regardless of confidence | Too low: excessive forced reviews for low-risk nurses. Too high: high-risk nurses pass to auto-submit. | Kim + Phase 0 calibration | Phase 0 |
| B8 | D3 arbitration: a deprioritized request with second-candidate score < 0.60 should escalate to coordinator | Medium | D3 fallback routing logic | Too low: coordinator sees too many D3 escalations. Too high: weak matches auto-submitted after D3. | Kim | Phase 0 |
| B9 | BLS is a universal implicit requirement and should be included in required_credential_classes for all shifts unless explicitly excluded | Medium | Inherited from D4a assumption A6; applies here when matching | Nurses without BLS proposed for BLS-required shifts if the requirement was silently assumed by the parser | Linda (compliance) | Week 1 |
| B10 | A nurse with AVOID preference for a hospital can still be ranked (not excluded) | Medium | AVOID vs. FLAGGED distinction in output contract | If AVOID should be treated as a hard exclusion (same as FLAGGED), then the preference scoring model is wrong — AVOID nurses should go to excluded_nurses | Kim (confirm coordinator intent of AVOID flag) | Week 1 |
| B11 | max_proximity_km = 80.0 km is the correct default maximum travel distance | Low | Proximity score formula denominator | Incorrect proximity score if MedFlex uses a different distance cap | Kim | Week 1 |
| B12 | The Concurrency State Machine is available and consistent during ranking runs | High | Mid-ranking state check (Section 7.2) depends on this | A stale or unavailable state machine produces a match based on incorrect reservation state; double-booking risk | Aaron (build + test state machine before Phase 1 activation) | Week 5 |
