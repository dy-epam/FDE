# Gate 2 — Scenario Input (Consolidated)

> Source: Gate2-Participant-Pack.md + Gate2-Artefacts/
> Compiled: 2026-05-06
> Usage: Pass as SCENARIO_TEXT to spec synthesis loop (Mode A — inline text)
> scenario_id: G2
> scenario_name: Apex Distribution — Customer Operations Agentic Transformation

---

## Scenario brief

**Apex Distribution Ltd** — Birmingham, UK. Regional carrier serving the Midlands, South, and East England. 800 employees, 180 vehicles, ~3,500 deliveries/day across B2B and DTC parcels.

Within the company, a **35-person "Customer Operations" function** handles four work streams that interlock and frequently cross-refer:

- **Delivery exceptions** (~180/day): driver issues, refused deliveries, damages, missed delivery windows. Avg handling time 12 min/case. Dispatcher discretion drives most decisions.
- **ETA inquiries** (~400/day): "where is my delivery?" Avg handling time 4 min/case. Mostly lookup-and-respond, with edge cases requiring driver call.
- **Dispatch adjustments** (~90/day): mid-route changes — additional pickups, diversions, driver swaps. Avg handling time 18 min/case. Tight time pressure.
- **Billing disputes** (~60/day): customer disputes a charge — fuel surcharge, redelivery fee, dimensional weight calculation. Avg handling time 28 min/case. Often crosses into the legacy billing system.

**Tooling landscape:**

- **Modern CRM** (Salesforce-based) — customer records, case history, communications. REST APIs available.
- **Driver app** (in-house iOS/Android) — GPS, route, scan-on-delivery, driver-to-dispatch messaging.
- **Dispatch console** (Java desktop, deployed via Citrix) — route planning, driver assignment, exception triage. Limited API surface.
- **Legacy billing system ("Aurum Billing", on-prem Oracle, since 2008)** — invoicing, fuel surcharge calculation, customer credit handling. **Batch-file exports only**: daily 02:00–04:00 GMT to CSV; no real-time API; reconciliation file lags 24 hours behind invoice generation. Modifications to invoices require a manual ticket to the Aurum support team (typical turnaround 48 hours). Aurum schema changes happen ~quarterly without prior notice.

**The COO, Sarah Whitmore**, was promoted internally 18 months ago after 5 years running the dispatch team. She wants to "put AI on this." She has watched two prior automation initiatives fail (a 2024 customer chatbot that customers hated; an RPA project for billing reconciliation that broke whenever Aurum's schema changed). Her CEO recently heard about a competitor saving £1.2M annualised on customer service using AI; he asked her to "look into it." She is sceptical of chatbots and sceptical of consultants, but open to something that actually works.

---

## Artefact 1 — Driver voicemail to dispatch desk

*Wednesday, 14:37. Inbound to Birmingham dispatch line. Caller: Mark Petrov, route 042 (south-east cluster).*

> "Yeah, hi, it's Mark — Mark Petrov, route 042. Listen, I'm at the Cobham drop, the big one, the Stein-Allen account? They're saying they won't take it because the pallet's leaning, looks damaged on one corner, but to me it looks fine, it's just been on the lorry. The site manager isn't here, it's just the warehouse guy and he's new I think, he doesn't want to sign for it. I've got six more drops on this route. Do I — do I bring it back, do I leave it, what do you want me to do? I tried Sandra but her line was busy. Call me back, I'm parked up till you tell me. Cheers."

---

## Artefact 2 — Email thread, billing dispute

*Subject: RE: RE: RE: Disputed invoice INV-2026-04318. From customer (Hayes & Sons Ltd) to Apex billing@; 4 messages over 9 days.*

**Message 1 (customer → billing@, day 1, 09:14):**
> "Invoice INV-2026-04318 dated 14th. £340 fuel surcharge on a delivery that arrived damaged — pallet was unusable, we had to dispose of half the consignment. Please remove the surcharge and confirm credit. Thanks, Pete H."

**Message 2 (billing → customer, day 1, 16:48):**
> "Hi Pete, fuel surcharges are calculated automatically by route distance and aren't tied to delivery condition. For damage claims please contact Customer Operations on the number below, they handle goodwill credits. Regards, Aurum Billing Team."

**Message 3 (customer → billing@, day 4, 11:02):**
> "I called Customer Ops, was on hold for 22 minutes, got cut off. This is the second time you've billed full surcharge on a damaged consignment from us this quarter. Escalating — who is your manager?"

**Message 4 (Customer Ops agent → customer, day 6, 15:30):**
> "Hi Pete, sorry for the run-around. I've applied a £170 goodwill credit, you'll see it on your next statement. We're aware fuel surcharge can't be adjusted on individual invoices because of how Aurum works, so this is the best I can do. Sandra"

*Day 9: customer reply not yet shown in thread. Internal note (not visible to customer): no entry in the credits audit log for this £170; Sandra applied it via a manual override.*

**Key pattern:** Billing system (Aurum) cannot adjust a fuel surcharge line item directly. Agent workaround: apply goodwill credit for equivalent amount. Credit is unaudited — the APEX_CREDITS CSV shows AUDIT_REF field but the Artefact 2 credit was never entered. This is the "Vanishing dispatcher" / shadow-accounting pattern.

---

## Artefact 3 — Customer ETA inquiry, SMS exchange

*Tuesday, 11:14. SMS thread between customer M.K. and Apex ETA inquiry line.*

> [11:14] **Customer:** Where is order #AX-771-3344?
> [11:16] **Apex agent:** Hi, let me check. Looks like it's out for delivery on route 028. ETA window is 13:00–17:00.
> [11:17] **Customer:** That's a 4 hour window, can you tell me anything more specific?
> [11:19] **Apex agent:** One moment, checking with dispatch.
> [11:24] **Apex agent:** Driver's last GPS ping was 10:48 in Watford. Best guess is your drop will be early afternoon, around 14:00–15:00. We don't have a tighter ETA than that — sorry.
> [11:25] **Customer:** OK, thanks.

**Key pattern:** Agent had to manually call dispatch for a tighter ETA because the system only shows a 4-hour window. GPS data exists (driver app) but is not surfaced to CRM. 5-minute response gap is due to phone call to dispatch desk.

---

## Artefact 4 — SOP fragment

*"Apex Customer Operations — Exception Handling SOP v2.3" (last revised October 2023). Excerpt from Section 4.*

> **4.2 Refused deliveries**
>
> When a recipient refuses a delivery, the driver should:
> 1. Note the reason for refusal on the **DispatchHub** tablet.
> 2. Confirm with **DispatchHub** whether to return-to-depot, hold, or re-attempt.
> 3. If the consignment is high-value (>£500), escalate to the Duty Manager via the dispatch console.
>
> **4.3 Damaged consignments**
>
> *[Section incomplete — "TBD pending review of insurance protocol" — no further content.]*
>
> **4.4 Unattended addresses**
>
> *[See Section 7.]*

*Coach footnote: DispatchHub was retired in October 2024 and replaced with the current Driver App. The SOP has not been updated since.*

**Key pattern (critical):** The SOP references a decommissioned system. Real process runs via Driver App. No SOP exists for damaged consignments (§4.3 TBD). Lived work vs documented work mismatch is severe — the SOP is ~18 months out of date and silent on one of the most common exception types.

---

## Artefact 5 — Aurum Billing batch export catalogue + sample data

### Export catalogue

Daily exports from Aurum Billing to `/exports/aurum/` between 02:00–04:00 GMT:

| File | Cadence | Description |
|---|---|---|
| `APEX_BILL_DAILY_YYYYMMDD.csv` | T-1 daily | Invoice header data |
| `APEX_FUEL_SURCH_YYYYMMDD.csv` | T-1 daily | Fuel surcharge line items linked via INVOICE_NO |
| `APEX_CREDITS_YYYYMMDD.csv` | T-1 daily | Manual credits with APPROVER_ID and AUDIT_REF |
| `APEX_RECON_YYYYMMDD.csv` | T-2 daily (24h lag) | Reconciliation against received payments |
| `APEX_DISPUTES_OPEN_YYYYMMDD.csv` | T-1 daily | Open dispute snapshot (point-in-time, not transactional) |
| `APEX_AGED_RECEIVABLES_YYYYMMDD.csv` | Weekly (Friday) | Customer ageing buckets |
| `APEX_CUSTOMER_MASTER_YYYYMMDD.csv` | Monthly (1st) | Customer reference data |

No real-time API. No webhook. Invoice modifications require manual ticket to Aurum support (48h turnaround). Schema changes ~quarterly without notice.

### APEX_BILL_DAILY — schema + sample

```
INVOICE_NO,CUSTOMER_ID,CUSTOMER_NAME,INVOICE_DT,AMT_NET,AMT_FUEL_SURCH,AMT_VAT,AMT_GROSS,ROUTE_CODE,DEPOT
INV-2026-04316,C-08841,Travis & Mason Ltd,2026-04-14,1240.00,124.50,272.90,1637.40,R-014,BHM
INV-2026-04318,C-04451,Hayes & Sons Ltd,2026-04-14,2840.00,340.00,636.00,3816.00,R-008,BHM
INV-2026-04320,C-04451,Hayes & Sons Ltd,2026-04-14,1100.00,132.00,246.40,1478.40,R-008,BHM
INV-2026-04321,C-07334,Severn Wholesale,2026-04-14,1620.00,145.80,353.16,2118.96,R-031,BHM
```

Note: Hayes & Sons (C-04451) has two invoices on the same day, same route R-008. Same customer with active dispute (Artefact 2).

### APEX_FUEL_SURCH — schema + sample

```
INVOICE_NO,ROUTE_CODE,FUEL_RATE_TIER,BASE_NET,FUEL_PCT,FUEL_AMT,CALC_TIMESTAMP,CALC_USER
INV-2026-04318,R-008,T3,2840.00,11.97,340.00,2026-04-14T02:14:38Z,SYS_BATCH
INV-2026-04319,R-008,T3,410.00,9.37,38.40,2026-04-14T02:14:38Z,SYS_BATCH
INV-2026-04322,R-014,T2,2208.00,8.15,180.00,2026-04-14T02:14:43Z,SYS_BATCH
```

Note: CALC_USER=SYS_BATCH — fuel surcharge is auto-calculated at batch time, not by a human. Route R-008 uses Tier T3 (highest surcharge band at 11.97%). Percentage varies by invoice within the same tier (9.37%–12.00%) — tier rules are not a single flat rate. No delivery-condition field in this export; fuel surcharge cannot be adjusted post-generation except via Aurum support ticket.

### APEX_CREDITS — schema + sample

```
CREDIT_ID,INVOICE_NO,CUSTOMER_ID,CREDIT_AMT,REASON_CODE,APPROVER_ID,AUDIT_REF,APPLIED_DT
CR-2026-00813,INV-2026-04211,C-09120,45.00,FUEL_RECALC,U-0042,AUD-2026-00211,2026-04-13
CR-2026-00814,INV-2026-04243,C-04451,88.00,GOODWILL,U-0089,AUD-2026-00212,2026-04-13
CR-2026-00816,INV-2026-04305,C-08213,140.00,GOODWILL,U-0089,AUD-2026-00214,2026-04-14
```

Note: APPROVER_ID=U-0089 appears on both GOODWILL credits (this is Sandra). AUDIT_REF present here — but the £170 credit from Artefact 2 (Sandra's manual override) is NOT in this file. Credits require an AUDIT_REF for the system record, but Sandra bypassed this. This is the governance gap in lived work.

### APEX_RECON — schema + sample (T-2 lag)

```
RECON_ID,INVOICE_NO,EXPECTED_AMT,RECEIVED_AMT,VAR,AGEING_DAYS,FLAG
REC-2026-08842,INV-2026-04201,1340.00,1252.00,-88.00,12,DISPUTE_OPEN
REC-2026-08843,INV-2026-04298,612.00,0.00,-612.00,3,AWAITING
REC-2026-08844,INV-2026-04102,3120.00,2995.50,-124.50,30,DISPUTE_OPEN
REC-2026-08845,INV-2026-04243,1840.00,1752.00,-88.00,9,RESOLVED_CR_APPLIED
```

Note: RECON is T-2 (24h lag beyond the already T-1 invoices). DISPUTE_OPEN flags identify under-payments. RESOLVED_CR_APPLIED shows the credit-resolution cycle. An agent trying to answer "is this invoice paid?" cannot use this file for anything newer than 48h.

### APEX_DISPUTES_OPEN — schema + sample

```
DISPUTE_ID,INVOICE_NO,CUSTOMER_ID,OPEN_DT,DISPUTE_TYPE,ASSIGNED_TO,STATUS,LAST_UPDT
D-2026-00342,INV-2026-04318,C-04451,2026-04-15,FUEL_SURCH_DAMAGE,340.00,Sandra W.,PENDING_CLAIM,2026-04-15
D-2026-00339,INV-2026-04201,C-08213,2026-04-12,DIM_WEIGHT,88.00,Tom J.,AWAITING_CUST,2026-04-13
D-2026-00337,INV-2026-04185,C-04451,2026-03-28,REDELIVERY_FEE,60.00,Sandra W.,AWAITING_CUST,2026-04-08
D-2026-00318,INV-2026-04055,C-04451,2026-02-28,FUEL_SURCH_DAMAGE,212.00,Sandra W.,PENDING_CLAIM,2026-03-12
```

Note: C-04451 (Hayes & Sons) has 3 open disputes — 2x FUEL_SURCH_DAMAGE and 1x REDELIVERY_FEE. All assigned to Sandra. The FUEL_SURCH_DAMAGE type appears repeatedly for the same customer, confirming this is a recurring pattern, not a one-off. No DISPUTE_AMT field — linking back to APEX_BILL_DAILY required to get the dispute value (cross-file join required).

### APEX_AGED_RECEIVABLES — schema + sample

```
CUSTOMER_ID,CUSTOMER_NAME,AGE_0_30,AGE_31_60,AGE_61_90,AGE_OVER_90,TOTAL_OPEN
C-04451,Hayes & Sons Ltd,8420.00,1640.00,212.00,0.00,10272.00
C-09120,Northstar Foods,4200.00,124.50,0.00,0.00,4324.50
C-08841,Travis & Mason Ltd,5240.00,0.00,42.50,0.00,5282.50
```

Note: C-04451 has £1,640 in 31–60 day bucket and £212 in 61–90 — consistent with the dispute history (open disputes since Feb/Mar). Weekly cadence means this could be up to 7 days stale.

### APEX_CUSTOMER_MASTER — schema + sample

```
CUSTOMER_ID,CUSTOMER_NAME,ACCT_OPEN_DT,CONTRACT_TYPE,RATE_CARD,CR_LIMIT,ACCT_MGR,STATUS
C-04451,Hayes & Sons Ltd,2019-08-12,B2B_STANDARD,RC-2024A,25000.00,U-0089,ACTIVE
C-07334,Severn Wholesale,2017-02-14,B2B_VOLUME,RC-2023,60000.00,U-0089,ACTIVE
C-09120,Northstar Foods,2020-06-15,B2B_VOLUME,RC-2024B,35000.00,U-0042,ACTIVE
```

Note: U-0089 (Sandra) is ACCT_MGR for both Hayes & Sons and Severn Wholesale — the same agent handling their billing disputes. This creates a conflict-of-interest risk when Sandra applies goodwill credits on accounts she manages. Monthly cadence = could be 35 days stale.

---

## Key analytical observations for synthesis

### Lived work vs documented work: major gaps

1. **SOP references decommissioned DispatchHub (retired Oct 2024)** — real process runs via Driver App; SOP has not been updated. §4.3 Damaged consignments is literally blank ("TBD"). Entire damaged-goods workflow is undocumented and improvised.
2. **Billing credits bypass audit trail** — Sandra applied a £170 goodwill credit (Artefact 2) with no AUDIT_REF in APEX_CREDITS. The credits file has an AUDIT_REF field but it is apparently not enforced.
3. **Fuel surcharge adjustment is structurally impossible in Aurum** — agents know this and use goodwill credits as a workaround. This is not documented anywhere but is confirmed by Artefact 2 ("We're aware fuel surcharge can't be adjusted on individual invoices because of how Aurum works").
4. **ETA inquiry requires phone call to dispatch** — GPS data exists in the driver app but is not piped to CRM. An agent manually bridges the systems.
5. **Disputes are person-assigned in Aurum (not role-assigned)** — Sandra W. holds multiple open dispute threads across different dispute types. No visibility into workload distribution.

### Critical system constraints

- **Aurum is read-only from an agent perspective** — no API, no webhook, batch export only. Any agent action that needs to modify billing data must go via a manual ticket (48h turnaround) or via the Aurum support team. This is NOT a solvable integration problem in short-term build.
- **Reconciliation lag is cumulative** — T-1 invoices + T-2 recon = up to 48h before payment status is known.
- **Dispatch console has limited API surface** — Java desktop via Citrix is essentially non-programmable without screen-scraping or a vendor-supplied API that is not confirmed to exist.
- **Driver app is in-house iOS/Android** — presumably has an internal API but this is not confirmed.

### Four work streams — volume/time summary

| Stream | Volume/day | Avg time | Annual hrs | Notes |
|---|---|---|---|---|
| ETA inquiries | ~400 | 4 min | ~4,267 hrs | Highest volume; mostly mechanical but has edge cases |
| Delivery exceptions | ~180 | 12 min | ~7,200 hrs | High judgment; dispatcher discretion; Aurum touches only on damage+billing |
| Dispatch adjustments | ~90 | 18 min | ~5,400 hrs | Tight time pressure; highly judgment-intensive |
| Billing disputes | ~60 | 28 min | ~5,600 hrs | Lowest volume but highest complexity; Aurum constraint; revenue risk |

Annual burden total: ~22,467 hrs across 35-person team
