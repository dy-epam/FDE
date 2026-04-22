# Project: Agentic Manuscript Review

by FDE Denis Yakovlev

This specification descibes the following business situation (Scenario 6):

> A mid-tier academic journal in applied statistics receives ~1,400 manuscript submissions per year. The editor-in-chief (1 person, 20% of their time on this role) and 3 associate editors currently run a desk-review step before sending any paper to peer reviewers: check scope fit, methodology adequacy, novelty threshold, obvious plagiarism, baseline writing quality. Roughly 55% of submissions are desk-rejected at this step. Average time-to-first-decision is currently 11 weeks, and the peer-reviewer pool is burning out because too many marginal papers reach them.
>
> The editor-in-chief wants agentic help with the desk-review step but is acutely sensitive to two failure modes: rejecting a paper that would have been a breakthrough, and letting through a fundamentally flawed paper that wastes a peer reviewer's time. Reputation matters. The journal runs on a thin editorial budget and cannot absorb a scandal.
>
> Design the agentic solution.

## Business problem: perform pre-desk review with help of AI agent, to speed up the review process and unload editors.

## Solution: involve AI agents to help with desk-review process.

Success critieria:

1. MVP
  1. Accuracy of the decisions (rejected/aproved) by AI Agents should be at least 90%**.
  2. Successfully identifying "breakthrough papers"
  3. Successgfully identifying "fundamentally flawed paper"
  4. Faster processing time - time-to-dist-decision should decrease from 11 weeks to 2**.
2. Future versions
  - Higher accuracy by AI agents

Current solution description and IT landscape (preudo-discovery results*)

- Authors sends the manuscripts via email. They are saved into am incoming shared folder.
- All Editors are using shared Excel file to syncronyze desk-review work. Excel contains all the manuscripts and corresponding fields: Author, Title, Status, etc.
- Desk-review performed by Editor-in-chief or Assiciate Editors and validate following categories:
  - Scope fit - TODO
  - Methodology adequacy - TODO
  - Novelty threshold - TODO
  - Plagitarism - TODO
  - Baseline quality - TODO
- If review is successfull, the manuscript sent to peer-review, otherwise author gets email with rejection and reasoning.



Desk-review Methodology

Based on industry standards from major academic publishers (such as Elsevier, Wiley, Nature, and Frontiers), here is how these desk-review checks are typically performed. You can use these details to fill in your specification for the **Scenario 6 Agentic Solution**.

### 1. Scope Fit

**How it's performed:** Editors perform a "topical and methodological alignment" check.

- **Aims & Scope Benchmark:** The paper is compared against the journal’s formal "Aims & Scope" statement. In an applied statistics journal, this means checking if the paper focuses on the *application* of statistics to real-world problems rather than purely theoretical proofs.
- **Recent Content Mapping:** Editors check if the topic or similar methodological frameworks have appeared in the journal over the last 24–36 months.
- **Audience Alignment:** Does the paper address the journal's specific readership? (e.g., a paper for economists submitted to a medical statistics journal is a scope mismatch).
- **Article Type Verification:** Ensuring the submission matches accepted formats (Original Research, Systematic Review, Case Study, etc.).

### 2. Methodology Adequacy

**How it's performed:** A "high-level technical sanity check" to identify "fatal flaws."

- **Research Question Alignment:** Checking if the chosen statistical model can actually answer the stated hypothesis.
- **Statistical Soundness:** For applied statistics, editors look for:
  - **Sample Size/Power:** Is the N-count sufficient for the complexity of the model?
  - **Assumption Validation:** Does the paper mention testing for normality, homoscedasticity, or other prerequisites for the chosen tests?
  - **Data Integrity:** Checking for handling of missing data and outliers.
- **Standard Reporting Guidelines:** Checking against checklists like **CONSORT** (trials), **STROBE** (observational), or **PRISMA** (reviews).

### 3. Novelty Threshold

**How it's performed:** Assessing "incremental vs. transformative" contribution.

- **Gap Identification:** Editors look specifically at the end of the Introduction to see if the author clearly defines a "knowledge gap" that hasn't been filled by the cited literature.
- **The "So What?" Test:** Editors evaluate if the findings advance the field, refine existing theories, or just replicate known results in a slightly different context.
- **Literature Currency:** Checking if the references are up-to-date. If the newest reference is 5 years old, the "novelty" is likely low.

### 4. Plagiarism

**How it's performed:** Automated screening followed by "expert interpretation."

- **Tooling:** Industry standard is **iThenticate** (via Crossref Similarity Check).
- **Similarity Index:** A percentage score is generated (typically, anything >20-25% triggers manual review, though there is no "magic number").
- **Pattern Analysis:** Editors look for "text recycling" (self-plagiarism) vs. "patchwriting" (copying phrases from multiple sources).
- **Permitted Overlap:** Editors manually exclude matches found in the **Methods section** (often standardized) and **References**, focusing primarily on the Introduction and Discussion.

### 5. Baseline Quality

**How it's performed:** An "editorial triage" of presentation and professionalism.

- **Language & Syntax:** Is the English (or target language) clear enough for a reviewer to understand the science without frustration?
- **Structure (IMRaD):** Does it follow the **Introduction, Methods, Results, and Discussion** flow? Missing sections or results presented in the Discussion are red flags.
- **Visual Standards:** Are figures high-resolution, legible, and correctly labeled? Do tables repeat the text, or do they summarize it?
- **Anonymization:** For double-blind journals, editors check if the authors accidentally left their names or institutions in the file properties or "Acknowledgements."

## Requirements and business logic model

Roles:

1. Editor in Chief
2. Associate Editor
3. Author
4. AI Agents
5. Peer-reviewer

Artifacts:

1. Manuscript - article text provided by an author to the Journal. Subject for review.
  1. Attributes
    1. status:
      1. Not processed
      2. AI: In review
      3. AI: Approved
      4. AI: Rejected
      5. Editor: In review
      6. Editor: Approved
      7. Editor: Rejected
      8. In Peer Review
      9. AI: Processing Error
    2. Document
    3. Author
    4. Date received
    5. Date processed
    6. Manuscript
      1. Title
      2. Text
      3. Subject
    7. Review score by AI Agent - number
      1. Scope fit
      2. Methodology adequacy
      3. Novelty threshold
      4. Plagitarism
      5. Baseline quality
    8. Review score by Editor - number
      1. Scope fit
      2. Methodology adequacy
      3. Novelty threshold
      4. Plagitarism
      5. Baseline quality
    9. AI Review notes
    10. Editor Review notes
    11. Peer Review notes

Processes:

1. Manuscript review process (TO BE)
  1. (Editor) Receiving a Manuscript from Author
  2. (Editor) Uploading for Document review
  3. (AI Agent) Desk-review by Agents [value, weight in total score]
    1. Check Scope fit [1-5, 1] - criteria and method?
    2. Check Methodology adequacy [1-5, 1] - criteria and method?
    3. Check Novelty threshold [1-5, 1] - criteria and method?
    4. Check plagitarism [1-5, 1 (inverted, i.e. 1 is high, 5 is low )]  - criteria and method?
    5. Check baseline quality  [1-5, 1] - criteria and method?
    6. Claculate total score: Weighted Average of the all 5 metrics (note that Plagitarism is inverted).
    7. Set status accordingly to the score
      1. Breakthough case: if the Novelty is 5, than ignore all other settings and set status to Approved.
      2. If any other metric is less than 3 than set status to Reject.
    8. Generate review notes, describe Breakthrough case
  4. Desk-review by Editors
    1. if successful: sent to peer review and change status to In-Peer-Review
    2. if not successfull: sent email to author about rejection and set status to
  5. Peer-review
2. Measure

---

- We assume that we had initial meetings with client to gather main requiremens and solution details.

** just the best guess for the initial solution. In real world scenario could be different value. It also could be reavaluated after prototype.