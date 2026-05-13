# Glossary — MedFlex Agentic System
# Shared Reference for D4a (Intake Parser) and D4b (Matching Agent)

> Status: Gate 3 submission — 2026-05-13
> Author: Denis Yakovlev
> Scope: All domain terms used in 04a-capability-spec-intake-parser.md and 04b-capability-spec-matching-agent.md. Terms are listed alphabetically within each category. Where a term belongs to both specs, both are noted.

---

## 1. Shift Types

| Term | Definition | Example | Used In |
|---|---|---|---|
| Day shift | A shift starting between 06:00 and 12:59 local hospital time. Typical duration: 8 or 12 hours. | "Day shift ICU RN, 7am–7pm" | D4a, D4b |
| Evening shift | A shift starting between 13:00 and 20:59 local hospital time. Typical duration: 8 hours. | "Evening med-surg, 3pm–11pm" | D4a, D4b |
| Night shift | A shift starting between 21:00 and 05:59 local hospital time. Typical duration: 8 or 12 hours. | "Night float ED, 11pm–7am" | D4a, D4b |
| 8-hour shift | Standard shift of exactly 8.0 hours. | "ICU RN, 8 hr day" | D4a, D4b |
| 12-hour shift | Extended shift of exactly 12.0 hours. Common in ICU, ED, and OR settings. | "12-hr night, med-surg" | D4a, D4b |
| Double shift | Two consecutive 8-hour shifts (= 16 hours). Rare. Requires explicit hospital confirmation in the request text. | "Need double coverage, 7am–11pm" | D4a |
| PRN shift | Per diem / as-needed shift. No guaranteed hours; hospital calls when needed. Treated as a single shift record for matching purposes. | "PRN float pool, any unit" | D4a, D4b |
| Urgent shift | A shift requested with a start time within 12 hours of the ServiceNow submission timestamp. Triggers `priority_flag = URGENT` in the shift record. | Request received at 14:00 for a 22:00 shift same day. | D4a, D4b |
| Standard shift | Any shift not classified as Urgent; start time >= 12 hours from ServiceNow submission timestamp. | Request on Monday for a Wednesday shift. | D4a, D4b |

---

## 2. Credential Categories

### 2.1 Licensure (Required for Legal Scope of Practice)

| Term | Definition | Example in Request Text | Used In |
|---|---|---|---|
| RN | Registered Nurse. State-issued license. Required for all nurse staffing assignments unless position explicitly authorizes LPN or CNA. The most common credential in MedFlex requests. | "Need RN for ICU", "registered nurse, night shift" | D4a, D4b |
| LPN | Licensed Practical Nurse (also Licensed Vocational Nurse / LVN in some states). Lower scope of practice than RN. Hospitals explicitly requesting LPN accept a reduced scope; hospitals requesting RN do not accept LPN substitution. | "LPN for long-term care wing", "LVN, evenings" | D4a, D4b |
| CNA | Certified Nursing Assistant. No prescriptive authority; assists with activities of daily living. Only valid substitution if hospital request explicitly names CNA. | "CNA needed for ortho unit" | D4a, D4b |
| NP | Nurse Practitioner. Advanced Practice Registered Nurse (APRN) with prescriptive authority. Distinct from RN — an NP request cannot be filled by an RN. | "NP for urgent care coverage" | D4a, D4b |
| CRNA | Certified Registered Nurse Anesthetist. High-specialization credential; used in surgical and anesthesia settings. Rare in MedFlex volume but high-value placement. | "CRNA for OR block, 8am" | D4a, D4b |

### 2.2 Specialty Certifications (Secondary — Narrow the Eligible Pool)

| Term | Definition | Example in Request Text | Used In |
|---|---|---|---|
| ACLS | Advanced Cardiac Life Support. Required for ICU, CCU, ED, and most cardiac units. BLS is a prerequisite. Ambiguity note: "ACLS" and "advanced cardiac cert" are synonymous; "cardiac certified" may mean ACLS or CCRN — parser must flag. | "ICU RN with ACLS", "advanced cardiac life support cert" | D4a, D4b |
| BLS | Basic Life Support (CPR). Near-universal requirement; almost all hospital requests include it implicitly. If not mentioned, treat as required by default. [ASSUMED — confirm with Linda, Week 1] | "RN, BLS required", or absent (assumed required) | D4a, D4b |
| PALS | Pediatric Advanced Life Support. Required for pediatric units, PICU, and NICU. Distinct from ACLS; a nurse may hold both. Ambiguity note: "PALS" and "pediatric cardiac cert" should map to the same credential class. | "PICU RN with PALS", "pediatric-certified nurse" | D4a, D4b |
| TNCC | Trauma Nursing Core Course. Required for Level I and Level II trauma centers. | "ED nurse, TNCC preferred" | D4a, D4b |
| CCRN | Critical Care Registered Nurse certification (AACN). Common in ICU requests from larger hospital systems; signals a higher-acuity care standard. | "CCRN for CVICU" | D4a, D4b |
| CNOR | Certified Nurse Operating Room. Required for scrub and circulating roles in surgical settings. | "OR circulator, CNOR required" | D4a, D4b |
| OCN | Oncology Certified Nurse. Required for oncology units at specialized hospitals. | "Oncology RN, OCN preferred" | D4a, D4b |
| NRP | Neonatal Resuscitation Program certification. Required for NICU and Labor & Delivery at hospitals with Level II+ NICU. | "L&D RN with NRP" | D4a, D4b |

### 2.3 Credential Status Flags

| Term | Definition | Used In |
|---|---|---|
| Valid credential | A credential whose expiry date on the nurse profile card is strictly greater than the shift date (`credential_expiry_date > shift_date`). Required to pass the Credential Validity Filter. | D4b |
| Expiring credential | A credential whose expiry date is within 14 days of the shift date. Valid for the shift but triggers a Yellow-class escalation flag for coordinator awareness. Threshold: `0 < (credential_expiry_date - shift_date) <= 14 days`. [ASSUMED — calibrate with Linda, Week 1] | D4b |
| Expired credential | A credential whose expiry date is on or before the shift date (`credential_expiry_date <= shift_date`). Hard disqualifier; Credential Validity Filter removes nurse from candidate pool. No agent override. | D4b |

---

## 3. Nurse Classification Tiers

MedFlex uses three internal nurse quality tiers based on placement history and quality scores. Tier definitions are used by the Matching Agent's quality scoring dimension.

| Tier | Definition | Quality Score Range | Used In |
|---|---|---|---|
| Tier 1 — Preferred | Nurse has 10+ prior placements at MedFlex hospitals; average quality score >= 4.2 / 5.0; no no-show incidents in the last 24 months. | 4.2–5.0 | D4b |
| Tier 2 — Standard | Nurse has 2–9 prior placements; average quality score 3.0–4.1; zero or one no-show incident in the last 24 months. | 3.0–4.1 | D4b |
| Tier 3 — Probationary | Nurse has fewer than 2 prior placements (new to MedFlex) OR quality score < 3.0 OR two or more no-show incidents in the last 24 months. Matches are valid but matched last unless no Tier 1/2 candidates are available. | 0.0–2.9 (or new) | D4b |

Note: Tier is a derived classification for matching purposes. It is not stored as a field on the nurse profile — it is computed by the Matching Agent from quality_score and no_show_history at match time. [ASSUMED — confirm tier thresholds with Kim, Week 1]

---

## 4. Hospital Request Formats

| Term | Definition | Example | Used In |
|---|---|---|---|
| Direct text entry | Hospital coordinator types the shift request directly into ServiceNow or emails it; the text is unstructured natural language. Most common format. | "Hi, we need an ICU RN with ACLS for Friday night, 7pm–7am, Unit 4B." | D4a |
| Abbreviation-dense format | Request uses clinical shorthand without expansion. Common in high-volume hospitals with experienced procurement staff. | "ICU RN ACLS/BLS 7p-7a Fri Unit 4B prn" | D4a |
| Implicit reference | Request references a prior shift or assignment without explicit details. Requires context retrieval from request history. | "Same as last Tuesday", "repeat of the OR shift from Nov 12" | D4a |
| Multi-shift single entry | A single ServiceNow record specifies two or more shifts (different dates or units). Must be split into separate shift records by the Intake Parser. | "Need coverage Monday through Wednesday, same ICU unit, 7am–7pm each day" | D4a |
| Phone-transcribed entry | A phone call intake that a MedFlex coordinator has typed into ServiceNow. May include paraphrasing, incomplete information, or transcription errors. Likely to have lower parse confidence. | "Called in — wants RN for their CVICU Friday, didn't specify time, said 'usual hours'" | D4a |

---

## 5. Status Codes

### 5.1 Parse Status (Intake Parser output)

| Code | Meaning | Used In |
|---|---|---|
| PARSE_COMPLETE | All required fields resolved with parse_confidence >= 0.7. Shift record is forwarded to Credential Validity Filter. | D4a |
| PARSE_PARTIAL | One or more required fields have parse_confidence < 0.7. Shift record is held; escalated to coordinator with unresolved_fields populated. | D4a |
| PARSE_FAILED | Intake Parser cannot extract a minimum viable shift record (at least hospital_id and shift_date cannot be resolved). Shift record is not created; the raw ServiceNow entry is escalated as CANNOT_PARSE. | D4a |
| SPLIT_REQUIRED | Intake Parser has detected a multi-shift entry. Multiple shift records will be emitted from this single ServiceNow record. Each sub-record is assigned a parent_request_id. | D4a |

### 5.2 Match Status (Matching Agent output)

| Code | Meaning | Used In |
|---|---|---|
| MATCH_PROPOSED | Matching Agent has produced a ranked candidate list; confidence >= match_confidence_threshold. Forwarded to coordinator queue (Phase 0) or Submission Service (Phase 1). | D4b |
| MATCH_LOW_CONFIDENCE | Matching Agent has produced a ranked candidate list but overall_match_confidence < match_confidence_threshold. Escalated to coordinator for review and approval before any submission. | D4b |
| MATCH_NO_CANDIDATES | Credential Validity Filter or the Matching Agent has found zero qualifying candidates. Shift is escalated immediately to coordinator. | D4b |
| MATCH_CONCURRENT_CONFLICT | The top-ranked nurse is already CONFIRMED or WITHDRAWN for another shift. Match record is regenerated without that nurse. | D4b |
| MATCH_OVERRIDE | A coordinator has manually selected a nurse not in the top-1 position, or has selected a nurse the agent excluded. Override is logged with coordinator_id and override_reason. | D4b |

### 5.3 Nurse Reservation State (Concurrency State Machine)

| Code | Meaning | Used In |
|---|---|---|
| IN_FLIGHT | Nurse has been included in a submitted proposal to a hospital; confirmation not yet received. | D4b |
| CONFIRMED | Hospital has confirmed the nurse for this specific shift. All other IN_FLIGHT states for this nurse are transitioned to WITHDRAWN. | D4b |
| WITHDRAWN | Nurse was IN_FLIGHT for this hospital but was withdrawn because she was CONFIRMED elsewhere or the hospital rejected her. | D4b |
| AVAILABLE | Nurse has no open IN_FLIGHT reservations for the relevant shift window. Default state between placements. | D4b |

---

## 6. Escalation Levels

| Level | Trigger Condition | Required Action | SLA | Used In |
|---|---|---|---|---|
| L1 — Parse Escalation | `parse_confidence < 0.7` on any required field | Coordinator receives parse result with unresolved_fields annotated; must clarify with hospital and re-submit corrected text to parser | 30 minutes before match pipeline can proceed | D4a |
| L2 — Match Escalation | `overall_match_confidence < match_confidence_threshold` OR no-show risk flag active on top candidate | Coordinator reviews full ranked list and reasoning traces; may confirm, reorder, or manually select | 15 minutes for Urgent shifts; 60 minutes for Standard shifts | D4b |
| L3 — No Candidates Escalation | Zero qualifying candidates after Credential Validity Filter | Coordinator handles manually; may expand search criteria, contact nurse directly, or escalate to Marcus | 10 minutes for Urgent shifts; 30 minutes for Standard shifts | D4b |
| L4 — Submission Failure | Submission Service retries exhausted (3 attempts) | Coordinator re-submits manually via alternate channel | 15 minutes | D4a, D4b |
| L5 — System Error | Intake Parser throws unhandled exception; Matching Agent returns null or malformed output | IT (Aaron) notified; shift is queued for manual processing; coordinator receives alert | 5 minutes notification; manual processing within 30 minutes | D4a, D4b |

---

## 7. Confidence Levels

### 7.1 Parse Confidence (D4a)

| Level | Score Range | Meaning | Routing |
|---|---|---|---|
| High | 0.85–1.0 | Field resolved unambiguously from explicit text; no synonyms in conflict; no implicit references used | Field included in PARSE_COMPLETE record; no escalation for this field |
| Medium | 0.70–0.84 | Field resolved from context inference, synonym mapping, or pattern matching; no alternative interpretations with equal probability | Field included in PARSE_COMPLETE record; unresolved_fields does not list this field, but reasoning_notes logs the inference |
| Low | 0.50–0.69 | Field resolved with ambiguity; at least one alternative interpretation has probability > 0.3 | Field listed in unresolved_fields; triggers L1 Parse Escalation |
| Cannot Resolve | 0.00–0.49 | No credible interpretation exists; field value cannot be determined from the text | Field listed in unresolved_fields with value `null`; triggers L1 Parse Escalation |

Note: parse_confidence in the shift record is the minimum confidence across all required fields. If one required field scores 0.55 and all others score 0.95, `parse_confidence = 0.55`.

### 7.2 Match Confidence (D4b)

| Level | Score Range | Meaning | Routing |
|---|---|---|---|
| High | 0.85–1.0 | All ranking dimensions scored; no conflicting signals; top candidate clearly differentiated from second | MATCH_PROPOSED; eligible for Phase 1 auto-submission on pilot slice |
| Medium | match_confidence_threshold–0.84 | Top candidate identified but one ranking dimension is uncertain (e.g., hospital preference signal sparse, proximity borderline) | MATCH_PROPOSED; Phase 0 coordinator review required |
| Low | 0.00–(match_confidence_threshold - 0.01) | Significant uncertainty in one or more ranking dimensions; multiple candidates within 0.1 of each other | MATCH_LOW_CONFIDENCE; mandatory coordinator review |

Note: `match_confidence_threshold` is not set in this document. It must be calibrated in Phase 0 from real coordinator-reviewed decisions (minimum 100 decisions). A starting value of 0.70 is used in code as a placeholder. [ASSUMED — calibrate with Kim and present to Marcus for sign-off per ADR-01]

---

## 8. Hospital and Specialty Unit Terminology

| Term | Definition | Used In |
|---|---|---|
| ICU | Intensive Care Unit. General critical care. Often used interchangeably with CCU in smaller hospitals. Requires ACLS at minimum. Ambiguity: "ICU" and "intensive care" map to the same unit type. | D4a, D4b |
| ICCU | Intermediate Critical Care Unit (also: Step-Down Unit, PCU, Telemetry). Less acute than ICU; typically requires ACLS or telemetry certification. "ICCU" and "ICU" must NOT be treated as equivalent by the parser — they are distinct unit types. | D4a |
| CVICU | Cardiovascular ICU. Subspecialty ICU for cardiac surgery patients. Requires ACLS; CCRN preferred. | D4a, D4b |
| PICU | Pediatric ICU. Requires PALS. Distinct from adult ICU. | D4a, D4b |
| NICU | Neonatal ICU. Requires NRP; often PALS. Distinct from PICU. | D4a, D4b |
| ED / ER | Emergency Department. Requires ACLS, BLS; TNCC preferred at trauma centers. "ED" and "ER" are synonymous. | D4a, D4b |
| Med-Surg | Medical-Surgical unit. General acute care; most common request type. BLS required; ACLS not always required. | D4a, D4b |
| OR | Operating Room. Requires CNOR for scrub/circulating role; CRNA for anesthesia. | D4a, D4b |
| L&D | Labor and Delivery. Requires NRP; sometimes ACLS. | D4a, D4b |
| Tele / Telemetry | Telemetry unit. Cardiac monitoring required; typically ACLS. Sometimes equivalent to ICCU in smaller hospitals. | D4a, D4b |
| Oncology | Cancer care unit. OCN preferred or required. May overlap with med-surg at smaller hospitals. | D4a, D4b |
| Float pool | Nurse assigned to fill gaps across multiple units within a hospital. Typically requires a broader credential set (at minimum ACLS + BLS). Hospital specifies float pool vs. unit-specific; parser must capture this. | D4a, D4b |

---

## 9. System-Specific Terms

| Term | Definition | Used In |
|---|---|---|
| ServiceNow record | A single entry in MedFlex's ServiceNow queue, corresponding to one inbound shift request. Contains: request_id, hospital_id, submitted_at, raw_text (the free-text body), and submission_channel. ServiceNow is the canonical source-of-record for all inbound requests. | D4a |
| Shift record | The structured output of the Intake Parser (D4a), serving as the input to the Matching Agent (D4b). Defined fully in D4a Section 4 (Output Contract). The shift record is the shared contract between D4a and D4b. | D4a, D4b |
| Nurse profile | The structured database record for each nurse, containing: nurse_id, credential classes and expiry dates, availability calendar, proximity data, hospital preferences, nurse preferences, quality_score per hospital, no_show_history, and free-text coordinator notes. | D4b |
| Candidate pool | The set of nurses who pass the Credential Validity Filter for a given shift record. This is the input to the Matching Agent, not the full nurse database. | D4b |
| Pre-filtered candidate | A nurse in the candidate pool: has passed credential validity check (all required credentials valid on shift date), is marked available on shift date in the nurse profile, and is within the hospital's maximum travel distance. | D4b |
| Quality score | A numeric score (0.0–5.0, two decimal places) representing a nurse's historical performance at a specific hospital, computed from past placement outcomes. The quality score is per nurse-hospital pair, not global. A nurse may have a 4.8 at Hospital A and a 2.1 at Hospital B. [ASSUMED reliable — validate with Kim, Week 1] | D4b |
| No-show history | A structured field on the nurse profile containing: total placements, no-show count, late arrival count (> 30 minutes), and no-show incidents with timestamps and hospital IDs. | D4b |
| Coordinator note | A free-text annotation written by a MedFlex coordinator on a nurse profile or shift record. Contains tacit preference information (e.g., "Hospital B doesn't like her pace", "call this nurse before submitting — she's picky about units"). Parsed by the Matching Agent for preference signals. | D4b |
| Reservation state | The current status of a nurse-submission relationship tracked by the Concurrency State Machine: AVAILABLE, IN_FLIGHT, CONFIRMED, or WITHDRAWN. | D4b |
| Pilot slice | The defined subset of shift requests routed through the agent pipeline during Phase 0 and early Phase 1 (50–100 requests/day; routine med-surg or standard ICU; hospitals with rich preference history). | D4a, D4b |
| Phase 0 | Coordinator review mode. Every agent proposal requires coordinator confirmation before submission. Active until Phase 0-to-Phase 1 transition criteria are met and Marcus signs off. | D4a, D4b |
| Phase 1 | Confidence-routed autonomy. Proposals above match_confidence_threshold on the pilot slice are auto-submitted. Below-threshold cases escalate. Phase 1 is pilot-bounded — it does not extend to full network within the 8-week engagement. | D4b |
| match_confidence_threshold | The numeric threshold above which a Matching Agent proposal is eligible for auto-submission in Phase 1. Placeholder value: 0.70. Must be calibrated in Phase 0 and approved by Marcus. | D4b |
| parse_confidence_threshold | The numeric threshold below which a parse result triggers L1 Parse Escalation. Fixed value: 0.70. Calibration may adjust this in Phase 0. | D4a |
| reasoning_trace | A natural-language explanation produced by the Matching Agent for each candidate ranking decision. Must be concise (max 200 characters per candidate), human-readable, and specifically cite the factors that drove the ranking. Used by coordinators in the review queue. | D4b |
