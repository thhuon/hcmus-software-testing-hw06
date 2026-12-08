---
name: api-test-design
description: Use when test cases for a REST API must be designed with an AI from the API specification and the requirements, step by step with a human review. Covers domain-partition and boundary cases for every parameter, state-transition cases, security cases (auth matrix, object-, property- and function-level authorization, injection) mapped to the project's security requirements, and schema and error-response cases. Also covers converting the specification to OpenAPI and auditing it, auditing AI-generated cases as VALID / INVALID / INCOMPLETE with a reason and a correction, adding the cases the AI missed with why it missed them, and building the Excel test case workbook and its summary.
---

# API Test Design

**Topic:** Black-box test design for a REST API. An AI generates the cases and a human audits them.

**Read first:** [../shared-rules.md](../shared-rules.md). It holds the rules every step follows: facts and missing information, real runs and their evidence, skill updates.

**Sources:** [SPEC], [REQ], [PROJECT], [REF], [ISTQB-FL] §4.2, [OWASP-API], [RFC9110], [OAS]. The codes are explained in `../SOURCES.md`.

## Overview

A suite generated from one prompt ("generate all API tests from the spec") looks complete but has the same defects every time. Each step below is built to prevent one of them:

| Defect | How this skill prevents it |
| --- | --- |
| **Expected results invented where the specification is silent.** The AI picks a plausible status (404, 201), and the case then "fails" against a rule nobody wrote. | Every expected value cites its source. Where the specification is silent, the case records a **spec gap** and the human decides. |
| **Status-only checks.** A `200` passes although the body or the stored state is wrong [REF]. | Every case names its body checks. A state-changing call also names the read-back request. |
| **Inputs skipped.** Domain cases cover the obvious field and forget headers, path ids, the token, or state that acts as an input (an account's lock, a cart). | An input and output model lists every input first. The coverage table checks each one. |
| **Security reduced to a few injection strings.** APIs usually break at authorization: whose object, which property, which function [OWASP-API]. | An auth matrix and authorization cases per endpoint, tied to the project's security requirement IDs. |
| **Negative cases with several faults.** Two invalid inputs in one case hide which rule is enforced. | One invalid class per negative case. |
| **UI rules tested through the API.** A "confirm password" box or the escaping of text on screen is not API behaviour. | The model marks where each rule lives. |

| Step | Writes | Who decides |
| --- | --- | --- |
| Contract (optional) | OpenAPI file converted from the specification, and its audit | The human labels every element |
| Generate: input and output model | §1.1 of the API's generation file. No cases | The human reviews the model before the next sub-step |
| Generate: equivalence classes and boundaries | §1.2. No cases | The human reviews the class table before any case is written |
| Generate: domain cases, in batches | §1.3.a, §1.3.b …: one batch per prompt | – |
| Generate: state transitions | §2 (in batches if long) | – |
| Generate: security | §3 (in batches if long) | – |
| Generate: schema and error responses | §4 (in batches if long), coverage tables | – |
| Audit | Audit file: label, reason and correction for every case | The human confirms every label and every spec-gap decision |
| Extend | Extension file: the cases the AI missed, and why | The human writes or picks the cases and gives every "why" |
| Test case workbook | Excel workbook built by a script | – |

The **Generate** steps are the test generator: given the specification, they produce the cases in six sub-steps. The first two write no cases, and the human reviews them before cases are written on top of them. Each sub-step is saved as generated (after its self-verification), then audited by the human.

After this skill: api-test-automation (requests, runs, CI). Failures caused by the product go to automation-bug-reporting.

**Core rules:**

- **One step per prompt** (one sub-step during Generate). Each starts from the committed output of the previous one.
- **The test basis is only what the project names**: the specification, the requirements and the security requirements.
  - During Generate the agent does not read the code, earlier bug reports, observed responses, or any AI-written file that is not yet audited (for example an OpenAPI conversion). The project's `CLAUDE.md` can widen or narrow this list.
  - From the Audit step on, the code may be read to understand preconditions and failures. It never changes an expected result.
- **The header of the generation file** (counts of cases, open markers, targets) is not part of any sub-step. The agent that runs the steps (the orchestrator, when there are sub-agents) updates it after every sub-step and after every decision of the human, and says where each number comes from. A sub-agent that may write only its own section leaves the header alone.
- **Each Generate sub-step (or batch) is committed once, after its self-verification.** From that commit on, its part of the generation file is **locked**: neither the audit, nor the human, nor a later fix edits it. Every later change is a correction in the audit file. The model's raw output from before the self-verification stays verbatim in the prompt log. The full order is in "Self-verification before review".
- **Every expected value cites its source:** `[SPEC] §x`, `[REQ] <requirement ID>`, or a security requirement ID.
  - Where the specification gives no status for a rejection, write `4xx` in Expected status (the class comes from [RFC9110]). If the project names a source for exact codes, use it and flag the code as `[ASSUMPTION]`. Otherwise flag `[NEEDS_CONFIRMATION] exact status code`.
  - Where nothing gives the value, flag the case `[NEEDS_CONFIRMATION] <what is missing>`. A case that cannot be written without the value is `[BLOCKED]` ([../shared-rules.md](../shared-rules.md) §1).
  - Never write a value without a source.
- **Only what the test basis describes.** Do not add endpoints, fields, headers, limits or rules the specification and requirements do not mention. Test-harness headers the project requires on every request (an ID header, for example) belong to the automation step, not to the cases.

## Project context (read first)

Take these from the project's `CLAUDE.md` or its task description:

- The test basis files, and the files the AI must **not** read during Generate.
- The APIs under test: the endpoints per API, the folder of each API, the file names of the steps.
- The targets: cases per API, added cases per API, and the techniques the project requires. Use only the targets the project states. This skill sets no number.
- The test case ID scheme (AI cases and added cases), the audit labels, and the categories of "why the AI missed it".
- Test data rules that affect other tests: accounts whose password or lock state changes, shared seed data, a database reset on restart.
- The workbook path, the commit format and the AI-use log.

If a value is missing, ask once and propose adding it to `CLAUDE.md`. When an API's first step starts, copy the templates from [templates/](templates/) into its folder.

## Contract (optional)

Convert the specification to OpenAPI 3.0 [OAS]. Cover the endpoints under test, plus the support endpoints the tests need for setup and read-back.

- **Copy what the specification states.** Trace every element with `x-source`.
  - A status or rule the specification does not give is `x-assumption`, with its reason and source.
  - A missing response, error body or rule is `x-spec-gap`.
  - A risk that a security requirement points to is `x-risk`.
- **Never fill a gap from the code or from observed responses.** A schema case would then check the system against itself.
- **Unspecified success codes stay `2XX`.** Do not add the project's test-harness headers to the contract.
- **Audit the contract** with [templates/contract-audit.md](templates/contract-audit.md): one row per element (operation, response, schema), with a label (VALID / INVALID / INCOMPLETE), a reason and the commit of the fix.
- **Review comments that do not apply yet** are listed under the API they belong to. Each API's elements are audited when its work starts.
- **An AI-written contract is not test basis for Generate**, unless the project says so.

## Generate

Run one sub-step per prompt and write it into the API's generation file ([templates/generation.md](templates/generation.md)). IDs continue across the sub-steps.

### Case format (fixed)

Every case table, in every file of this skill, has these columns in this order:

`ID | Endpoint | Category | Technique | Target | Preconditions | Auth | Request data | Expected status | Expected assertions | Source | Flag`

Each cell holds one kind of fact, written as below. This keeps the table easy to read and lets each column map to one part of an automated request (see api-test-automation).

| Column | Write | Example |
| --- | --- | --- |
| ID | The project's scheme | `A-007` |
| Endpoint | `METHOD /path`, copied exactly from the specification, with path parameters as written there. One endpoint per case | `PUT /api/products/:id` |
| Category | One coverage category: `Happy path`, `Validation & bad input`, `AuthN / AuthZ`, `State & data errors` | `Validation & bad input` |
| Technique | `Domain partition`, `Boundary value`, `State transition`, `Security`, `Schema` or `Error handling` | `Boundary value` |
| Target | The input, rule, transition or requirement ID the case exercises | `price > 0` |
| Preconditions | Facts separated by `;`: the account, the data state, earlier calls. Name any shared data the case changes. `none` if there are none | `admin logged in; product 1 exists` |
| Auth | Only the role or state of the credential: `none`, `<role> token`, `other user's token`, `expired token`, `malformed token` or `forged token`. How it is sent (header, scheme) and the sample values are written once, in the model's "Auth transport" row, not here | `admin token` |
| Request data | Only the parts that exist, separated by `;`: `path: <name>=<value>`, `query: <name>=<value>`, `header: <Name>=<value>`, `body: <JSON on one line>`. `none` if there are none. A `header:` for the credential appears only when the case sends it differently from the model's auth transport on purpose (another scheme, a cookie, two tokens) | `path: id=1; body: {"name": "A", "price": 0}` |
| Expected status | A 3-digit code, or a class such as `4xx`. Nothing else in the cell | `4xx` |
| Expected assertions | One check per line, separated by `<br>`, each in one of the forms below. Never empty | `body.message exists<br>no internal detail` |
| Source | Where the endpoint, the input and every expected value come from. A point the human has decided is cited by its question or row in the audit file (`decision Q6`, `row 14`), never with the words "assumption" or "spec gap": those words mark an open point | `[SPEC] §3.3; [REQ] FR-15` |
| Flag | Empty, or the markers of [../shared-rules.md](../shared-rules.md) §1: `[ASSUMPTION] …`, `[NEEDS_CONFIRMATION] …`, `[BLOCKED] …` | `[ASSUMPTION] 400 – based on [REF]` |

Forms of an assertion (one per line):

- `body.<path> == <value>`
- `body.<path> exists`
- `body.<path> absent`
- `body.<path> matches <regex>`
- `body is <array | object | empty>`
- `header <Name> == <value>`
- `schema: <response named in the specification>`
- `no internal detail` (no stack trace, query or file path in the body)
- `body[.<path>] length == <n>` (also `>=`, `<=`); `length == 0` is an empty result
- `every body[.<path>][*].<field> <op> <value>`: every item meets it, for example search results. `<op>` is `==`, `contains`, `matches`, `>=` or `<=`
- `some body[.<path>][*].<field> == <value>`: at least one item, for example the object just created
- `none body[.<path>][*].<field> == <value>`: no item, for example the object just deleted
- `body[.<path>] sorted by <field> <asc | desc>`: only where the specification states an order
- `read-back: <METHOD /path> → <one of the forms above>`
- `read-back (<who> token): <METHOD /path> → <one of the forms above>`: the read-back is sent with another credential than the case's Auth (written like the Auth column, for example `other user's token`), for example to check that another user's data did not change

Write list checks (length, order, paging) only for what the specification states. A list endpoint whose order or page size is not specified gets no `sorted by` or exact `length` check beyond what the test data itself fixes.

Values are copied verbatim from the source. Write a `|` inside a cell as `\|`.

A placeholder for a value that comes from setup (`<name>`, `<cart total>`) has **no space** when it sits in the path of a read-back, because the path ends at the first space; say in Target what it stands for (`?search=<name>`, with `<name>` = the setup name).

**One case = one request + its read-back.** A case that needs two different actions is two cases. A sequence (use → reuse) is written as a precondition of the later case.

### Batches

A prompt that has to write many cases tends to shorten the end of its output: invalid classes get dropped and columns slip. Every sub-step that writes cases therefore works in **batches**.

- **One batch** = one group of inputs (or transitions, or security items) of one endpoint, with at most **5 inputs or 15 cases**. This limit is agent judgement and provisional: the project may change it after the first API.
- **One batch per prompt,** written into its own subsection (`§1.3.a`, `§1.3.b` …). IDs continue across batches.
- **Each batch ends with its own check table** (`Class or item from §1.2 | Case IDs`). Every class or item the batch covers points to at least one case, so a class left out shows up in that batch.
- A small API (a few inputs per endpoint) may need only one batch per sub-step. Batching adds prompts only where the output would be long.

### Input and output model

Model each endpoint of the API. This sub-step writes **no cases**. The human reviews the model before the next sub-step, because every later sub-step is built on it.

- **Every input,** with its type, its rules and the source of each rule: path, query, headers, body fields, and state that acts as an input (the cart, the account's lock or reset state, the object's current status).
- **Auth transport:** how the credential is sent (header name and scheme), with its source. Also the sample values used for `malformed token` and `forged token`, and how an `expired token` is obtained. If the specification does not say how a token expires, write `[NEEDS_CONFIRMATION] how to obtain an expired token`. Where an endpoint's section does not state the transport, write it as `[ASSUMPTION]`, based on the sections that do.
- **Every documented response.**
- **The state the call reads or changes,** and the side effects to read back.
- **UI-only rules** (input boxes, display escaping). They cannot be tested through the API.
- **Open questions:** gaps in the specification, and contradictions between the specification and the requirements, each with its marker.

### Equivalence classes and boundaries

For every input of the reviewed model, find the valid and invalid equivalence classes and the boundaries of ordered ranges [ISTQB-FL] §4.2.1–4.2.2. Write a class table per input (`Input | Class | Valid? | Representative | Source`). This sub-step writes **no cases**. The human reviews the class table before the cases are written.

- Presence and type classes, where the input exists: missing, `null`, wrong type, empty string.
- **Only boundaries the test basis states are boundaries.** A range with no stated limit gets no invented limit. An "upper bound" question goes to the open questions.

**Boundaries by type.** Boundary value analysis applies to ordered partitions [ISTQB-FL] §4.2.2. For a string, the ordered attribute is its **length**, not its content. Use this table only where the test basis states the limit:

| Type | Boundary values (2-value; 3-value where the project asks) | Classes to consider as well |
| --- | --- | --- |
| String | Length: min−1, min / max, max+1 (3-value adds min+1 and max−1) | Empty string; whitespace only; multi-byte characters (for example letters with diacritics) at the maximum length |
| Number | min−1, min / max, max+1 in the stated step (1 for integers; the stated precision for decimals) | 0, a negative value, a decimal where an integer is stated, a numeric string |
| Date and time | One unit (the stated precision) before and after each stated limit (an expiry date, a time window) | Wrong format, a date that does not exist, a time zone where one is stated |
| Array | 0, 1 item; max, max+1 where a maximum is stated | Wrong item type |

- **String length unit.** Count in characters unless the test basis says bytes. If the unit matters (multi-byte input) and the test basis does not say, write `[NEEDS_CONFIRMATION] length unit: characters or bytes`.
- **The classes in the last column** are written only where the input takes them. An unstated rule, such as whether spaces are trimmed, is an open question with its marker; it is not an expected result.

### Domain cases

Write the cases from the reviewed class table, batch by batch:

- one case per valid class (several valid classes may share a case);
- **one case per invalid class, with every other input valid** (single fault);
- boundary values: 2-value (the boundary and its neighbour across it), or 3-value where the project asks.

### State transitions

Model the states from the requirements: states, events (the calls), guards and final states [ISTQB-FL] §4.2.4. Write a state table (`From | Event | Guard | To | Source`). Include the **invalid** transitions: calls in a state where they must be refused, and calls on a final state.

Cases cover:

- every valid transition;
- every invalid transition the API under test exposes;
- short sequences (use → reuse; create → update → delete → read).

Each case names the precondition that puts the object in its state, and the read-back that shows the new state.

**When the API has no state machine of its own,** model the states it does touch: a resource's life cycle, a one-time token, an account's lock counter, or the state it leaves for the next call. Do not borrow transitions that belong to other features' endpoints.

### Security

Write cases per endpoint. Each case cites the project's security requirement ID it checks, or the requirement it protects. Use the [OWASP-API] code only to classify the case. Write a case only where the endpoint takes that input or the test basis sets the rule.

- **Auth matrix** [REF]: no token, a malformed token, an expired or forged token, a valid token of the wrong role, a valid token of the right role. Missing or invalid credentials give 401; an authenticated caller who is not allowed gives 403 [RFC9110] §15.5.2, §15.5.4. Use them where the specification gives no status.
- **Object level** (API1, BOLA / IDOR): user A acts on user B's object, through a path id, a body id or a user id sent by the client.
- **Property level** (API3):
  - Mass assignment: the client sends fields the server must ignore or reject, such as a role, a price, a total or an id.
  - Data exposure: secrets in a response, such as password hashes, tokens or one-time codes.
- **Function level** (API5): a user calls an admin function.
- **Authentication flows** (API2): the rules the requirements set for one-time codes (length, expiry, single use), lockout, and whether the answer reveals that an account exists.
- **Injection:** SQL metacharacters and HTML / script in each string input. The test basis decides whether stored HTML is an API issue or a UI issue.

### Schema and error responses

- **Schema:** for every response the specification documents, check the required fields, their types and formats, the absence of secret fields, and the content type.
  - A response the specification does not document gets **one** case flagged `[NEEDS_CONFIRMATION] response shape not specified`. Do not invent a shape.
  - Do not invent an error body schema. Error cases check the status class and the absence of internal detail.
- **Errors:** one negative case per failure mode not yet covered [REF].
  - The status class follows [RFC9110].
  - The error body contains no stack trace and no internal detail ([OWASP-API] API8).
- **Repeated calls:** only where the test basis states a rule (an idempotency key, "no duplicate order"). [RFC9110] §9.2.2 defines idempotent methods; it does not make POST idempotent.

### Coverage checklist per endpoint

End the generation file with two coverage tables.

**1. The checklist** (`Endpoint | Category | Checklist item | Cases | Not applicable / marker`). Every endpoint under test gets every item below, each with one of three answers:

- the IDs of its cases;
- `N/A – <reason, with the source that shows it does not apply>`, for example "public endpoint, [SPEC] §1.3 gives no auth header";
- a marker from [../shared-rules.md](../shared-rules.md) §1.

| Category | Checklist items |
| --- | --- |
| Happy path | A valid request with every required input · each documented success response · the read-back of each side effect (state-changing endpoints) |
| Validation & bad input | A missing required field (each one) · a wrong type · below and above each stated boundary · an empty string · special characters and injection strings · `null` · an unknown or extra field |
| AuthN / AuthZ | No token · an expired token · a malformed or forged token · a valid token of the wrong role (function level) · another user's object (object level) · fields the client must not set (property level) |
| State & data errors | Resource not found · conflict or duplicate · a call in a state where it must be refused (invalid transition) · a repeated call, only where the test basis states a rule · failure of a dependency, only where the test environment can cause it |

- **Status codes follow the source rules** of [Case format](#case-format-fixed) and [../shared-rules.md](../shared-rules.md) §1. For example, "resource not found" is a 404 only where a source gives 404. Otherwise the case expects `4xx` and carries its marker.
- **Do not write a case just to fill a cell.** An item that does not apply is `N/A` with its source. That is a complete answer.

**2. Model coverage** (`Input / rule / transition / requirement | Cases`):

- every row of the model has at least one case, or a reason why it has none;
- the number of cases is compared with the project's target.

## Self-verification before review

Before a reply asks the human to review cases, run this check. It applies after every Generate sub-step (or batch), after the audit corrections and after the Extend step.

**Order of work for a Generate sub-step.** This keeps "committed once, then locked" and "fix the errors" from conflicting:

| # | Work | What is changed | Commit |
| --- | --- | --- | --- |
| 1 | The AI writes the sub-step (or batch) into the generation file | The working copy only | – |
| 2 | Self-verification (below), then fix the draft | The same part of the working copy | – |
| 3 | At most **two** fix rounds ([../shared-rules.md](../shared-rules.md) §3). An error still open after them is not fixed by guessing: its case gets `[BLOCKED] check: <the error>` in Flag, and the check is run once more to make the log final (the script lists these as "Blocked errors", which do not count for its exit code) | The same part of the working copy | – |
| 4 | Commit the sub-step and its log file together. One purpose: one sub-step and its own check | Generation file + `checks/…` | **One commit** |
| 5 | That part of the generation file is now locked. Later fixes, from the human or found later, are corrections in the audit file | Audit file | One commit per correction |

For the audit and the Extend step the order is the same, except that the file being written (audit or extension file) is the one fixed in rounds 2–3.

1. **Mechanical check.** Run the script with `--out`, so its whole output and exit code are saved in the API's self-verification log:

   ```bash
   python3 <skill-dir>/scripts/check_cases.py <api folder> --spec <specification file> [--generated-only] [--partial] \
     [--ids <first>..<last>] --out <api folder>/checks/<sub-step or step>_<YYYYMMDD-HHMM>.md
   ```

   - During Generate: `--generated-only --partial`, plus `--ids <first>..<last>` for the batch just written. Coverage categories that later sub-steps will fill show as "not yet". The last sub-step (schema and error responses) runs without `--partial`, so missing coverage is an error there.
   - After the audit and after the Extend step: the default (final cases), without `--partial`.
   - It checks every case against the fixed format, and against the specification itself:
     - the endpoint exists as written;
     - the status codes stated for that endpoint;
     - the body field names;
     - sources and markers;
     - duplicates;
     - the coverage checklist of every endpoint.
   - **Errors:** fix them in the draft, in at most two rounds (the order above). A fix that needs a fact the sources do not give becomes a marker, not a guess.
   - **Warnings:** fix each one, or write one line on why it is right (for example "unknown field on purpose: mass assignment").
2. **Reading check.** The script cannot judge meaning. Go through the self-verification checklist in [review-rubric.md](review-rubric.md) for every case. Fix what fails.
3. **Report in the reply,** in the reply section "Self-verification (raw output)" (below). The output is pasted, never summarised:
   - the command and the log file path;
   - the exit code;
   - copied verbatim from the log: the "Cases checked" line, the Errors table, the Blocked errors table and the Warnings table;
   - under the pasted output: the warnings kept (each with its reason) and the reading-check items that failed (and how they were fixed).

The human is asked to review only when the final log shows 0 errors, or when every error still open has become `[BLOCKED] check: …` and is listed under Decisions needed.

## Audit

Every AI case gets one row in the audit file ([templates/audit.md](templates/audit.md)), with the columns `ID | Label | Reason | Correction`.

| Label | When |
| --- | --- |
| VALID | Correct, testable through the API, expected result sourced. Used as generated |
| INVALID | Wrong: the expected result contradicts the test basis or is not in it, the case tests a UI-only rule, duplicates another case, has two faults, or cannot be run. Corrected, or `Dropped: <reason>` when it cannot be made valid |
| INCOMPLETE | Right idea, but something is missing: a status-only check, no read-back, no precondition / test data / state reset, no requirement ID, a vague request |

- **Reason** cites the source: [SPEC], [REQ], a requirement ID, [ISTQB-FL], [OWASP-API] or [RFC9110].
- **Correction:** `Field: new value` pairs separated by `<br>`. The fields are the case table columns. Changed words are in **bold**. Leave it empty for VALID.
- **Spec gaps** found by the AI or by the auditor get one row each in the gap table of the audit file. The row records the human's decision: which expected result the case uses, and why. A gap is also a finding for the test report.
- The code may be read here to learn how to reach a state or which test data a case needs. The expected result still comes from the test basis.
- The counts per label go at the top of the file. Labels and gap decisions stay `(proposed)` until the human confirms them.
- **Regenerating cases after the audit** follows the loop limit of [../shared-rules.md](../shared-rules.md) §3: at most two regenerations per sub-step, each with new input. Issues still open after that go to the human as `[NEEDS_CONFIRMATION]`.

**Checklist of what the AI usually gets wrong:**

- status-only expected results;
- 401 and 403 swapped;
- expected statuses the specification does not give;
- an invalid class with no case;
- boundaries off by one;
- cases that change shared test data without saying so;
- security cases without a requirement ID;
- schema cases for undocumented responses;
- UI-only rules.

## Extend

Write the cases the AI missed in [templates/extension.md](templates/extension.md): the case columns plus `Why the AI missed it`. Add at least the number the project asks for, focused where the project asks.

- **The cases are the human's.** The agent may list coverage holes as hints: rows of the coverage table, rules or transitions with no case, OWASP classes the endpoint takes. The human writes or picks the cases, and the agent formats them.
- **"Why the AI missed it"** uses the project's categories and is written by the human. The agent leaves it empty.
- **An added case on an endpoint the generation file does not cover** (for example a read endpoint) needs that endpoint's rows of the coverage checklist. The generation file is locked, so they go into the extension file, in a table with the same columns (`Endpoint | Category | Checklist item | Cases | Not applicable / marker`); `check_cases.py` reads it with the final cases.

## Test case workbook

Rebuild the workbook whenever a step changes the cases:

```bash
python3 <skill-dir>/scripts/build_test_cases_xlsx.py --api "<sheet name>=<api folder>" [--api …] --out <workbook.xlsx>
```

- The script reads the API folder's `*generation*.md`, `*audit*.md`, `*extension*.md` and `*execution*.md` files.
- It builds one sheet per API:
  - the generated cases, with the audit corrections applied;
  - dropped cases, marked;
  - the added cases;
  - the execution results, when present.
- A Summary sheet holds the counts as formulas, and the script prints the same counts.
- It stops with an error when a correction names an unknown field, or an ID appears twice.
- Never edit the workbook by hand: fix the Markdown and rebuild. The test summary of the report copies the printed counts.

## Every reply has exactly this shape

1. The step done, the API, the file and section, in one line.
2. The content, or the path and the counts when it is long.
3. **Decisions needed:** every marker raised in the step (`[BLOCKED]` first, then `[NEEDS_CONFIRMATION]`, then `[ASSUMPTION]`), with its location, plus the open questions and the labels to confirm. For each: the issue, why the human decides, the options and a recommendation.
4. **Self-verification (raw output):** the command, the log file path, the exit code, and the verbatim "Cases checked" line, Errors, Blocked errors and Warnings tables from the log, followed by the kept warnings and the reading-check fixes. A step that wrote no cases (model, class table) says "no cases – not run". A step that should have run it but did not says `Not verified: self-verification – <why>`, and the gate is blocked.
5. **AI self-review:** score [../review-rubric-shared.md](../review-rubric-shared.md) and the step's table of [review-rubric.md](review-rubric.md), then end with `Gate: passed` or `Gate: blocked by <criterion>`.
6. **Skill update proposals** ([../shared-rules.md](../shared-rules.md) §3), or "none". Each proposal names the concrete defect it comes from.
7. The commit made (or suggested) and the next step. Then stop.

## Commits and AI-use log

- **One commit per step**, in the project's message format (git-commit-conventions, or the project's own).
- **Each Generate sub-step (or batch) is one commit:** its output after the self-verification, plus its log file. No commit for the draft before the check.
- **The human's corrections are their own commits.**
- **AI-use log:** if the project keeps an AI audit log or a prompt log, add the step's entry in the same turn.

## Integrity

| Excuse | Reality |
| --- | --- |
| "The spec says nothing, 404 is the obvious answer" | Write the spec gap and let the human decide. An invented status turns a spec gap into a false bug. |
| "Read the code so the expected results are right" | The code is what is under test. Expected results come from the test basis. |
| "Use the response the server gives as the schema" | Then the schema case checks the system against itself. An undocumented shape is a spec gap. |
| "Fix the generated case in place, it is faster" | After its commit the generation file is locked. The correction goes in the audit file. |
| "A third fix round will get it to 0 errors" | Two rounds at most. What is still open becomes `[BLOCKED] check: …` for the human. |
| "200 is enough for a happy path" | Body values and the read-back are part of the expected result. |
| "Add an upper length limit, every API has one" | Only limits the test basis states. Ask instead. |
| "I can write the missing cases myself" | Added cases and "why the AI missed it" are the human's work. List holes as hints only. |
| "0 errors, no need to paste the log" | The reply pastes the log's counts and tables verbatim, and the log file is committed. A claim with no log is `Not verified`. |
| "The script passed, so the cases are right" | The script checks form and traceability. Meaning (is this the right expected result?) is the reading check and the human's review. |
| "One prompt for all six sub-steps saves time" | Each sub-step is reviewed before the next. One prompt hides which technique produced which case. |
| "All the cases of this endpoint fit in one long prompt" | Long outputs lose their end: classes are dropped and columns slip. Write in batches, each with its check table. |
| "The target count is not reached, pad with near-duplicates" | A duplicate is INVALID in the audit. Coverage of the model counts, not rows. |
