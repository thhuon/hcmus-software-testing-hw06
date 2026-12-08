# Pool A – FR-03 Forgot password and reset: execution with Postman + Newman

<!-- Run and triage step of api-test-automation (brief §6.4). Every request carries X-Student-Id: 23120046 (collection pre-request script).
     Results come only from the Newman reports, through newman_results.py. Never type a result by hand and never edit a report. -->

| Item | Value |
| --- | --- |
| Collection | `postman/HW06_EShop_API.postman_collection.json`, folder `Pool A – FR-03 Forgot password and reset`; environment `postman/environments/local.postman_environment.json` |
| Newman commands | Three calls, each in its own evidence folder (exact command in each `command.txt`): **main** – the folders `FR-03 Domain – forgot-password`, `FR-03 Domain – reset-password`, `FR-03 State transitions`, `FR-03 Security`, `FR-03 Schema and errors`, `FR-03 Added cases`, `FR-03 Lockout (slow)`, `FR-03 No Content-Type`; **forgot-data** – `FR-03 Forgot-password rejections (data-driven)` with `-d postman/data/fr03_forgot_rejections.json`; **reset-data** – `FR-03 Reset-password rejections (data-driven)` with `-d postman/data/fr03_reset_rejections.json`. All with `-r cli,json,htmlextra` |
| Run | 08/12/2026 13:57:01–13:57:49 (+07:00), **run by the student** (`run by: human`), hostname `hg`, base URL `http://localhost:3000`, system commit `85af3ba`, Newman 6.2.3 (`environment.txt`). Restarted before the run: yes – the first user registered got `id` 3, as in the agent's dev run from a fresh start (`report.json` of both main runs, request `A-001 setup register user1`) |
| Evidence folders | [main](../../evidence/runs/20261208-1357_official-pool-a-main/README.md), [forgot-data](../../evidence/runs/20261208-1357_official-pool-a-forgot-data/README.md), [reset-data](../../evidence/runs/20261208-1357_official-pool-a-reset-data/README.md) (each: README index, command, environment, `console.log`, `report.json`, `report.html`, `results.md`) |
| HTML reports | [main](../../evidence/runs/20261208-1357_official-pool-a-main/report.html), [forgot-data](../../evidence/runs/20261208-1357_official-pool-a-forgot-data/report.html), [reset-data](../../evidence/runs/20261208-1357_official-pool-a-reset-data/report.html) (htmlextra) |
| `X-Student-Id` screenshot | [newman-console-x-student-id.png](../../evidence/x-student-id/newman-console-x-student-id.png), the student's terminal during the main run |
| Cases executed / passed / failed | **74 / 39 / 35** (main 34 / 20 / 14, forgot-data 11 / 1 / 10, reset-data 29 / 18 / 11; run line and table of each `results.md`). 1 final case not automated (§2). 0 cases without assertions; 0 failed test or pre-request scripts (Newman summary table in each `console.log`) |
| Earlier runs | First official run [`20261208-1352_official-pool-a-*`](../../evidence/runs/20261208-1352_official-pool-a-main/README.md): invalid, the backend stopped during A-073's wait (`ECONNREFUSED`), superseded by this run. Agent dev run [`20261208-1327_dev-pool-a-full-*`](../../evidence/runs/20261208-1327_dev-pool-a-full-main/README.md): every case has the same result and first failure as this run (`diff` of the `results.md` files, OTP values aside) |

## 1. Results

Result per case from the official run's `results.md` files. "Automated request" is the folder and the case's own request (setup and read-back requests of the case are in the same folder, named with its ID); a data-driven case is a row of the data file sent through the folder's shared requests. The Bug column is filled in the bug-reporting step, after the student confirms the triage.

| ID | Automated request | Result | Bug |
| --- | --- | --- | --- |
| A-001 | `FR-03 Domain – forgot-password` › `A-001 forgot-password user1` | Fail | BUG-01 ([#1](https://github.com/thhuon/hcmus-software-testing-hw06/issues/1)) |
| A-002 | `FR-03 Forgot-password rejections (data-driven)` › data row A-002 | Fail |  |
| A-003 | `FR-03 Forgot-password rejections (data-driven)` › data row A-003 | Fail | BUG-04 ([#4](https://github.com/thhuon/hcmus-software-testing-hw06/issues/4)) |
| A-004 | `FR-03 Forgot-password rejections (data-driven)` › data row A-004 | Fail |  |
| A-005 | `FR-03 Forgot-password rejections (data-driven)` › data row A-005 | Fail |  |
| A-006 | `FR-03 Forgot-password rejections (data-driven)` › data row A-006 | Fail |  |
| A-007 | `FR-03 Forgot-password rejections (data-driven)` › data row A-007 | Fail |  |
| A-008 | `FR-03 Forgot-password rejections (data-driven)` › data row A-008 | Fail |  |
| A-009 | `FR-03 Forgot-password rejections (data-driven)` › data row A-009 | Fail |  |
| A-010 | `FR-03 Forgot-password rejections (data-driven)` › data row A-010 | Pass |  |
| A-011 | `FR-03 Domain – forgot-password` › `A-011 forgot-password user1 (second request)` | Fail | BUG-01 ([#1](https://github.com/thhuon/hcmus-software-testing-hw06/issues/1)) |
| A-012 | `FR-03 Domain – reset-password` › `A-012 reset with valid OTP` | Pass |  |
| A-013 | `FR-03 Reset-password rejections (data-driven)` › data row A-013 | Pass |  |
| A-014 | `FR-03 Reset-password rejections (data-driven)` › data row A-014 | Fail | BUG-04 ([#4](https://github.com/thhuon/hcmus-software-testing-hw06/issues/4)) |
| A-015 | `FR-03 Reset-password rejections (data-driven)` › data row A-015 | Pass |  |
| A-016 | `FR-03 Reset-password rejections (data-driven)` › data row A-016 | Pass |  |
| A-017 | `FR-03 Reset-password rejections (data-driven)` › data row A-017 | Pass |  |
| A-018 | `FR-03 Reset-password rejections (data-driven)` › data row A-018 | Pass |  |
| A-019 | `FR-03 Reset-password rejections (data-driven)` › data row A-019 | Pass |  |
| A-020 | `FR-03 Domain – reset-password` › `A-020 reset with user2 e-mail and user1 OTP` | Pass |  |
| A-021 | `FR-03 Reset-password rejections (data-driven)` › data row A-021 | Pass |  |
| A-022 | `FR-03 Reset-password rejections (data-driven)` › data row A-022 | Pass |  |
| A-023 | `FR-03 Domain – reset-password` › `A-023 reset with resetToken as a JSON number` | Fail | BUG-03 ([#3](https://github.com/thhuon/hcmus-software-testing-hw06/issues/3)) |
| A-024 | `FR-03 Reset-password rejections (data-driven)` › data row A-024 | Pass |  |
| A-025 | `FR-03 Reset-password rejections (data-driven)` › data row A-025 | Pass |  |
| A-026 | `FR-03 Reset-password rejections (data-driven)` › data row A-026 | Pass |  |
| A-027 | `FR-03 Reset-password rejections (data-driven)` › data row A-027 | Pass |  |
| A-028 | `FR-03 Reset-password rejections (data-driven)` › data row A-028 | Pass |  |
| A-029 | `FR-03 Reset-password rejections (data-driven)` › data row A-029 | Fail | BUG-02 ([#2](https://github.com/thhuon/hcmus-software-testing-hw06/issues/2)) |
| A-030 | `FR-03 Reset-password rejections (data-driven)` › data row A-030 | Fail | BUG-02 ([#2](https://github.com/thhuon/hcmus-software-testing-hw06/issues/2)) |
| A-031 | `FR-03 Reset-password rejections (data-driven)` › data row A-031 | Fail | BUG-02 ([#2](https://github.com/thhuon/hcmus-software-testing-hw06/issues/2)) |
| A-032 | `FR-03 Reset-password rejections (data-driven)` › data row A-032 | Fail | BUG-02 ([#2](https://github.com/thhuon/hcmus-software-testing-hw06/issues/2)) |
| A-033 | `FR-03 Reset-password rejections (data-driven)` › data row A-033 | Fail | BUG-02 ([#2](https://github.com/thhuon/hcmus-software-testing-hw06/issues/2)) |
| A-034 | `FR-03 Domain – reset-password` › `A-034 reset with 8-character password` | Pass |  |
| A-035 | `FR-03 Reset-password rejections (data-driven)` › data row A-035 | Fail | BUG-02 ([#2](https://github.com/thhuon/hcmus-software-testing-hw06/issues/2)) |
| A-036 | `FR-03 Reset-password rejections (data-driven)` › data row A-036 | Fail | BUG-02 ([#2](https://github.com/thhuon/hcmus-software-testing-hw06/issues/2)) |
| A-037 | `FR-03 Reset-password rejections (data-driven)` › data row A-037 | Fail | BUG-02 ([#2](https://github.com/thhuon/hcmus-software-testing-hw06/issues/2)) |
| A-038 | `FR-03 Reset-password rejections (data-driven)` › data row A-038 | Fail | BUG-02 ([#2](https://github.com/thhuon/hcmus-software-testing-hw06/issues/2)) |
| A-039 | `FR-03 Reset-password rejections (data-driven)` › data row A-039 | Fail | BUG-02 ([#2](https://github.com/thhuon/hcmus-software-testing-hw06/issues/2)) |
| A-040 | `FR-03 Domain – reset-password` › `A-040 reset user2 with OTP never issued` | Pass |  |
| A-041 | `FR-03 Domain – reset-password` › `A-041 reset with OTP sent before only in a rejected call` | Fail | BUG-02 ([#2](https://github.com/thhuon/hcmus-software-testing-hw06/issues/2)) |
| A-042 | `FR-03 Domain – reset-password` › `A-042 reset with used OTP` | Pass |  |
| A-044 | `FR-03 State transitions` › `A-044 reset NewPass1! with valid OTP` | Pass |  |
| A-045 | `FR-03 State transitions` › `A-045 forgot-password after a successful reset` | Fail | BUG-01 ([#1](https://github.com/thhuon/hcmus-software-testing-hw06/issues/1)) |
| A-046 | `FR-03 State transitions` › `A-046 second reset NewPass2@ with new OTP` | Pass |  |
| A-047 | `FR-03 State transitions` › `A-047 reset NewPass1! with newest of two OTPs` | Pass |  |
| A-048 | `FR-03 State transitions` › `A-048 reset user2 with its own OTP after user1 reset` | Pass |  |
| A-049 | `FR-03 State transitions` › `A-049 reset user1 after rejected call with user2 e-mail` | Pass |  |
| A-050 | `FR-03 State transitions` › `A-050 reset with right OTP after a wrong guess` | Pass |  |
| A-051 | `FR-03 Forgot-password rejections (data-driven)` › data row A-051 | Fail |  |
| A-052 | `FR-03 Forgot-password rejections (data-driven)` › data row A-052 | Fail |  |
| A-053 | `FR-03 Security` › `A-053 forgot-password with client resetToken 123456` | Fail | BUG-01 ([#1](https://github.com/thhuon/hcmus-software-testing-hw06/issues/1)) |
| A-054 | `FR-03 Security` › `A-054 forgot-password response holds no password` | Fail | BUG-01 ([#1](https://github.com/thhuon/hcmus-software-testing-hw06/issues/1)) |
| A-055 | `FR-03 Security` › `A-055 forgot-password user2 OTP differs from user1 OTP` | Fail | BUG-01 ([#1](https://github.com/thhuon/hcmus-software-testing-hw06/issues/1)) |
| A-056 | `FR-03 Reset-password rejections (data-driven)` › data row A-056 | Pass |  |
| A-057 | `FR-03 Reset-password rejections (data-driven)` › data row A-057 | Pass |  |
| A-058 | `FR-03 Reset-password rejections (data-driven)` › data row A-058 | Pass |  |
| A-059 | `FR-03 Reset-password rejections (data-driven)` › data row A-059 | Pass |  |
| A-060 | `FR-03 Security` › `A-060 reset with SQL metacharacters in newPassword` | Pass |  |
| A-061 | `FR-03 Security` › `A-061 reset with HTML in newPassword` | Pass |  |
| A-062 | `FR-03 Security` › `A-062 reset user2 with user1 OTP, user2 has no OTP` | Pass |  |
| A-063 | `FR-03 Security` › `A-063 reset user1 with extra id of user2` | Pass |  |
| A-064 | `FR-03 Security` › `A-064 reset response holds no password` | Pass |  |
| A-065 | `FR-03 Security` › `A-065 11th wrong OTP guess` | Pass |  |
| A-066 | `FR-03 Schema and errors` › `A-066 forgot-password response schema` | Fail | BUG-01 ([#1](https://github.com/thhuon/hcmus-software-testing-hw06/issues/1)) |
| A-067 | `FR-03 Schema and errors` › `A-067 forgot-password with unknown field note` | Fail | BUG-01 ([#1](https://github.com/thhuon/hcmus-software-testing-hw06/issues/1)) |
| A-068 | `FR-03 Schema and errors` › `A-068 reset with unknown field note` | Pass |  |
| A-069 | `FR-03 Reset-password rejections (data-driven)` › data row A-069 | Pass |  |
| A-070 | `FR-03 Added cases` › `A-070 reset with newPassword equal to current password` | Pass |  |
| A-071 | `FR-03 Added cases` › `A-071 forgot-password with spaces around email` | Fail |  |
| A-072 | `FR-03 Added cases` › `A-072 reset with spaces around resetToken` | Fail |  |
| A-073 | `FR-03 Lockout (slow)` › `A-073 reset while account is locked` | Fail | BUG-05 ([#5](https://github.com/thhuon/hcmus-software-testing-hw06/issues/5)) |
| A-074 | `FR-03 Added cases` › `A-074 reset response holds a confirmation message` | Pass |  |
| A-075 | `FR-03 No Content-Type` › `A-075 forgot-password with no Content-Type header` | Fail | BUG-04 ([#4](https://github.com/thhuon/hcmus-software-testing-hw06/issues/4)) |

## 2. Cases not automated

| ID | Reason |
| --- | --- |
| A-043 | `[BLOCKED] OTP lifetime – needed from: document`: [SRS] SEC-07 l. 284 says the OTP expires, but no document gives the lifetime, so the case has no wait to automate (`02_audit.md` §2 Q3 and correction l. 62; `postman/COLLECTION_DESIGN.md` §8). Once a lifetime is given, it can use the wait mechanism of A-073 |

## 3. Failure triage

Verdicts **confirmed by the student on 08/12/2026** (decisions 1-a, 2-a, 3-a, 4-a, below the table); before that they were the orchestrator's proposals. Candidate product defects: (1) 4-digit OTP, (2) `newPassword` not validated, (3) numeric OTP accepted, (4) stack trace in error answers, (5) lock still active after 30 s. "Spec gap": the failing assertion rests on an `[ASSUMPTION]` or on a fact no document gives, so it goes back to the audit, not to a bug report. Evidence lines are in the official run's `console.log` of the named run; the response bodies are in its `report.json`.

| ID | First failure | Evidence (file, line) | Verdict | Reason | Action |
| --- | --- | --- | --- | --- | --- |
| A-001 | A-001 body.resetToken matches ^[0-9]{6}$: expected '9310' to match /^[0-9]{6}$/ | `main` `console.log` l. 12 | Product defect (1) | Step 1 returns a 4-digit OTP; [SRS] FR-03 l. 51 and SEC-07 l. 284 give 6 digits | BUG-01 ([#1](https://github.com/thhuon/hcmus-software-testing-hw06/issues/1)) |
| A-002 | A-002 status 400 (assumption): expected response to have status code 400 but got 404 | `forgot-data` `console.log` l. 14 | Spec gap | Got 404, the case expects 400 from [SLIDE] p. 24 under `[ASSUMPTION]`; no document gives the code | Back to the audit: the student decides the code |
| A-003 | A-003 no internal detail: internal detail patterns found: expected [ 'stack-frame line', …(3) ] to deeply equal [] | `forgot-data` `console.log` l. 35 | Product defect (4) | Malformed JSON answers with an HTML error page holding a stack trace and absolute paths; [OWASP-API] API8, the case's source. The status 400 assertion passed | BUG-04 ([#4](https://github.com/thhuon/hcmus-software-testing-hw06/issues/4)) |
| A-004 | A-004 status 400 (assumption): expected response to have status code 400 but got 404 | `forgot-data` `console.log` l. 58 | Spec gap | Got 404, the case expects 400 from [SLIDE] p. 24 under `[ASSUMPTION]`; no document gives the code | Back to the audit: the student decides the code |
| A-005 | A-005 status 400 (assumption): expected response to have status code 400 but got 404 | `forgot-data` `console.log` l. 80 | Spec gap | Got 404, the case expects 400 from [SLIDE] p. 24 under `[ASSUMPTION]`; no document gives the code | Back to the audit: the student decides the code |
| A-006 | A-006 status 400 (assumption): expected response to have status code 400 but got 404 | `forgot-data` `console.log` l. 102 | Spec gap | Got 404, the case expects 400 from [SLIDE] p. 24 under `[ASSUMPTION]`; no document gives the code | Back to the audit: the student decides the code |
| A-007 | A-007 status 400 (assumption): expected response to have status code 400 but got 404 | `forgot-data` `console.log` l. 124 | Spec gap | Got 404, the case expects 400 from [SLIDE] p. 24 under `[ASSUMPTION]`; no document gives the code | Back to the audit: the student decides the code |
| A-008 | A-008 status 400 (assumption): expected response to have status code 400 but got 404 | `forgot-data` `console.log` l. 146 | Spec gap | Got 404, the case expects 400 from [SLIDE] p. 24 under `[ASSUMPTION]`; no document gives the code | Back to the audit: the student decides the code |
| A-009 | A-009 status 400 (assumption): expected response to have status code 400 but got 404 | `forgot-data` `console.log` l. 168 | Spec gap | Got 404, the case expects 400 from [SLIDE] p. 24 under `[ASSUMPTION]`; no document gives the code | Back to the audit: the student decides the code |
| A-011 | A-011 body.resetToken matches ^[0-9]{6}$: expected '2459' to match /^[0-9]{6}$/ | `main` `console.log` l. 38 | Product defect (1) | Step 1 returns a 4-digit OTP; [SRS] FR-03 l. 51 and SEC-07 l. 284 give 6 digits | BUG-01 ([#1](https://github.com/thhuon/hcmus-software-testing-hw06/issues/1)) |
| A-014 | A-014 no internal detail: internal detail patterns found: expected [ 'stack-frame line', …(3) ] to deeply equal [] | `reset-data` `console.log` l. 52 | Product defect (4) | Malformed JSON answers with an HTML error page holding a stack trace and absolute paths; [OWASP-API] API8, the case's source. The status 400 assertion passed | BUG-04 ([#4](https://github.com/thhuon/hcmus-software-testing-hw06/issues/4)) |
| A-023 | A-023 status 400 (assumption): expected response to have status code 400 but got 200 | `main` `console.log` l. 162 | Product defect (3) | A JSON-number `resetToken` is accepted and the password changes (read-back 401); every field is a string (audit decision row 13) | BUG-03 ([#3](https://github.com/thhuon/hcmus-software-testing-hw06/issues/3)) |
| A-029 | A-029 status 400 (assumption): expected response to have status code 400 but got 200 | `reset-data` `console.log` l. 574 | Product defect (2) | The reset accepts a `newPassword` that breaks the password rule and changes the password (read-back with the old password: 401); [SRS] FR-01 l. 34, FR-03 l. 58 | BUG-02 ([#2](https://github.com/thhuon/hcmus-software-testing-hw06/issues/2)) |
| A-030 | A-030 status 400 (assumption): expected response to have status code 400 but got 200 | `reset-data` `console.log` l. 614 | Product defect (2) | The reset accepts a `newPassword` that breaks the password rule and changes the password (read-back with the old password: 401); [SRS] FR-01 l. 34, FR-03 l. 58 | BUG-02 ([#2](https://github.com/thhuon/hcmus-software-testing-hw06/issues/2)) |
| A-031 | A-031 status 400 (assumption): expected response to have status code 400 but got 200 | `reset-data` `console.log` l. 654 | Product defect (2) | The reset accepts a `newPassword` that breaks the password rule and changes the password (read-back with the old password: 401); [SRS] FR-01 l. 34, FR-03 l. 58 | BUG-02 ([#2](https://github.com/thhuon/hcmus-software-testing-hw06/issues/2)) |
| A-032 | A-032 status 400 (assumption): expected response to have status code 400 but got 200 | `reset-data` `console.log` l. 694 | Product defect (2) | The reset accepts a `newPassword` that breaks the password rule and changes the password (read-back with the old password: 401); [SRS] FR-01 l. 34, FR-03 l. 58 | BUG-02 ([#2](https://github.com/thhuon/hcmus-software-testing-hw06/issues/2)) |
| A-033 | A-033 status 400 (assumption): expected response to have status code 400 but got 200 | `reset-data` `console.log` l. 734 | Product defect (2) | The reset accepts a `newPassword` that breaks the password rule and changes the password (read-back with the old password: 401); [SRS] FR-01 l. 34, FR-03 l. 58 | BUG-02 ([#2](https://github.com/thhuon/hcmus-software-testing-hw06/issues/2)) |
| A-035 | A-035 status 400 (assumption): expected response to have status code 400 but got 200 | `reset-data` `console.log` l. 775 | Product defect (2) | The reset accepts a `newPassword` that breaks the password rule and changes the password (read-back with the old password: 401); [SRS] FR-01 l. 34, FR-03 l. 58 | BUG-02 ([#2](https://github.com/thhuon/hcmus-software-testing-hw06/issues/2)) |
| A-036 | A-036 status 400 (assumption): expected response to have status code 400 but got 200 | `reset-data` `console.log` l. 816 | Product defect (2) | The reset accepts a `newPassword` that breaks the password rule and changes the password (read-back with the old password: 401); [SRS] FR-01 l. 34, FR-03 l. 58 | BUG-02 ([#2](https://github.com/thhuon/hcmus-software-testing-hw06/issues/2)) |
| A-037 | A-037 status 400 (assumption): expected response to have status code 400 but got 200 | `reset-data` `console.log` l. 857 | Product defect (2) | The reset accepts a `newPassword` that breaks the password rule and changes the password (read-back with the old password: 401); [SRS] FR-01 l. 34, FR-03 l. 58 | BUG-02 ([#2](https://github.com/thhuon/hcmus-software-testing-hw06/issues/2)) |
| A-038 | A-038 status 400 (assumption): expected response to have status code 400 but got 200 | `reset-data` `console.log` l. 898 | Product defect (2) | The reset accepts a `newPassword` that breaks the password rule and changes the password (read-back with the old password: 401); [SRS] FR-01 l. 34, FR-03 l. 58 | BUG-02 ([#2](https://github.com/thhuon/hcmus-software-testing-hw06/issues/2)) |
| A-039 | A-039 status 400 (assumption): expected response to have status code 400 but got 200 | `reset-data` `console.log` l. 939 | Product defect (2) | The reset accepts a `newPassword` that breaks the password rule and changes the password (read-back with the old password: 401); [SRS] FR-01 l. 34, FR-03 l. 58 | BUG-02 ([#2](https://github.com/thhuon/hcmus-software-testing-hw06/issues/2)) |
| A-041 | A-041 precondition: reset NewPa1! rejected (4xx): expected 200 to be within 400..499 | `main` `console.log` l. 258 | Product defect (2), case blocked | The setup reset with the 7-character `NewPa1!` was accepted and used the OTP, so the case's class ("an OTP sent only in a rejected call stays valid") was not tested | BUG-02 ([#2](https://github.com/thhuon/hcmus-software-testing-hw06/issues/2)) (blocked case); rerun when `NewPa1!` is rejected |
| A-045 | A-045 body.resetToken matches ^[0-9]{6}$: expected '2306' to match /^[0-9]{6}$/ | `main` `console.log` l. 383 | Product defect (1) | Step 1 returns a 4-digit OTP; [SRS] FR-03 l. 51 and SEC-07 l. 284 give 6 digits | BUG-01 ([#1](https://github.com/thhuon/hcmus-software-testing-hw06/issues/1)) |
| A-051 | A-051 status 400 (assumption): expected response to have status code 400 but got 404 | `forgot-data` `console.log` l. 213 | Spec gap | Got 404, the case expects 400 from [SLIDE] p. 24 under `[ASSUMPTION]`; no document gives the code | Back to the audit: the student decides the code |
| A-052 | A-052 status 400 (assumption): expected response to have status code 400 but got 404 | `forgot-data` `console.log` l. 235 | Spec gap | Got 404, the case expects 400 from [SLIDE] p. 24 under `[ASSUMPTION]`; no document gives the code | Back to the audit: the student decides the code |
| A-053 | A-053 body.resetToken matches ^(?!123456$)[0-9]{6}$: expected '4668' to match /^(?!123456$)[0-9]{6}$/ | `main` `console.log` l. 686 | Product defect (1) | Step 1 returns a 4-digit OTP; [SRS] FR-03 l. 51 and SEC-07 l. 284 give 6 digits | BUG-01 ([#1](https://github.com/thhuon/hcmus-software-testing-hw06/issues/1)) |
| A-054 | A-054 body.resetToken matches ^[0-9]{6}$: expected '6144' to match /^[0-9]{6}$/ | `main` `console.log` l. 712 | Product defect (1) | Step 1 returns a 4-digit OTP; [SRS] FR-03 l. 51 and SEC-07 l. 284 give 6 digits | BUG-01 ([#1](https://github.com/thhuon/hcmus-software-testing-hw06/issues/1)) |
| A-055 | A-055 body.resetToken matches ^[0-9]{6}$: expected '4496' to match /^[0-9]{6}$/ | `main` `console.log` l. 739 | Product defect (1) | Step 1 returns a 4-digit OTP; [SRS] FR-03 l. 51 and SEC-07 l. 284 give 6 digits | BUG-01 ([#1](https://github.com/thhuon/hcmus-software-testing-hw06/issues/1)) |
| A-066 | A-066 schema: POST /api/forgot-password success response ([API] §1.3 l. 42): expected data to satisfy schema but found following errors:  data.resetToken should match pattern "^[0-9]{6}$" | `main` `console.log` l. 1152 | Product defect (1) | Step 1 returns a 4-digit OTP; [SRS] FR-03 l. 51 and SEC-07 l. 284 give 6 digits | BUG-01 ([#1](https://github.com/thhuon/hcmus-software-testing-hw06/issues/1)) |
| A-067 | A-067 body.resetToken matches ^[0-9]{6}$: expected '2143' to match /^[0-9]{6}$/ | `main` `console.log` l. 1181 | Product defect (1) | Step 1 returns a 4-digit OTP; [SRS] FR-03 l. 51 and SEC-07 l. 284 give 6 digits | BUG-01 ([#1](https://github.com/thhuon/hcmus-software-testing-hw06/issues/1)) |
| A-071 | A-071 status 400 (assumption): expected response to have status code 400 but got 404 | `main` `console.log` l. 1274 | Spec gap | Got 404, the case expects 400 from [SLIDE] p. 24 under `[ASSUMPTION]`; no document gives the code | Back to the audit: the student decides the code |
| A-072 | A-072 body.message exists: message key in the body: expected false to equal true | `main` `console.log` l. 1293 | Spec gap | `body.message exists` fails: the error body uses an `error` key; no document gives an error body ([API] §1.4 documents the success body only). Status 400 and the read-back passed | Back to the audit |
| A-073 | A-073 read-back: POST /api/login → body.token exists: token key in the login body: expected false to equal true | `main` `console.log` l. 1363 | Product defect (5) | The account is still locked 35014 ms after the 3rd failed login (403 "locked"), against the 30 s of [SRS] FR-02 l. 42. Preconditions held: OTP 8 ms, reset 28 ms after the 3rd login, reset 2xx. The case's own class (a reset during the lock) cannot be judged while the login stays locked | BUG-05 ([#5](https://github.com/thhuon/hcmus-software-testing-hw06/issues/5)); the case's class stays open |
| A-075 | A-075 status 400 (assumption): expected response to have status code 400 but got 500 | `main` `console.log` l. 1441 | Product defect (4); status: spec gap | No `Content-Type` gives 500 with a stack trace (`TypeError … req.body`). The 400 rests on the case's `[ASSUMPTION]`; a 5xx for a client request is named for the student | BUG-04 ([#4](https://github.com/thhuon/hcmus-software-testing-hw06/issues/4)) (the `500` is part of it, decision 2-a) |

Count by verdict: product defect (1) 8 cases, (2) 10 cases + A-041 blocked, (3) 1, (4) 3 (A-003, A-014, A-075), (5) 1; spec gap 11 (10 status `404` instead of the assumed `400`, plus A-072).

**Student decisions (08/12/2026):**

| # | Point | Decision |
| --- | --- | --- |
| 1 | The five candidate product defects (1)–(5) | (a) All five confirmed: each becomes a bug report and an issue |
| 2 | A-075's `500` | (a) Part of bug (4): the `500` is a detail of the stack-trace report, not a separate bug |
| 3 | The 11 spec-gap findings (`404` for the assumed `400`; `error` key for `message`) | (a) The expected results stay as they are: the cases keep failing and are reported as specification-gap findings, not bugs. Observed behaviour is not a source of truth |
| 4 | The login answer that returns the user record with the password (§5) | (a) A separate bug report with the `report.json` evidence |

## 4. Passes and fails that do not reach their class

Notes from `postman/REQUEST_REVIEW.md` (rows 5–6 and 8–13, design points decided by the student on 08/12/2026, option (a)). They say what a result does **not** show; the result itself stays as the report gives it.

| Case | Note | Source |
| --- | --- | --- |
| A-002, A-013 | "No body" is sent as 0 body bytes **with** the JSON `Content-Type` header, the API's normal contract ([API] §1.3 l. 36, §1.4 l. 46). A request with no `Content-Type` at all is A-075's class | Review row 5, option (a) |
| A-073 | The lock after the 3rd failed login follows from [SRS] FR-02 l. 42 and is **not checked** by a precondition test (the three precondition tests check `body.token absent`). In this run the 3rd login answered `403 Forbidden` (`main` `console.log` l. 1381–1388) | Review row 6, option (a) |
| A-025, A-026, A-027, A-028 | Passed, but the wrong OTPs are derived from a 4-digit OTP (3, 5, 4 and 4 characters), so the boundary values 5 and 7 and the 6-character / 6-digit wrong-OTP classes are not reached while step 1 returns 4 digits | Review row 8 |
| A-050 | Passed; the wrong OTP was a 4-digit one, not the "wrong 6-digit `resetToken`" of the Target | Review row 9 |
| A-065 | Passed; the 6-digit guesses could never equal a 4-digit OTP, so the probe was not one against a 6-digit OTP | Review row 10 |
| A-012 and the other resets with the issued OTP | Passed, but the valid class "issued OTP of exactly 6 digits" was always represented by a 4-digit OTP | Review row 11 |
| A-041 | Failed at its precondition; the case request never tested its class (§3) | Review row 12 |
| A-073 | Failed; with the login still locked at 35 s the run cannot tell whether the reset during the lock changed the password, the case's class | Review row 13 |

These cases are rerun once step 1 returns 6-digit OTPs; until then their class is open.

## 5. Observations outside the cases

Seen in the responses of this run while checking the triage; no case asserts them. The student decided to report them as one separate bug (decision 4-a, §3): [BUG-06](../../bugs/BUG_REPORT.md#bug-06) ([#6](https://github.com/thhuon/hcmus-software-testing-hw06/issues/6)).

| Observation | Evidence | Rule |
| --- | --- | --- |
| The login answer returns the whole user record: `password` in plain text (`"password":"NewPass1!"`), `reset_token`, `login_attempts`, `locked_until` | `main` `report.json`, response of `A-012 read-back` (`console.log` l. 93) | [OWASP-API] API3 Broken Object Property Level Authorization (excessive data exposure); SEC list of [SRS] (the student picks the item) |
| Passwords appear to be stored in plain text: the login answer above echoes the password as sent | Same response | [SRS] SEC list (the student picks the item); the storage itself is a code fact (`code-facts.md`) |

## 6. Not verified

- `Not verified: why the backend stopped during the first official run – its terminal output was not captured.`
- `Not verified: the retry loops of A-020 and A-023 (a second OTP when the first one starts with 0) – no run triggered a retry.`
