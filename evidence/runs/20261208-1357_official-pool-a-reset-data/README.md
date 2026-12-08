# Run evidence: 20261208-1357_official-pool-a-reset-data

| Item | Value |
| --- | --- |
| Run by | human |
| Started / ended | 2026-12-08T13:57:44+07:00 / 2026-12-08T13:57:49+07:00 |
| Hostname | hg |
| Command | see [command.txt](command.txt) |
| Exit code | 1 |

## Files

| File | Size (bytes) |
| --- | ---: |
| [command.txt](command.txt) | 489 |
| [console.log](console.log) | 60814 |
| [environment.txt](environment.txt) | 263 |
| [exit_code.txt](exit_code.txt) | 2 |
| [report.html](report.html) | 2313137 |
| [report.json](report.json) | 1745576 |
| [terminal-summary.png](terminal-summary.png) | 317768 |

## Results

**Official run of pool A** by the student (`run by: human`, [environment.txt](environment.txt); hostname `hg`, base URL `http://localhost:3000`). It replaces the first official run [`../20261208-1352_official-pool-a-main/`](../20261208-1352_official-pool-a-main/), which the backend outage made invalid. The backend was up for the whole run: no `ECONNREFUSED` in [console.log](console.log); 0 failed test scripts and 0 failed pre-request scripts (Newman summary table). Every case has the same result and the same first failure as the agent's dev run [`../20261208-1327_dev-pool-a-full-reset-data/`](../20261208-1327_dev-pool-a-full-reset-data/) (only the random OTP values differ; compared with `diff` on `results.md`).

**Counts** (from [results.md](results.md), built from [report.json](report.json)): 29 cases executed (one per iteration), 18 passed, 11 failed, 0 without assertions; 116 requests, 174 assertions, 21 failed. Exit code 1 ([exit_code.txt](exit_code.txt)).

**Failures first.** Verdicts are proposals; the student decides them in the triage step. Candidate defects: (1) 4-digit OTP, (2) `newPassword` not validated, (3) numeric OTP accepted, (4) stack trace in error answers, (5) lock still active after 30 s.

| Case | First failure | `console.log` line | Proposed verdict |
| --- | --- | ---: | --- |
| A-029, A-030, A-031, A-032, A-033, A-035, A-036, A-037, A-038, A-039 | `status 400 (assumption)`: got 200; the read-back login with the old password got 401 | 574, 614, 654, 694, 734, 775, 816, 857, 898, 939 | Candidate defect (2) |
| A-014 | `no internal detail`: `stack-frame line` and 3 other patterns found (status 400) | 52 | Candidate defect (4) |

**Passed:** the other 18 cases ([results.md](results.md)). A-025..A-028 passed, but against a 4-digit OTP they do not reach the boundary values they target ([`postman/REQUEST_REVIEW.md`](../../../postman/REQUEST_REVIEW.md) row 8); a triage question.

**Not run:** none of the 29 cases.

**Screenshot:** [terminal-summary.png](terminal-summary.png), taken by the student after the run (Newman summary table: 29 iterations, 116 requests, 174 assertions, 21 failed; first failures A-014, A-029..A-032). Added to the folder after the run; no file of the run was changed.

**Not verified:** none.
