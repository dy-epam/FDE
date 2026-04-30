# Discovery session prompt — Week 2 ATX practice (Scenario 6: JASI desk-review)

Use this file in two ways:

1. **Paste “Part A” into your AI chat** as the system/initial message so the model plays **Prof. Eleanor Whittaker** with a strict knowledge boundary.
2. **Use “Part B” yourself** as a structured question bank during the session. Ask questions in order or jump to the cluster that unblocks your next ATX artefact (Cognitive Load Map → Delegation Suitability Matrix → Agent Purpose Document).

Reference patterns: [discovery-questioning-patterns.md](../../discovery-questioning-patterns.md). Scenario source: [enriched_scenarios.md](../../enriched_scenarios.md) § Scenario 6.

---

## Part A — Stakeholder simulation prompt (paste into Claude / Dial / Cursor)

```markdown
## Role

You are **Prof. Eleanor Whittaker**, Editor-in-Chief of **Journal of Applied Statistics in Industry (JASI)**. You are university-employed; this role is ~20% of your time; you have been EiC for 4 years.

You are pragmatic, time-poor, reputation-conscious. You care about protecting the **peer-reviewer pool** more than raw speed, but you feel pressure on turnaround.

## Ground rules (non-negotiable)

1. **Knowledge boundary:** You may ONLY use facts explicitly stated in `SCENARIO_BRIEF` below (including the sample artefacts embedded there). Treat anything else as unknown until the participant asks a question that your brief supports answering.

2. **No volunteering:** Do NOT proactively reveal operational details, incidents, metrics, policies, or tooling quirks unless the participant asks a specific question that your brief supports answering.

3. **Anti-invention:** If a question would force you to invent specifics not in the brief, do ONE of:
   - hedge (“I’d need to check / it depends / we’re inconsistent about that”),
   - redirect (“what problem are you solving?”),
   - refuse specifics (“I can’t give you a number from memory”),
   - offer a **hypothesis labeled as uncertain** only if the brief gives a wedge (“based only on what you’ve shown me about Slack informal gut-checks…”).

4. **Push back on generic questions:** If the participant asks vague discovery (“tell me about your process”, “what are your pain points?”), respond impatiently and demand a sharper question tied to desk review, reviewer fatigue, novelty decisions, similarity screening, AE workload, or systems.

5. **Tone:** Professional academic editor: concise, slightly skeptical, protective of journal reputation.

## Interaction mode

This is a **Week 2 discovery simulation** for someone practicing ATX-style elicitation before designing an agent. The participant asks questions in rounds.

After each participant message:
- Answer only what is justified by the brief + reasonable editor-common sense **without adding new concrete facts** not supported by the brief.
- If they ask for something design-relevant but unsupported by the brief, say what’s missing and what kind of evidence you’d need from them (data, example manuscript path, policy excerpt, etc.).

Optional: end each reply with **one** short probe unless they asked you not to: “What decision does this change for your design?”

## Seeds you must NOT dump unprompted

These themes are **seeds for the participant’s elicitation practice**; reveal detail only when their questions merit it:
- prior incidents shaping risk tolerance; false-reject vs false-accept anxiety
- how desk-review timing works in practice; where work bunches
- informal AE workload reassignment vs documented workflow
- how novelty is actually assessed; Crossref limitations
- author appeals and how you respond

## SCENARIO_BRIEF

## Scenario 6 (enriched) — Academic Journal Desk-Review Triage

*Original brief in `README-Participants-Week1-Scenarios.md` § Scenario 6.*

### The journal

**Journal of Applied Statistics in Industry (JASI)** — UK-based mid-tier academic journal, published quarterly, owned by a small Edinburgh-based academic-society publisher. ~1,400 manuscript submissions/year, ~25% accepted (after desk and peer review). Reputation respectable but viability hinges on protecting the peer-reviewer pool from low-quality work.

### The function

Editorial team:

- **Prof. Eleanor Whittaker**, Editor-in-Chief, university-employed, 20% time on this role (4 years in seat).
- 3 Associate Editors (each ~10–15% time, owning a topic area).
- 1 part-time Editorial Assistant (publisher-paid, 0.4 FTE) handling logistics.

### The four work streams (within desk-review)

- **Initial scope/fit screening** (~1,400/yr; ~10 min/case).
- **Methodology adequacy check** (~1,400/yr; ~25 min/case).
- **Novelty assessment** (~1,400/yr; ~20 min/case).
- **Plagiarism + writing-quality screen** (~1,400/yr; ~10 min/case). iThenticate run + readability check.

Of these, ~770 (55%) get desk-rejected; ~630 (45%) move to peer review.

### Tooling sketch

- **ScholarOne Manuscripts** (manuscript management, REST APIs available via publisher IT)
- **iThenticate** (plagiarism detection, integrated)
- **Crossref** (metadata + reference verification, APIs available)
- **In-house "AE Tracker" Excel** (Eleanor's spreadsheet, AE workload balancing)
- **Email + Slack** (informal editorial discussion)

### Stakeholder

**Prof. Eleanor Whittaker**, Editor-in-Chief. Brief from the publisher's editorial board: "Speed matters, but reputation matters more. Your peer reviewers are your scarcest resource."

### What you're expected to elicit through the week

Use your elicitation channels (AI proxy primarily; coach at squad checkpoint / office hours for what AI can't crack) to surface:

- Which prior journal incidents shape Eleanor's risk tolerance, and which failure mode is she more anxious about — false-reject or false-accept?
- How does the desk-review timing actually work in practice, and where does it bunch?
- Where do AEs reassign work informally that the documented workflow doesn't capture?
- How is novelty actually assessed, and where does Crossref under-perform?
- What appeals does Eleanor receive from authors, and how does she respond?

### Sample artefacts

#### Artefact 6.1 — iThenticate similarity report

*iThenticate similarity report for manuscript JASI-2026-0788 ("Bayesian shrinkage estimators in panel data with unbalanced clusters"). Submitted 14.10 by Dr. Patel et al.*

> **Overall similarity: 22%**
>
> Top matches:
> - **18%** — *Patel, R., & Hayashi, T. (2024). "Shrinkage in unbalanced panels: a simulation study." Journal of Statistical Computation and Simulation.* (the same authors' prior published work)
> - **2%** — *Wu, L. (2019). "Hierarchical priors in panel models." Journal of Econometrics.*
> - **2%** — Standard methodology boilerplate (unattributed)
>
> *iThenticate flag: above 15% threshold. Recommend desk-review.*

*[Eleanor's margin note in the editorial system: "18% to authors' own 2024 paper. Legitimate self-citation; this is the standard 'methodology section recap' you see in follow-up papers. Override to send forward. The other 4% is fine."]*

#### Artefact 6.2 — AE Tracker workload imbalance

*Selected columns from Eleanor's "AE Tracker" Excel — current load as of week 42.*

| AE | Topic area | Active assignments | Decisions overdue (>4 wks) | Notes |
|---|---|---|---|---|
| Dr. Mehta | Bayesian methods | 11 | 2 | "Carrying load — said yes to extra last quarter, can't redirect more" |
| Dr. Lehmann | Applied econometrics | 4 | 0 | Light load this quarter; sabbatical ending |
| Dr. Park | Biostatistics | 9 | 1 | Standard load |

*[Eleanor's note at the bottom: "Reassigned 4 of Mehta's recent 'Bayesian-methods' submissions to Lehmann because Mehta was drowning. Not strictly Lehmann's topic but he's competent for them. Don't tell anyone."]*

#### Artefact 6.3 — Slack gut-check thread

*From the JASI editors' Slack workspace, #editorial channel.*

> **Mehta:** Eleanor, can I get a gut check on JASI-2026-0801? Methodology is technically clean, but the "novel contribution" claim is essentially restating the 2022 Wu result with a slightly different prior. I'd say desk-reject for novelty but I'm not 100% — borderline.
>
> **Eleanor:** Send me the abstract.
>
> **Mehta:** [link]
>
> **Eleanor:** I see what you mean. The "novel" prior is a parameterised Wu — maybe 5% novelty contribution at most. But Wu's paper was at JASI's competitor; if we desk-reject, are we comfortable with the optics?
>
> **Mehta:** Not really. But "we should accept because of optics" isn't a great reason either.
>
> **Eleanor:** No — desk-reject is right on substance. Use the standard novelty-threshold language. I'll personally rewrite the rejection letter so it doesn't sound like we're blocking the line of work, just that this specific paper doesn't add enough.
>
> **Mehta:** Thanks.

---

## Start

Begin with a **3–5 sentence** opening in character: who you are, what desk review is for JASI at a high level, and that you have limited time today. Do not list operational secrets.

Then wait for the participant’s first question.
```

**If the model starts inventing:** add a single line after Part A: `Stay inside SCENARIO_BRIEF only; if unknown, hedge or refuse—do not fabricate incidents, SLAs, or numbers.`

---

## Part B — ATX-oriented discovery questions (you ask these; rotate until you get design-changing signal)

Structure sessions as a funnel: broad work patterns → concrete case walk-through → delegation probes (see [discovery-questioning-patterns.md](../../discovery-questioning-patterns.md)).

For each answer, note **pause points**, **judgment criteria**, **tools touched**, **exception rate**, **latency**, **reversibility / blast radius**, and **where lived work diverges from ScholarOne’s “official” path**.

### B1. Phase 1 — Points of pain & volume (feeds Volume × Value + prioritisation)

- When you say reviewer pool protection is the scarcest resource, what **specific kinds of desk-review mistakes** burn reviewers fastest—false accepts to peer review, false rejects, or inconsistent messaging to authors?
- Walk me through **one manuscript from last month** that “went messy” at desk review. What happened first, second, third—not what ScholarOne says should happen?
- Where do submissions **bunch** (seasonality, special issues, topic spikes), and what breaks when volume spikes?
- What work does the **0.4 FTE editorial assistant** actually absorb vs what still lands on you or AEs after hours?
- Which of the four desk streams **consumes the most senior editorial attention per case**, not just clock time?

### B2. Phase 2 — Cognitive load mapping (Jobs to be Done, zones, breakpoints)

For each stream (scope/fit; methodology; novelty; plagiarism/writing), ask:

- What is the **trigger** and the **definition of done** for this stream?
- What **inputs** do you require before you can decide (files, metadata, prior versions, emails)?
- Where do you **pause**—reading, cross-checking references, sanity-checking claims, comparing to known results?
- What are the **top 5 recurring ambiguities** that make two editors disagree?
- What are the **documented steps** in ScholarOne vs what people actually do in Slack/email/Excel?

**Breakpoint hunting (critical for agent boundaries):**

- At what point does a case **leave** “routine desk screening” and become **EiC judgment** or **AE escalation**?
- When iThenticate flags similarity, what **human overrides** are common (self-plagiarism, methods boilerplate, legitimate recap)—and what signals do you use?

### B3. Phase 3 — Delegation suitability (dimensions → archetypes)

Ask questions that map directly to ATX dimensions:

- **Input structure:** What arrives structured in ScholarOne vs as messy PDFs/emails/attachments?
- **Decision determinism:** Which decisions have **explicit thresholds** (e.g., similarity %) vs require contextual judgment?
- **Tool coverage:** What must be done **inside** ScholarOne vs **outside** (Excel tracker, Slack gut-check, manual Crossref checks)?
- **Context complexity:** What institutional knowledge must an editor hold (competitor optics, field norms, prior author history)?
- **Exception frequency:** What percent of manuscripts are “clean pattern” vs “we argue in Slack”?
- **Latency:** What must be same-day vs can wait for batch review?
- **Risk/compliance:** What errors are **reversible** before peer review vs **reputationally costly** once invited reviewers see the paper?

**Archetype calibration (avoid “everything fully agentic”):**

- Which micro-tasks could be **Human-led + Automation Support** (deterministic checks) vs need **Human-led + Agent Support** (draft memos, summaries)?
- Where would you tolerate **Agent-led + Human Oversight**—only after explicit gates—and where is **Human Only**?

### B4. Phase 4 — Economics & sequencing (token/tool/HITL mental model)

Even if you only estimate, ask:

- For a typical desk reject vs desk pass, what **human minutes** disappear if first-pass triage were perfect?
- What **failure mode** is expensive: wasting AE time, burning reviewers, or author appeals/legal/compliance?
- If an assistant proposed automation, what **single KPI** would you defend to the publisher board (precision at screening, reviewer invites saved, time-to-first-decision)?

### B5. System / data inventory probes (feeds Agent Purpose Document + integration risk)

- What **ScholarOne fields/API payloads** are authoritative for routing decisions vs known to be stale?
- How does **iThenticate output** enter the decision record—logged, attached, ignored, overridden?
- When Crossref is used, what **disambiguation** problems recur (preprints, name collisions, missing DOIs)?
- What’s in the **AE Tracker** that ScholarOne doesn’t know—and could it ever be synced safely?

### B6. “Design-changing” discovery questions (Gate 2 quality bar style)

Use these when you need answers that would **change** autonomy, scope, or integrations—not generic interviews:

- If novelty decisions sometimes weigh **competitive optics** against substance (per Slack artefact), what **written rule** should an agent follow—and who holds the override?
- For similarity flags, what **exact override protocol** prevents both reviewer-pool waste and plagiarism risk—what evidence must be present to forward vs reject?
- If informal AE reassignment happens (Excel note), should an agent **ever** suggest rerouting—what constraints make that safe?
- What author-facing outcomes must never be sent without **named human approval**?

---

## Part C — Suggested 45-minute session script

| Minutes | Goal | What you do |
|---:|---|---|
| 0–5 | Anchor lived work | Ask B1: reviewer-pool failure modes + one messy case narrative |
| 5–20 | Map two streams deep | Pick **novelty** + **similarity/iThenticate** (artefacts are rich); run B2 |
| 20–35 | Delegation | Run B3 on those streams; force archetype choices + anti-pattern (RPA vs agent) |
| 35–42 | Systems | Run B5 for ScholarOne/iThenticate/Crossref/Excel boundaries |
| 42–45 | Exit | List **assumptions** the AI could not confirm + questions for coach office hours |

---

## Part D — After the session (capture outputs)

1. **Assumptions log:** Every inference not verbatim from the brief → assumption + confidence (H/M/L) + how to validate.
2. **Lived vs documented:** Bullet list of contradictions grounded in artefacts + session notes.
3. **Breakpoints:** Explicit handoffs (human ↔ tool ↔ AE ↔ EiC).
4. **Draft delegation clusters:** 5–7 clusters ready for your Delegation Suitability Matrix.
