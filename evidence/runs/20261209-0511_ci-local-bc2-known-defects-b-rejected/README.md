# Run evidence: 20261209-0511_ci-local-bc2-known-defects-b-rejected

| Item | Value |
| --- | --- |
| Run by | agent |
| Started / ended | 2026-12-09T05:11:50+07:00 / 2026-12-09T05:11:55+07:00 |
| Hostname | hg |
| Command | see [command.txt](command.txt) |
| Exit code | 1 |

## Files

| File | Size (bytes) |
| --- | ---: |
| [command.txt](command.txt) | 551 |
| [console.log](console.log) | 45261 |
| [environment.txt](environment.txt) | 330 |
| [exit_code.txt](exit_code.txt) | 2 |
| [report.html](report.html) | 1670864 |
| [report.json](report.json) | 3864604 |

## Results

**Purpose:** local copy of the CI job (`.github/workflows/api-tests.yml`, step named in [environment.txt](environment.txt)) after the student's decision (a) of 09/12/2026: the 8 pool C cases that read `body.price` by id are listed under known defects (178 IDs). The 20 calls ran in the workflow's order on one backend started once by `scripts/with_backend.sh` (fresh seed before the first call only), as the job does.

**Counts** (from [results.md](results.md), built from [report.json](report.json) with `--id-from assertion`): 9 executed, 0 passed, 9 failed, 0 without assertions. Newman: 9 iteration(s), 81 request(s), 153 assertion(s), 16 failed. Exit code 1 ([exit_code.txt](exit_code.txt)).

**Failures:**

| Case | First failure | `console.log` line |
| --- | --- | ---: |
| B-008 | B-008 no internal detail: internal detail patterns found: expected [ 'stack-frame line', …(3) ] to deeply equal [] | 55 |
| B-009 | B-009 status 400 (assumption): status 200, expected 400: expected false to be true | 160 |
| B-010 | B-010 status 400 (assumption): status 200, expected 400: expected false to be true | 263 |
| B-011 | B-011 status 400 (assumption): status 200, expected 400: expected false to be true | 367 |
| B-012 | B-012 status 400 (assumption): status 200, expected 400: expected false to be true | 470 |
| B-013 | B-013 status 400 (assumption): status 200, expected 400: expected false to be true | 574 |
| B-038 | B-038 status 400 (assumption): status 200, expected 400: expected false to be true | 678 |
| B-039 | B-039 no internal detail: internal detail patterns found: expected [ 'stack-frame line', …(3) ] to deeply equal [] | 783 |
| B-040 | B-040 status 400 (assumption): status 200, expected 400: expected false to be true | 885 |

**Passed:** none.

**Not run (skipped by the collection, as designed):** 0 cases of the other group, 0 `'skip', <ID>, 'known-defects'` lines in [console.log](console.log).

**Group check:** every executed case is in `knownDefectCases`.

**Not verified:** the same run on the GitHub runner: it runs only after the orchestrator pushes.
