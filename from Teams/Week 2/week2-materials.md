
# Week 2 — Cognitive Work Assessment & Agent Design

## Where you are

Week 1 tested whether you can design an agentic solution to a business problem and write a buildable spec. Week 2 takes the same skill and turns it outward: given a real business process with people doing messy, inconsistent, partially-documented work, can you figure out what the agents should actually *do*?

Week 2 introduces **ATX — Agentic Transformation** — the methodology the program uses for decomposing cognitive work, scoring delegation suitability, and designing agents that fit real business reality. There is no lecture on ATX. You read the reference pack yourself (5 short documents), you apply the methodology under time pressure on Friday's gate, and you use AI to accelerate every phase of the assessment.

## Your goal this week

Assess a business process as it is actually lived (not as it is documented), map its cognitive work using ATX, determine the delegation architecture, and produce an agent design precise enough to begin development.

## By Friday, you must demonstrate that you can:

- **Elicit how work actually happens** — not what the SOP says
- Decompose cognitive work into **Jobs to be Done, Cognitive Zones, and Breakpoints**
- Score tasks on **delegation suitability** dimensions and assign delegation archetypes (fully agentic, agent-led with oversight, human-led with agent support, human-only)
- Design an agent with purpose, scope, activity catalog, autonomy matrix, and system/data requirements
- Identify where an agent creates **value** versus where it creates **risk**
- Use AI to accelerate every phase of this assessment

## Week 2 calendar

The standing weekly rhythm applies. Week 2 starts on a **physical Tuesday**. Specific physical dates for Week 2's virtual days are confirmed by your coach team in the **Teams General channel** at the start of the week (the exact physical Tuesday depends on the Week 1 wrap and any holiday adjustments).

| Virtual day, Week 2 | Main event |
|---|---|
| **Monday, Week 2** | Coach-led week orientation (1h); self-directed ATX practice begins on this week's scenario |
| **Tuesday, Week 2** | Self-directed work — cognitive load mapping, delegation matrix, agent purpose document |
| **Wednesday, Week 2** | **Morning:** continue practice. **Afternoon:** per-squad mid-week coach checkpoint (~30–45 min per squad) on your in-progress agent designs |
| **Thursday, Week 2** | **Morning:** finish required closed build loop. **14:15 CET:** peer review submission deadline. **14:30–16:00:** peer cross-review session. **16:00–17:00:** feedback incorporation. **17:00 onward:** self-directed refinement and gate prep |
| **Friday, Week 2** | **09:00–12:00 CET:** Gate 2 timed exercise (3 hours). **15:30–17:30 CET:** ~10-minute live clarification round with a coach (your specific slot is confirmed by your coach team). Between 12:00 and 15:30, coaches review submissions — use the time for lunch, decompression, and live-round preparation |
| **Following Monday (Week 3)** | Gate 2 results |

Throughout the week, check the Teams General channel for the **physical date** each virtual day maps to. Week 2's physical calendar is affected by the **Friday 1 May** public holiday — your coach team will have adjusted the schedule accordingly.

## The closed build loop — same principle, different artefact

Same as Week 1, with one key difference: this week, the artefact you hand to Claude Code is your **Agent Purpose Document** (not a traditional capability spec). Use a build prompt along the lines of:

> *"Begin building the agent described in this document. First, tell me what you can build confidently without asking questions. Second, tell me what you need to clarify before building the rest. Third, build the parts you are confident about."*

Then review three outputs from Claude Code:
1. **What it built** — is it faithful to your Agent Purpose Document, or did it drift?
2. **What questions it asked** — each question is a gap in your document
3. **What it said it couldn't build** — each is a buildability gap, usually at a delegation boundary

Diagnose each gap against the Week 1 taxonomy plus one new Week 2-specific category: **delegation boundary gaps** — where Claude Code can't tell from your document whether a step should be fully agentic, agent-led, or human-led, and defaults to whichever is cheapest to implement.

Revise your Agent Purpose Document on the basis of the diagnosis. A good revision usually touches the **autonomy matrix** or the **escalation triggers**, not just the purpose statement. Re-run and verify.

This loop is the move that exposes the "everything is fully agentic" anti-pattern in your own work. **Doing it by Thursday early afternoon is required** — your refined artefact then feeds into the 14:30 peer review session.

## Virtual Thursday afternoon peer cross-review

The Week 2 peer cross-review follows the same pattern as Week 1's, applied against **ATX-shaped artefacts** instead of capability specs. It happens **before** Friday's timed Gate 2 exercise, so you go into the gate with cross-squad feedback already absorbed.

### What to submit (Thursday 14:15 CET cutoff)

Your strongest ATX-shaped practice artefact from Monday–Thursday — typically a **cognitive load map + delegation suitability matrix + agent purpose document** for the practice domain you worked on this week. Your coach introduces the specific practice-domain options at the Virtual Monday orientation; the submission must be for that practice domain (not for the sealed Gate 2 scenario, which you will not have seen yet).

The submission should exercise the **ATX methodology** — not the Week 1 spec-writing skill set. Reviewers will score against the Gate 2 rubric.

### How the 90 minutes are spent

| Phase | Duration | Activity |
|---|---|---|
| Read | 15 min | Each reviewer reads both assigned submissions end-to-end, including any `CLAUDE.md` the participant submitted with their artefact |
| Review 1 | 25 min | Score against the Gate 2 rubric; write returned feedback (see minimum bar below) |
| Review 2 | 25 min | Same pattern for the second assigned submission |
| Feedback return + logistics | 25 min | Post returned feedback to the shared doc; squad leads confirm every participant received their 2 reviews before 16:00 |

**Cross-squad assignment:** You review 2 submissions from **different squads** and receive reviews from 2 reviewers **from different squads**. No one reviews a submission from their own squad. Week 2's assignments are freshly randomised (no reviewer pair repeats from Week 1).

### Minimum feedback bar (Gate 2 rubric focus)

Your returned feedback on each submission must include:

- **At least 3 specific gaps** named against specific elements of the cognitive load map, delegation matrix, or agent purpose document — each gap with a proposed minimum-change fix
- **A delegation-archetype calibration comment:** does the submission justify why each task cluster gets the delegation level it gets, or does it default everything to "fully agentic"? This is the Week 2 anti-pattern peer review must catch
- **A lived-work vs documented-process comment:** does the cognitive load map reflect what the humans actually do, or only what the SOP claims they do?
- **At least 1 strength** the participant should preserve and why
- **A one-sentence calibration note:** is this submission tracking toward a Gate 2 pass as currently drafted?

"Everything is fine" reviews are not acceptable — the bar is higher in Week 2 than in Week 1 because you've had one full week of practice giving peer feedback already.

### What happens between Thursday 17:00 and Friday's Gate 2 timed exercise

You have Thursday evening and Friday morning (before 09:00 CET) to internalise the feedback you received and refine your understanding before the timed exercise begins. Use the time deliberately — re-read the feedback once cold, identify the two or three patterns you'd take into the gate, and prepare. You **cannot** reuse your peer-reviewed artefact as your Gate 2 submission — the gate is a previously unseen scenario released at the start of the timed window.

## Gate 2 — what you'll hand in

On Virtual Friday afternoon you receive a sealed scenario you'll have to work with.

You have **3 hours** to produce **7 deliverables**:

1. **Cognitive Load Map** — decompose at least 2 of the 4 work streams into Jobs to be Done, micro-tasks, and cognitive dimensions. Map zones and breakpoints.
2. **Delegation Suitability Matrix** — score each major task cluster on delegation dimensions; assign archetypes with rationale
3. **Volume × Value Analysis** — plot the 4 work streams; identify the primary agentic target and justify why it wins
4. **Agent Purpose Document** — for the highest-value opportunity: purpose, scope, KPIs, autonomy matrix, escalation triggers, failure modes
5. **System/Data Inventory** — what the agent needs to access, what's available, what's missing, what's risky (the scenario includes a legacy billing system with batch-file-only exports — address it, don't hand-wave)
6. **Discovery questions for the Main Stakeholder** — questions whose answers would *actually* change your design, not generic discovery questions
7. **`CLAUDE.md` for the project** — demonstrates workflow discipline

After submission, you do a **10-minute live clarification round** where a coach plays the Main Stakeholder. She's impatient, sceptical, and answers some questions precisely and others vaguely or contradictorily. You must ask focused discovery questions, detect evasion, and adapt.

**The full Gate 2 rubric (criteria, weights, and pass threshold) will not be shared this time**

## Operating in a domain you don't yet know

Most participants will not have prior expertise in the domain the Gate 2 scenario covers. That's intentional — a working FDE walks into client domains they don't know, every engagement. Gate 2 is partly testing whether you can produce thoughtful, honest work without bluffing the parts you don't know.

Three things change for the domain-naïve participant:

- **Spend the first ~25 minutes on AI-accelerated domain orientation.** Use Claude / Dial / Cursor to build working models of the workflows, decision points, and failure modes typical to the domain you're given. This is a budgeted activity, not procrastination.
- **Discovery Questions (Deliverable #6) carry more weight than they look.** They are the most direct signal of FDE judgment when domain knowledge is shallow. Generic questions ("walk me through your process") are read as bluffing; questions whose answers would actually change your design are read as expertise.
- **The Assumptions log is your honesty register.** Anything you are inferring about the client's tooling, system behaviour, or stakeholder priorities — name it as an assumption with a confidence level and a way to test it. Quiet inference dressed as fact is the failure mode.

The Gate 2 scenario brief includes sample artefacts (snippets of how the work actually happens — calls, emails, partial SOPs, system fragments). They exist to give you something concrete to ground your "lived work" claims against. Use them.

## What coaches are looking for

- Your **Cognitive Load Map reflects lived work**, not the documented SOP. Zones, breakpoints, and micro-tasks are specific and defensible.
- Your **delegation archetypes are justified** — **not everything is "fully agentic".** If every box in your matrix is agentic, you haven't done the real thinking yet. The Week 2 anti-pattern that peer reviewers and coaches watch for most is delegation boundary drift.
- In the **live clarification round**, you ask questions that would materially change the design if answered differently. "Tell me about your process" won't land; "If your standard delivery-exception call takes 4 minutes but your system/billing dispute takes 25, are those the same job or two jobs?" will.
- Your **Discovery Questions show real FDE judgment.** Generic questions are read as bluffing. Questions tied to specific tensions in your brief — friction between work streams, system constraints named in the scenario, stakeholder concerns expressed in the brief — are read as thinking under uncertainty.
- You **don't bluff domain knowledge.** Stating client behaviour or system internals as fact when the brief did not give it to you is the most common Week 2 failure mode. Marked assumptions with confidence levels are the alternative.

## Week 2 Suggested Resource Library

These are starting points, not assignments. Navigate them based on what you need to achieve the week's objective.

**ATX Framework (read this this week):**
- ATX Concepts Reference — `references/atx-concepts.md` — the three production factors, lived vs documented work, compounding thesis
- ATX Business Assessment Reference — `references/atx-assessment.md` — the four-phase ATX assessment methodology
- ATX Agent Mapping Reference — `references/atx-agent-mapping.md` — mapping cognitive work to agent designs
- ATX Use Case Scoring Reference — `references/atx-scoring.md` — volume × value, delegation suitability scoring
- ATX Economics Reference — `references/atx-economics.md` — economics of digital labour (you'll use this more in Week 4)

**Domain-Driven Design (as it applies to agent design):**
- DDD Crew: Free Learning Resources — https://github.com/ddd-crew/free-ddd-learning-resources
- Event Storming Complete Guide — https://www.qlerify.com/post/event-storming-the-complete-guide
- Statecharts: concepts and specification-level modeling — https://statecharts.dev/

**Systems Thinking:**
- Donella Meadows: Leverage Points — https://donellameadows.org/archives/leverage-points-places-to-intervene-in-a-system/

**Agent Design:**
- Anthropic: Writing Tools for Agents — https://www.anthropic.com/engineering/writing-tools-for-agents
- Simon Willison: Agentic Engineering Patterns — https://simonwillison.net/guides/agentic-engineering-patterns/

**Discovery & Questioning:**
- Discovery questioning patterns — `discovery-questioning-patterns.md`

**Carried forward from Week 1:**
- Build-loop diagnostic taxonomy — `spec-ambiguity-vs-builder-mistakes.md`



# ATX Concepts Reference

## The three production factors

Enterprises have historically scaled through two mechanisms:

1. **Traditional software** — deterministic, rules-based, limited to structured inputs. Productivity gains from software plateau once all rule-expressible work is automated.

2. **Human labour scaling** — hiring, contracting, outsourcing. Throughput scales linearly with headcount, but cost and coordination overhead scale with it.

3. **Digital labour (GenAI agents)** — the third mechanism. Agents absorb cognitive load, reason over unstructured inputs, and act with a degree of autonomy. They scale like software but must be governed like a workforce.

The key distinction: agents are **statistical** (not deterministic), requiring reliability to be engineered through design, testing, and guardrails — not assumed from code.

---

## Why digital labour must be owned, not rented

Pre-built agents from SaaS platforms or hyperscaler "agent products" create **hidden outsourcing**:

- **Sourcing risk**: vendor's commercial model dictates your agent's evolution
- **Lock-in**: concentration with a hyperscaler or product company
- **Limited control**: enterprise cannot adapt agents to their operating model
- **No compounding**: each vendor's agents are siloed; they don't accumulate shared assets

Enterprises cap human outsourcing (typically at 30%) to preserve control, resilience, and competitiveness. The same logic applies to digital labour. Agents must be **hired and trained, not rented**.

Ownership means:
- The orchestration logic that coordinates agents and tools
- The delegation boundaries that define what agents may and may not do
- The prompts, guardrails, validation rules, and policies that shape behaviour
- The tool interfaces through which agents act on enterprise systems
- The evaluation and testing harnesses that establish reliability
- The operational controls that enable supervision, intervention, and auditability

---

## Why "Spray and Pray" AI fails

**95% of AI projects fail** to meet their objectives (MIT). **46% of PoCs** are abandoned before production. **80%+ of organisations** see no tangible EBIT impact (McKinsey 2025).

The six structural causes:

1. **No clear business problem** — misidentified or miscommunicated goals
2. **Poor data quality** — fragmented, inconsistent, concentrated in individuals
3. **Pilot paralysis** — no clear path from PoC to production (88% fail: Capgemini)
4. **Resource underestimation** — especially data preparation and token economics
5. **Organisational disconnect** — technical teams and business leaders misaligned; 45% of workers burned out by change
6. **Technology-first approach** — model fetishism; optimising technical metrics while integration sits in backlog

ATX addresses all six structurally: it starts with business rationale, grounds every decision in economics, and builds a platform that compounds rather than stacks isolated projects.

---

## The compounding thesis

Companies that build platform assets — system integrations, tool interfaces, retrieval patterns, evaluation harnesses, governance controls — make every new agent cheaper and faster:

- **Backward compounding**: new integrations improve existing agents automatically
- **Forward compounding**: existing infrastructure reduces the cost of future agents

This is the divergence between AI leaders and laggards. By 2030, companies that compound effectively are projected to be 10× ahead of those that run isolated pilots.

---

## Cognitive work vs. processes

Traditional automation (ERP, RPA, BPM) targets **processes** — sequences of activities with stable inputs and outputs. This is not sufficient for cognitive work.

**Cognitive work lives in the spaces between processes**: in interpretation, judgment, exception handling, reconciliation of partial truths, and translation between what systems record and what humans mean.

ATX changes the unit of analysis: we don't automate processes, we decompose and recompose **cognitive work**.

### Lived work vs. documented work

Every enterprise has two versions of operations:
- **Documented**: SOPs, swimlane diagrams, compliance manuals
- **Lived**: how work actually gets done when systems are slow, data is missing, customers behave unexpectedly

Agentic value is found in the gap between these. Agents built from documentation will be built for an imaginary organisation. ATX requires explicit elicitation of lived processes through interviews, shadowing, and case walk-throughs.

---

## Jobs to be Done as cognitive contracts

A **Job to be Done** is not a task. It is a cognitive contract between an actor and an outcome. "Resolve a billing dispute" is not "update an invoice" — it includes understanding intent, validating identity, reconciling data, applying policy, choosing a resolution path, and communicating a decision.

JtDs decompose work into:
- What must be **decided** vs. what must be **executed**
- Which parts are **knowledge-bound**, **rule-bound**, or **exception-bound**
- Which systems and data sources participate in the cognitive act

JtDs are the atomic units of delegation — they define purpose, context, and acceptable outcomes.

---

## Cognitive Zones and Breakpoints

Within a single JtD, cognitive effort is not uniform:

**Cognitive Zones**: clusters of similar cognitive activity (intent recognition, authentication, diagnosis, resolution, documentation). Each zone has its own data dependencies, error tolerance, and latency constraints.

**Cognitive Breakpoints**: points where control must be handed off — from customer to agent, system to human, rule to judgment. These are where agents create disproportionate value **or** disproportionate risk.

Mapping zones and breakpoints turns vague "complexity" into a precise cognitive topology: where probabilistic reasoning is required, where deterministic execution suffices, and where human sense-making is indispensable.

---

## Delegation archetypes

Five stable operating modes — these are not maturity levels, they are design choices:

| Archetype | Description | When |
|-----------|-------------|------|
| **Human Only** | Tacit knowledge, ethics, irreversibility | No suitable structure or automation path |
| **Human-led + Automation Support** | Tools accelerate execution, judgment stays human | Rule-bound tasks with human control preferred |
| **Human-led + Agent Support** | Agent provides synthesis and recommendations | Complex analysis, research, decision support |
| **Agent-led + Human Oversight** | Execution delegated, supervision mandatory | High-volume structured decisions with human backstop |
| **Fully Agentic** | Autonomous within defined bounds | High-volume, structured, reversible, well-governed |

---

## Control planes — who controls the agent controls the value

Every agent runs on a control plane. Three categories:

| Type | Examples | Use when |
|------|----------|----------|
| **SaaS ecosystem** | Salesforce, ServiceNow, SAP | Work is fully contained within one platform |
| **Hyperscaler platform** | Azure AI Foundry, AWS AgentCore, Google AgentSpace | Need cloud infra + model access + data services |
| **Independent agentic platform** | AI/Run.Transform, Clarity | Cross-system, cross-channel work requiring owned orchestration |

Rule of thumb: if the cognitive work spans more than one system, the agent belongs to the enterprise, not the vendor.

---

## Economics of digital labour

The agent cost model has four variables:
- **Token consumption** (input + output tokens per case, shaped by context engineering)
- **Tool calls** (API calls, database queries, system writes)
- **Infrastructure** (compute, storage, networking)
- **Residual human oversight** (HITL, exception handling, audit)

The economic thesis: agentic transformation is justified where it replaces expensive cognitive time with a **controlled variable cost** at the required volume and reliability. Economics must close **before** production.

Token economics is not just a cost measure — it is a **governance instrument**. Model selection, context window management, caching strategy, and retrieval precision all affect cost and risk simultaneously.

---

## The AI-native enterprise (end state)

An AI-native enterprise is not one that uses many models. It is one whose **operating model assumes the existence of digital labour**.

Key characteristics:
- Agents continuously produced, upgraded, and retired on a shared platform
- New roles: Agent Product Manager (defines purpose), Agent Operations (supervises), Risk/Compliance (governs autonomy)
- Institutional learning compounds faster than any single team
- Competitive advantage: lower marginal cost of cognition, faster response, greater scale

The end state is a **hybrid organisation** where humans and agents collaborate under a single operating model. Humans are placed where judgment is actually required, not where process friction has historically placed them.



# ATX Business Assessment Reference

## Overview

The ATX assessment converts a client's real operations into a prioritised agentic opportunity map. It runs in four phases: discovery, cognitive mapping, delegation qualification, and candidate prioritisation.

**Critical principle**: start from lived work, not documented processes. Ask to shadow people, review transcripts, walk through real cases — not SOPs.

---

## Phase 1: Discovery — Understanding Points of Pain

### Goal
Identify the cognitive workloads that consume the most skilled human time, carry the most operational friction, or represent the highest cost-per-task.

### Interview guide

Ask process owners and frontline workers, not just IT and project managers:

**Volume & time:**
- What tasks do your best people spend the most time on every day?
- Which processes require the most back-and-forth, clarification, or exception handling?
- How many cases/requests/decisions does your team handle per day, week, month?
- Where do queues build up? What are your SLA breach patterns?

**Cognitive nature:**
- What decisions do you make dozens of times a day that "mostly follow a pattern"?
- Where do you spend time gathering information before you can act on something?
- What would you automate if you could — not the whole job, but the exhausting parts of it?
- What knowledge lives in your head (or in colleagues' heads) that isn't written down anywhere?

**Data and systems:**
- Which systems do you touch in a typical workday?
- Where do you manually copy data between systems?
- Which systems have good APIs? Which are black boxes?
- Where is data messy, incomplete, or inconsistent?

**Risk and compliance:**
- Which decisions have the highest consequence if wrong?
- Which processes are regulated, audited, or subject to strict SLAs?
- Are there approval workflows that feel excessive for the risk involved?

**Organisational:**
- Where do you rely heavily on outsourcing or contractors?
- What tasks are hardest to onboard new staff into?
- What do people complain about most?

### Output
- A **Points of Pain inventory**: a list of candidate processes with rough volume, pain level, and data/system context.

---

## Phase 2: Cognitive Load Mapping

### Goal
For each candidate process, decompose the cognitive work into Jobs to be Done, Cognitive Zones, and micro-tasks.

### Step-by-step

**Step 1: Map the lived process**
- Walk through a real case (not an SOP) with the person who does the work
- Capture: triggers, inputs, intermediate decisions, outputs, escalations
- Document where the worker pauses, checks a reference, calls someone, or makes a judgment call — these are the cognitive hotspots

**Step 2: Decompose into Jobs to be Done**
- Break the process into JtDs: cognitive contracts between actor and outcome
- Each JtD should have: trigger, actor, goal, key decisions, key systems, expected output
- Flag whether the JtD is primarily decision-making, execution, synthesis, communication, or exception-handling

**Step 3: Map Cognitive Zones and Breakpoints**
- Group micro-tasks into zones (e.g. intent understanding, data retrieval, diagnosis, decision, action, documentation)
- Mark breakpoints where control shifts: human → system, system → human, rule → judgment

**Step 4: Build the micro-task inventory**

For each micro-task, capture:

| Dimension | Description | Score (H/M/L) |
|-----------|-------------|---------------|
| **Cognitive Load** | How much reasoning, tacit knowledge, or disambiguation required | |
| **Input Structure** | Are inputs structured, semi-structured, or unstructured? | |
| **Decision Determinism** | Are outcomes predictable given inputs, or judgment-dependent? | |
| **Exception Frequency** | How often do edge cases occur that break the standard path? | |
| **Turn-Taking Degree** | How much back-and-forth with humans, systems, or both? | |
| **Latency Constraint** | Is real-time response required, or is batch acceptable? | |
| **Compliance/Risk Sensitivity** | What is the cost of an error? Regulated? Audited? | |
| **Tool/API Availability** | Can the agent access the required data and systems? | |

### Output
- **Cognitive Load Map**: table of micro-tasks with dimension scores
- **Process topology diagram**: zones, breakpoints, and handoffs (textual or visual)
- **Lived process narrative**: 1-page description of what really happens vs. what the SOP says

---

## Phase 3: Delegation Qualification

### Goal
Determine how far each task or JtD can be safely delegated to an agent.

### Suitability scoring

Score each candidate on the delegation suitability dimensions:

| Dimension | High suitability | Low suitability |
|-----------|-----------------|-----------------|
| Input structure | Structured, machine-readable | Unstructured, ambiguous, requires interpretation |
| Decision determinism | Clear rules, predictable outputs | Judgment-dependent, contextual, implicit |
| Tool coverage | APIs available or buildable | Systems inaccessible, black-box, or manual |
| Context complexity | State can be made explicit | Requires institutional knowledge or relationship history |
| Exception rate | Rare, predictable exceptions | Frequent, unpredictable edge cases |
| Latency constraint | Batch or async acceptable | Real-time, sub-second response required |
| Risk/compliance | Reversible, low consequence | Irreversible, regulated, high-consequence |

### Delegation archetype assignment

Based on suitability scores, assign each JtD/task to an archetype:

- **Human Only**: ≥3 dimensions at Low suitability, especially risk/compliance and decision determinism
- **Human-led + Automation Support**: deterministic sub-tasks can be automated; judgment stays human
- **Human-led + Agent Support**: agent provides synthesis, research, recommendations; human decides
- **Agent-led + Human Oversight**: agent acts autonomously; human reviews or approves high-stakes outputs
- **Fully Agentic**: all dimensions at Medium or High; volume justifies full delegation

**Anti-pattern check**: If a task could be solved with static rules, RPA, or a simple script — do not build an agent. Agents are for non-determinism, not for engineering overhead.

### Output
- **Delegation Suitability Matrix**: tasks × dimensions × archetype assignment with rationale

---

## Phase 4: Candidate Prioritisation

### Volume × Value grid

Plot each qualified candidate on:
- **Y-axis**: Execution frequency / volume (cases per day/week)
- **X-axis**: Non-deterministic decision effort (how much does this task require reasoning beyond rules?)

Priority zones:
- **Top right** (high volume, high non-determinism): primary agentic targets
- **Top left** (high volume, low non-determinism): rules/RPA, not agents
- **Bottom right** (low volume, high non-determinism): consider agents in select use cases
- **Bottom left**: not worth automating

### Feasibility scoring

For each prioritised candidate, score:

| Factor | Score (1-5) | Notes |
|--------|-------------|-------|
| Data availability | | Is required data accessible and clean? |
| System integration feasibility | | APIs, connectors, or reasonable build effort |
| Compliance risk | | Red flags for EU AI Act, GDPR, sector regulation |
| Context stability | | Does the domain change frequently? |
| Organisational readiness | | Change management, HITL tolerance, leadership buy-in |
| TCO viability | | Preliminary sense-check: does economics likely close? |

### Output
- **Prioritised candidate shortlist**: ranked with feasibility scores and recommended waves
- **Implementation sequencing logic**: which use cases fund the next wave

---

## Assessment delivery format

For a formal client engagement, deliver these artefacts in sequence:

1. Points of Pain workshop output (sticky notes / affinity map → structured list)
2. Cognitive Load Map (spreadsheet or structured document, one per process)
3. Delegation Suitability Matrix (one per process, with archetype assignments)
4. Volume × Value grid (visual, 2×2 quadrant)
5. Prioritised candidate shortlist (with feasibility scores and wave sequencing)

These five artefacts constitute the "Discovery and Assessment" phase of the ATX Blueprint and are the input to Agent Mapping and Business Case development.



# ATX Use Case Scoring Reference

## Purpose

This reference covers how to score, qualify, and prioritise agentic use cases — moving from a raw list of candidates to a sequenced implementation roadmap with economic justification.

---

## Step 1: Suitability gating

Before scoring volume or value, confirm the use case passes the suitability gate. A use case is unsuitable if:

- It can be fully solved with deterministic rules, scripts, or RPA → **don't build an agent**
- It requires tacit human judgment with no structure → **not yet delegatable**
- Critical data or system integrations are unavailable with no realistic path → **blocked**
- Compliance risk is extreme with no viable HITL or audit design → **escalate to governance first**

Pass criteria: at least Medium suitability on Input Structure, Decision Determinism, and Tool Coverage; no hard blocks on Risk/Compliance.

---

## Step 2: Volume × Value scoring

Score each candidate on two primary dimensions:

### Execution Frequency (Volume)

| Score | Description |
|-------|-------------|
| 5 | Very frequent: hundreds+ per day or continuous stream |
| 4 | Frequent: 50–200 per day |
| 3 | Regular: 10–50 per day, or high volume per week |
| 2 | Moderate: several per day or high volume per month |
| 1 | Infrequent: weekly or monthly |

### Non-Deterministic Decision Effort (Value driver)

| Score | Description |
|-------|-------------|
| 5 | High reasoning: requires synthesis of multiple data sources, policy interpretation, contextual judgment |
| 4 | Significant reasoning: follows patterns but requires contextual adaptation and exception handling |
| 3 | Mixed: core path is rule-based but exceptions and edge cases require reasoning |
| 2 | Mostly deterministic: small reasoning component around structured rules |
| 1 | Fully deterministic: pure rules/logic, no reasoning required |

**Agentic value score = Volume × Non-Determinism** (1–25 scale)

- Score ≥ 15: Strong agentic candidate
- Score 8–14: Consider agentic, validate with TCO
- Score < 8: Use rule-based automation or don't automate

---

## Step 3: Total Cost of Ownership assessment

TCO analysis determines whether a use case is economically viable. Run this for all candidates scoring ≥ 8.

### Baseline cost (what the human currently costs)

```
Baseline cost per case =
  (time per case in hours) × (fully loaded hourly cost)

Annual baseline =
  (cases per year) × (baseline cost per case)
```

Fully loaded cost includes: salary + benefits + management overhead + opportunity cost of skilled worker doing manual tasks.

### Agent cost model

```
Cost per case (agent) =
  Token cost + Tool call cost + Infrastructure cost + HITL cost

Token cost =
  (avg input tokens per case × input token price) +
  (avg output tokens per case × output token price)

Tool call cost =
  number of tool calls × average cost per call

HITL cost =
  (% cases requiring human review) × (time per review) × (hourly cost)
```

### Token economics levers

These affect both cost and reliability — they are design choices:

| Lever | Impact | Trade-off |
|-------|--------|-----------|
| **Context window size** | Larger = more accurate | More tokens = higher cost |
| **Model selection** | More capable = more reliable | More capable = more expensive |
| **Caching** | Repeated context costs once | Requires stable context patterns |
| **Retrieval precision** | Better retrieval = fewer tokens needed | Requires well-structured knowledge bases |
| **Prompt compression** | Shorter prompts = lower cost | Risk of losing critical instructions |
| **Reasoning strategy** | CoT/o1 = more accurate | Higher latency + token cost |

Calibrating these levers during mock testing is how you find the optimal operating point (accuracy vs. cost).

### ROI calculation

```
Annual saving = Annual baseline cost - Annual agent cost

Build cost = Development + integration + testing + platform overhead

Payback period = Build cost / Annual saving

Year 1 ROI = (Annual saving - Build cost) / Build cost × 100%

3-year ROI = ((Annual saving × 3) - Build cost) / Build cost × 100%
```

**Economic gate**: only proceed to production if:
- Year 1 ROI > 0% or payback period ≤ 18 months (adjust for organisation's hurdle rate)
- The accuracy/cost operating point is validated in mock testing
- The human-in-the-loop cost is accounted for at the expected exception rate

---

## Step 4: Strategic sequencing

Sequence use cases so that early wins finance later investments and platform assets compound.

### Sequencing criteria

| Criterion | Weight | Rationale |
|-----------|--------|-----------|
| **Self-financing ROI** | High | First wave must pay for itself; funds wave 2 |
| **Integration reusability** | High | Use cases that build shared integrations amplify future agents |
| **Low compliance risk** | Medium | Start with lower-risk use cases to build governance confidence |
| **Data readiness** | Medium | Use cases with clean, accessible data move faster |
| **Organisational readiness** | Medium | Need stakeholder buy-in and HITL tolerance |
| **Strategic visibility** | Low | Some use cases are good for executive sponsorship even if not highest ROI |

### Wave structure

**Wave 1 (self-funding foundation)**:
- Highest ROI, lowest integration complexity
- Builds 2–3 foundational integrations that will be reused in Wave 2+
- Establishes governance, testing, and monitoring infrastructure
- Target payback: ≤ 12 months

**Wave 2 (compounding)**:
- Inherits Wave 1 integrations and platform assets
- Higher cognitive complexity or wider cross-system scope
- Lower marginal build cost due to reuse

**Wave 3+ (AI-native operations)**:
- Multi-agent workflows
- Agents that coordinate with each other
- Platform-level optimisation (model routing, cost management)

---

## Use case scoring template

```
Use Case: [Name]
Process: [Department / Process name]
Volume: [Cases/day or week]

Suitability gate:
  Input structure: [H/M/L]
  Decision determinism: [H/M/L]
  Tool coverage: [H/M/L]
  Exception rate: [H/M/L — lower is better]
  Compliance risk: [H/M/L — lower is better]
  Gate result: [Pass / Conditional / Fail]

Scoring:
  Execution frequency score: [1–5]
  Non-deterministic effort score: [1–5]
  Agentic value score: [product, 1–25]

Economics (preliminary):
  Avg time per case (human): [hours]
  Cases per year: [number]
  Fully loaded hourly cost: [£/$/€]
  Annual baseline cost: [calculated]

  Estimated tokens per case: [input / output]
  Model: [e.g. GPT-4o, Claude Sonnet]
  Estimated token cost per case: [calculated]
  HITL rate: [%]
  Estimated agent cost per case: [calculated]
  Annual agent cost: [calculated]

  Annual saving: [baseline - agent cost]
  Estimated build cost: [£/$/€]
  Payback period: [months]
  Year 1 ROI: [%]

Sequencing:
  Wave: [1 / 2 / 3]
  Key integrations built: [list shared assets]
  Dependencies: [list blockers or prerequisites]

Delegation archetype: [archetype name]
Recommended next step: [proceed to Agent Mapping / validate data / governance review]
```



# ATX Agent Mapping Reference

## Purpose

Agent mapping translates a prioritised use case into a fully specified agent design: purpose, scope, activity catalog, data/system map, autonomy levels, and a compounding implementation roadmap.

This is the bridge between "we know what cognitive work to delegate" and "we know what to build."

---

## The five elements of an enterprise agent

An agent that is missing any of these is not an enterprise agent — it is a model invocation.

| Element | Definition | Common failure mode |
|---------|------------|---------------------|
| **Purpose** | The Job to be Done the agent exists to fulfil | "Assist users" — too vague; no measurable outcome |
| **Scope** | The boundary of authority: what it may decide, act on, and escalate | Undefined scope = uncontrolled risk |
| **Context** | What the agent can see: data sources, memory, retrieval patterns, real-time signals | Insufficient context = poor accuracy; excessive context = high cost |
| **Tools** | The interfaces through which the agent acts on the world | Missing tools = agent can't complete the job; too many = safety risk |
| **Governance** | Logging, auditability, human override, compliance classification | Absent governance = production liability |

---

## Agent Purpose Document

Complete one per agent.

```
Agent Name: [descriptive name]
Job to be Done: [the cognitive contract — what outcome does this agent produce?]
Business context: [which department, process, customer journey step]

Primary objectives (what success looks like):
  1. [objective 1]
  2. [objective 2]

KPIs:
  - Accuracy: [target % correct decisions / outputs]
  - Coverage: [% of cases handled without human escalation]
  - Throughput: [cases per hour/day]
  - Cost per case: [target £/$ at expected token + tool cost]
  - HITL rate: [% requiring human review — target and acceptable ceiling]

Failure modes:
  - [What does a bad output look like?]
  - [What is the consequence of failure?]
  - [Recovery path?]

Delegation archetype: [archetype name + rationale]

Escalation triggers:
  - [Condition 1 → escalate to [human role]]
  - [Condition 2 → return to user for clarification]
  - [Condition 3 → flag for compliance review]
```

---

## Agent Activity Catalog

Enumerate every micro-task the agent performs. For each task, specify:

| Task | Type | Delegation level | Data required | Tool required | Risk level |
|------|------|-----------------|---------------|---------------|------------|
| Extract customer intent | Reasoning | Fully agentic | Conversation input | None | Low |
| Query customer record | Retrieval | Fully agentic | CRM access | CRM API | Low |
| Validate identity | Decision | Agent-led + HITL on anomaly | Auth system | Auth API | High |
| Diagnose issue | Reasoning | Agent-led + HITL on ambiguous | KB, CRM, service history | RAG, KB API | Medium |
| Propose resolution | Generation | Human-led + Agent support | Policy docs, KB | None | Medium |
| Execute resolution | Action | Agent-led + HITL approval | Case system | Case API, payment API | High |
| Document outcome | Generation | Fully agentic | Conversation, case data | CRM write API | Low |

Task types: **Reasoning** (model does the cognitive work), **Retrieval** (fetch and return data), **Decision** (choose between outcomes), **Action** (write to a system or trigger a process), **Generation** (produce text or structured output).

---

## Autonomy Matrix (Decision Authority Matrix)

Defines what the agent decides alone vs. what requires human approval. This is the operational contract between the agent and the organisation.

```
AGENT DECIDES ALONE (no HITL required):
  - [list of decisions / actions]
  Examples: intent classification, data retrieval, drafting responses,
            low-value standard resolutions (< £X), non-regulated document generation

AGENT ACTS, HUMAN NOTIFIED AFTER:
  - [list of decisions / actions]
  Examples: standard policy application within defined rules,
            resolutions within pre-approved parameters

AGENT PROPOSES, HUMAN APPROVES BEFORE ACTION:
  - [list of decisions / actions]
  Examples: resolutions above £X threshold,
            changes to sensitive customer data,
            exceptions to standard policy

HUMAN TAKES OVER (agent supports):
  - [list of triggers]
  Examples: customer escalation request, compliance flag,
            ambiguous edge case outside training distribution,
            agent confidence below threshold X
```

---

## System and Data Inventory

For each data source or system the agent needs to interact with:

| System | Data needed | Access type | Availability | Gap/Risk |
|--------|-------------|-------------|--------------|----------|
| CRM (Salesforce) | Customer record, case history | Read | API available | Rate limits |
| Core billing system | Invoice data, payment status | Read/Write | Legacy SOAP API | Integration effort: medium |
| Knowledge Base | Policy docs, FAQs, SOPs | Read (RAG) | Static PDFs | Needs chunking + indexing |
| Regulatory blacklist | Sanctioned entities | Read | External REST API | Latency: 200ms |
| Case management | Case creation, status updates | Read/Write | REST API | Auth: OAuth 2.0 |

Annotate shared sources: if another agent already uses the same integration, mark it as "shared" — this signals a compounding opportunity (build once, reuse across agents).

---

## Context Engineering Design

Context quality determines agent quality. For each agent, design:

### Memory architecture

| Memory type | Content | Storage | Lifecycle |
|-------------|---------|---------|-----------|
| **In-context** (short-term) | Current conversation, active case details | Prompt window | Per session |
| **Episodic** (medium-term) | Customer history, prior interactions | Vector DB / summary | Per customer |
| **Semantic** (long-term) | Policy docs, KB articles, product catalogue | RAG / vector search | Updated on change |
| **Procedural** (static) | Agent instructions, guardrails, decision rules | System prompt | Version-controlled |

### Retrieval strategy

- What triggers a retrieval call? (query keywords, intent classification, explicit tool call)
- What is the retrieval target? (top-K chunks, exact document, structured record)
- How is retrieval quality evaluated? (relevance scoring, user feedback, accuracy evals)
- How are retrieval costs managed? (chunking strategy, index structure, caching)

### Prompt / context engineering principles

1. **Role and purpose first**: always open the system prompt with a clear statement of the agent's role and the job it exists to do
2. **Explicit scope**: state what the agent may and may not do in the system prompt — this is part of the governance contract
3. **Few-shot examples**: include representative examples of good outputs, especially for complex reasoning or formatting tasks
4. **Guardrail instructions**: include explicit instructions for refusal, escalation, and handling uncertainty
5. **Structured output when needed**: for downstream processing, specify JSON schema or structured format in the prompt
6. **Chain of thought for complex reasoning**: instruct the agent to reason step-by-step before concluding, especially for high-stakes decisions
7. **Token discipline**: minimise verbose instructions; prefer concise, direct language; avoid repetition in system prompts

---

## Compounding Roadmap

The agent roadmap should be designed so that integrations and platform assets built for Wave 1 agents amplify Wave 2 and beyond.

### Roadmap structure

**Wave 1 — Foundation agents** (self-funding, build shared assets):
- Agent 1: [name, purpose, wave rationale]
  - Key integrations built: [list]
  - Shared assets created: [retrieval pipeline, auth pattern, etc.]
- Agent 2: [name, purpose]
  - Reuses: [what from Agent 1]

**Wave 2 — Compounding agents** (leverage Wave 1 assets):
- Agent 3: [name, purpose]
  - Reuses: [CRM integration, RAG pipeline, etc.]
  - New integrations: [list]

**Wave 3 — Multi-agent workflows**:
- Workflow: [name, agents involved, orchestration pattern]

### Integration reuse matrix

| Integration / Asset | Agent 1 | Agent 2 | Agent 3 | Notes |
|--------------------|---------|---------|---------|-------|
| CRM read API | ✓ Build | ✓ Reuse | ✓ Reuse | Shared client |
| RAG / KB pipeline | ✓ Build | ✓ Reuse | | Shared index |
| Auth / identity | ✓ Build | ✓ Reuse | ✓ Reuse | Platform-level |
| Payment API | | | ✓ Build | New in Wave 2 |

Maximising this matrix is the compounding strategy. Every shared asset reduces the marginal cost of future agents.

---

## Agent mapping deliverables summary

Complete these artefacts in order before beginning development:

1. ✅ Agent Purpose Document (one per agent)
2. ✅ Agent Activity Catalog (micro-tasks with delegation levels and tool requirements)
3. ✅ Autonomy Matrix (Decision Authority Matrix)
4. ✅ System and Data Inventory (required integrations, availability, gaps)
5. ✅ Context Engineering Design (memory, retrieval, prompt architecture)
6. ✅ Compounding Roadmap (wave sequencing, integration reuse matrix)

These artefacts are the input to development. A development team that begins without all six artefacts will scope-creep, miss integrations, and produce an agent that works in demos but fails in production.



# ATX Economics Reference

## Purpose

This reference covers how to build the economic model for agentic transformation: token economics, cost modelling, ROI business case, and the self-financing roadmap. Economics is not a post-hoc justification — it is a design constraint that shapes every architectural decision.

---

## The economic logic of digital labour

### Why economics is different from traditional automation

Traditional automation (RPA, BPM): high upfront build cost, near-zero marginal cost, applies only to deterministic work.

Human labour: marginal cost = time × headcount, scales linearly.

Digital labour (GenAI agents): **variable cost per cognitive act**. Each case consumes tokens, tool calls, and infrastructure. This cost is measurable, forecastable, and optimisable.

The strategic implication: as token prices fall and model capabilities rise, the substitution curve accelerates. Enterprises that have already built the platform compound this advantage. Those starting later face a steeper ramp.

---

## Step 1: Baseline cost model

Quantify what the current cognitive work costs.

```
Baseline unit cost:
  Time per case (hours) = [measured or estimated from interviews]
  Fully loaded hourly cost = salary + benefits + management overhead + facilities
  [Typical knowledge worker: £50–120/hr fully loaded]

  Baseline cost per case = time × hourly cost

Annual baseline:
  Cases per year = [volume × working days]
  Annual baseline cost = cases per year × cost per case

Example:
  Claims triage: 15 min per case × £80/hr = £20 per case
  Volume: 500 cases/day × 250 working days = 125,000 cases/year
  Annual baseline: 125,000 × £20 = £2.5M
```

Include indirect costs where material:
- **Queue cost**: delayed cases cause SLA breaches, penalties, or customer churn
- **Error cost**: rework, exceptions, compliance failures from manual processing
- **Opportunity cost**: skilled workers doing low-value tasks instead of high-value work

---

## Step 2: Token economics model

Model the cost of each agent interaction.

### Token consumption per case

Estimate the average tokens consumed per case by the agent:

```
Input tokens per case:
  System prompt tokens: [stable, amortised across sessions if cached]
  Retrieved context tokens: [KB chunks, CRM data, documents]
  Conversation / case input tokens: [user messages, data payloads]

Output tokens per case:
  Agent reasoning (CoT, intermediate steps): [if using extended thinking]
  Final response / action payload: [structured output or user-facing text]

Total tokens per case = input + output (or input + reasoning + output for extended thinking models)
```

### Token pricing reference (approximate, verify with current provider pricing)

| Model tier | Input (per 1M tokens) | Output (per 1M tokens) | Use when |
|------------|----------------------|------------------------|----------|
| Frontier (Claude Opus, GPT-4o) | $15–25 | $75–100 | Complex reasoning, high-stakes decisions |
| Mid-tier (Claude Sonnet, GPT-4o-mini) | $3–5 | $15–20 | Balanced cost/capability |
| Fast/cheap (Claude Haiku, GPT-3.5) | $0.25–1 | $1.25–5 | High-volume, simple tasks |
| Reasoning models (o1, o3) | $15–60 | $60–240 | Multi-step planning, math, complex logic |

Note: prices change frequently. Model the sensitivity to price changes (±50%) in your business case.

### Tool call costs

```
Tool call cost per case:
  API calls × average cost per call
  Database queries × cost per query
  Storage reads/writes × cost
  Third-party service fees (if applicable)

Example:
  3 CRM API calls × £0.001 = £0.003
  1 RAG retrieval × £0.002 = £0.002
  1 case system write × £0.001 = £0.001
  Tool calls total: £0.006/case
```

### Infrastructure cost

Allocate platform infrastructure costs across agents:

```
Monthly platform cost: [compute, storage, networking, monitoring]
Cases per month: [volume]
Infrastructure cost per case: monthly platform cost / cases per month

For early use cases: often negligible vs. token costs
For high-volume agents: can become material — model explicitly
```

### Human-in-the-loop (HITL) cost

```
HITL rate: [% of cases that require human review or approval]
Time per HITL review: [minutes]
Reviewer hourly cost: [£]
HITL cost per case = HITL rate × (time / 60) × hourly cost

Example:
  HITL rate: 15% (agent handles 85% autonomously)
  Time per review: 5 minutes
  Reviewer cost: £60/hr
  HITL cost: 0.15 × (5/60) × 60 = £0.75/case
```

### Total agent cost per case

```
Agent cost per case =
  Token cost + Tool call cost + Infrastructure cost + HITL cost

Example:
  Token cost: £0.08
  Tool calls: £0.006
  Infrastructure: £0.01
  HITL: £0.75
  Total: £0.85/case

vs. Baseline: £20/case
Saving: £19.15/case (96% reduction)
```

---

## Step 3: ROI and business case

### Standard business case model

```
Annual volume: [cases/year]
Annual baseline cost: [volume × cost/case]
Annual agent cost: [volume × agent cost/case]
Annual saving: [baseline - agent cost]

Build cost:
  Assessment and design: [£]
  Development: [£]
  Integration: [£]
  Testing and calibration: [£]
  Platform infrastructure setup: [£]
  Change management / training: [£]
  Total build cost: [sum]

Year 1 net: Annual saving - Build cost
Payback period: Build cost / Annual saving (months)

3-year ROI:
  Total saving over 3 years: Annual saving × 3
  Total investment: Build cost + (Annual maintenance × 3)
  Net 3-year value: Total saving - Total investment
  ROI %: Net 3-year value / Total investment × 100
```

### Financial sensitivity table

Always model scenarios:

| Scenario | Token cost assumption | HITL rate | Annual saving | Payback |
|----------|-----------------------|-----------|---------------|---------|
| Conservative | +50% current price | 25% | £X | X months |
| Base case | Current price | 15% | £X | X months |
| Optimistic | -30% current price | 5% | £X | X months |

This demonstrates to clients that the business case holds even under adverse assumptions.

---

## Step 4: Self-financing roadmap

Structure the use case sequence so early ROI funds subsequent waves.

```
Wave 1 use cases (months 0–6):
  Use case A: build cost £X, annual saving £Y, payback Z months
  Use case B: build cost £X, annual saving £Y, payback Z months
  Wave 1 cumulative saving by month 12: £[sum]

Platform assets built in Wave 1 (reused in Wave 2):
  - CRM integration (saves £X in Wave 2 build)
  - RAG pipeline (saves £X)
  - Auth + governance layer (saves £X)
  Estimated Wave 2 build cost reduction: £[sum]

Wave 2 use cases (months 6–12):
  Funded by: Wave 1 savings + reduced build cost
  [repeat]

Cumulative 3-year picture:
  Total investment: £[sum]
  Total saving: £[sum]
  Net value: £[sum]
  Portfolio ROI: [%]
```

The self-financing model is the key sales argument: each wave pays for the next. The client is not betting a large budget on a single outcome.

---

## Step 5: Calibration — making economics survive reality

Business case assumptions must be validated before production.

### Mock environment testing

Before production release:
- Set up a mock environment with realistic data volumes and realistic edge cases
- Run the agent against test cases and measure: accuracy rate, token consumption per case, tool call patterns, HITL trigger rate
- Compare measured costs to business case assumptions
- Adjust model selection, context engineering, or HITL thresholds until operating point matches the business case

### Key calibration metrics

| Metric | Target | Impact if missed |
|--------|--------|-----------------|
| Task accuracy | ≥[threshold from business case] | HITL rate rises, cost increases |
| Tokens per case | ≤[budget from business case] | Cost per case rises, ROI erodes |
| HITL rate | ≤[threshold from business case] | Human cost rises, eliminates saving |
| Latency | ≤[SLA requirement] | User experience fails, adoption drops |
| Exception rate | ≤[expected from suitability scoring] | Operational chaos, trust loss |

### Sigma (variance) as an operational concept

Agents produce a **distribution of outputs**, not a single deterministic result. Calibration is the process of tuning this distribution:

- **Wide sigma**: creative, variable output — acceptable for low-stakes generation tasks
- **Narrow sigma**: consistent, predictable output — required for regulated decisions, high-volume structured tasks

Tuning levers: model selection, temperature, retrieval precision, prompt constraints, output validation, post-processing rules.

Only release to production when the measured operating point (accuracy at cost) matches the business case assumptions.

---

## Economic governance — ongoing

Once in production, treat economics as a live governance instrument:

- **Monthly**: review cost per case vs. budget; token consumption trends
- **Quarterly**: re-evaluate HITL rate; is the agent handling more autonomously as it matures?
- **On model release**: re-evaluate model selection — new models may offer better accuracy at lower cost
- **On volume change**: re-forecast annual saving and infrastructure costs

Economic visibility is what allows the organisation to tune autonomy over time: higher-risk tasks can be migrated from HITL-gated to autonomous as the agent proves reliability. This is how digital labour compounds operationally as well as economically.



# Spec Ambiguity vs Builder Mistakes: A Taxonomy for Build Failure Diagnosis

## Why This Matters

When an AI coding agent produces output that doesn't match expectations, the instinct is usually to blame the agent: "the builder missed the requirement" or "the agent didn't read the spec carefully."

But this is often wrong. The failure may not be the agent's fault.

Build failures fall into four categories. Learning to diagnose which one you're in is critical to FDE growth. Each category has a different fix, and if you apply the wrong fix, you'll waste time re-prompting the wrong thing.

## The Four Categories

### Category 1: Spec Ambiguity (Not the Builder's Fault)

**Definition:** The spec was unclear or could be interpreted multiple ways. The builder (AI agent) chose a valid interpretation that wasn't the intended one. This is an FDE failure, not a builder failure.

**The key signal:** The agent's implementation matches the spec as written, but not as you intended.

#### Example 1: Validation Rule Interpretation

**Spec (as written):**
> "Validate that the customer's address is valid before processing the order."

**What the agent built:**
> Checks that address has non-empty street, city, state, ZIP. Returns true if all fields present.

**What you intended:**
> Check that the address exists in the US Postal Service database (geocode + verify).

**Why this is spec ambiguity (not builder error):**
- The spec says "validate address is valid"
- The agent interpreted "valid" = "has all required fields"
- You interpreted "valid" = "geocodable in USPS"
- Both are defensible interpretations of "valid"
- The spec didn't specify which validation method to use

**The fix:**
Rewrite the spec. Do not re-prompt the agent.

```markdown
Before (ambiguous):
"Validate that the customer's address is valid before processing the order."

After (clear):
"Before placing an order, call the USPS Address Validation API to geocode the address.
- If geocoding succeeds, address is valid; proceed.
- If geocoding fails (address not found), reject with error: 'Address not found in USPS database. Please verify and try again.'
- If API call times out, escalate to human review."
```

#### Example 2: Rounding Behavior

**Spec (as written):**
> "Calculate tax as 8.5% of the subtotal."

**What the agent built:**
> `tax = round(subtotal * 0.085, 2)`

**What you intended:**
> `tax = floor(subtotal * 0.085 * 100) / 100` (truncation toward zero — always rounds down)

**Why this is spec ambiguity:**
- Rounding has multiple valid approaches (round, ceil, floor, banker's rounding, etc.)
- The spec didn't specify which one
- The agent chose a reasonable default

**The fix:**
```markdown
Before:
"Calculate tax as 8.5% of the subtotal."

After:
"Calculate tax as follows:
1. Multiply subtotal by 0.085
2. Round down to nearest cent (floor)
3. Example: subtotal = $100.00 → tax = floor($8.50) = $8.50
           subtotal = $100.01 → tax = floor($8.50085) = $8.50"
```

#### Example 3: Default Behavior When Input is Missing

**Spec (as written):**
> "If the user provides a phone number, validate it. Otherwise, skip validation."

**What the agent built:**
> If phone number field is empty, set phone = null and proceed.

**What you intended:**
> If phone number field is empty, use a default phone number from company config.

**Why this is spec ambiguity:**
- "Skip validation" is satisfied by both: "set to null" and "use default"
- The spec didn't say what to do with the field if it's missing

**The fix:**
```markdown
Before:
"If the user provides a phone number, validate it. Otherwise, skip validation."

After:
"Phone number field is optional. If user provides a phone number:
1. Validate format using regex [pattern]
2. If invalid, return error
If user does NOT provide a phone number:
1. Use default phone number from config.COMPANY_PHONE
2. Do not ask user; silently apply default
3. Log: 'Phone field empty; used default: {phone}'"
```

---

### Category 2: Builder Misread (The Builder's Fault)

**Definition:** The spec was clear. The agent ignored, misinterpreted, or didn't find a relevant spec section. The builder made an error. Fix: re-prompt with the relevant spec section highlighted.

**The key signal:** The agent's implementation contradicts the spec as written.

#### Example 1: Ignored a Constraint

**Spec (clear):**
> "Orders over $5,000 require manager approval before payment is processed. Do NOT process payment until approval is received."

**What the agent built:**
> Processes payment immediately; approvals are post-hoc.

**Why this is a builder error:**
- The spec explicitly says "require approval BEFORE payment"
- The spec explicitly says "DO NOT process until approval"
- The agent violated both statements
- This is not ambiguous; it's a misread

**The fix:**
Re-prompt the agent with the constraint highlighted.

```
The spec says:
"Orders over $5,000 require manager approval BEFORE payment is processed. Do NOT process payment until approval is received."

Your implementation processes payment immediately. This violates the spec. Please revise:
1. When order total > $5,000, transition to PENDING_APPROVAL state
2. Do not call payment API until PENDING_APPROVAL → APPROVED transition
3. Only APPROVED orders can be processed for payment
```

#### Example 2: Didn't Read the Data Model

**Spec (clear):**
```
Entity: Order

Attributes:
- id: UUID
- customer_id: UUID, foreign key to Customer, immutable
- status: enum [DRAFT, PLACED, CONFIRMED, SHIPPED, CANCELLED]
- ...

Constraint: "customer_id is immutable. Once an order is created, the customer cannot be changed."
```

**What the agent built:**
> Allows changing customer_id on existing orders.

**Why this is a builder error:**
- The spec explicitly defines customer_id as "immutable"
- The spec explicitly has a constraint stating this
- The agent ignored both

**The fix:**
```
The spec defines:
- customer_id: "immutable"
- Constraint: "customer_id is immutable. Once an order is created, the customer cannot be changed."

Your implementation allows modifying customer_id. This violates the immutability constraint.
Please add a guard: if order.id is not null (already created), reject any attempt to modify customer_id with error: "Customer ID is immutable after order creation."
```

#### Example 3: Chose Wrong Default

**Spec (clear):**
```
Entity: Shift

Attributes:
- status: enum [OPEN, CONFIRMED, CANCELLED], default OPEN
```

**What the agent built:**
> Sets status to CONFIRMED by default.

**Why this is a builder error:**
- The spec explicitly says default is OPEN
- The agent used CONFIRMED instead
- No ambiguity

**The fix:**
```
The spec says:
status: enum [OPEN, CONFIRMED, CANCELLED], default OPEN

Your code sets status = CONFIRMED by default. This is wrong. Change to status = OPEN.
```

---

### Category 3: Test Problem (The Validation's Fault)

**Definition:** The build matches the spec. The test expectation is wrong. The spec and the build are aligned; it's the validation that's wrong.

**The key signal:** When you carefully read both the spec and the agent's code, they match. But the test fails.

#### Example 1: Test Expects Wrong Value

**Spec:**
> "Round tax to nearest cent using standard rounding (round half up)."

**What the agent built:**
> `Math.round(tax * 100) / 100` (correct for round half up)

**Test expects:**
```python
assert tax_on_100_001 == 8.50  # expects floor behavior
```

**What actually happens:**
```python
assert tax_on_100_001 == 8.51  # round half up behavior
```

**Why this is a test problem:**
- The spec says "round half up"
- The agent implemented round half up
- The test is checking for floor behavior
- The test is wrong, not the implementation

**The fix:**
Update the test, not the code.

```python
Before:
assert tax_on_100_001 == 8.50  # wrong; expects floor

After:
assert tax_on_100_001 == 8.51  # correct; round half up
```

#### Example 2: Test Assumes Implementation Detail

**Spec:**
> "Retrieve the user's recent orders. Return them sorted by date, most recent first."

**What the agent built:**
```python
orders = db.query(Order).filter(Order.user_id == user_id).order_by(Order.created_at.desc())
```

**Test expects:**
```python
assert orders[0].id == expected_first_order  # expects specific order ID
```

**Problem:**
If two orders have the exact same created_at timestamp, the sort order is undefined. The test may pass or fail depending on database implementation or row insertion order.

**Why this is a test problem:**
- The spec says "sort by date, most recent first"
- The agent implemented that correctly
- The test is assuming a specific behavior when timestamps are identical
- The test is too brittle

**The fix:**
Make the test more robust by either:
1. Ensuring test data has distinct timestamps
2. Using a secondary sort key (e.g., id) to break ties
3. Testing the ordering relationship, not specific order IDs

---

### Category 4: Design Gap (The Hardest to Detect and Most Important for Growth)

**Definition:** The spec was precise about what was stated, but failed to address something that should have been obvious. The agent built what was asked for, but missed something important that wasn't explicitly mentioned.

This is different from spec ambiguity—it's not ambiguous, it's missing.

**The key signal:** The implementation is "correct" according to the spec, but it's obviously incomplete.

#### Example 1: No Error Handling

**Spec (as written):**
> "When user clicks 'save order,' validate all fields. If validation passes, save the order to the database."

**What the agent built:**
> Validates; if valid, calls db.save(); returns success.

**What's missing:**
> Database call can fail (network error, permission denied, duplicate key). The spec didn't say what to do if db.save() fails.

**Why this is a design gap (not ambiguity):**
- The spec was clear about the happy path
- The spec was silent on failure modes
- A production system obviously needs error handling
- But the spec didn't explicitly require it

#### Example 2: No Concurrency Control

**Spec (as written):**
> "Create an assignment between a nurse and a shift."

**What the agent built:**
> Creates a record in the assignments table.

**What's missing:**
> Two simultaneous requests create two assignments for the same nurse/shift. Spec didn't say this is forbidden, but in practice it should be.

**Why this is a design gap:**
- The spec didn't mention race conditions
- The spec didn't say "prevent duplicate assignments"
- But a real system needs this constraint

#### Example 3: No Observability

**Spec (as written):**
> "Process payment through the payment gateway."

**What the agent built:**
> Calls payment gateway API; returns success/failure.

**What's missing:**
> No logging. If payment fails, there's no audit trail of what went wrong.

**Why this is a design gap:**
- The spec said "process payment"
- It didn't say "log this"
- But compliance and debugging obviously require it

---

## Diagnostic Signals: How to Tell Which Category You're In

### Diagnosis Decision Tree

```
Question 1: Does the agent's implementation match the spec as written?

YES → Question 2: Does the implementation match your intent?
      YES → PASS (no problem)
      NO → Category 1 (Spec Ambiguity)
            Fix: Rewrite the spec

NO → Question 2: Is the agent's implementation valid under any reasonable interpretation?
     YES → Question 3: Is the difference meaningful (does it affect correctness)?
           YES → Category 1 (Spec Ambiguity)
                 Fix: Clarify the spec
           NO → ACCEPTABLE VARIATION (not a defect)
                 The builder's choice differs from the spec's literal wording but is
                 valid and does not affect correctness.
                 Action: Note the variation. Optionally update the spec to match
                 the builder's choice if it is clearer or more conventional.
                 Do not re-prompt — this is not an error.
     NO → Question 3: Does the spec address this scenario?
          YES → Category 2 (Builder Misread)
                Fix: Re-prompt
          NO → Category 4 (Design Gap)
               Fix: Add to spec explicitly — do not leave it as an implied "best practice"
```

### Signals for Each Category

#### Spec Ambiguity Signals
- The agent's code is well-written and logically consistent
- The agent's choice is defensible under the spec
- You have to trace through the code to see why it doesn't match your intent
- Two different people reading the spec might interpret it differently
- The spec uses words like "appropriate," "valid," "reasonable," "handle"

#### Builder Misread Signals
- The agent's code contradicts an explicit statement in the spec
- A sentence in the spec directly refutes the agent's implementation
- The agent missed a required constraint or field
- The agent used a wrong default value
- The error is something you'd catch in a code review: "wait, did you read the part about...?"

#### Test Problem Signals
- The code is correct per the spec
- The test checks for a specific value that's implementation-dependent
- The test makes assumptions not stated in the spec (e.g., sort order on ties)
- The agent's logic is sound, but the test data or assertions are wrong

#### Design Gap Signals
- The spec is clear, but it's missing an entire category (error handling, concurrency, observability)
- The agent built exactly what was asked for, but it's obviously incomplete
- A production system obviously needs X, but the spec doesn't mention X
- The gap is something that's true across most systems (error handling, logging, retry logic)

#### Acceptable Variation Signals
- The builder's code works correctly
- The difference is cosmetic, stylistic, or involves an equivalent technical choice (e.g. HTTP 422 vs 400 for validation errors, a different but equivalent date format, a renamed variable that preserves semantics)
- A reasonable person reading the spec could justify the builder's choice
- Changing the implementation back to match the spec's literal wording would not improve correctness, performance, or maintainability
- The difference would not confuse a future reader of the code

---

## Response Templates: What to Do for Each Category

### If It's Spec Ambiguity

**What to change:** The spec

**Process:**
1. Rewrite the ambiguous statement to be precise
2. Add examples if the statement is complex
3. List all possible interpretations; clarify which one is correct
4. If needed, add acceptance criteria ("must pass this test")
5. Re-run the agent with the updated spec

**Example fix script:**
```markdown
I've identified a spec ambiguity. The original statement:
"Validate that the customer's address is valid"

Could mean:
A) Check that all address fields are present and non-empty
B) Verify the address against a database (USPS, OpenAddress, etc.)
C) Geocode the address to lat/long

I intended (B). Please revise the spec to clarify this. The new statement should include:
- The specific validation method (USPS API)
- What counts as success/failure
- How to handle failures (reject, escalate, log)
```

### If It's Builder Misread

**What to change:** Re-prompt the agent (don't change the spec)

**Process:**
1. Extract the relevant spec section
2. Highlight the statement that the agent missed
3. Show the agent what it built vs. what the spec requires
4. Give the agent the specific code change needed

**Example re-prompt:**
```
The spec says:
"Orders over $5,000 require manager approval before payment is processed. 
Do NOT process payment until approval is received."

Your code processes payment immediately for all orders. This violates the spec.

Please revise:
1. When order total > $5,000:
   - Set order.status = PENDING_APPROVAL
   - Do not call the payment API
   - Send an email to the manager with approval link

2. When manager approves:
   - Set order.status = APPROVED
   - Call the payment API
   - Log the approval with timestamp and manager ID

3. Reject any attempt to process payment if status != APPROVED
```

### If It's a Test Problem

**What to change:** The test (not the code, not the spec)

**Process:**
1. Verify that the implementation matches the spec
2. Verify that the implementation is logically correct
3. Fix the test to match the spec and implementation
4. Re-run tests

**Example:**
```
The spec says: "Sort orders by creation date, most recent first."
The code does: ORDER BY created_at DESC
The test expects: orders[0].id == '12345' (brittle; depends on data)

The test is wrong because it assumes a specific ID when multiple orders
could have the same created_at. Fix the test:

Before:
assert orders[0].id == expected_id

After:
assert orders[0].created_at >= orders[1].created_at
assert all(orders[i].created_at >= orders[i+1].created_at for i in range(len(orders)-1))
```

### If It's a Design Gap

**What to change:** Update the spec with the missing requirement

**Process:**
1. Identify the missing category (error handling, concurrency, observability, etc.)
2. Add it to the spec explicitly
3. Re-prompt the agent with the updated spec
4. Do not accept the gap as an "implied best practice" — AI coding agents do not reliably infer best practices from context. If it matters enough to notice, it matters enough to specify.

**Example (update spec):**
```
Original spec section:
"When user saves an order, validate all fields and save to database."

Updated spec section:
"When user saves an order:
1. Validate all fields
2. If validation fails, return error with details
3. Save to database
4. If save fails (network error, constraint violation, etc.):
   - Log the error with order_id, timestamp, error_message
   - Return error to user: 'Order could not be saved. Please try again.'
   - Alert ops if database is consistently failing
5. On success, return {success: true, order_id: ..., created_at: ...}"
```

---

## Reading Build/Test Signals Critically

### Don't Assume the Builder is Wrong

When you see output that doesn't match expectations:
- Don't immediately blame the agent
- Read the spec; does it actually require what you expected?
- Read the agent's code; is it logically wrong, or just interpreted differently?
- If the code is defensible under the spec, the spec is incomplete, not the code

### Don't Assume the Spec is Right

- Specs are written by humans and are often incomplete or ambiguous
- Just because something is in the spec doesn't mean it was thought through
- Design gaps are common (missing error handling, missing concurrency control)
- Be willing to update the spec when the agent surfaces a missing requirement

### Diagnose Before Acting

- Take 5 minutes to classify the failure
- Is it spec ambiguity? Don't re-prompt; rewrite the spec
- Is it builder misread? Re-prompt with the relevant section highlighted
- Is it test problem? Fix the test
- Is it design gap? Update the spec — every gap you specify now prevents a build failure later

### Use Spec Updates as Learning

Every time you find spec ambiguity or a design gap, update the spec. Over time, your specs become more complete and production-ready. Future builds from the updated spec will be better.

---

## Example Workflow: Full Diagnosis

**Scenario:** Agent built a feature. Tests fail. You're frustrated.

**Step 1: Read the Failure**
```
Test: test_order_invalid_address
Expected: Order rejected with error "Address not found"
Actual: Order accepted; address field set to empty string
```

**Step 2: Check the Spec**
Spec says: "Validate address is valid before processing."

**Step 3: Read the Code**
Agent checks: if address not None and address != "", then valid.

**Step 4: Diagnose**
- Spec says "address is valid"
- Agent interpreted valid = "not empty"
- You intended valid = "geocoded in USPS"
- This is spec ambiguity (not builder error)
- The agent's interpretation is defensible

**Step 5: Fix Appropriately**
Update the spec (don't re-prompt):

```markdown
Before:
"Validate address is valid before processing."

After:
"Before processing, geocode the address using the USPS Address Validation API:
- If geocoding succeeds (returns a match), address is valid; proceed
- If geocoding fails (no match found), address is invalid; reject with error
- If API timeout (> 5s), escalate to human review (do not auto-reject)

Example valid address: '123 Main St, Springfield, IL 62701' → geocodes to (39.7817, -89.6501)
Example invalid address: '999 Fake Lane, Nowhere' → geocoding returns no match"
```

**Step 6: Re-run**
Give the agent the updated spec; ask it to revise.

Result: Fewer clarifying questions, better builds, faster delivery.



# Enriched Practice Scenarios — Week 1 Pool, Re-Usable for Week 2 ATX Practice

These scenarios extend the 7-scenario pool defined in `README-Participants-Week1-Scenarios.md` with Week 2-grade texture: named companies, multi-stream decomposition, volumes and handling times, tooling sketches, and named stakeholders. Each scenario can support a Cognitive Load Map, Delegation Suitability Matrix, Volume × Value analysis, Agent Purpose Document, and System/Data Inventory.

---

## A note on what this document contains — and what it deliberately doesn't

The brief below is your **starting context**. Like a real client engagement, the named stakeholder knows things this document doesn't tell you. **Eliciting what's not in the brief is the Week 2 skill.** This document gives you enough to start; it deliberately does not give you everything you need to finish.

Each scenario also includes **3 sample artefacts** — fragments of how the work actually happens (calls, emails, system extracts, sticky-note margins). They exist so your "lived work" claims are grounded in evidence rather than narration. Mine them.

### How elicitation actually happens during Week 2

Coaches cannot run 1:1 30-minute role-play sessions with every participant for every scenario — that would be ~6+ hours per coach for one round of one scenario. Elicitation is therefore multi-channel:

1. **AI as your primary stakeholder proxy.** Feed the scenario brief below into Claude / Dial / Cursor with a prompt like: *"You are [stakeholder name]. Role-play in character given **only** the information in this brief. Do not volunteer information you weren't asked about. Hedge or change topic if a question would force you to invent. Push back on generic questions."* This is your unlimited practice surface. The AI's hedging, non-answers, and generic deflections are real elicitation pressure — they're how a partial-information stakeholder behaves under questioning. Sharpen your questions until the AI gives you signal.

2. **Coach during the Wednesday squad mid-week checkpoint** (~30–45 min per squad). Your coach plays the stakeholder for the squad. Each participant gets to ask 1–2 questions; the squad listens to all questions. Bring questions you could not crack with the AI alone. The coach has access to deeper context than the brief reveals — they reveal it selectively in response to sharp questions.

3. **Coach office hours** (shared, ~1 hour per week). Borderline cases and design-impacting unknowns. Office hours are scarce; don't burn them on questions answerable by AI.

The scarce coach resource (channels 2 and 3) reveals what the AI can't — the deeper layer of stakeholder context that lives in coach-only material. **Use AI for breadth; use coach time for depth on questions that surface from your AI practice.**

If you find yourself producing a Cognitive Load Map purely from the brief without referencing artefacts or elicited material from any channel, you are skipping the work.

---

## What Gate 2 signals these scenarios practice

Gate 2 grades seven deliverables. These enriched scenarios give you practice surface for five of them directly, and for two judgment signals that determine pass/fail at the margin.

| Gate 2 deliverable / signal | How these scenarios support practice |
|---|---|
| Cognitive Load Map | Work-stream decomposition + artefacts give you raw material to decompose. |
| Delegation Suitability Matrix | Lived-vs-documented tensions in the artefacts force defensible delegation reasoning. |
| Volume × Value Analysis | Volumes and handling times in the brief give you the V × V data. |
| Agent Purpose Document | Stakeholder context + system constraints shape the agent's purpose and autonomy boundaries. |
| System/Data Inventory | Tooling sketch + artefact-level system references (filenames, batch windows, manual workarounds) give the inventory's substance. |
| **Discovery Questions (#6)** | The "What you're expected to elicit" list in each scenario is the **seed** for your Discovery Questions deliverable. Your job is to shape those seeds into questions whose answers would *materially change your design* — that's the Gate 2 quality bar, not restating the seeds. |
| **Assumptions discipline** | The brief and artefacts are partial by design. Every inference you make — about volumes the brief doesn't state, stakeholder priorities not yet surfaced through coach role-play, system behaviours implied by an artefact — is an assumption. **Mark each as one, with explicit confidence levels.** Unmarked inferences read as bluffing. |
| CLAUDE.md | Workflow-level, not scenario-specific. See `claude-md-examples-guide.md`. |

Discovery Question quality and Assumption honesty are two of the seven Gate 2 rubric criteria — and the two where domain-naïve participants most often distinguish themselves. But they are **two of seven, not the whole rubric.** The Gate 2 rubric also weights the **professional quality of your deliverables** (clarity, organisation, readability) and **evidence of effective AI use across the week** (your CLAUDE.md, your build-loop diagnosis, your iterative refinement, the trail of how you got from blank page to submission). Strong work across all dimensions wins the gate; over-investing in two of them while neglecting the others doesn't compensate.

---

## Scenario 1 (enriched) — HR Onboarding Coordination

*Original brief in `README-Participants-Week1-Scenarios.md` § Scenario 1.*

### The company

**Aldridge & Sykes** — Manchester-headquartered regional professional services firm (UK). 1,200 employees across audit, tax, and consulting; offices in Manchester, Leeds, Birmingham, and a small Dublin team. ~85% FTE, ~15% contractors / secondments / rehires. 220+ hires/year, with strong growth in the consulting division.

### The function

3-person HR Ops team supporting all hires across the firm: an HR Ops Lead and 2 HR Coordinators.

### The four work streams

- **New-hire system & access setup** (~190/yr; effective handling ~3 hrs/case spread across 2 weeks). Workday record creation, IT requests, badge ordering, payroll setup, building access.
- **Compliance training assignment & tracking** (~220/yr; ~45 min/case for assignment plus chasing). Choosing the right LMS path based on role, country (UK vs Republic of Ireland), prior employment certifications.
- **Buddy matching & welcome cadence** (~220/yr; ~30 min initial + ~60 min across the first 30 days). Buddy assignment, 30-day check-in scheduling, welcome materials, manager handoff.
- **Edge-case resolution** (~30–50/yr; ~4 hrs/case but unpredictable). Late right-to-work checks (Home Office share-code / passport verification), expired visa work permits, missing reference checks, contractor-to-FTE conversions, rehires with frozen records.

### Tooling sketch

- **Workday** (core HR, modern, REST APIs available)
- **ServiceNow** (IT requests, robust auto-routing)
- **Saba LMS** (compliance training, no API)
- **SharePoint** (onboarding doc library)
- **Outlook** (most stakeholder communication)

### Stakeholder

**Priya Aggarwal**, HR Ops Lead. Recently asked by the CFO to "look at AI options" after onboarding delays surfaced as a complaint from the consulting division.

### What you're expected to elicit through the week

You do not have the full picture. Use your elicitation channels (AI proxy primarily; coach at squad checkpoint / office hours for what AI can't crack) to surface:

- What automation has been tried at Aldridge & Sykes before, and what happened?
- How does the team's actual practice differ from the documented onboarding SOP?
- What tools does Priya rely on that aren't in the system list above?
- What does she fear about an AI-driven approach?
- Where do contractors, secondments, and rehires fit in real practice — not just on paper?

### Sample artefacts

#### Artefact 1.1 — Email thread, delayed laptop

*Subject: RE: RE: RE: New consultant Tom Reeves — Day 5 with no laptop. Between Mike Tehrani (Consulting Director's PA) and Priya Aggarwal (HR Ops Lead). 5 messages over 5 days.*

**Day 1, 09:14 — Mike → Priya:**
> "Morning Priya — Tom Reeves started Monday, the senior consulting hire from the Deloitte poach. He's been here three days and hasn't received his laptop. Anyone in your team handling this? Mike."

**Day 1, 16:48 — Priya → Mike:**
> "Sorry Mike — checking now. ServiceNow ticket #INC-44102 is open, sitting with IT for hardware allocation. Will chase. P."

**Day 3, 11:02 — Mike → Priya:**
> "Hi Priya, status? It's Wednesday now, Tom's on a loaner from reception that security need back tomorrow. The director is not happy."

**Day 3, 15:30 — Priya → Mike:**
> "Reset the ticket priority and pinged IT directly. ServiceNow ETA tomorrow. Apologies for the delay — the consulting laptop spec changed last quarter and the auto-routing didn't pick it up."

**Day 5, 08:45 — Mike → Priya:**
> "Still nothing. The director has emailed the CFO. Please escalate."

#### Artefact 1.2 — Master Tracker excerpt

*Selected row from Priya's "Onboarding Master Tracker" (Excel, OneDrive). Some hidden columns un-hidden for this excerpt.*

| Hire | Start | Type | Workday status | Visible status | (hidden) Notes | (hidden) Risk flag | (hidden) Buddy override |
|---|---|---|---|---|---|---|---|
| Tom Reeves | 14.10 | FTE | Active | Pending IT — laptop | Director's hire from Deloitte; sensitive about onboarding speed | Amber — laptop ETA missed | Paired with Sarah J (peer level), not Anna (rule says senior pair) |
| Maria Costa | 14.10 | Contractor → FTE Q1 | Active (FTE record only) | On track | Originally contractor June; FTE conversion record didn't pull contractor compliance history | Green | Default rule |
| James O'Connor | 21.10 | Returning hire | Pending Workday reactivation | On hold | Was contractor 2022; old record frozen, IT thinks duplicate | Red — start delayed | n/a until live |

*Workday is the "system of record" but Priya updates the tracker first and refreshes Workday end-of-week.*

#### Artefact 1.3 — Compliance Training Routing Flowchart fragment

*From SharePoint > HR Ops > Onboarding > "Compliance Training Routing v4.2" (last revised October 2023).*

```
[Hire Type?] → [FTE]                    → Path A (Standard FTE Pack)
            → [Contractor]              → Path B (Reduced — see below)
            → [Secondment]              → Path C (Client-specific)

[Path B — Contractor]
  ├─ Role code = CONS-A,B,C  → assign 6-module compliance pack
  ├─ Role code = CONS-D       → assign 4-module compliance pack
  └─ Role code = TEMP-EXT     → no assignment (out of scope)
```

*Footnote pencilled on the printed copy on Priya's desk: "TEMP-EXT retired 2024-Q1 — these now route as CONS-D. Update flowchart sometime."*

---

## Scenario 2 (enriched) — Vendor Contract Clause Review

*Original brief in `README-Participants-Week1-Scenarios.md` § Scenario 2.*

### The company

**Helix Workforce Software** — UK-based mid-size B2B SaaS (London + Bristol offices, ~480 employees, ARR £42M, growing 25% YoY). Sells workforce-planning software to large UK and EU enterprises (banks, retailers, NHS trusts). Vendor contracts arrive at high volume from prospects and renewals because every customer's procurement team has its own paper.

### The function

5-person Legal & Commercial team: General Counsel, 3 Commercial Lawyers (mid-level, 3–6 yrs), 1 Paralegal (Tom).

### The four work streams

- **First-pass clause classification** (~300 contracts/quarter; ~25 min/case). Triaging an inbound contract, classifying each major clause against the playbook (liability cap / DPA / termination / IP / SLA / governing law / indemnity).
- **Standard-deviation redlining** (~60/quarter; ~45 min/case). Negotiable deviations the paralegal can redline against the playbook without escalation.
- **Escalated clause review** (~30/quarter; ~90 min/case). A senior lawyer reviews unusual clauses, frames a counteroffer position, drafts the redline.
- **Counteroffer drafting & sign-off** (~90/quarter; ~30 min/case). Drafting the response to procurement, named-lawyer sign-off, sending out.

### Tooling sketch

- **Ironclad** (CLM, modern SaaS, REST APIs)
- **Microsoft Word + Track Changes** (where redlining happens) and **SharePoint** (storage)
- **Salesforce** (sales pipeline; procurement requests for new contracts come in here)
- **Outlook** (vendor procurement teams send their paper here)
- **Internal "playbook" SharePoint page** (position statements per clause type)

### Stakeholder

**Amelia Forsythe**, General Counsel, 12 years at Helix. Hard rule: no counteroffer leaves Legal's queue without a named lawyer's sign-off on the specific clauses being negotiated. The CRO is pressuring Legal to halve contract turnaround (currently 4–6 days) to support enterprise sales targets.

### What you're expected to elicit through the week

Use your elicitation channels (AI proxy primarily; coach at squad checkpoint / office hours for what AI can't crack) to surface:

- Why the named-lawyer-sign-off rule exists, and what specifically would break if it were relaxed.
- What recent regulatory changes (e.g., DPDI Act updates) are or aren't reflected in the playbook.
- How the paralegal actually triages cases day-to-day vs how the playbook describes triage.
- Where in the workflow shortcuts already exist that aren't in the SOP.
- What Amelia fears about AI-driven contract review — what specific failure mode would damage her position.

### Sample artefacts

#### Artefact 2.1 — Inbound clause excerpt with paralegal annotations

*Excerpts from a vendor MSA inbound from VendorCo Ltd (sales-tools procurement). Tom's margin notes captured during first-pass review.*

**Section 7.3 — Limitation of Liability**

> "Notwithstanding any other provision of this Agreement, neither party shall be liable to the other for any indirect, incidental, consequential, special, or punitive damages, regardless of the form of action, whether in contract, tort, or otherwise, even if advised of the possibility of such damages. The total aggregate liability of either party arising from this Agreement shall not exceed the lesser of (a) the fees paid by Customer in the six (6) months preceding the event giving rise to liability or (b) £50,000."

*[Tom's margin note: "Cap is below playbook minimum (12 months / £250k for enterprise). FLAG — but the term is borderline negotiable, not escalation. Will redline to playbook position."]*

**Section 11.2 — Data Processing Addendum**

> "The parties acknowledge that Customer's data may be processed in jurisdictions outside the United Kingdom. Vendor agrees to comply with applicable data protection laws including the UK GDPR and the Data Protection Act 2018."

*[Tom's margin note: "DPDI updates aren't reflected — playbook is stale on this. Honestly not sure if this needs escalation. Will ask Sarah."]*

**Section 14.1 — Termination for Convenience**

> "Either party may terminate this Agreement upon ninety (90) days' written notice without cause."

*[Tom's margin note: "Ours is 30 days for our paper, 90 for theirs. Routine — accept."]*

#### Artefact 2.2 — Vendor procurement insists on email-only redline

*Subject: VendorCo MSA — please return all redlines via this thread, our system can't accept SharePoint links.*

**Linda Carrington (VendorCo Procurement) → Tom Reilly (Helix Legal), Day 1:**
> "Hi Tom — sorry but our procurement workflow tool only accepts attachments via email. Please return the redlined Word doc as an attachment to this thread; do not send a SharePoint link as I won't be able to open it. We aim to turn around in-house review within 5 business days. Linda."

**Tom internal forwarding to Amelia, Day 1:**
> "FYI — VendorCo can't take our SharePoint link. I'll attach the redline directly. This is the third vendor this quarter who has the same issue; just flagging. Tom."

#### Artefact 2.3 — Playbook DPA section with sticky note

*From SharePoint > Legal > Contract Playbook > "Position Statements v3.4" (last revised 9 months ago).*

> **Section 12 — Data Processing Addendum (DPA)**
>
> **Position:** "We accept the standard UK GDPR / Data Protection Act 2018 DPA template provided in Annex C of this playbook. Vendors proposing materially different DPA terms should be redirected to Annex C; if they refuse, escalate to GC.
>
> **Standard clauses to verify:**
> - Sub-processor list disclosure
> - Data residency (UK/EEA preferred)
> - Breach notification SLA (≤72 hours)
> - SCC fallback clause for data leaving the UK"

*[Sticky note attached on the printed copy on Amelia's desk: "DPDI Act updates landed Q1 — need to add new sections re: legitimate interests test and data subject access changes. Talked about this with Sarah in March, never got round to it. — A."]*

---

## Scenario 3 (enriched) — Retail Returns Disposition

*Original brief in `README-Participants-Week1-Scenarios.md` § Scenario 3.*

### The company

**Heron Apparel** — UK-headquartered mid-size apparel retailer (Reading HQ). 60 stores across UK, Republic of Ireland, and the Netherlands, plus a direct online channel. ~£280M annual revenue, growing 8% YoY but with margin compression from rising return rates.

### The function

Central returns facility (Reading, single location, two shifts). 12 returns processors handle everything that comes back to the warehouse. **Lara Bekova** is the VP Operations who owns the function.

### The four work streams

- **Reason-code classification** (~4,500/wk inbound; ~3 min/item). Look at the return + customer's stated reason; classify into 5 codes (defective / didn't fit / changed mind / wrong item / suspected fraud).
- **Condition inspection** (~4,500/wk; ~2 min/item). Visual inspection: tags, signs of wear, damage.
- **Disposition routing** (~4,500/wk; ~1.5 min/item). Restock as new / discount to outlet / refurbish / donate / destroy.
- **Suspected-fraud workup** (~150/wk current — 40% of suspected-fraud cases caught; ~225/wk target; ~15 min/case). Cross-reference customer history, look at order patterns, decide whether to flag for the customer service team.

### Tooling sketch

- **NetSuite** (ERP + WMS, modern, REST APIs)
- **Shopify Plus** (online channel, REST APIs)
- **In-house "ReturnsPanel"** (Java backend, AWS, custom web app — what processors actually use at the bench)
- **Stripe Radar** (payment fraud signals, referenced manually for fraud workup)
- **SharePoint + Excel** (disposition policy docs)

### Stakeholder

**Lara Bekova**, VP Operations, 18 months in the role. Under direct margin pressure from the CFO (4% returns-cost recovery target over 12 months). Receptive to a phased AI approach with measurable savings per phase.

### What you're expected to elicit through the week

Use your elicitation channels (AI proxy primarily; coach at squad checkpoint / office hours for what AI can't crack) to surface:

- What automation projects have been tried at Heron, and what was learned from each?
- Where do processors apply tribal-knowledge overrides that aren't in the disposition policy?
- How does the suspected-fraud routing actually work in practice vs how the policy describes it?
- What constraints govern "destroy" disposition decisions — are there charity or sustainability angles?
- What would a phase-one AI deployment have to demonstrate before Lara would commit to phase two?

### Sample artefacts

#### Artefact 3.1 — ReturnsPanel processor session note

*Free-text "notes" field captured by processor Sam W. on a single returned item. Item arrived warehouse 14.10, processed 16.10.*

> "Item: Marsh Bay knit jumper, navy, M. Customer reason: defective. Order #SO-44712.
>
> Inspected: tag still on, no obvious damage. Marsh Bay always have seam issues at the shoulder so I checked there — yes, slight pull on the left shoulder where it joins the sleeve. Not visible at first glance. Customer right to return.
>
> Disposition: outlet (not new restock — Marsh Bay seam is structural, will reappear after one wash even if fixed). Have flagged customer's account in my fraud sheet — second Marsh Bay return from this customer in 6 weeks. Not fraud yet but watching.
>
> Sam"

#### Artefact 3.2 — Customer service ticket, disputed disposition

*Ticket #CST-9931, submitted via Heron's web form 21.10.*

> **Subject: Refund denied unfairly**
>
> "I returned a Heron Apparel coat (order SO-39988, returned 14.10) within the 30-day window. Tags attached. Used once. The disposition email today says 'restock denied due to condition; partial refund applied (£42 of £85 paid).' I was not informed there was a condition issue at point of return. I'd like to know specifically what the issue was and dispute the partial refund.
>
> J. Patel"

*[Internal flag attached by Heron Customer Service: "Processor was Sam W. — disposition note mentions 'slight wear on inner lining, hard to spot' but customer was not notified of the inspection finding before partial refund was applied. Lara, please advise — full refund and move on, or stand by Sam's call? Third one like this in two weeks."]*

#### Artefact 3.3 — Disposition policy with sticky note

*From SharePoint > Operations > Returns > "Disposition Policy v2.1" (last updated 18 months ago, March).*

> **Section 4 — Suspected Fraud Workup**
>
> "When a returns processor identifies a suspected-fraud case, route to the Fraud Review Queue (NetSuite custom queue 'FRAUD_PENDING'). The Fraud Review team will:
> 1. Cross-reference customer order history and prior returns
> 2. Apply the Fraud Screening Matrix (Appendix C)
> 3. Decide within 3 business days: confirm fraud, dismiss, or request more evidence."

*[Sticky note attached to the policy binder in Lara's office, in her handwriting: "Fraud Review team is one part-timer (Maya, Tue/Thu). 3-day SLA is fiction — actually 7–10 days. Matrix in Appendix C is from 2022, missing newer fraud patterns (multi-account same delivery address, etc.). Needs full revisit but no slack to do it. — L, June."]*

---

## Scenario 4 (enriched) — Community Content Moderation

*Original brief in `README-Participants-Week1-Scenarios.md` § Scenario 4.*

### The platform

**MiniBase** — UK-incorporated tabletop-miniature hobbyist community platform (~180K active users, mostly UK / Western Europe / North America, with smaller bases in Japan and Australia). 12K posts/day across 14 sub-forums plus a gallery section. Revenue ~£1.4M/yr from premium memberships, gallery commissions, and sponsored content from miniature manufacturers.

### The function

Hybrid moderation team: 8 volunteer moderators (US, UK, Germany, Australia, Japan — covering time zones) + 2 paid staff (the Community Manager and a Senior Moderator).

### The four work streams (queue + IP)

Of the ~12K daily posts, the community is largely self-regulating — most pass without any moderator attention. About **12.5% of posts (~1,500/day) enter the moderation queue** via user flags, automated detection, or moderator sampling.

- **Routine spam / clear-violation removal** (~1,080/day; ~30 sec/case; ~72% of the queue). Obvious spam, off-topic, miscategorised posts.
- **Grey-zone case review** (~360/day; ~5 min/case; ~24% of the queue, matching the original brief's "3% of all posts sit in genuine grey zones"). Hobbyist critique that reads harsh, commercial posts from long-standing community members, regional cultural-reference disputes, ambiguous self-promotion.
- **User dispute appeals** (~60/day; ~8 min/case; ~4% of the queue, fed by prior moderation actions).
- **IP-claim resolution** (~3–5/wk; ~30 min/case + escalation). Separate inbound channel — sculptors claiming copyright over user uploads, manufacturers asserting trademark on miniature designs.

*Total moderator effort ≈ 47 hours/day across the 10-person team; the team is at capacity.*

### Tooling sketch

- **Discourse** (forum platform, self-hosted on AWS, REST APIs)
- **In-house gallery** (Rails app, custom; limited API surface)
- **Stripe** (premium memberships and gallery commissions)
- **Discord** (volunteer moderator coordination)
- **Google Sheets** (Community Manager's tracker)
- **Email** (IP-claim correspondence; legal record-keeping)

### Stakeholder

**Tomasz "Tom" Włodarczyk**, Community Manager (paid, Warsaw-based, ex-volunteer moderator promoted). Brief from the founder: "False positives are survivable; one viral false negative is existential."

### What you're expected to elicit through the week

Use your elicitation channels (AI proxy primarily; coach at squad checkpoint / office hours for what AI can't crack) to surface:

- What previous moderation incidents have shaped Tom's risk tolerance?
- Where do sub-forum-specific norms diverge from the global 14-page policy?
- How are IP claims actually triaged in practice — by whom, against what criteria?
- Where do volunteer moderators disagree, and what happens when they do?
- What sponsorship / commercial dynamics constrain content decisions in ways the policy doesn't acknowledge?

### Sample artefacts

#### Artefact 4.1 — A grey-zone post

*Post in the "Painting Critique" sub-forum, 18.10. Reported by 4 users; queued for moderator review.*

**Original post by user @greenwingmolar in critique thread "Help me figure out what's wrong with my Imperial Knight":**
> "Honestly mate, your highlights are gone, your edges are blurry, the freehand is wonky, and the basing looks like you used cat litter without thinking about colour. The OSL is the only thing saving this from being a beginner Reddit post. If you're entering this in Golden Demon you'll get DQ'd at the table. Fix the highlights first, then come back."

**Reactions on the post:**
- 12 ❤️
- 6 😐
- 4 reported as "harsh / harassment" (the trigger for moderator review)

*Original poster (@knightmodeller_v2) replied 90 minutes later: "thanks, that's actually really useful. cat litter ouch lol. will redo highlights."*

#### Artefact 4.2 — Discord thread between volunteer mods

*From the "#mod-decisions" channel on the MiniBase volunteer-mod Discord. Aki (Japan, painters sub) and Klaus (Germany, historical sub).*

> **Aki:** This @greenwingmolar critique post — 4 reports. Within painters norm or harassment?
>
> **Klaus:** I'd call it normal critique. The OP literally asked for help. The tone is sharp but the content is feedback.
>
> **Aki:** Yeah but the painters sub has the "no critique without invitation" thing — but this is a critique thread so invitation is implicit. I think it's fine, want a second opinion before I close the report.
>
> **Klaus:** That "no critique without invitation" is painters-sub-specific. Thread title is literally "help me figure out what's wrong" so OP invited it.
>
> **Aki:** OK closing as no action. Tom said before to be careful about harshness reports though, the 2024 thing.
>
> **Klaus:** That was the sponsor incident. Different. OP isn't a high-profile sculptor and the reply shows they took it well.
>
> **Aki:** Closing. Logging in Discourse as "no action — invited critique within sub norms."

#### Artefact 4.3 — Tom's "moderation patterns" Google Sheet

*Selected rows. Shared with the senior moderator only; not in the volunteer Discord.*

| User / topic | Pattern | Action default | Notes |
|---|---|---|---|
| @sculpturedragon | Established sculptor; recurring IP claims about user uploads | Tom personally reviews every IP claim from this account | After 2024 incident, full review every time |
| @vortex_minis | Sponsor account; commercial-content posts | Tom personally reviews; do not auto-flag as commercial-spam | THE 2024 SPONSOR — never get this wrong |
| Painters sub | "No critique without invitation" | Apply norm; flag posts that critique uninvited | Not in global policy; sub-forum-specific |
| Historical sub | More permissive on historically-charged imagery | Don't apply global "controversial imagery" rule strictly | Flag to Tom if uncertain |
| Japanese painters sub | English-language critiques sometimes read harsher than intended | Soft-warning before any removal action | Aki has flagged this; we're learning |
| @vintage_kitbasher | IP claims credibility unclear; small sculptor | Standard escalation, no fast-track | Watch for retaliatory reports |

---

## Scenario 5 (enriched) — Small-Clinic Patient Intake

*Original brief in `README-Participants-Week1-Scenarios.md` § Scenario 5.*

### The practice

**Westbridge Family Medicine** — 6-physician family medicine practice (US, mid-Atlantic suburb). Two locations 12 miles apart. ~180 patients/day across both sites: routine visits, chronic-disease management, urgent same-day appointments, pre-procedure screenings.

### The function

4-person front-desk intake team supporting both locations (typically 2 at each site, with cross-site rotation when one location is short-staffed). **Dana Velazquez**, RN-trained Practice Manager, oversees the function.

### The four work streams (per visit)

- **Insurance verification** (~180/day; ~3 min/case automated + ~5 min/case for the ~30% that fail auto-verify). Especially complex for self-pay or Medicaid managed-care patients.
- **Prior-authorisation check** (~25/day; ~12 min/case). For scheduled procedures, imaging, specialty referrals.
- **Pre-visit questionnaire & visit-reason triage** (~180/day; ~4 min/case). Routine vs urgent vs same-day classification.
- **Medication reconciliation & allergy-flag review** (~180/day; ~6 min/case). Pharmacy history review, allergy alerts, change flagging.

### Tooling sketch

- **athenahealth** (EHR, modern SaaS, REST APIs)
- **Availity** (insurance eligibility, separate REST-API tool)
- **DoseSpot** (pharmacy / medication reconciliation, integrated with athenahealth)
- **Phone + paper intake forms** (for patients without portal accounts)
- **Google Sheets** (Dana's PA chase list and flagged-patient tracker)

### Stakeholder

**Dana Velazquez**, Practice Manager, RN by background, 11 years at Westbridge. The senior physician has discovered three intake misses in the last quarter (all expired prior auths) and has asked her to "look at this AI thing the medical society keeps emailing about."

### Hard constraints (preserved from the original brief)

1. No clinical judgment by the agent.
2. Any contact with the stated visit reason must preserve a clear human escalation path.
3. HIPAA and state medical-records compliance is non-negotiable.

### What you're expected to elicit through the week

Use your elicitation channels (AI proxy primarily; coach at squad checkpoint / office hours for what AI can't crack) to surface:

- What happens when prior authorisations fail, and how does Dana actually chase them?
- Where does DoseSpot's medication reconciliation miss things in real practice?
- Which patient populations don't fit the standard intake flow, and how is the team accommodating them today?
- What HIPAA / malpractice insurance constraints govern AI usage at the practice?
- What's Dana's personal stake in this — what is she planning for beyond this project?

### Sample artefacts

#### Artefact 5.1 — Dana's PA chase list

*Selected rows from Dana's "PA chase list" Google Sheet. Shared with the front desk only.*

| Patient | Procedure | Insurer | Submitted | Standard SLA | My target chase | Status | Notes |
|---|---|---|---|---|---|---|---|
| MR (DOB 1962-03-14) | Cardiac stress test | Aetna | 18.10 | 5 days | Chase 23.10 | Approved 22.10 | Aetna fast this month, unusual |
| TJ (DOB 1989-07-22) | MRI right knee | UnitedHealthcare Choice | 16.10 | 5 days | Chase 22.10 | Pending | UHC Choice is always 6 days, sometimes 7; visit on 28.10 |
| RB (DOB 1955-11-02) | Colonoscopy | Medicaid Managed Care (Wellpath) | 11.10 | 5 days | Chase day 7 (18.10) | Denied — needs prior visit doc | Wellpath always denies first time on this — resubmit with the August visit note |
| KS (DOB 1976-04-09) | Specialty referral (rheum) | BCBS PPO | 14.10 | 3 days | Chase 19.10 | Approved 16.10 | Standard |
| DP (DOB 1944-12-01) | Cardiac echo | Medicare Advantage (Humana) | 19.10 | 5 days | Chase 26.10 | Pending | Humana always exactly 6 days; never 5 |

*[Footer note in Dana's hand: "Wellpath colonoscopy denial pattern — they want the prior visit note attached, never says so on the form. Standing rule: include with submission, save the resubmit cycle."]*

#### Artefact 5.2 — Physician portal note

*Note attached to patient TJ's chart by Dr. Westbridge after the visit on 28.10.*

> "Visit reason was MRI follow-up for right knee. Patient arrived expecting results review. PA for the MRI was still pending at visit time — see athenahealth ticker. Front desk did not flag this at check-in.
>
> Visit aborted at exam-room check; rescheduled for 04.11 once PA confirmed. Patient frustrated — 'this is the second time this has happened to me.' Please review with Dana.
>
> JW"

#### Artefact 5.3 — Patient phone call about a bill

*Phone call notes captured by front-desk staff (paraphrased; full call ~7 minutes).*

> Patient called about a bill received 22.10 for visit on 12.08 — $340 listed as 'self-pay portion, insurance not on file at date of service.'
>
> Patient (TJ): "I've been on Aetna for three years and I gave you my card every time. Why is this insurance-not-on-file?"
>
> Looked into athenahealth. Patient was actually verified as Aetna at the August visit, but the verification is dated 22.05 (last verified) and somehow when the claim was submitted, the system pulled the older record showing self-pay from 2022.
>
> Resolved: refiled the claim with the Aetna info; refund pending. Took 12 minutes including hold time with billing.
>
> *Front-desk note added to chart: "Patient verification refresh window > 6 months caused billing miss. We don't refresh for chronic patients on stable insurance — Dana said this is the third time. Need to discuss."*

---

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

## Scenario 7 (enriched) — Municipal Building Permit Screening

*Original brief in `README-Participants-Week1-Scenarios.md` § Scenario 7.*

### The city

**City of Brookfield** — US Mid-Atlantic suburb (~95K population). Mix of established residential (1930s–1960s housing stock with historic-district overlay), modern subdivisions, and small-scale infill development pressure. Permit volume up 35% over 5 years.

### The function

Building Department under City Public Works:

- **Marcus Trent**, Building Department Director (9 years).
- 18 plan reviewers (residential, commercial, structural specialists).
- 3 senior plans examiners (variances, historic district, unusual structures).
- 2 administrative staff handling intake and applicant communications.

### The four work streams

- **Intake & documentation completeness** (~5,800/yr; ~12 min/case).
- **Standard code compliance review** (~3,800/yr — the 65% routine; ~75 min/case). IBC + state amendments + ~40 pages of local amendments across zoning, fire, energy, accessibility.
- **Correctable-deficiency kickbacks** (~1,450/yr — the 25%; ~45 min/case to identify + write up).
- **Senior plans-examiner escalations** (~580/yr — the 10%; ~3.5 hrs/case). Variances, historic-district, unusual structural designs.

### Tooling sketch

- **Accela Civic Platform** (permit-management, modern, REST APIs)
- **GIS layers** (city GIS — zoning, flood, historic district, APIs available)
- **City SharePoint + scanned drawing archive** (some still on microfiche)
- **Bluebeam Revu** (markup software — what reviewers actually use)
- **Email** (most applicant communication)

### Hard constraint (preserved from the original brief)

**No permit decision — approval, rejection, or kickback — may be made without a named human plan reviewer attached to the record.** This is a City Council mandate and is non-negotiable.

### Stakeholder

**Marcus Trent**, Building Department Director. Under personal political pressure: the 19-day average time-to-first-review is a Council issue, and one Council member is publicly calling for outsourcing plan review to a private firm.

### What you're expected to elicit through the week

Use your elicitation channels (AI proxy primarily; coach at squad checkpoint / office hours for what AI can't crack) to surface:

- What previous process-improvement or automation pilots have been tried, and what happened?
- Where do reviewers' code interpretations diverge in ways the documentation doesn't capture?
- Which parts of the workflow live in email vs Accela vs Bluebeam vs reviewers' heads?
- What's Marcus's personal political risk profile — what failure mode would end his role?
- How does the GIS check actually fit into routine reviews vs how the SOP describes it?

### Sample artefacts

#### Artefact 7.1 — Returned-with-comments email (kickback)

*Email from plan reviewer Carlos Diaz to applicant architect Sarah O'Brien, 18.10. CC: City permit-intake@ (which routes to a generic inbox, not Accela).*

> "Hi Sarah,
>
> Reviewed the permit application for 1442 Linden Ave. Six items needing correction before I can move this forward:
>
> 1. Stair stringer dimensions on Sheet A-3.2 don't match the framing detail on S-2.1 — need consistent
> 2. Energy code: U-factor for the new windows on the south elevation shown as 0.32, but state amendment requires 0.30 max
> 3. Accessibility ramp slope calculated at 1:11.8 — code allows 1:12 max, this is over (just barely but over)
> 4. Smoke detector locations missing from the bedroom additions on the second floor
> 5. Lot setback diagram appears to use the older 1978 boundary — check current GIS, this lot was re-platted 2018
> 6. Structural drawings reference 2018 IBC; we're now on 2021 IBC + Brookfield amendments. Update references.
>
> Resubmit when ready.
>
> P.S. — I noticed the historic-district overlay edge runs through your front yard setback. You probably want Mariela to look at that before resubmitting; she has the historic-district experience in our office.
>
> Carlos D.
> Senior Plan Reviewer, City of Brookfield"

*[Note from Marcus, attached separately to the file: "Carlos's kickback didn't make it into Accela — he typed 'see email' in the comments field. Third time this month from Carlos. Need to discuss."]*

#### Artefact 7.2 — Marcus's "issues log" Excel

*Selected rows from Marcus's personal "Plan Review Inconsistencies" Excel — unshared, on his C: drive.*

| Issue | Reviewers diverge | Cases observed | Root cause | Status |
|---|---|---|---|---|
| Energy code U-factor for additions: state amendment vs. IECC 2021 | Carlos, James apply state amendment (0.30); Reagan, Patel apply IECC 2021 (0.32) | 14 in last quarter | State amendment issued mid-2024, not all reviewers caught the update | NEED TO RESOLVE — keep flagging |
| Setback measurement from face of structure vs. face of foundation | Mariela measures from foundation; rest from structure | 6 cases | Old-school habit from Mariela's previous city | DECISION: confirmed Mariela is correct per current code; rest of team needs retraining |
| Garage as habitable vs. accessory for ADU compliance | Reagan, James treat as accessory; Patel as habitable | 5 cases this year | 2023 zoning amendment ambiguity | NEEDS LEGAL REVIEW; not resolved |

*[Marcus's note at the bottom: "Haven't formalised any of these because each one creates extra retraining work and I don't have the slack. They keep biting us though. Council member's 'inconsistency' complaint is partly about exactly this — he's heard from developers who got conflicting comments on similar projects."]*

#### Artefact 7.3 — Council member email

*Forwarded by the City Manager to Marcus. Original from Council Member Doris Aldrich, 11.10.*

> "Subject: Building Department turnaround — discussion at next session
>
> City Manager,
>
> I've heard now from three different builder-association members in two weeks about building department review times. The common complaint is the 19-day average, but a more specific concern is **inconsistency**: builders submitting similar projects to similar reviewers are getting different kinds of kickbacks.
>
> I'd like the next session to include a discussion of: (a) compression of average review time, (b) outsourcing options for routine permits — there are private firms advertising 5-day turnaround, (c) whether the inconsistency is a training issue, a code-amendment issue, or a staffing issue.
>
> Marcus should be ready to speak to all three at the public session 25.10.
>
> Doris."

---

## Closing note

If you reach Thursday's peer review with a Cognitive Load Map, Delegation Suitability Matrix, and Agent Purpose Document built only from this document — without coach-elicited material in your Assumptions log — you have skipped the central skill the week is testing. Use your coach.



