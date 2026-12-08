# Run evidence: 20261208-1327_dev-pool-a-full-forgot-data

| Item | Value |
| --- | --- |
| Run by | agent |
| Started / ended | 2026-12-08T13:27:53+07:00 / 2026-12-08T13:27:57+07:00 |
| Hostname | hg |
| Command | see [command.txt](command.txt) |
| Exit code | 1 |

## Files

| File | Size (bytes) |
| --- | ---: |
| [command.txt](command.txt) | 493 |
| [console.log](console.log) | 18799 |
| [environment.txt](environment.txt) | 295 |
| [exit_code.txt](exit_code.txt) | 2 |
| [report.html](report.html) | 488772 |
| [report.json](report.json) | 687255 |

## Results

Dev run of the whole of pool A (agent run, **not an official run**): the three Newman calls of the planned official run, from one backend start (fresh seed; `kill` of its PID after). Purpose: check that the full collection runs with no script error before the student makes the official run. Script errors: 0 failed test scripts and 0 failed pre-request scripts (the Newman summary table at the end of [console.log](console.log)).

Folder `FR-03 Forgot-password rejections (data-driven)` with data file `postman/data/fr03_forgot_rejections.json` (see [command.txt](command.txt)).

**Counts** (from [results.md](results.md), built from [report.json](report.json)): 11 cases executed (one per iteration), 1 passed, 10 failed, 0 without assertions; 22 requests, 44 assertions, 10 failed (run line of `results.md`). Exit code 1 ([exit_code.txt](exit_code.txt)).

**Failures first.** Verdicts are proposals; the student decides them in the triage step. Candidate defects are numbered as in the request review: (1) 4-digit OTP, (2) `newPassword` not validated, (3) numeric OTP accepted, (4) stack trace in error answers, (5) lock still active after 30 s.

| Case | First failure | `console.log` line | Proposed verdict |
| --- | --- | ---: | --- |
| A-002, A-004, A-005, A-006, A-007, A-008, A-009, A-051, A-052 | `status 400 (assumption)`: got 404 | 14, 58, 80, 102, 124, 146, 168, 213, 235 | Specification-gap finding (the 400 rests on the case's `[ASSUMPTION]`) |
| A-003 | `no internal detail`: found `stack-frame line` and 3 other patterns (status 400) | 35 | Candidate defect (4) |

**Passed:** A-010.

**Not run:** none of the 11 cases.

**Not verified:** none.
