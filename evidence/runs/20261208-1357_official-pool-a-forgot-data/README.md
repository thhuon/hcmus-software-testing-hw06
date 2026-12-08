# Run evidence: 20261208-1357_official-pool-a-forgot-data

| Item | Value |
| --- | --- |
| Run by | human |
| Started / ended | 2026-12-08T13:57:41+07:00 / 2026-12-08T13:57:44+07:00 |
| Hostname | hg |
| Command | see [command.txt](command.txt) |
| Exit code | 1 |

## Files

| File | Size (bytes) |
| --- | ---: |
| [command.txt](command.txt) | 493 |
| [console.log](console.log) | 19129 |
| [environment.txt](environment.txt) | 263 |
| [exit_code.txt](exit_code.txt) | 2 |
| [report.html](report.html) | 488772 |
| [report.json](report.json) | 687255 |

## Results

**Official run of pool A** by the student (`run by: human`, [environment.txt](environment.txt); hostname `hg`, base URL `http://localhost:3000`). It replaces the first official run [`../20261208-1352_official-pool-a-main/`](../20261208-1352_official-pool-a-main/), which the backend outage made invalid. The backend was up for the whole run: no `ECONNREFUSED` in [console.log](console.log); 0 failed test scripts and 0 failed pre-request scripts (Newman summary table). Every case has the same result and the same first failure as the agent's dev run [`../20261208-1327_dev-pool-a-full-forgot-data/`](../20261208-1327_dev-pool-a-full-forgot-data/) (only the random OTP values differ; compared with `diff` on `results.md`).

**Counts** (from [results.md](results.md), built from [report.json](report.json)): 11 cases executed (one per iteration), 1 passed, 10 failed, 0 without assertions; 22 requests, 44 assertions, 10 failed. Exit code 1 ([exit_code.txt](exit_code.txt)).

**Failures first.** Verdicts are proposals; the student decides them in the triage step. Candidate defects: (1) 4-digit OTP, (2) `newPassword` not validated, (3) numeric OTP accepted, (4) stack trace in error answers, (5) lock still active after 30 s.

| Case | First failure | `console.log` line | Proposed verdict |
| --- | --- | ---: | --- |
| A-002, A-004, A-005, A-006, A-007, A-008, A-009, A-051, A-052 | `status 400 (assumption)`: got 404 | 14, 58, 80, 102, 124, 146, 168, 213, 235 | Specification-gap finding (assumed code) |
| A-003 | `no internal detail`: `stack-frame line` and 3 other patterns found (status 400) | 35 | Candidate defect (4) |

**Passed:** A-010.

**Not run:** none of the 11 cases.

**Not verified:** none.
