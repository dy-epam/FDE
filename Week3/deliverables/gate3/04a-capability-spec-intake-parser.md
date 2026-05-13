# D4a — Capability Specification: Intake Parser Agent
# MedFlex Agentic System — Gate 3

> Status: Gate 3 submission — 2026-05-13
> Author: Denis Yakovlev
> Glossary: see glossary.md (all domain terms referenced below are defined there)
> Architecture source: 03-architecture.md (Agent 1 definition)
> Cross-reference: D4b input contract (04b-capability-spec-matching-agent.md Section 3) must match this document's Section 4 Output Contract exactly.

---

## 1. Purpose

The Intake Parser Agent transforms raw free-text shift requests from the MedFlex ServiceNow queue into structured shift records that downstream components — the Credential Validity Filter and the Matching Agent — can process without further natural-language interpretation.

Hospital requests arrive as unstructured English text. A single hospital may write "ICU RN with ACLS, 7pm to 7am Friday, Unit 4B" while another writes "need intensive care nurse advanced cardiac cert night shift this Fri unit four B" to express identical requirements. Abbreviations are inconsistent, units are implicit, credential requirements are shorthand, and some requests reference prior shifts without repeating details. A regex or NER pipeline cannot generalize across this variation reliably. Language understanding is required — this is the sole reason this component is an LLM agent rather than deterministic code.

The Intake Parser does not match nurses, score candidates, or make any decision about which nurse to send. It extracts intent from text and packages it into a precise structured record. Nothing more.

---

## 2. Trigger

The Intake Parser is invoked once per ServiceNow record, on one of two event types:

1. **Webhook trigger:** ServiceNow fires a POST event to the Intake Parser endpoint when a new record enters the queue. The record is processed within 30 seconds of arrival.
2. **Polling fallback:** If webhook delivery is unavailable or unconfirmed (see Assumption A1), the system polls the ServiceNow queue every 60 seconds and processes all records with `status = NEW` and `processed_by_parser = false`. [ASSUMED — confirm trigger mechanism with Aaron, Week 1]

The Intake Parser must be idempotent: if the same ServiceNow `request_id` is submitted twice (duplicate webhook delivery or polling overlap), the parser must detect the duplicate (check for existing shift record with the same `source_request_id`) and return the existing parse result without re-invoking the LLM.

---

## 3. Input Contract

### 3.1 ServiceNow Record Fields

The following fields are available in each ServiceNow record. Field names reflect MedFlex's current ServiceNow schema. [ASSUMED schema — validate with Aaron, Week 1; schema must be confirmed before parser test harness merge]

| Field | Type | Required | Description | Example |
|---|---|---|---|---|
| `request_id` | string, UUID format | Required | ServiceNow's unique identifier for this request. Immutable. Used as the Intake Parser's idempotency key. | `"sn-20260512-00437"` |
| `hospital_id` | string, max 64 chars | Required | ServiceNow's internal identifier for the submitting hospital. Matches the hospital's record in the MedFlex hospital database. | `"HOSP-042"` |
| `submitted_at` | ISO 8601 timestamp, UTC | Required | Timestamp when the record entered the ServiceNow queue. Used to determine Urgent vs. Standard shift priority. | `"2026-05-12T14:03:22Z"` |
| `raw_text` | string, max 4000 chars | Required | The free-text body of the shift request, exactly as entered or transcribed. This is the primary parsing target. | `"Need ICU RN with ACLS Friday night 7p-7a Unit 4B"` |
| `submission_channel` | enum: `EMAIL`, `PORTAL`, `PHONE_TRANSCRIBED` | Required | How the request arrived. `PHONE_TRANSCRIBED` requests are tagged for lower default parse_confidence (see Section 6.3). | `"EMAIL"` |
| `requester_name` | string, max 128 chars | Optional | Name of the hospital contact who submitted the request. Used in escalation notifications. | `"Sarah Chen, House Supervisor"` |
| `requester_contact` | string, max 256 chars | Optional | Phone or email for the hospital contact. Used for coordinator follow-up during escalation. | `"schen@hospital.org"` |

### 3.2 Context Available to the Parser

The parser has read-only access to the following reference data at parse time. These are used for abbreviation resolution and implicit reference lookup.

| Context Source | Purpose | Access Method |
|---|---|---|
| Hospital profile record | Provides the hospital's typical unit types, preferred credential shorthand patterns, and time zone (required to interpret relative times like "7pm" without ambiguity). | Read API — `GET /hospitals/{hospital_id}` |
| Request history for this hospital | Last 30 days of parsed shift records for this hospital_id. Used to resolve implicit references ("same as last Tuesday"). | Read API — `GET /shift-records?hospital_id={hospital_id}&limit=30&sort=submitted_at_desc` |
| Credential taxonomy | Canonical list of all credential classes, their synonyms, and their abbreviations. Used for normalizing free-text credential references. | Static configuration file: `credential_taxonomy.json` |
| Unit type taxonomy | Canonical list of all unit types, their synonyms, and their abbreviations. Used for normalizing free-text unit references. | Static configuration file: `unit_taxonomy.json` |

---

## 4. Output Contract — Shift Record Schema

This is the authoritative definition of the shift record. Every field listed here is the D4b input contract. No field may be added, removed, or renamed between D4a output and D4b input. Changes to this schema require simultaneous updates to both specifications.

### 4.1 Top-Level Shift Record

| Field | Type | Required | Constraints | Description | Example |
|---|---|---|---|---|---|
| `shift_id` | string, UUID v4 | Required | Generated by parser on creation. Immutable. | Unique identifier for this shift record within the MedFlex system. | `"shift-8f3a2c1d-..."` |
| `source_request_id` | string | Required | Must match `request_id` from the originating ServiceNow record. | Traceability link back to ServiceNow. Used for idempotency check. | `"sn-20260512-00437"` |
| `hospital_id` | string, max 64 chars | Required | Copied from ServiceNow record. Must match a record in the hospital database. | Hospital identifier for routing to the Matching Agent and submission. | `"HOSP-042"` |
| `shift_date` | string, ISO 8601 date (YYYY-MM-DD) | Required | Must be a future date relative to `parsed_at`. Must be >= the calendar date of `submitted_at` in the hospital's time zone. | The calendar date on which the shift begins. | `"2026-05-15"` |
| `shift_start_time` | string, HH:MM (24-hour, local hospital time) | Required | Format: "HH:MM". Values 00:00–23:59. The hospital's time zone is applied at this field; all downstream processing works in local hospital time. | The time the shift starts. | `"19:00"` |
| `shift_duration_hours` | float | Required | Values: 4.0, 6.0, 8.0, 10.0, 12.0, 16.0. No other values are valid. If duration cannot be resolved, set to `null` and add `shift_duration_hours` to `unresolved_fields`. | Total duration of the shift in hours. | `12.0` |
| `required_credential_classes` | array of strings | Required | Array length >= 1. Each element must match a canonical credential class from `credential_taxonomy.json`. Order within the array is not significant. | Credential classes the nurse must hold for this shift. | `["RN", "ACLS", "BLS"]` |
| `specialty` | string | Required | Must match a canonical unit type from `unit_taxonomy.json`. | The clinical unit or specialty type. | `"ICU"` |
| `unit_identifier` | string, max 64 chars | Optional | Free text if provided; null if not specified. Not used for matching; informational for coordinator and submission. | Hospital's internal unit name or number, if stated in the request. | `"Unit 4B"` |
| `shift_type` | enum: `DAY`, `EVENING`, `NIGHT` | Required | Derived from `shift_start_time` per Glossary Section 1 definitions. Computed field — set by parser, not by caller. | Shift type classification based on start time. | `"NIGHT"` |
| `priority_flag` | enum: `URGENT`, `STANDARD` | Required | `URGENT` if `shift_start_time` on `shift_date` is within 12 hours of `submitted_at` UTC. `STANDARD` otherwise. Computed field. | Urgency classification based on submission-to-shift-start lead time. | `"STANDARD"` |
| `is_float_pool` | boolean | Required | `true` if the request explicitly specifies float pool or "any unit". `false` if unit-specific. Default: `false` if unspecified. | Whether the nurse is being requested as a float pool fill rather than for a specific unit. | `false` |
| `multi_shift_parent_id` | string or null | Optional | Null for single-shift records. Set to the `source_request_id` of the originating ServiceNow record when this shift record is one of multiple produced from a single ServiceNow entry. | Links split records back to the originating request. | `null` |
| `multi_shift_index` | integer or null | Optional | Null for single-shift records. Sequence number (1-based) for split records (e.g., record 1 of 3, record 2 of 3). | Ordering within a multi-shift split. | `null` |
| `parse_confidence` | float | Required | Range: 0.00–1.00, two decimal places. Computed as the minimum parse_confidence across all required fields with non-null values. If `shift_duration_hours` is null (cannot be resolved), parse_confidence reflects only the fields that could be resolved. The field level confidence is tracked separately in `field_confidence` (see Section 4.2). | Overall parse confidence for this shift record. Routing decision is based on this value vs. `parse_confidence_threshold` (0.70). | `0.82` |
| `unresolved_fields` | array of strings | Required | Empty array if no fields are unresolved. Each element is the name of a required field that could not be resolved or was resolved below the Medium confidence threshold (< 0.70). | Required fields that the parser could not resolve with confidence >= 0.70. L1 Parse Escalation is triggered if this array is non-empty. | `[]` or `["shift_duration_hours"]` |
| `parse_status` | enum: `PARSE_COMPLETE`, `PARSE_PARTIAL`, `PARSE_FAILED`, `SPLIT_REQUIRED` | Required | Set by parser at completion. See Glossary Section 5.1 for definitions. | Overall parse outcome. | `"PARSE_COMPLETE"` |
| `reasoning_notes` | string, max 2000 chars | Required | Human-readable explanation of non-obvious parsing decisions: which synonyms were mapped, which inferences were made, and how ambiguous fields were resolved. Used by coordinators reviewing escalated cases. | Parser reasoning log. Not used by downstream agents. | `"'intensive care' mapped to specialty=ICU; 'advanced cardiac cert' resolved to ACLS via synonym table; duration inferred as 12h from 7p-7a pattern."` |
| `implicit_reference_used` | boolean | Required | `true` if the parser resolved any field by looking up the hospital's request history (e.g., "same as last Tuesday" triggered a prior record lookup). `false` otherwise. | Flags records where fields are inherited from prior request history rather than stated explicitly. Used to weight parse confidence lower in coordinator review. | `false` |
| `implicit_reference_source_id` | string or null | Optional | Required if `implicit_reference_used = true`. The `shift_id` of the prior shift record that was used as the reference. | Links the current record to the reference record used for implicit field resolution. | `null` |
| `parsed_at` | ISO 8601 timestamp, UTC | Required | Set by parser at completion. Immutable. | Timestamp when parsing completed. | `"2026-05-12T14:03:55Z"` |
| `submission_channel` | enum: `EMAIL`, `PORTAL`, `PHONE_TRANSCRIBED` | Required | Copied from ServiceNow record. | Preserved for coordinator context and confidence weighting. | `"EMAIL"` |

### 4.2 Field-Level Confidence Map

Each required field carries its own confidence score in the `field_confidence` object. This is separate from the top-level `parse_confidence` (which is the minimum). `field_confidence` is used by the coordinator escalation view to show which specific fields are uncertain.

```
field_confidence: {
  shift_date:                 float,  // 0.00–1.00
  shift_start_time:           float,  // 0.00–1.00
  shift_duration_hours:       float,  // 0.00–1.00; 0.00 if null
  required_credential_classes: float, // 0.00–1.00; minimum across all resolved credentials
  specialty:                  float,  // 0.00–1.00
  priority_flag:              float   // always 1.00 (computed deterministically from timestamps)
}
```

All float values in `field_confidence` are rounded to two decimal places.

---

## 5. Parse Confidence Scoring

### 5.1 Confidence Factors — What Drives Score Up

| Factor | Effect on Confidence | Example |
|---|---|---|
| Field stated explicitly and unambiguously in the raw text | +High (0.90–1.00) | "Friday May 15th" for shift_date with current date context confirms 2026-05-15 → 0.98 |
| Credential matches a canonical term exactly (case-insensitive) | +High | "ACLS" in text matches "ACLS" in taxonomy → 0.97 |
| Credential matches an unambiguous synonym | +Medium-High (0.80–0.90) | "advanced cardiac life support" → ACLS via synonym table, only one match → 0.88 |
| Duration stated explicitly ("7pm to 7am", "8 hour shift") | +High | "7p-7a" = 12 hours, unambiguous math → 0.95 |
| Unit type matches canonical term or common abbreviation | +High to Medium | "ICU" → 0.97; "intensive care" → 0.85 |
| Implicit reference resolved from a unique matching prior record | +Medium (0.70–0.79) | "same as last Tuesday" → one record found for last Tuesday → 0.74 for all inherited fields |

### 5.2 Confidence Factors — What Drives Score Down

| Factor | Effect on Confidence | Example |
|---|---|---|
| Credential abbreviation has two or more plausible interpretations | -Significant (score capped at 0.60) | "cardiac cert" could mean ACLS or CCRN — two valid expansions with near-equal likelihood |
| Shift date is relative and ambiguous ("this Friday" when today is Friday) | -Moderate (score capped at 0.65) | "This Friday" submitted at 23:50 on Friday — could mean today (expired) or next Friday |
| Duration not stated; must be inferred from shift type and specialty defaults | -Moderate (confidence 0.60–0.70) | "ICU RN night shift" without explicit end time — parser infers 12h based on ICU/night default |
| Implicit reference found multiple matching prior records | -Significant (score capped at 0.55) | "same as last Tuesday" — two distinct ICU records from last Tuesday found |
| Implicit reference found zero matching prior records | -Critical (score = 0.20) | "same as last Tuesday" — no records from last Tuesday in this hospital's history |
| `submission_channel = PHONE_TRANSCRIBED` | -Flat penalty of 0.08 applied to all field confidence scores | All scores reduced by 0.08 after initial calculation; floor is 0.00 |
| Unit type ambiguous between two canonical types | -Moderate (score capped at 0.65) | "ICU" in a hospital that has both a CVICU and a general ICU — unclear which unit is meant |
| Required field absent from the text entirely | Score = 0.00; field added to `unresolved_fields` | No mention of shift date anywhere in the text |

### 5.3 Confidence Threshold Semantics

- `parse_confidence >= 0.70`: `parse_status = PARSE_COMPLETE`. Shift record forwarded to Credential Validity Filter. No L1 escalation.
- `0.50 <= parse_confidence < 0.70` on any required field: `parse_status = PARSE_PARTIAL`. Shift record held. L1 Parse Escalation triggered. `unresolved_fields` lists the specific fields below threshold.
- `parse_confidence < 0.50` on `hospital_id` OR `shift_date` (the two minimum viable fields): `parse_status = PARSE_FAILED`. No shift record created. Raw ServiceNow entry escalated as CANNOT_PARSE.

The `parse_confidence_threshold` of 0.70 is a named assumption: [ASSUMED — calibrate in Phase 0 with Kim; adjust based on coordinator override patterns; value 0.70 is the starting point per architecture document]

---

## 6. Escalation Triggers

| Trigger | Condition | Action | Escalation Level |
|---|---|---|---|
| Required field below threshold | Any required field has field_confidence < 0.70 | Shift record held. `parse_status = PARSE_PARTIAL`. Coordinator notified via Escalation Queue with unresolved_fields annotated. Coordinator must clarify with hospital and re-submit raw_text correction. | L1 |
| Total parse failure | `hospital_id` or `shift_date` cannot be resolved (field_confidence < 0.50 after all inference attempts) | `parse_status = PARSE_FAILED`. Raw ServiceNow entry forwarded to coordinator as CANNOT_PARSE. No shift record emitted. Coordinator resolves manually. | L1 |
| Ambiguous credential that cannot be resolved | Two or more credential classes have near-equal probability (< 0.15 difference in probability mass) for the same text token | Field added to `unresolved_fields` regardless of confidence score. Coordinator receives the two candidate interpretations and must select. | L1 |
| Multi-shift entry detected | Parser identifies two or more distinct shift patterns in a single ServiceNow record | `parse_status = SPLIT_REQUIRED`. Multiple shift records emitted. Each tagged with `multi_shift_parent_id`. Coordinator notified that a split occurred; confirms split is correct before any downstream processing. | L1 (coordinator confirmation required before records proceed) |
| Implicit reference unresolvable | `raw_text` contains an implicit reference AND no matching prior record found | All fields that would have been inherited from the reference are set to null and added to `unresolved_fields`. Coordinator must supply explicit values. | L1 |
| Phone-transcribed with overall confidence < 0.75 | `submission_channel = PHONE_TRANSCRIBED` AND `parse_confidence < 0.75` (stricter threshold for transcribed records due to higher transcription error rate) | Same as standard PARSE_PARTIAL. Additional note added to escalation: "phone-transcribed request — verify all fields with hospital contact before proceeding." | L1 |
| LLM invocation failure | Parser LLM API call returns an error, times out, or returns a malformed response | Shift held. Retry once after 5 seconds. If second attempt fails: `parse_status = PARSE_FAILED`. L5 System Error escalation. IT (Aaron) notified. | L5 |

### 6.1 Escalation Queue Entry Schema

When an L1 escalation is raised, the Escalation Queue receives the following payload:

```json
{
  "escalation_id": "string (UUID)",
  "escalation_level": "L1",
  "escalation_type": "PARSE_PARTIAL | PARSE_FAILED | CANNOT_PARSE | SPLIT_CONFIRM",
  "source_request_id": "string",
  "hospital_id": "string",
  "shift_id": "string or null (null for PARSE_FAILED)",
  "unresolved_fields": ["array of field names"],
  "candidate_interpretations": {
    "field_name": ["array of candidate values with probabilities"]
  },
  "raw_text": "string (original ServiceNow raw_text)",
  "reasoning_notes": "string",
  "escalated_at": "ISO 8601 UTC timestamp",
  "sla_due_by": "ISO 8601 UTC timestamp (escalated_at + 30 minutes for Standard; + 10 minutes for Urgent)"
}
```

---

## 7. Error Handling

| Failure Mode | Detection Method | Immediate Action | Recovery Path |
|---|---|---|---|
| ServiceNow API unavailable | HTTP 5xx or connection timeout on polling request | Log error. Retry with exponential backoff: 10s, 30s, 60s (3 attempts). If all fail, alert IT (Aaron) via system alert. Parser enters degraded mode — manual polling instruction sent to coordinator on duty. | IT restores ServiceNow API. Parser resumes automatic polling. Any records missed during outage are re-queued by ServiceNow on reconnection (requires ServiceNow queue durability — [ASSUMED — confirm with Aaron]). |
| Hospital profile not found | `GET /hospitals/{hospital_id}` returns 404 | Log warning. Proceed with parse using only the raw_text. All fields dependent on hospital context (time zone, unit type defaults) are parsed without hospital-specific context. Apply a 0.05 penalty to all field confidence scores. Add note to `reasoning_notes`: "hospital profile unavailable — hospital context not applied." | No automatic recovery; parse proceeds in degraded context mode. If `parse_confidence >= 0.70` despite penalty, record proceeds. If below threshold, L1 escalation includes the hospital profile gap as a note. |
| Request history API unavailable | `GET /shift-records?hospital_id=...` returns 5xx or times out | Log warning. Treat all implicit references as unresolvable. Fields that depend on history lookup receive confidence 0.20. Add to `unresolved_fields` if confidence falls below 0.70. | Parser continues without history context. Coordinator resolves any implicit references during L1 escalation. |
| credential_taxonomy.json missing or malformed | File read fails at parser startup | Parser fails to start. L5 System Error raised immediately. IT (Aaron) notified. Parser does not process any records until taxonomy file is restored and validated. | IT restores correct taxonomy file. Parser restart clears the error. Records that accumulated during outage are processed on restart (requires idempotency key check to avoid duplicates). |
| LLM returns malformed JSON (missing required fields) | JSON schema validation of LLM response | Log error with raw LLM output. Retry LLM call once with explicit reminder in the prompt to return the required schema. If second attempt is also malformed: `parse_status = PARSE_FAILED`, L5 escalation. | System alert to IT (Aaron). FDE reviews malformed output to identify prompt engineering issue if pattern recurs (>3 malformed responses in 24 hours triggers automated alert). |
| LLM hallucination detected | A field value returned by the LLM is not present in the raw_text AND cannot be found in the context data (hospital profile, request history, taxonomies) | Field is treated as unresolved. Set field value to null. Add field to `unresolved_fields`. Adjust field_confidence to 0.00. Log hallucination event with shift_id and field name. | Hallucination log is reviewed daily during Phase 0. If hallucination rate exceeds 2% of fields per day, prompt engineering review is triggered. |
| Duplicate ServiceNow record | `source_request_id` already exists in the shift record store | Return existing shift record. Do not re-invoke LLM. Log duplicate detection event. | No recovery needed. Idempotency maintained. |

---

## 8. Worked Examples

### Example 1 — Standard Single-Shift Request

**Input (ServiceNow record):**
```
hospital_id: "HOSP-042"
submitted_at: "2026-05-12T14:03:00Z"
submission_channel: "EMAIL"
raw_text: "Hi, we need an ICU RN with ACLS and BLS for Friday night shift, 7pm to 7am, Unit 4B. Thanks, Sarah"
```

**Hospital profile context:** HOSP-042 is in Eastern time (UTC-4). General ICU exists as a unit type. Default ICU night shift is 12 hours.

**Parser reasoning:**
- `shift_date`: "Friday" = 2026-05-15 (next Friday relative to 2026-05-12). No ambiguity (today is Tuesday). confidence: 0.95
- `shift_start_time`: "7pm" = 19:00 local. confidence: 0.99
- `shift_duration_hours`: "7pm to 7am" = 12.0 hours. Explicit math. confidence: 0.99
- `required_credential_classes`: "RN" exact match, "ACLS" exact match, "BLS" exact match. confidence: 0.99
- `specialty`: "ICU" exact match. confidence: 0.97
- `unit_identifier`: "Unit 4B" — literal, copied verbatim. Optional field.
- `shift_type`: NIGHT (19:00 start). Computed.
- `priority_flag`: STANDARD (shift is 3 days away). Computed.

**Output (shift record):**
```json
{
  "shift_id": "shift-8f3a2c1d-4b5e-6f7a-8b9c-0d1e2f3a4b5c",
  "source_request_id": "sn-20260512-00437",
  "hospital_id": "HOSP-042",
  "shift_date": "2026-05-15",
  "shift_start_time": "19:00",
  "shift_duration_hours": 12.0,
  "required_credential_classes": ["RN", "ACLS", "BLS"],
  "specialty": "ICU",
  "unit_identifier": "Unit 4B",
  "shift_type": "NIGHT",
  "priority_flag": "STANDARD",
  "is_float_pool": false,
  "multi_shift_parent_id": null,
  "multi_shift_index": null,
  "parse_confidence": 0.95,
  "unresolved_fields": [],
  "parse_status": "PARSE_COMPLETE",
  "reasoning_notes": "All fields resolved from explicit text. 'Friday' resolved to 2026-05-15 (next Friday, no ambiguity). Duration computed from 7pm–7am = 12h. Credentials matched exactly.",
  "implicit_reference_used": false,
  "implicit_reference_source_id": null,
  "parsed_at": "2026-05-12T14:03:08Z",
  "submission_channel": "EMAIL",
  "field_confidence": {
    "shift_date": 0.95,
    "shift_start_time": 0.99,
    "shift_duration_hours": 0.99,
    "required_credential_classes": 0.99,
    "specialty": 0.97,
    "priority_flag": 1.00
  }
}
```

**Routing:** PARSE_COMPLETE. Forwarded to Credential Validity Filter.

---

### Example 2 — Ambiguous Abbreviation (ICU vs. ICCU; ACLS vs. PALS)

**Input (ServiceNow record):**
```
hospital_id: "HOSP-017"
submitted_at: "2026-05-12T09:15:00Z"
submission_channel: "PORTAL"
raw_text: "Need RN for ICCU Monday 7a-3p, cardiac cert required"
```

**Hospital profile context:** HOSP-017 has both a general ICU and a documented ICCU (Step-Down unit). "Cardiac cert" is used by this hospital to mean ACLS (confirmed in hospital profile preferred terminology field).

**Parser reasoning:**
- `specialty`: "ICCU" in raw text. Hospital has both ICU and ICCU. However, the raw text says "ICCU" explicitly (not "ICU"). ICCU and ICU are distinct in the taxonomy. Since the text is explicit and the hospital has both units, specialty = ICCU. confidence: 0.91 (high because text is explicit; not 0.99 because the hospital's ICU/ICCU distinction is documented but the requester might have meant ICU colloquially — however, policy is to trust explicit text unless contradicted elsewhere).
- `required_credential_classes`: "cardiac cert" — parser checks hospital-specific terminology mapping. HOSP-017 hospital profile has entry: `"cardiac cert" → ACLS`. confidence: 0.88. Note: if hospital profile were absent, "cardiac cert" would be flagged as ambiguous (ACLS or CCRN), confidence would be 0.58.
- `shift_date`: "Monday" = 2026-05-18 (next Monday from 2026-05-12). confidence: 0.94
- `shift_start_time`: "7a" = 07:00. confidence: 0.98
- `shift_duration_hours`: "7a-3p" = 8.0 hours. Explicit math. confidence: 0.99
- BLS: not mentioned but is a universal requirement. Default applied from specialty profile: BLS is always required for ICCU. Added to `required_credential_classes` with confidence 0.82. [ASSUMED BLS default — confirm with Linda]

**Output (shift record excerpt):**
```json
{
  "shift_date": "2026-05-18",
  "shift_start_time": "07:00",
  "shift_duration_hours": 8.0,
  "required_credential_classes": ["RN", "ACLS", "BLS"],
  "specialty": "ICCU",
  "parse_confidence": 0.82,
  "unresolved_fields": [],
  "parse_status": "PARSE_COMPLETE",
  "reasoning_notes": "'ICCU' resolved to specialty=ICCU (not ICU) — both units exist at HOSP-017; explicit text honored. 'cardiac cert' resolved to ACLS via HOSP-017 hospital profile terminology mapping. BLS added as default requirement for ICCU specialty. If 'cardiac cert' mapping were absent from hospital profile, this field would have been escalated.",
  "field_confidence": {
    "shift_date": 0.94,
    "shift_start_time": 0.98,
    "shift_duration_hours": 0.99,
    "required_credential_classes": 0.82,
    "specialty": 0.91,
    "priority_flag": 1.00
  }
}
```

**Routing:** PARSE_COMPLETE (parse_confidence 0.82 >= 0.70). Forwarded to Credential Validity Filter. `reasoning_notes` log the credential inference so coordinator can verify if they review the record.

---

### Example 3 — Implicit Reference ("Same as Last Tuesday")

**Input (ServiceNow record):**
```
hospital_id: "HOSP-009"
submitted_at: "2026-05-12T11:00:00Z"
submission_channel: "EMAIL"
raw_text: "Hi, same as last Tuesday please. This week Friday."
```

**History lookup:** `GET /shift-records?hospital_id=HOSP-009&limit=30` returns records. Searching for records with `shift_date = 2026-05-05` (last Tuesday). Result: one record found with shift_id `shift-1234...`:
```
shift_date: 2026-05-05
shift_start_time: 07:00
shift_duration_hours: 8.0
required_credential_classes: ["RN", "BLS"]
specialty: "MED_SURG"
unit_identifier: "3 West"
```

**Parser reasoning:**
- `implicit_reference_used = true`. One unambiguous prior record found for "last Tuesday."
- `shift_date`: "This week Friday" = 2026-05-15. Explicit. confidence: 0.95.
- All other fields: inherited from prior record shift-1234. Inherited fields receive a base confidence of 0.74 (implicit reference found, unique match).
- `shift_start_time`: 07:00 inherited. confidence: 0.74.
- `shift_duration_hours`: 8.0 inherited. confidence: 0.74.
- `required_credential_classes`: ["RN", "BLS"] inherited. confidence: 0.74.
- `specialty`: "MED_SURG" inherited. confidence: 0.74.
- `parse_confidence`: min(0.95, 0.74, 0.74, 0.74, 0.74, 1.00) = 0.74.

**Output (shift record excerpt):**
```json
{
  "shift_date": "2026-05-15",
  "shift_start_time": "07:00",
  "shift_duration_hours": 8.0,
  "required_credential_classes": ["RN", "BLS"],
  "specialty": "MED_SURG",
  "unit_identifier": "3 West",
  "parse_confidence": 0.74,
  "unresolved_fields": [],
  "parse_status": "PARSE_COMPLETE",
  "implicit_reference_used": true,
  "implicit_reference_source_id": "shift-1234...",
  "reasoning_notes": "'same as last Tuesday' resolved via history lookup. One record found for HOSP-009 on 2026-05-05 (shift-1234). All fields except shift_date inherited from that record. Shift_date set to 2026-05-15 ('this week Friday'). Inherited field confidence capped at 0.74."
}
```

**Routing:** PARSE_COMPLETE (parse_confidence 0.74 >= 0.70). Forwarded. The coordinator's review queue shows `implicit_reference_used = true` as a visual flag — the coordinator can verify the inherited fields are still appropriate.

---

### Example 4 — Multi-Shift Single Entry

**Input (ServiceNow record):**
```
hospital_id: "HOSP-031"
submitted_at: "2026-05-12T08:00:00Z"
submission_channel: "EMAIL"
raw_text: "We need ICU coverage Monday, Tuesday, and Wednesday next week, all 12-hour night shifts 7pm–7am, RN with ACLS and BLS please."
```

**Parser reasoning:**
Three distinct shift dates detected: Monday 2026-05-18, Tuesday 2026-05-19, Wednesday 2026-05-20. All share the same credential profile and duration.

`parse_status = SPLIT_REQUIRED`. Three shift records emitted with shared `multi_shift_parent_id = "sn-20260512-00501"`.

**Output: Three shift records emitted**

Record 1:
```json
{
  "shift_id": "shift-AAA...",
  "source_request_id": "sn-20260512-00501",
  "hospital_id": "HOSP-031",
  "shift_date": "2026-05-18",
  "shift_start_time": "19:00",
  "shift_duration_hours": 12.0,
  "required_credential_classes": ["RN", "ACLS", "BLS"],
  "specialty": "ICU",
  "shift_type": "NIGHT",
  "priority_flag": "STANDARD",
  "multi_shift_parent_id": "sn-20260512-00501",
  "multi_shift_index": 1,
  "parse_confidence": 0.97,
  "unresolved_fields": [],
  "parse_status": "SPLIT_REQUIRED",
  "reasoning_notes": "Multi-shift entry: 3 dates detected. Record 1 of 3."
}
```

Records 2 and 3 are identical except for `shift_date` (2026-05-19 and 2026-05-20) and `multi_shift_index` (2 and 3).

**Routing:** L1 escalation (SPLIT_CONFIRM type) sent to coordinator before any records proceed downstream. Coordinator confirms the split is correct (or corrects it). Once confirmed, all three records proceed independently through the Credential Validity Filter and Matching Agent pipeline. Note: independent matching means the agent may — and typically will — propose different nurses for each of the three shifts.

---

## 9. Non-Goals

The following are explicitly outside the scope of this agent. Any implementation attempting these in the Intake Parser is a scope violation.

| Non-Goal | Rationale |
|---|---|
| Matching nurses to shifts | The Intake Parser produces shift records. Nurse matching is the Matching Agent's role (D4b). The parser must not consult the nurse database. |
| Validating credential expiry dates | Credential validity checking is the Credential Validity Filter's role (deterministic code). The parser identifies which credential classes are required — not whether any specific nurse holds them. |
| Correcting hospital requests | If a hospital says "ICU RN" but their unit is actually a CVICU, the parser records what was stated. Correction is a coordinator and hospital-relationship concern. |
| Determining nurse availability | The parser has no access to nurse availability data. |
| Constructing hospital submission proposals | The parser outputs shift records, not proposals. Proposal formatting is the Submission Service's role. |
| Enforcing business rules on shift scheduling | The parser does not verify whether a shift date is a holiday, whether the hospital has an active contract, or whether the requested shift falls within coverage hours. |
| Learning from coordinator corrections | Feedback loop from coordinator overrides to parser improvement is a Phase 2 capability. The parser in Phase 0/1 uses a fixed taxonomy and prompt; prompt tuning is a periodic FDE maintenance task, not an in-process adaptation. |

---

## 10. Performance Requirements

| Requirement | Target | Measurement Method | Notes |
|---|---|---|---|
| Parse latency (p50) | <= 4 seconds from ServiceNow record receipt to shift record emitted (PARSE_COMPLETE) | Timestamp: `submitted_at` vs. `parsed_at`. Measured per record in system log. | LLM API call is the dominant latency component. Assumes LLM API p50 response < 3 seconds. |
| Parse latency (p95) | <= 10 seconds | Same as above, p95 computation over rolling 24-hour window. | Includes LLM retries on malformed response. |
| Parse latency (p99) | <= 20 seconds | Same as above. | Outliers due to LLM API degradation or complex multi-shift records. |
| Throughput | >= 100 records per minute at peak | Load test: submit 100 records simultaneously; measure time to last PARSE_COMPLETE or PARSE_PARTIAL emitted. | Required to handle MedFlex's projected load of 960+/day plus burst; at 100/minute capacity, the daily volume processes in under 10 minutes. |
| Parse accuracy — required fields | >= 90% of required fields resolved correctly (no escalation needed) on standard single-shift requests within the pilot cohort | Measure during Phase 0: coordinator override rate on parse results. Target: < 10% of records require coordinator parse correction. | [ASSUMED starting target — calibrate with Kim in Phase 0; override rate > 15% triggers prompt engineering review] |
| PARSE_COMPLETE rate | >= 85% of records in the pilot cohort achieve PARSE_COMPLETE (parse_confidence >= 0.70 on all required fields) | Count PARSE_COMPLETE / total records per day. | Architecture document Phase 0-to-Phase 1 criterion requires parse escalation rate < 15%, which corresponds to this target. |
| Idempotency | 100% of duplicate submissions return the existing parse result without LLM re-invocation | Test: submit the same request_id twice; verify no second LLM call and same shift_id returned. | Must be enforced before production. |

---

## 11. Assumptions Register

| ID | Assumption | Confidence | Design Dependency | What Breaks if Wrong | Validation Owner | Deadline |
|---|---|---|---|---|---|---|
| A1 | ServiceNow API supports programmatic read access with the field schema described in Section 3.1 | Medium | Parser cannot be built against live data without this schema | Parser must be redesigned around actual ServiceNow schema | Aaron (IT) | Week 1 |
| A2 | ServiceNow supports either webhook push or queue polling at 60-second intervals | Medium | Determines trigger mechanism | If neither is available, parser requires a different intake integration | Aaron (IT) | Week 1 |
| A3 | Hospital profile records are accessible via a GET API at the endpoint specified | Medium | Context-enriched parsing depends on this; parser degrades to context-free mode if unavailable | Credential synonym resolution and time zone inference may fail for some hospitals; higher escalation rate | Aaron (IT) | Week 1 |
| A4 | Request history for a hospital is queryable by hospital_id and date | Medium | Implicit reference resolution requires this | Implicit references always escalate; no automatic resolution | Aaron (IT) | Week 1 |
| A5 | parse_confidence_threshold of 0.70 is the correct starting value | Low | All routing decisions are based on this threshold | Too high: excessive escalations burden coordinators. Too low: low-quality parse records reach matching. | Kim (calibration) + Marcus (sign-off per ADR-01) | Phase 0, after 100 reviewed decisions |
| A6 | BLS is a universal default requirement for all shift types unless explicitly excluded by the hospital | Medium | Default credential completion logic | Nurse with BLS excluded when not needed (minor); nurse without BLS proposed for a shift where it is silently required (critical) | Linda (compliance) | Week 1 |
| A7 | PHONE_TRANSCRIBED records have a higher error rate than EMAIL or PORTAL, justifying the 0.08 flat confidence penalty | Medium | PHONE_TRANSCRIBED confidence adjustment | If transcription quality is actually equivalent to email, the penalty produces unnecessary escalations | Kim + coordinator team | Phase 0 calibration |
| A8 | ServiceNow records contain the hospital's time zone or it is derivable from the hospital profile | Medium | shift_start_time is in local hospital time; time zone is needed to compute priority_flag correctly | Incorrect URGENT/STANDARD classification for hospitals not in UTC | Aaron (IT) | Week 1 |
| A9 | Implicit references in hospital requests ("same as last Tuesday") are always referencing the most recent prior record for that hospital, not records from any other hospital | High | Implicit reference lookup scope | Low risk — explicit text "same as last Tuesday" strongly implies this hospital's own prior record | — | Not blocking |
| A10 | shift_duration_hours is constrained to the set {4.0, 6.0, 8.0, 10.0, 12.0, 16.0} — no other durations are used by MedFlex hospitals | Medium | Enum constraint on shift_duration_hours field | Unusual durations (e.g., 10.5 hours) would be rounded or escalated incorrectly | Kim + coordinator team | Week 1 |
