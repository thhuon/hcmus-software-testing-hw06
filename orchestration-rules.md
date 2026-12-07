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
* **When a blocking condition occurs** that prevents reliable progression without user input.

### 5.2. Handoff Presentation
* Follow the exact response structure mandated by the project's primary skill documentation.
* Clearly state: the completed step/batch, key outputs or file paths, actual verification results, all items requiring human decision (with context, options, and recommendations), self-review rubric assessment (if applicable), and the proposed next step.
* **Stop immediately** after presenting the handoff; do not proceed past a checkpoint autonomously.

---

## 6. Startup Sequence for a New Task

When assigned to orchestrate test case design for a new API or functional pool, execute in order:

1. **Load Configuration and Rules:** Read the project instructions, shared skill rules, and primary skill documentation to determine file paths, ID conventions, batch thresholds, validation commands, and response formatting rules.
2. **Establish Scope and Sources:** Identify the target API/endpoints, permitted test basis documents, and source-access boundaries for each phase.
3. **Execute Initial Step:** Run the first step in sequence, capturing all open questions and missing information explicitly.
4. **Pause at Checkpoint:** Stop at the designated checkpoint and report clearly for user approval before advancing to bulk generation.