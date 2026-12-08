# Run evidence: 20261208-1327_dev-pool-a-full-reset-data

| Item | Value |
| --- | --- |
| Run by | agent |
| Started / ended | 2026-12-08T13:27:57+07:00 / 2026-12-08T13:28:03+07:00 |
| Hostname | hg |
| Command | see [command.txt](command.txt) |
| Exit code | 1 |

## Files

| File | Size (bytes) |
| --- | ---: |
| [command.txt](command.txt) | 489 |
| [console.log](console.log) | 60155 |
| [environment.txt](environment.txt) | 295 |
| [exit_code.txt](exit_code.txt) | 2 |
| [report.html](report.html) | 2313138 |
| [report.json](report.json) | 1745648 |

## Results

Dev run of the whole of pool A (agent run, **not an official run**): the three Newman calls of the planned official run, from one backend start (fresh seed; `kill` of its PID after). Purpose: check that the full collection runs with no script error before the student makes the official run. Script errors: 0 failed test scripts and 0 failed pre-request scripts (the Newman summary table at the end of [console.log](console.log)).

Folder `FR-03 Reset-password rejections (data-driven)` with data file `postman/data/fr03_reset_rejections.json` (see [command.txt](command.txt)).

**Counts** (from [results.md](results.md), built from [report.json](report.json)): 29 cases executed (one per iteration), 18 passed, 11 failed, 0 without assertions; 116 requests, 174 assertions, 21 failed (run line of `results.md`). Exit code 1 ([exit_code.txt](exit_code.txt)).

**Failures first.** Verdicts are proposals; the student decides them in the triage step. Candidate defects are numbered as in the request review: (1) 4-digit OTP, (2) `newPassword` not validated, (3) numeric OTP accepted, (4) stack trace in error answers, (5) lock still active after 30 s.

| Case | First failure | `console.log` line | Proposed verdict |
| --- | --- | ---: | --- |
| A-029, A-030, A-031, A-032, A-033, A-035, A-036, A-037, A-038, A-039 | `status 400 (assumption)`: got 200; the read-back login with the old password got 401 (password changed) | 574, 614, 654, 694, 734, 775, 816, 857, 898, 939 | Candidate defect (2) |
| A-014 | `no internal detail`: found `stack-frame line` and 3 other patterns (status 400) | 52 | Candidate defect (4) |

**Passed:** the other 18 cases ([results.md](results.md)).

**Not run:** none of the 29 cases. A-025..A-028 passed, but against a 4-digit OTP they do not reach the boundary values they target ([`postman/REQUEST_REVIEW.md`](../../../postman/REQUEST_REVIEW.md) row 8); a triage question.

**Not verified:** none.
