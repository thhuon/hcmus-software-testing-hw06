# HW06-AI – API Testing on EShop

| Student name | Student ID | Class | Exercise |
| --- | --- | --- | --- |
| HỒ THÙY HƯƠNG | 23120046 | CQ2023/3 | HW06-AI |

**AI declaration:** I use AI tools for the following tasks, as recorded in the AI Audit Report (Appendix) and `prompt_log.md`.

## Table of Contents

1. Environment and tools
2. Selected APIs and test basis
3. Method: guiding the AI step by step
4. API A
5. API B
6. API C
7. Execution: Postman and Newman
8. CI/CD
9. Bugs
10. AI test generator and Agent Skills
11. Test summary
12. AI Critique
13. Appendix – AI Audit Report

## 1. Environment and tools

## 2. Selected APIs and test basis

## 3. Method: guiding the AI step by step

## 4. API A

**Pool A – FR-03 Forgot password and reset (two steps):** `POST /api/forgot-password` (step 1, get an OTP) and `POST /api/reset-password` (step 2, set a new password with the OTP) ([API] §1.3–1.4). Working files: [apis/pool-a/](apis/pool-a/). Test cases with labels and results: sheet "Pool A FR-03" of [test-cases/HW06_Test_Cases.xlsx](test-cases/HW06_Test_Cases.xlsx).

### 4.1 Generation

- **Test basis given to the AI:** [API] §1.2–1.4, [SRS] §1 (seed accounts), FR-01 (password rule), FR-02 (lockout), FR-03, SEC-01–SEC-07. Not given: the backend code, earlier bug reports, the OpenAPI file ([01_generation.md](apis/pool-a/01_generation.md) header).
- **Guided in six sub-steps, one prompt each,** by an orchestrator with one sub-agent per sub-step or batch (briefs and run records in [agent-runs/](apis/pool-a/agent-runs/)): input and output model → 53 equivalence classes and boundaries (14 for step 1, 39 for step 2) → domain cases in five batches → state transitions → security → schema and error responses with a coverage table. I reviewed the model and the class table before any case was written.
- **69 cases generated** (target ≥ 35, brief §6.1): domain A-001..A-043, state transitions A-044..A-050, security A-051..A-065, schema and errors A-066..A-069. By category: 18 happy path, 40 validation and bad input, 6 AuthN / AuthZ, 5 state and data errors.
- **Error codes:** neither [API] nor [SRS] states any 4xx or 5xx code, so every rejection code comes from the lecture's table ([SLIDE] p. 24) and is marked `[ASSUMPTION]`.

### 4.2 Audit

[02_audit.md](apis/pool-a/02_audit.md): every AI case labelled with its reason and the source it rests on.

| Label | Count | Cases |
| --- | ---: | --- |
| VALID | 63 | |
| INVALID | 0 | |
| INCOMPLETE | 6 | A-043 (status for an expired OTP), A-053, A-067, A-068 (flag closed by the decision on unknown fields), A-063 (same, plus a missing read-back of user1's new password), A-055 (one line joined two sources) – each with its corrected version |

The audit also holds my decisions on the gaps of the specification (§2): the status mapping for rejections, unknown body fields ignored, every field a string, the expired OTP.

### 4.3 Cases the AI missed

[03_extension.md](apis/pool-a/03_extension.md): six cases I added, A-070..A-075, each with "why the AI missed it".

| ID | What it tests | Result |
| --- | --- | --- |
| A-070 | New password equal to the current one | Pass |
| A-071 | Spaces around `email` (copy and paste) | Fail – specification gap (`404`, the assumed code is `400`) |
| A-072 | Spaces around `resetToken` | Fail – specification gap (error body uses `error`, not `message`) |
| A-073 | Reset while the account is locked by FR-02 | Fail – [BUG-05](bugs/BUG_REPORT.md#bug-05) (lock longer than 30 s) |
| A-074 | Confirmation message after a reset | Pass |
| A-075 | Body with no `Content-Type` header | Fail – [BUG-04](bugs/BUG_REPORT.md#bug-04) (`500` with a stack trace) |

### 4.4 Execution and bugs

- **Automation:** [04_execution.md](apis/pool-a/04_execution.md). 34 cases have their own requests and 40 run as data rows (11 for step 1, 29 for step 2) in [postman/HW06_EShop_API.postman_collection.json](postman/HW06_EShop_API.postman_collection.json). Every case registers its own accounts. Every request carries `X-Student-Id: 23120046`. A-043 is not automated (`[BLOCKED]`: no document gives the OTP lifetime).
- **Official run:** by me on 08/12/2026 at 13:57, against `localhost:3000`, system commit `85af3ba`, with a fresh backend. Three Newman calls, with evidence folders [main](evidence/runs/20261208-1357_official-pool-a-main/README.md), [forgot-data](evidence/runs/20261208-1357_official-pool-a-forgot-data/README.md) and [reset-data](evidence/runs/20261208-1357_official-pool-a-reset-data/README.md). Each folder holds the HTML report, `report.json`, the console and `results.md`.
- **Results: 74 executed, 39 passed, 35 failed** (`results.md` of the three runs).
- **Triage, with verdicts confirmed by me** (§3 of the execution file):
  - **24 failed cases are product defects, reported as six bugs** (BUG-01..BUG-05; BUG-06 comes from the responses).
  - **11 failed cases are specification-gap findings.** Ten answer `404` where the assumed code is `400`, and A-072's error body has no `message`. Their expected results stay as written, because observed behaviour is not a source of truth.
- **Classes not reached:** while step 1 returns 4-digit OTPs, some passes do not reach their class: A-025..A-028, A-050, A-065, and the valid resets (§4 of the execution file).

| Bug | Title | Found by | Severity (proposed) |
| --- | --- | --- | --- |
| [BUG-01](bugs/BUG_REPORT.md#bug-01) | Forgot-password returns a 4-digit OTP instead of 6 digits | AI cases A-001, A-011, A-045, A-053..A-055, A-066, A-067 | High |
| [BUG-02](bugs/BUG_REPORT.md#bug-02) | Reset accepts a `newPassword` that breaks FR-01 (also missing, `null`, empty) | AI cases A-029..A-033, A-035..A-039 | High |
| [BUG-03](bugs/BUG_REPORT.md#bug-03) | Reset accepts `resetToken` as a JSON number | AI case A-023 | Medium |
| [BUG-04](bugs/BUG_REPORT.md#bug-04) | Malformed JSON or no `Content-Type` returns a stack trace with server paths | AI cases A-003, A-014; my case A-075 | Medium |
| [BUG-05](bugs/BUG_REPORT.md#bug-05) | Account still locked 35 s after the 3rd failed login | My case A-073 (the AI missed it) | Medium |
| [BUG-06](bugs/BUG_REPORT.md#bug-06) | Login returns the password in clear text | Observed in the read-back responses; no case | Critical |

## 5. API B

### 5.1 Generation

### 5.2 Audit

### 5.3 Cases the AI missed

### 5.4 Execution and bugs

## 6. API C

### 6.1 Generation

### 6.2 Audit

### 6.3 Cases the AI missed

### 6.4 Execution and bugs

## 7. Execution: Postman and Newman

### 7.1 `X-Student-Id` pre-request script

### 7.2 Postman features used

### 7.3 Newman report

## 8. CI/CD

## 9. Bugs

All bugs: [bugs/BUG_REPORT.md](bugs/BUG_REPORT.md), filed on the Issues page of this repository: <https://github.com/thhuon/hcmus-software-testing-hw06/issues> (#1–#6 for pool A). Each bug quotes the requirement it breaks and the evidence of the official run.

| API | Bugs | Of which the AI's cases found | Found only by my cases | Outside the cases |
| --- | ---: | ---: | ---: | ---: |
| A – FR-03 | 6 (BUG-01..BUG-06) | 4 (BUG-01..BUG-04) | 1 (BUG-05) | 1 (BUG-06) |

Four of the six were already reported in the HW02 group tracker (BUG-01: #3, BUG-02: #2 and #8, BUG-05: #91, BUG-06: #121). The automated run confirms them on the API (Outcome column of the bug report).

## 10. AI test generator and Agent Skills

## 11. Test summary

Numbers from [test-cases/HW06_Test_Cases.xlsx](test-cases/HW06_Test_Cases.xlsx) (Summary sheet, built by script) and the Newman runs.

| API | Generated by AI | VALID / INVALID / INCOMPLETE | Added by me | Final cases | Executed | Passed | Failed | Bugs |
| --- | ---: | --- | ---: | ---: | ---: | ---: | ---: | ---: |
| A – FR-03 | 69 | 63 / 0 / 6 | 6 | 75 | 74 | 39 | 35 | 6 |
| B – FR-08 | | | | | | | | |
| C – FR-15 | | | | | | | | |

## 12. AI Critique

## 13. Appendix – AI Audit Report
