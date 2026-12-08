# Run evidence: 20261209-0511_ci-local-bc2-known-defects-a-reset-data

| Item | Value |
| --- | --- |
| Run by | agent |
| Started / ended | 2026-12-09T05:11:29+07:00 / 2026-12-09T05:11:35+07:00 |
| Hostname | hg |
| Command | see [command.txt](command.txt) |
| Exit code | 1 |

## Files

| File | Size (bytes) |
| --- | ---: |
| [command.txt](command.txt) | 544 |
| [console.log](console.log) | 49096 |
| [environment.txt](environment.txt) | 329 |
| [exit_code.txt](exit_code.txt) | 2 |
| [report.html](report.html) | 931724 |
| [report.json](report.json) | 2325481 |

## Results

**Purpose:** local copy of the CI job (`.github/workflows/api-tests.yml`, step named in [environment.txt](environment.txt)) after the student's decision (a) of 09/12/2026: the 8 pool C cases that read `body.price` by id are listed under known defects (178 IDs). The 20 calls ran in the workflow's order on one backend started once by `scripts/with_backend.sh` (fresh seed before the first call only), as the job does.

**Counts** (from [results.md](results.md), built from [report.json](report.json) with `--id-from assertion`): 11 executed, 0 passed, 11 failed, 0 without assertions. Newman: 29 iteration(s), 44 request(s), 66 assertion(s), 21 failed. Exit code 1 ([exit_code.txt](exit_code.txt)).

**Failures:**

| Case | First failure | `console.log` line |
| --- | --- | ---: |
| A-014 | A-014 no internal detail: internal detail patterns found: expected [ 'stack-frame line', …(3) ] to deeply equal [] | 44 |
| A-029 | A-029 status 400 (assumption): expected response to have status code 400 but got 200 | 445 |
| A-030 | A-030 status 400 (assumption): expected response to have status code 400 but got 200 | 485 |
| A-031 | A-031 status 400 (assumption): expected response to have status code 400 but got 200 | 525 |
| A-032 | A-032 status 400 (assumption): expected response to have status code 400 but got 200 | 565 |
| A-033 | A-033 status 400 (assumption): expected response to have status code 400 but got 200 | 605 |
| A-035 | A-035 status 400 (assumption): expected response to have status code 400 but got 200 | 646 |
| A-036 | A-036 status 400 (assumption): expected response to have status code 400 but got 200 | 687 |
| A-037 | A-037 status 400 (assumption): expected response to have status code 400 but got 200 | 728 |
| A-038 | A-038 status 400 (assumption): expected response to have status code 400 but got 200 | 769 |
| A-039 | A-039 status 400 (assumption): expected response to have status code 400 but got 200 | 810 |

**Passed:** none.

**Not run (skipped by the collection, as designed):** 18 cases of the other group, 72 `'skip', <ID>, 'known-defects'` lines in [console.log](console.log): A-013, A-015, A-016, A-017, A-018, A-019, A-021, A-022, A-024, A-025, A-026, A-027, A-028, A-056, A-057, A-058, A-059, A-069.

**Group check:** every executed case is in `knownDefectCases`.

**Not verified:** the same run on the GitHub runner: it runs only after the orchestrator pushes.
