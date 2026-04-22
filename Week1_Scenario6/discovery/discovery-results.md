# Scenario 6 — Discovery Session Results

**Simulated interviewer:** FDE (Week 1 practice)
**Simulated client:** Dr. M., editor-in-chief — applied-statistics journal (role-played)
**Session format:** single 60-minute semi-structured interview
**Date:** 2026-04-21
**Simulation caveat:** this transcript is a role-played simulation produced for FDE Week 1 practice. No real client was interviewed. All client-side content is either [SCENARIO] (from the 5-line scenario text), [EDITOR STATED] (in-character position of the role-played editor), or [INFERRED] (plausible choice flagged as an educated guess).

## Opening context

The interviewer brought a one-page agenda of eleven priority-grouped questions, a goal of understanding the desk-review step well enough to decide whether and where agentic help would fit, and a promise that nothing said committed the journal.

Dr. M. was cautious but interested. They've been "hearing about AI for two years from everyone who wants to sell the journal something"; what got them to say yes was the framing — *what would help a desk-reviewing editor, not what would replace one.* They asked the transcript be shareable with the AEs and eventually publisher's legal.

## Q1 — False-accept budget

### The interviewer
> When you say the journal can't absorb a scandal — can you put a number on it? How many fundamentally-flawed papers slipped past desk last year, and what does "acceptable" look like in twelve months?

### Dr. M.
"Fundamentally flawed" is a spectrum. Papers a peer reviewer eventually flagged with a methodological problem we should have caught — maybe eight or ten last year out of six hundred past desk. Outright fabrication or plagiarism we missed entirely — one, maybe two.

The one I can tell you about was eighteen months ago. Plausible first read, clean writing. Two peer reviewers spent about twenty hours before one noticed the table-three statistics couldn't come from the described dataset. The data was synthesised. That reviewer declined my next three invitations, and I don't blame her. That's the failure I'm trying to avoid repeating, and the one the board would hear about.

Acceptable twelve months out: no more than one or two "should-have-caught" cases a year, and AEs feeling less rushed. I won't sign up to zero — zero is how you end up desk-rejecting the next prize-winning paper because you got nervous.

### Natural follow-up
> And desk-rejecting something that turned out to be important?

Less a number, more a memory. Three years ago I desk-rejected a paper I thought was a retread; it was picked up by a higher-ranked journal and won their best-paper prize. I kept the email. We don't follow up on what we reject, so I can't give you a rate — but it shapes how I think about any system that makes rejection easier.

### Structured extraction
- ~600 papers/year reach peer review (1,400 × 45%) — [SCENARIO] derivation / [INFERRED] split
- Current leakage: ~8–10 methodological misses + 1–2 outright fabrication/plagiarism per year — [INFERRED]
- 12-month target: ≤1–2 "should-have-caught" cases/year; zero-tolerance refused — [EDITOR STATED]
- Prize-paper anecdote anchors false-reject posture; fabrication anecdote cost ~20 reviewer-hours + one relationship — [EDITOR STATED]

### Surfaced-but-not-asked
- AE-missed vs. EIC-missed split on "should-have-caught" cases? Any log of where our desk-rejects go?

## Q2 — Confidentiality of pre-publication manuscripts

### The interviewer
> If a manuscript's text left your infrastructure and reached a third-party AI vendor — reaction? Approvals? Precedent?

### Dr. M.
Discomfort. Substantive: manuscripts are confidential by field norm; authors submit on the understanding that editors and chosen peer reviewers are the readers. Reputational: if it got out we were "feeding submissions to an AI," we'd have a small fire to put out.

Approval chain: publisher's legal, without question — I don't know whether our author contract allows it. Editorial board informed and probably signing off. AEs told before anything goes live. I wouldn't sign this off alone.

Precedent is partial. Our plagiarism screen already sends text to an external vendor, but that's a contracted, narrow-purpose service. A general-purpose AI vendor is different. My daughter mentioned some of these services train on the data you send; I don't know which. That's a question for your side or legal.

### Natural follow-up
> If a vendor contractually guaranteed no training, bounded retention, on-shore processing — does that change your answer?

It softens it; doesn't close it. I'd still want legal to read the contract and the board to be told. But yes — that's a different category from the consumer AI apps on my daughter's phone.

### Structured extraction
- Manuscripts confidential by field norm; editor will not unilaterally approve third-party AI processing — [EDITOR STATED]
- Approval chain: publisher's legal → editorial board → notify AEs — [EDITOR STATED]
- Plagiarism screen already sends text externally (narrow precedent) — [INFERRED]
- Contractual guarantees (no training, bounded retention, jurisdiction) soften but don't close the concern — [EDITOR STATED]

### Surfaced-but-not-asked
- What does the author contract say about third-party processing? What posture are peer journals accepting?

## Q3 — Adoption model

### The interviewer
> Three options. (A) AI recommends + rationale; you sign off or override every paper. (B) AI decides autonomously when confident; you see only uncertain ones. (C) AI triages only; you still read everything. Which would you sign?

### Dr. M.
(A), without much hesitation. (B) is out because of the prize paper — if that had been autonomously rejected I'd never have seen it, and never known I needed to. The false-reject cost on borderline papers is too asymmetric to outsource the signature.

(C) is tempting on lowest-risk grounds but doesn't move the needle on eleven weeks. If we're still reading every paper end-to-end, all the AI has saved is "which one first."

(A) is where editorial judgement sits on top of pre-work. Garbage rationale gets ignored; persuasive rationale earns its persuasion. That I can defend to the board.

One correction — I just implied (C) saves barely any time and I don't actually know. I suspect (C) is much smaller than (A), but can't quantify it.

### Structured extraction
- Preferred model (A): AI recommends + rationale; human signs or overrides every paper — [EDITOR STATED]
- (B) rejected on asymmetric false-reject grounds; (C) rejected as insufficient for the time target — [EDITOR STATED]
- Editor self-corrected a made-up comparative figure — [EDITOR STATED]

### Surfaced-but-not-asked
- Who signs off — AE or EIC? What does "override" look like in the workflow?

## Q4 — Historical data for evaluation

### The interviewer
> Could you produce ~200 past desk-review decisions with reasons in some usable form?

### Dr. M.
Probably yes for the last eighteen months, with caveats. The system records the decision plus a short free-text "editor's note" — notes vary wildly, two sentences to half a page. The rejection letter is a separate template-derived document. Depending on what you mean by "reason," it sits in the note, the letter, or an email exchange that never made it into the system.

Before eighteen months ago it's messier. We changed submission systems — managing editor will know the date, I think late 2023 — and older records are in an export of unknown cleanness.

200 *decisions* I can probably get. 200 *structured reasons* is a different question. Honest answer: I don't know. Let me ask the managing editor before you plan an evaluation around data I haven't checked.

### Structured extraction
- System logs decision + free-text editor's note; rejection letters are separate template-derived documents — [INFERRED]
- Last ~18 months extractable; older data is a pre-migration export of unknown quality — [INFERRED]
- 200 decisions likely; 200 structured reasons uncertain — managing editor confirms — [EDITOR STATED]

### Surfaced-but-not-asked
- Is the note field ever retro-edited? Do the three AEs share note conventions?

## Q5 — Peer-reviewer burnout, how you'd measure it

### The interviewer
> How would you know in a year if this project made reviewer burnout better or worse?

### Dr. M.
We don't track it formally, which is part of the problem. What I notice is anecdotal: invitations declined more than they used to be; people who said yes in a day now take two weeks or never reply. Guessing — acceptance maybe 35% today, was closer to 50% five or six years ago. I'd verify before quoting.

Metrics if someone set them up: invitation-acceptance, time to first reply, completion rate, turnaround time, and — my preferred proxy — re-invitation rate: what fraction of reviewers who did one review accept the next within twelve months. The fabricated-dataset reviewer is a negative signal there, and she isn't unique. I wouldn't load the pool with a survey; they're already tired. A behavioural metric beats "how burned out are you?"

### Structured extraction
- No formal burnout metric tracked today — [EDITOR STATED]
- Invitation acceptance perceived ~35% today vs. ~50% five years ago — [INFERRED]
- Preferred metrics: invitation-acceptance, time-to-first-reply, completion rate, turnaround; 12-month re-invitation is the single best proxy — [EDITOR STATED]
- Reviewer surveys ruled out as burnout-compounding — [EDITOR STATED]

### Surfaced-but-not-asked
- Does the system compute any of these today, or is a separate data pull needed?

## Q6 — The 2-week target

### The interviewer
> If time-to-first-decision dropped from 11 weeks to 2, where does the time come from?

### Dr. M.
Most of the eleven weeks is waiting, not working. Actual human attention across the AE and me is forty to ninety minutes per paper; the rest is queue time because the AE has a day job, I have 20% of mine on this, and we batch. I do my pass on Saturday mornings.

AI pre-read lands on the AE's desk day two; AE endorses or amends within three working days; paper's on my list the next weekend. Eight or nine working days end-to-end. The compression comes from collapsing dead time between passes, not from making humans think faster.

Two flags. Two weeks is your framing, not mine — four weeks would make me very happy and I could tell the board I halved time-to-first-decision. And the compression only works if the AE doesn't redo the AI's reading. Otherwise we've added a step, not removed one.

### Structured extraction
- 11-week latency is mostly queue time; combined AE+EIC attention ~40–90 min/paper — [EDITOR STATED] / [INFERRED]
- EIC reviews in weekend batches; AEs batch on own rhythm — [EDITOR STATED]
- Editor's preferred target: 4 weeks, not 2 — [EDITOR STATED]
- Compression depends on AE not re-reading the AI's reading — [EDITOR STATED]

### Surfaced-but-not-asked
- Is 11 weeks a median or mean, and what's the tail? Is a narrow subset (clearly out-of-scope) safe for sub-day decisions?

## Q7 — The rubric in your own words

### The interviewer
> For each of the five checks — clear fail, clear pass. Cases, not scores.

### Dr. M.
**Scope.** Fail: a pure-math proof with no statistical application, or an ML-engineering paper with no inferential content. Pass: a statistical method applied in a domain our readers work in. Most arguments live in the grey middle.

**Methodology.** Fail: a hypothesis test on data that plainly violates its assumptions with no acknowledgement, or a simulation with n=1. Pass: stated assumptions, sensitivity analysis, proof or honest empirical argument. "Adequate" is not "perfect" — desk is for what peer review cannot fix.

**Novelty.** The one I'm most cautious on, because of the prize paper. Fail: visibly a repackaging with no new insight — and I'd hedge even there, because applications sometimes *are* the novelty. Pass: clearly states what's new, more than a re-parameterisation. I'd rather let a borderline through than reject at desk on novelty alone.

**Plagiarism.** Fail: literal reuse without citation, or substantial self-plagiarism. Pass: properly cited reuse, or none. The most binary check.

**Writing quality.** Fail: I can't tell from the abstract what was done, or figures are unreadable. Pass: a reviewer can engage on first read. The softest check; peer review asks for rewrites.

### Structured extraction
- Five checks articulated as cases, not scores — [EDITOR STATED]
- Novelty is the highest-risk check; editor prefers false-accept on novelty borderlines — [EDITOR STATED]
- Plagiarism is the most binary check — [EDITOR STATED]
- Writing quality is the softest; often deferred to peer review — [EDITOR STATED]

### Surfaced-but-not-asked
- Implicit sixth check — statistical-reporting completeness — applied without naming?

## Q8 — The plagiarism-tool question

### The interviewer
> Do you run a plagiarism check today — what tool, who pays?

### Dr. M.
Yes, through the publisher. I'm fairly sure it's iThenticate, but I don't personally run it — the managing editor does, and the cost sits on the publisher's side. We run it on most submissions. Let me correct myself — I was about to say "every submission" and that's not right; I believe we skip resubmissions of already-checked papers, and I'm not certain whether it runs before or after the scope screen. Managing editor will know.

### Structured extraction
- Plagiarism screen runs via publisher-provided tool (likely iThenticate); publisher pays — [INFERRED]
- Runs on most but not all submissions; exact trigger point uncertain — [INFERRED]
- Editor self-corrected mid-answer on "every submission" — [EDITOR STATED]

### Surfaced-but-not-asked
- Can AI desk-review reuse the existing similarity report rather than re-run?

## Q9 — Current system of record

### The interviewer
> Walk a paper from inbox to decision. Who touches it, what gets written down where?

### Dr. M.
Author submits via our web system. Managing editor does a light sanity check within a day — files, cover letter, format — triggers the plagiarism screen, and assigns to one of three AEs by subject area. The AE reads abstract, intro, methods, and writes a recommendation into the free-text editor's-note field. That sits in my queue; on the weekend I sign off or occasionally flip, and flips get discussed over email.

Desk reject → letter under my name from a managing-editor-customised template. Peer review → AE handles reviewer selection. End-to-end median ~eleven weeks.

Worth flagging: the AEs' judgement — the actual "why" — is mostly free text written by tired people on weekends. If your AI learns from the system, it learns from that.

### Structured extraction
- Web system; managing editor is first touchpoint; plagiarism before AE; AE assignment manual by subject area — [INFERRED]
- AE recommendation lives in a free-text note field; EIC batches sign-offs weekly, occasionally flipping — [EDITOR STATED] / [INFERRED]
- AE reasoning is unstructured and style-variable — [EDITOR STATED]

### Surfaced-but-not-asked
- Does the system have an API/clean export, and is an EIC-over-AE flip logged structurally?

## Q10 — Appeals and overrides

### The interviewer
> What happens when an author argues a desk rejection? How often, how often do they win?

### Dr. M.
Appeals come to me by email, not through the system — maybe one in fifteen or twenty desk rejections, estimating. Most are short and emotional; I reply within a day with a polite restatement. A small fraction are substantive — author cites recent work, or points out something the AE missed. I probably reverse one in four or five of those. Well under 2% of all desk rejections. Gut feel, not record.

The reversal case is the interesting one. When I reverse, it's almost always on novelty or scope — the author made a case the AE didn't have context to see. That's where the desk step is weakest, and it's why I'd want any AI rationale to surface the paper's own claimed contribution prominently.

### Structured extraction
- Appeals arrive by email outside the system; rate ~5–7% of desk rejections; reversal ~20–25% of appeals (<2% of all rejections) — [INFERRED]
- Reversals almost always on novelty or scope; appeal data unstructured today — [EDITOR STATED]

### Surfaced-but-not-asked
- Could past appeals (reversals especially) be a higher-signal evaluation set than the full decision log?

## Q11 — The question we didn't ask

### The interviewer
> What should we have asked and didn't?

### Dr. M.
Two. First, and the one I care more about — you haven't asked about the political weight of the author. A manuscript from a senior figure on editorial boards doesn't carry symmetric false-reject cost with a grad student's first submission. I don't want a system that treats them identically, and I don't want my overriding the AI on senior-author papers to become a visible pattern. I don't have an answer — I'm flagging it.

Second, smaller — when the AE and I disagree, what happens to the AI's recommendation? Today we talk it out. If the AI is a third opinion, I need it presented so it doesn't become the default tiebreaker just because it's in writing.

### Structured extraction
- Senior-author papers carry asymmetric reputational cost on false desk-reject — [EDITOR STATED]
- Editor wants author identity not to drive recommendation (aware this is hard) — [EDITOR STATED]
- AE-EIC disagreement workflow must not be distorted by the AI becoming a default tiebreaker — [EDITOR STATED]

### Surfaced-but-not-asked
- Should the AI see author identity (blind vs. unblinded pre-read), and who owns the override log?

## Closing — outstanding unknowns for a second session

- **State of historical decision data.** Data probe against the submission-system export, not another EIC session.
- **Legal posture on third-party AI processing.** Publisher's legal counsel session; EIC doesn't answer this.
- **AE-level workflow variance.** Short session with Dr. K. plus one other AE.
- **Current metric baselines** (invitation-acceptance, re-invitation, turnaround). Data probe; managing editor executes.
- **Plagiarism tool identity and contract terms.** Publisher conversation; EIC doesn't own this.
- **Author-identity sensitivity.** FDE-side design discussion; not client-resolvable in another EIC session.

## Simulation honesty note

Three answers are load-bearing for the Week-1 spec and should be `[Flagged for Validation]`:

- **Q1's acceptable target ("1–2 should-have-caught/year").** A real Dr. M., after reflection and conversation with AEs, could shift this by a factor of two — it drives the whole evaluation plan.
- **Q3's clean preference for (A).** A real editor might split — (A) for borderline cases, (C) for clearly-strong papers. The role-play committed cleanly; a real interview would hedge more.
- **Q4's "probably yes" on 200 decisions with reasons.** Most likely to flip once the managing editor pulls data. If free-text notes are unusable at scale, the evaluation design changes shape, not just volume.
