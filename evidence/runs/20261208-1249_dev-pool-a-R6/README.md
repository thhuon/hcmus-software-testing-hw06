# Run evidence: 20261208-1249_dev-pool-a-R6

| Item | Value |
| --- | --- |
| Run by | agent |
| Started / ended | 2026-12-08T12:49:27+07:00 / 2026-12-08T12:50:06+07:00 |
| Hostname | hg |
| Command | see [command.txt](command.txt) |
| Exit code | 1 |

## Files

| File | Size (bytes) |
| --- | ---: |
| [command.txt](command.txt) | 399 |
| [console.log](console.log) | 19814 |
| [environment.txt](environment.txt) | 260 |
| [exit_code.txt](exit_code.txt) | 2 |
| [report.json](report.json) | 886059 |

## Results

Dev run of batch R6 (agent run, not an official run): folders `FR-03 Schema and errors`, `FR-03 Added cases`, `FR-03 Lockout (slow)` and `FR-03 No Content-Type` in one run, no data file, backend started fresh before the run (`kill` of its PID after). **Superseded** by [`../20261208-1250_dev-pool-a-R6-fix1/`](../20261208-1250_dev-pool-a-R6-fix1/) because of a test defect found in A-075's request (below).

**Counts** (from [results.md](results.md), built from [report.json](report.json)): 9 cases executed, 3 passed, 6 failed, 0 without assertions; 33 requests, 55 assertions, 9 failed (run line of `results.md`). Exit code 1 ([exit_code.txt](exit_code.txt)).

**Failures first** (proposed verdicts; the verdict is the student's). The six failed cases and their first failures are the same as in the rerun; triage of A-066, A-067, A-071, A-072 and A-073 is in the rerun's README.

| Case | First failure | Evidence | Proposed verdict |
| --- | --- | --- | --- |
| A-066 | `A-066 schema …`: `data.resetToken should match pattern "^[0-9]{6}$"`; `A-066 body.resetToken matches ^[0-9]{6}$`: expected '2912' | `console.log` l. 14, 334–344 | Candidate product defect: 4-digit OTP (as R1–R5) |
| A-067 | `A-067 body.resetToken matches ^[0-9]{6}$`: expected '2728' | `console.log` l. 43, 346–349 | Candidate product defect: 4-digit OTP |
| A-071 | `A-071 status 400 (assumption)`: got 404; `A-071 body.message exists` | `console.log` l. 141, 351–359 | See rerun |
| A-072 | `A-072 body.message exists` | `console.log` l. 164, 361–364 | See rerun |
| A-073 | `A-073 read-back: POST /api/login → body.token exists` (login 403 after the 35 s wait) | `console.log` l. 280–292, 366–369 | See rerun |
| A-075 | `A-075 status 400 (assumption)`: got 500; `A-075 no internal detail` | `console.log` l. 303–308, 371–379 | **Test defect (proposed)**: `report.json` lists the request header `Content-Type: text/plain` for `A-075 forgot-password with no Content-Type header`. The request had no raw `language` option, unlike the configuration the pre-run verified (P1: raw `language: json` plus `protocolProfileBehavior.disabledSystemHeaders`). Fixed to match P1 and rerun into a new folder |

**Passed:** A-068, A-070, A-074 (`results.md`).

**Not run:** none of the batch's 9 cases.

**Not verified:**

- Whether the `Content-Type: text/plain` that `report.json` lists for A-075 was really on the wire. The header check [`../20261208-1251_dev-pool-a-R6-A075-header-check/`](../20261208-1251_dev-pool-a-R6-A075-header-check/) shows that `report.json` also lists a `Content-Type` that is not sent for the fixed request. So this run's A-075 verdict rests on a report field that does not show the wire. The fixed request follows the pre-run configuration that the design binds, and its wire headers were checked.
