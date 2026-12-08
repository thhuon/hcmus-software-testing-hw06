---
name: api-test-automation
description: Use when audited API test cases must be turned into an automated Postman collection and run with Newman, step by step with an AI and a human review. Covers designing the collection (folders, variables and their scopes, login and tokens, a header every request must carry set by a collection-level pre-request script, test data and state reset, data-driven folders) and generating the requests of one API with status, body, schema and read-back assertions. Also covers reviewing AI-generated requests (status-only or always-true assertions, expected values copied from observed responses), running Newman with HTML / JSON reports, turning the report into a per-case results table, triaging failures, running the suite in a GitHub Actions pipeline, and listing the Postman features used with their evidence.
---

# API Test Automation (Postman + Newman)

**Topic:** Turning audited API test cases into an automated suite, running it and putting it in CI.

**Read first:** [../shared-rules.md](../shared-rules.md). It holds the rules every step follows: facts and missing information, real runs and their evidence, skill updates.

**Sources:** [POSTMAN], [NEWMAN], [GHA], [REF], [SPEC], [REQ], [PROJECT]. The codes are explained in `../SOURCES.md`.

**Input:** the final cases of each API from the api-test-design skill: the generated cases with the audit corrections, plus the added cases.

## Overview

Generated request scripts tend to fail in the same ways. Each step below is built to prevent one of them:

| Failure | How this skill prevents it |
| --- | --- |
| **Assertions copied from the response.** The agent runs the request, sees `{"id": 7}` and asserts it, so the test checks the system against itself. | Every assertion comes from the audited expected result, never from an observed response. |
| **Assertions that cannot fail.** `pm.expect(true)`, a status check only, or a check wrapped in `if (response ok)`. | The review step checks every assertion against the case. |
| **Tests that depend on each other's leftovers.** A reset password or a locked account breaks the next folder. | The collection design names what each folder changes and how the state is reset. |
| **Results that do not map back.** A report full of "Status code is 200" lines cannot be traced to case IDs. | Request names (or assertion names) carry the case ID. A script builds the per-case table. |

| Step | Writes | Who decides |
| --- | --- | --- |
| Collection design | Collection design file (once per project, extended per API) | Test data and reset strategy, run order |
| Requests of one API | The API's folder in the collection, and its data files | – |
| Review the requests | Findings and fixes, as their own commit | The human confirms the fixes |
| Run and triage | Newman reports, execution file of the API, failure triage | The verdict of every failure |
| CI pipeline | Workflow file, CI report | How known-defect cases are treated; which runs are the samples |
| Tool features | List of the tool features used, with evidence | – |

**Core rules:**

- **One step per prompt.** For a large API, write the requests one technique folder per prompt.
- **The expected result is the audited one.** Where the audit left a spec gap with a decision, assert the decided value. Where it left no decision, stop and ask.
- **No fabricated results.** Results come only from a Newman report produced by a real run. The agent never writes "passed" for a request it did not run. It never edits a report.
- **Evidence the project marks as the tester's own** (a run on their machine, a console screenshot) is produced by the human. The agent prepares the command and reads the report afterwards.
- **Secrets stay out of git.** Tokens are set by scripts at run time. A committed environment holds only the test accounts the system documents.

## Project context (read first)

Take these from the project's `CLAUDE.md` or its task description:

- The base URL, how to start and stop the system under test, and whether a start resets its data.
- Test accounts (from the system's documentation, never invented), and the rules that change shared state: lockout, password change, stock.
- Headers every request must carry, and how the project wants them shown (for example console output).
- The collection, environment, data file, report and execution file paths, and the request naming scheme.
- The CI requirements (platform, the sample runs it asks for, the report).
- The tool features the project asks to show.
- The commit format and the AI-use log.

If a value is missing, ask once and propose adding it to `CLAUDE.md`.

## Collection design

Write it once, before the first API, with [templates/collection-design.md](templates/collection-design.md). Extend it when a new API needs something new.

- **Folders:** one per API, with sub-folders per technique, plus a setup folder (login, test data) and, if needed, a reset folder.
- **Request names:** `<case ID> <short title>`. A read-back request carries the same ID (`<case ID> read-back`). For data-driven rows that are different cases, the case ID goes into the assertion name (see Run and triage).
- **Variables and scopes** [POSTMAN]:
  - environment: base URL, account names;
  - collection: values set by scripts during the run (tokens, ids of created objects);
  - data file: the rows of a data-driven request;
  - local: per-request temporaries.
  Never hard-code a URL or a token in a request.
- **Login:** setup requests log in and store the tokens. Each protected request uses the token of the role its case needs.
- **Required headers:** set them in the **collection-level pre-request script** with `pm.request.headers.upsert({key, value})`, so no request can miss them. Log them with `console.log`, together with the resolved URL (`pm.variables.replaceIn(pm.request.url.toString())`); otherwise the console shows `{{baseUrl}}`.
- **Test data and state:** for every folder, list the data it creates or changes and how that is undone.
  - Undo options: restart the system when a start reseeds it, use the folder's own data, or clean up in a later request.
  - Order the folders so that a lockout or a password change cannot break a later folder.
- **Data-driven folders:** move a group of cases that share one request and differ only in input and expected value into a CSV or JSON data file, one row per case, with the case ID as a column.
- **Assertion pattern** (one `pm.test` per check):
  - the status;
  - the body values the case names;
  - the schema, for documented responses only (`pm.response.to.have.jsonSchema(schema)`, with a schema written from the specification);
  - the headers the specification states;
  - for state changes, the read-back.

## Requests of one API

Write one request per final case, or one data-file row per case.

- **Each test** comes from the case's Expected column:
  - the status (or the status class for a spec gap decided as `4xx`);
  - the named body checks;
  - the read-back request after a state change;
  - for errors, that the body holds no stack trace or internal detail.
- **No assertion value** may come from a response observed by the agent. If a value is unknown, the case goes back to the audit.
- **Dropped cases get no request.** Cases that cannot be automated get a line in the execution file with the reason.
- **Write the collection as a Postman Collection v2.1 JSON file.** The human imports it into Postman when they want to use the app.

### From the case format to a request

The cases use the fixed case format of api-test-design. Each column maps to one part of the request:

| Case column | Postman |
| --- | --- |
| ID + Target | Request name `<ID> <short title>` |
| Endpoint | Method, and URL `{{baseUrl}}<path>`, with path parameters from Request data |
| Auth | Sent the way the model's "Auth transport" row says (for example `Authorization: Bearer <token>`). `none`: no credential. `<role> token`: the token variable `{{<role>Token}}` set by the setup folder. `expired` / `malformed` / `forged token`: the sample value from the model, kept as a collection variable. A `header:` in Request data overrides the transport for that case only |
| Request data | `path:` → URL, `query:` → params, `header:` → headers, `body:` → raw JSON body |
| Preconditions | Setup requests or a folder order from the collection design. A precondition that cannot be set up makes the case `[BLOCKED]` |
| Expected status | `pm.response.to.have.status(<code>)`, or for a class: `pm.expect(pm.response.code).to.be.within(400, 499)` |
| Expected assertions | One `pm.test` per line, named `<ID> <the line>`. `read-back:` becomes a following request `<ID> read-back`; `read-back (<who> token):` sends that request with the token of `<who>` instead of the case's. List forms: `length` → `pm.expect(list).to.have.lengthOf(n)` (or a comparison); `every` / `some` / `none` → `list.every(…)`, `list.some(…)`, `!list.some(…)` inside one `pm.expect`; `sorted by` → compare each item with the next |
| Flag | `[BLOCKED]` or `[NEEDS_CONFIRMATION]`: not automated until resolved (listed under "Cases not automated"). `[ASSUMPTION]`: automated, and the test name ends with `(assumption)` |

A line of Expected assertions that does not fit a form of the case format goes back to the audit. It is not guessed into a test.

## Review the requests

Review in a separate prompt, with findings first, then fixes as their own commit.

- **Count:** final cases = requests or data rows + cases marked not automatable.
- **Names:** every request maps to a case ID.
- **Assertions:**
  - each matches the case's audited expected result;
  - none is status-only when the case names body checks;
  - none is always true;
  - no checks hide inside an `if`.
- **State:** state-changing cases have their read-back; setup does not depend on a previous run.
- **Headers:** the required headers are present on every request (the collection script).
- **Optional (agent judgement, not a project rule):** to show that an assertion can fail, change one expected value on a scratch copy, run it, see it fail, then discard the copy.

## Run and triage

Follow [../shared-rules.md](../shared-rules.md) §2 (real runs and their evidence) for every run, including runs made only to review the requests.

1. **Run plan** in the reply: the command, the system commit and base URL, who runs it, the pre-checks and the evidence folder.
   - Pre-checks: `newman --version`, and the system answers (for example `curl -s -o /dev/null -w "%{http_code}" <base URL><path>`).
   - If the project requires the human's own run, or the agent cannot run it, stop with `[BLOCKED] run – <reason>` and give the human the full command below.
2. **Start the system as the project says.**
   - If a start reseeds the data, restart it before each official run.
   - Stop only the process you started (by its PID).
3. **Run Newman through the evidence wrapper** [NEWMAN], with the reports written into the evidence folder:

   ```bash
   <skills>/scripts/run_with_evidence.sh <evidence folder>/<YYYYMMDD-HHMM>_<scope> --run-by <agent|human> \
     --info "base URL=<url>" --info "system commit=<hash>" --version-cmd "npx newman --version" -- \
     npx newman run <collection> -e <environment> [--folder <folder>]… [-d <data file>] \
       -r cli,json,htmlextra \
       --reporter-json-export <evidence folder>/<run>/report.json \
       --reporter-htmlextra-export <evidence folder>/<run>/report.html
   ```

   - Check the installed flags with `newman run --help`.
   - The exit code is non-zero when an assertion fails. That is a result, not a reason to stop collecting evidence.
4. **Results table:**

   ```bash
   python3 <skill-dir>/scripts/newman_results.py <run>/report.json --console <run>/console.log [--id-from assertion] > <run>/results.md
   ```

   - The table has one row per case: the requests, the status codes, failed / total assertions, the result, the first failure, and the `console.log` line where the case starts. The counts follow the table.
   - Add the summary to the run's `README.md` (shared rules §2): counts, failures first, cases not run, anything not verified.
   - Copy the table into the API's execution file ([templates/execution.md](templates/execution.md)), with a link to the evidence folder.
   - Never type a result by hand.
   - A case "without assertions" is a defect of the request: fix it.
5. **Triage every failed case** and record the proposed verdict. Cite the evidence line it rests on.
   - **Product defect:** the system breaks a requirement. It goes to automation-bug-reporting.
   - **Test defect:** a wrong request or assertion. Fix it and rerun into a new evidence folder.
   - **Environment:** the system was not started or not reset. Fix it and rerun into a new evidence folder.
   - **Spec gap:** the expected result has no source, or rests on an `[ASSUMPTION]`. Back to the audit.

   The verdict is the human's. The code may be read here to explain a failure, never to change the expected result.

## CI pipeline

Use [templates/api-tests.yml](templates/api-tests.yml) for GitHub Actions [GHA]. The workflow:

1. checks out the tests;
2. checks out the system under test at a fixed commit;
3. installs and starts the system;
4. waits for the API to answer;
5. runs Newman;
6. uploads the HTML report as an artifact (`if: always()`).

- **Cases that find a real defect fail on every run.** How the pipeline treats them is the human's decision. Show the options:
  - (a) run them in their own step with `continue-on-error: true`, so the report still shows them and the job result says so;
  - (b) keep them in the main run and accept a red pipeline;
  - (c) exclude their folder with `--folder` selection in one named run.

  Whatever is chosen is written in the CI report. Never weaken an assertion to make a run pass.
- **The sample runs the project asks for** come from real commits and real workflow runs. The CI report links them and holds the human's screenshots.

## Tool features

List the tool features the suite really uses, each with its evidence: a file, a request name or a screenshot.

- Features run in the human's own account (workspace, monitor, mock server, cloud runs) are set up by the human, who also takes the screenshots.
- A feature that was not used is not listed.

## Every reply has exactly this shape

1. The step done, the API, the files, in one line.
2. The content, or the paths and the counts when it is long.
3. **Decisions needed:** every marker raised in the step (`[BLOCKED]` first, then `[NEEDS_CONFIRMATION]`, then `[ASSUMPTION]`), with its location, plus the open questions and the labels to confirm. For each: the issue, why the human decides, the options and a recommendation.
4. **Run evidence (raw output),** for a step that ran something: the evidence folder path, the exit code from `exit_code.txt`, and copied verbatim from `results.md`: the run line, the per-case table rows that failed, and the counts lines. A step that ran nothing says "no run". A run that could not be made says `[BLOCKED] run – <reason>`.
5. **AI self-review:** score [../review-rubric-shared.md](../review-rubric-shared.md) and the step's table of [review-rubric.md](review-rubric.md), then end with `Gate: passed` or `Gate: blocked by <criterion>`.
6. **Skill update proposals** ([../shared-rules.md](../shared-rules.md) §3), or "none". Each proposal names the concrete defect it comes from.
7. The commit made (or suggested) and the next step. Then stop.

## Commits and AI-use log

- **One commit per step**, in the project's message format.
- **Reports are committed as produced.**
- **Each fix found by the review is its own commit.**
- **AI-use log:** if the project keeps one, add the step's entry in the same turn.

## Integrity

| Excuse | Reality |
| --- | --- |
| "Run it once and paste the actual values as expected" | Then the suite tests the system against itself. The expected values come from the audit. |
| "The case fails, relax the assertion" | A failing case is a finding. Triage it; never weaken it to get green. |
| "Mark the case passed, the response looked right" | Only the Newman report says passed. No report, no result. |
| "Edit the HTML report to remove the setup noise" | Reports are never edited. Filter with `--folder` and run again. |
| "The run is blocked, write the expected outcome for now" | Raise `[BLOCKED] run` in the same reply and give the human the command. No result without a run. |
| "Generate the console screenshot / the run output for the human" | Evidence the project marks as the tester's own comes from the tester's run. |
| "List every Postman feature, the grader will not check" | Only features with evidence. |
