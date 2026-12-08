# Run evidence: 20261208-1357_official-pool-a-main

| Item | Value |
| --- | --- |
| Run by | human |
| Started / ended | 2026-12-08T13:57:01+07:00 / 2026-12-08T13:57:41+07:00 |
| Hostname | hg |
| Command | see [command.txt](command.txt) |
| Exit code | 1 |

## Files

| File | Size (bytes) |
| --- | ---: |
| [command.txt](command.txt) | 655 |
| [console.log](console.log) | 68185 |
| [environment.txt](environment.txt) | 263 |
| [exit_code.txt](exit_code.txt) | 2 |
| [report.html](report.html) | 3150489 |
| [report.json](report.json) | 2695248 |

## Results

**Official run of pool A** by the student (`run by: human`, [environment.txt](environment.txt); hostname `hg`, base URL `http://localhost:3000`). It replaces the first official run [`../20261208-1352_official-pool-a-main/`](../20261208-1352_official-pool-a-main/), which the backend outage made invalid. The backend was up for the whole run: no `ECONNREFUSED` in [console.log](console.log); 0 failed test scripts and 0 failed pre-request scripts (Newman summary table). Every case has the same result and the same first failure as the agent's dev run [`../20261208-1327_dev-pool-a-full-main/`](../20261208-1327_dev-pool-a-full-main/) (only the random OTP values differ; compared with `diff` on `results.md`).

**Counts** (from [results.md](results.md), built from [report.json](report.json)): 34 cases executed, 20 passed, 14 failed, 0 without assertions; 162 requests, 236 assertions, 20 failed. Exit code 1 ([exit_code.txt](exit_code.txt)).

**Failures first.** Verdicts are proposals; the student decides them in the triage step. Candidate defects: (1) 4-digit OTP, (2) `newPassword` not validated, (3) numeric OTP accepted, (4) stack trace in error answers, (5) lock still active after 30 s.

| Case | First failure | `console.log` line | Proposed verdict |
| --- | --- | ---: | --- |
| A-001, A-011, A-045, A-053, A-054, A-055, A-067 | `body.resetToken matches ^[0-9]{6}$` (A-053: `^(?!123456$)[0-9]{6}$`): a 4-digit value (e.g. '9310' in A-001) | 12, 38, 383, 686, 712, 739, 1181 | Candidate defect (1) |
| A-066 | `schema: POST /api/forgot-password success response`: `data.resetToken` fails the 6-digit pattern | 1152 | Candidate defect (1) |
| A-023 | `status 400 (assumption)`: got 200; the read-back login with the old password got 401 | 162 | Candidate defect (3) |
| A-041 | `precondition: reset NewPa1! rejected (4xx)`: got 200, so the setup step used the OTP | 258 | Not executed as designed: blocked by candidate defect (2) |
| A-071 | `status 400 (assumption)`: got 404 | 1274 | Specification-gap finding (assumed code) |
| A-072 | `body.message exists`: false (the error body uses an `error` key) | 1293 | Specification-gap finding (no document gives an error body) |
| A-073 | `read-back: POST /api/login → body.token exists`: the login answered 403 35014 ms after the 3rd failed login; OTP sent 8 ms and reset 28 ms after it, reset 2xx | 1363, 1402–1429 | Candidate defect (5) |
| A-075 | `status 400 (assumption)`: got 500; `no internal detail` failed | 1441 | Candidate defect (4) for the stack trace; the code is a specification-gap finding |

**Passed:** the other 20 cases ([results.md](results.md)).

**Not run:** none of the 34 cases.

**Screenshot:** the student's terminal during this run (A-073's 35 s wait, `X-Student-Id` log lines, window title `hg@hg`): [`../../x-student-id/newman-console-x-student-id.png`](../../x-student-id/newman-console-x-student-id.png).

**Not verified:** none.
