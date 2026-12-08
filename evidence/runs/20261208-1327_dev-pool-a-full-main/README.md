# Run evidence: 20261208-1327_dev-pool-a-full-main

| Item | Value |
| --- | --- |
| Run by | agent |
| Started / ended | 2026-12-08T13:27:11+07:00 / 2026-12-08T13:27:53+07:00 |
| Hostname | hg |
| Command | see [command.txt](command.txt) |
| Exit code | 1 |

## Files

| File | Size (bytes) |
| --- | ---: |
| [command.txt](command.txt) | 655 |
| [console.log](console.log) | 67557 |
| [environment.txt](environment.txt) | 295 |
| [exit_code.txt](exit_code.txt) | 2 |
| [report.html](report.html) | 3150493 |
| [report.json](report.json) | 2695292 |

## Results

Dev run of the whole of pool A (agent run, **not an official run**): the three Newman calls of the planned official run, from one backend start (fresh seed; `kill` of its PID after). Purpose: check that the full collection runs with no script error before the student makes the official run. Script errors: 0 failed test scripts and 0 failed pre-request scripts (the Newman summary table at the end of [console.log](console.log)).

Folders: `FR-03 Domain – forgot-password`, `FR-03 Domain – reset-password`, `FR-03 State transitions`, `FR-03 Security`, `FR-03 Schema and errors`, `FR-03 Added cases`, `FR-03 Lockout (slow)`, `FR-03 No Content-Type` (see [command.txt](command.txt)).

**Counts** (from [results.md](results.md), built from [report.json](report.json)): 34 cases executed, 20 passed, 14 failed, 0 without assertions; 162 requests, 236 assertions, 20 failed (run line of `results.md`). Exit code 1 ([exit_code.txt](exit_code.txt)).

**Failures first.** Verdicts are proposals; the student decides them in the triage step. Candidate defects are numbered as in the request review: (1) 4-digit OTP, (2) `newPassword` not validated, (3) numeric OTP accepted, (4) stack trace in error answers, (5) lock still active after 30 s.

| Case | First failure | `console.log` line | Proposed verdict |
| --- | --- | ---: | --- |
| A-001, A-011, A-045, A-053, A-054, A-055, A-067 | `body.resetToken matches ^[0-9]{6}$` (A-053: `^(?!123456$)[0-9]{6}$`): got a 4-digit value (e.g. '2799' in A-001) | 6, 32, 377, 680, 706, 733, 1175 | Candidate defect (1) |
| A-066 | `schema: POST /api/forgot-password success response`: `data.resetToken` fails the 6-digit pattern | 1146 | Candidate defect (1) |
| A-023 | `status 400 (assumption)`: got 200; the read-back login with the old password got 401 (password changed) | 156, 182–192 | Candidate defect (3) |
| A-041 | `precondition: reset NewPa1! rejected (4xx)`: got 200, so the OTP was used by the setup step; the two case assertions then fail as a consequence | 252, 275–291 | Case not executed as designed: blocked by candidate defect (2) |
| A-071 | `status 400 (assumption)`: got 404 | 1268 | Specification-gap finding (assumed code); same verdict as the R6 rerun |
| A-072 | `body.message exists`: false (the error body uses an `error` key) | 1287 | Specification-gap finding (no document gives an error body) |
| A-073 | `read-back: POST /api/login → body.token exists`: login answered 403 35014 ms after the 3rd failed login; preconditions held (OTP 9 ms, reset 36 ms after it, reset 2xx) | 1357, 1402–1429 | Candidate defect (5) |
| A-075 | `status 400 (assumption)`: got 500; `no internal detail` failed | 1435 | Candidate defect (4) for the stack trace; the code is a specification-gap finding, a 5xx for a client request named for the student |

**Passed:** the other 20 cases of the run ([results.md](results.md)), including A-060 and A-063 with their numbered read-back tests.

**Not run:** none of the 34 cases.

**Not verified:** none beyond the earlier note on `report.json` request headers (A-075's headers on the wire were checked in [`../20261208-1251_dev-pool-a-R6-A075-header-check/`](../20261208-1251_dev-pool-a-R6-A075-header-check/)).
