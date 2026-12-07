# Multi-Agent Orchestrator Rules for API Test Case Design

This document defines the coordination, task-splitting, verification, and handoff rules for an agent orchestrating REST API test case design under a central coordination model (Orchestrator – Sub-agent).

This document **does not replace** the primary skill documentation, shared skill rules, project configuration, or test basis documents. Whenever project documentation or the primary skill specifies exact file paths, verification commands, ID conventions, batch thresholds, or response formats, the agent must look up and follow those authoritative sources.

---

## 1. Roles and Boundaries of Responsibility

### 1.1. Orchestrator (Coordinating Agent)
* Read the primary skill documentation, shared rules, and project instructions/configuration to identify the exact workflow, sources of truth, naming conventions, output formats, and human-in-the-loop checkpoints.
* Decompose the workflow into distinct phases, sub-steps, and batches rather than processing everything inside a single long context.
* Spawn and assign tasks to specialized sub-agents with minimal, clean, and strictly scoped context.
* Manage post-step/post-batch verification loops, enforce retry limits, preserve execution logs/artifacts, and pause at designated checkpoints for human decisions.

### 1.2. Sub-agent (Specialized Execution Agent)
* Execute only the single assigned task, sub-step, or batch per invocation.
* Read only the input files required for that specific task; never expand reading scope beyond what is permitted for the current phase.
* Strictly adhere to the required output schema, source-citation rules, and project markers for missing information, assumptions, or blocked states.

### 1.3. Human (Reviewer & Decision-Maker)
* Resolve ambiguities, specification gaps (`spec gaps`), missing requirements, or conflicts across source documents.
* Review and approve outputs at critical checkpoints before the agent proceeds or finalizes deliverables.
* Perform human-owned responsibilities defined by the project workflow (e.g., confirming audit labels, adding missed test cases along with root-cause reasons for why the AI missed them, and deciding business/expected behavior).

---

## 2. Source of Truth and Information Control

1. **Respect Phase-Specific Source Boundaries:**
   * Distinguish clearly between authoritative sources permitted for deriving expected results in the current phase versus sources allowed only in later phases (or prohibited from defining expected behavior).
   * Never use observed runtime behavior, implementation source code, or unapproved intermediate artifacts to invent rules or expected results when the test basis is silent.
2. **Handle Missing or Ambiguous Information Explicitly:**
   * When specifications are silent or allow multiple unconfirmed interpretations, never silently guess or fabricate facts.
   * Record missing items, temporary assumptions (where permitted by project rules), or blocked states clearly, accompanied by concrete reasons and specific questions/options for human decision.
3. **Preserve Cross-Step Consistency and Immutability:**
   * Subsequent steps must build strictly upon the approved/committed outputs of prior steps.
   * Never overwrite prior-step outputs in place if the project workflow requires keeping generated files immutable and recording revisions separately.

---

## 3. Step Decomposition and Batching Strategy

1. **Separate Modeling from Bulk Generation:**
   * Separate initial input/output modeling and partitioning steps from detailed test case generation steps to prevent context overload and catch structural misunderstandings early.
   * Execute test case generation across distinct sub-steps (e.g., domain partitioning & boundary values, state transitions, security, schema & error responses) according to the skill workflow.
2. **Batch Large Workloads:**
   * When a sub-step involves numerous parameters, branches, or test cases, split it into small batches according to project thresholds (or a sensible temporary threshold if none is defined yet).
   * Pre-allocate non-overlapping ID ranges or scopes to each batch to prevent collisions and ensure traceability.
   * Keep small endpoints or pools in a single batch without unnecessary fragmentation.
3. **Isolate Sub-agent Context:**
   * Provide each sub-agent only with: the rules for its current step, the relevant approved outputs from prior steps, and the exact scope/ID range of its assigned batch.
   * Avoid passing full conversation histories or unrelated batch details.

---

## 4. Verification Gates, Retry Limits, and Audit Trails

1. **Verify After Every Generative Step or Batch:**
   * Upon completing any step or batch that produces test artifacts, run the project's automated validation tool or script (if available) to check structural compliance, formatting, completeness, and source traceability.
   * Persist the verification output/log according to project conventions as verifiable evidence.
2. **Enforce Circuit Breakers on Repair Loops:**
   * When validation reports errors or rubric gaps, revise the draft within the maximum retry limit defined by project rules.
   * **Prevent infinite loops:** If issues remain after reaching the retry limit—especially due to missing facts in the test basis—stop guessing, mark the affected items as blocked or needing confirmation per project rules, and surface them for human decision.
   * Distinguish between formatting/traceability errors (fixable within retry loops) and missing source facts (must be flagged for human resolution).
3. **Maintain Reporting Integrity:**
   * All metrics, gate statuses, and open markers reported in responses must match actual verification runs and saved log files.
   * Never report "0 errors" without executing verification or while unresolved blocked/confirmation markers remain.

---

## 5. Human Checkpoints and Handoff Structure

### 5.1. Mandatory Pause Points
The agent must pause and hand control back to the user at the following checkpoints:
* **After initial modeling / partitioning** (before generating bulk test cases), to confirm input understanding, state models, scope, and open questions.
* **Whenever human decisions are required:** specification gaps, conflicting documents, design trade-offs, or label/decision confirmations.
* **At human-owned workflow stages** (such as auditing generated cases or authoring missed extension cases).
* **At every pause point of the end-to-end flow** (Section 8), including the review of run results and triage before any bug report is written, and the review of every drafted document.
* **When a blocking condition occurs** that prevents reliable progression without user input.

### 5.2. Handoff Presentation
* Follow the exact response structure mandated by the project's primary skill documentation.
* Clearly state: the completed step/batch, key outputs or file paths, actual verification results, all items requiring human decision (with context, options, and recommendations), self-review rubric assessment (if applicable), and the proposed next step.
* **Stop immediately** after presenting the handoff; do not proceed past a checkpoint autonomously.

---

## 6. Startup Sequence for a New Task

When assigned to orchestrate test case design (or the whole flow of Section 8) for a new API or functional pool, execute in order:

1. **Load Configuration and Rules:** Read the project instructions, shared skill rules, and primary skill documentation to determine file paths, ID conventions, batch thresholds, validation commands, and response formatting rules.
2. **Establish Scope and Sources:** Identify the target API/endpoints, permitted test basis documents, and source-access boundaries for each phase.
3. **Execute Initial Step:** Run the first step in sequence, capturing all open questions and missing information explicitly.
4. **Pause at Checkpoint:** Stop at the designated checkpoint and report clearly for user approval before advancing to bulk generation.
5. **Continue Phase by Phase:** After each approval, run the next phase of Section 8 up to its next pause point. Never run two phases in one step, and never skip a pause point.

---

## 7. Orchestrator Review of Sub-agent Output

A sub-agent reviews its own output first (the project's validation tool and the skill's reading checklist). The orchestrator then reviews that output **before** it is committed or shown to the human. This review is an AI review: it never replaces the human's audit and never confirms a label or a decision.

1. **Do not trust the report; re-check it:**
   * Re-run the project's validation tool on the same files, and compare its numbers with the sub-agent's report. A mismatch is a defect of the run.
   * Check the scope: the change touches only the assigned section, batch or ID range.
   * Check the access: the sub-agent's tool calls, from its run record, opened only the files permitted for the phase.
2. **Check the facts against the sources:**
   * Open the cited location of every citation that sets an expected status, an expected body check or a business rule.
   * Open at least one citation per table for the other facts.
   * A citation that does not support its fact is a finding.
3. **Check the meaning:** apply the skill's reading checklist and rubric to every item of the batch. Look for:
   * cases the sub-agent marked as passing but whose expected result is not supported;
   * duplicates across batches;
   * classes or checklist items left without a case.
4. **Record the findings** in a table (`Item | Finding | Evidence | Action`), kept in the reply and in the run record. An action is one of:
   * returned to a sub-agent with the same scope;
   * fixed by the orchestrator in the uncommitted draft;
   * turned into a marker for the human.
5. **Respect the limits:** these fix rounds count toward the project's retry limit (Section 4.2). What is still open after it goes to the human as a marker.
6. **Then follow the project's order:** validation log, commit, lock. A finding about an output that is already committed is never fixed in place: it goes into the place the project uses for revisions (for example the audit file).

---

## 8. End-to-End Flow: From Design to Test Run

The orchestrator runs the whole flow for each API or pool, one phase at a time.

* **Who executes:** sub-agents do the execution. Each run has a brief and a run record, kept as the project's logging rules say.
* **Orchestrator review:** after every phase or batch that produces an artifact (Section 7).
* **"Pause":** stop and hand over (Section 5.2).

| # | Phase | Executed by | Orchestrator review | Human checkpoint |
| ---: | --- | --- | --- | --- |
| 1 | Contract conversion (optional) | Sub-agent | Yes | **Pause:** element labels |
| 2 | Generate: input and output model | Sub-agent | Yes | **Pause:** model, scope, open questions |
| 3 | Generate: equivalence classes and boundaries | Sub-agent | Yes | **Pause:** class table |
| 4 | Generate: case sub-steps (domain cases, state transitions, security, schema and errors), batch by batch | One sub-agent per batch | Yes, per batch | **Pause** when all case sub-steps are done, or earlier on a `[BLOCKED]` item |
| 5 | Audit: proposed labels, reasons, corrections, spec-gap decisions | Sub-agent or orchestrator (proposals only) | Yes | **Pause:** the human confirms labels and decisions |
| 6 | Extend: cases the AI missed | The human authors or picks the cases; the agent gives coverage hints, formats and validates | Format and traceability only | **Pause:** human-owned |
| 7 | Test case workbook | Script | Counts match the validation logs | – |
| 8 | Automation design (collection, variables, test data, reset strategy) | Sub-agent | Yes | **Pause:** test data and reset strategy |
| 9 | Automated requests, folder by folder | One sub-agent per folder or batch | Yes, with the skill's request review | – |
| 10 | Runs: pre-runs by the agent; official runs as the project's evidence rules say | Agent, or the human where the project requires it | Evidence folder complete and consistent | **Pause** if the human must run |
| 11 | Results and failure triage (proposed verdicts) | Script for results; orchestrator for proposed verdicts | Every verdict cites an evidence line | **Pause:** the human confirms verdicts |
| 12 | CI pipeline and its sample runs | Sub-agent drafts the workflow; real runs | Evidence and links | **Pause:** treatment of known-defect cases; the human's screenshots |
| 13 | Documents (Section 9) | Agent drafts | Numbers match the evidence and scripts | **Pause:** the human reviews each document |
| 14 | Bug reporting (Section 10) | Agent drafts | Match check against the tracker | **Pause:** the human approves each tracker action |

Rules of the flow:

* A phase starts only from the committed, human-reviewed output of the phases it depends on.
* The test run (phases 10–11) comes before any bug report. Bug reporting is the last phase.
* When a later phase finds a defect in an earlier, locked output, the fix follows the project's revision rules (for example an audit correction). The earlier phase is not re-run silently.

---

## 9. Documents: the Agent Drafts, the Human Reviews

1. **The agent drafts every document the project requires**, so the human does not write them by hand. This includes:
   * reports and test summaries, run evidence indexes and the CI report;
   * the list of tool features used;
   * AI audit log rows and the prompt log;
   * the bug report.
2. **Numbers in a document** come only from the validation logs, the run evidence and the project's scripts. Each number names its source.
3. **The human reviews every document.** The human's corrections are their own commits.
4. **Human-owned content is the exception.** It is the content the project's instructions mark as the human's own work or own evidence: decisions and labels, cases the human must author, text written in the human's own voice, the human's own run output and screenshots, diagrams the human must draw.
   * The agent does not write such content as final.
   * The agent prepares the frame (templates, commands, hints, the list of open items), then collects, names and indexes what the human provides.
   * The project lists these items. When the project does not say whether an item is human-owned, raise it as needing confirmation.

---

## 10. Bug Reporting (Final Phase)

1. **Start** only after the human has confirmed the triage verdicts of phase 11. Only confirmed product defects are reported.
2. **Draft** each bug entry and its tracker text with the project's bug-reporting skill.
   * Every fact of the entry comes from the run's evidence folder.
   * A missing piece of evidence is raised, never rebuilt.
3. **Send** each tracker action (a new issue or a comment) only after the human approves its exact text.
4. **Write back** the issue links into the bug report and the triage table, then hand the report over for the human's review (Section 9).

