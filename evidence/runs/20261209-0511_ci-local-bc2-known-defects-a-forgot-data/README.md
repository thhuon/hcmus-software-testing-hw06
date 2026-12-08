# Run evidence: 20261209-0511_ci-local-bc2-known-defects-a-forgot-data

| Item | Value |
| --- | --- |
| Run by | agent |
| Started / ended | 2026-12-09T05:11:25+07:00 / 2026-12-09T05:11:29+07:00 |
| Hostname | hg |
| Command | see [command.txt](command.txt) |
| Exit code | 1 |

## Files

| File | Size (bytes) |
| --- | ---: |
| [command.txt](command.txt) | 548 |
| [console.log](console.log) | 18461 |
| [environment.txt](environment.txt) | 330 |
| [exit_code.txt](exit_code.txt) | 2 |
| [report.html](report.html) | 449636 |
| [report.json](report.json) | 1908584 |

## Results

**Purpose:** local copy of the CI job (`.github/workflows/api-tests.yml`, step named in [environment.txt](environment.txt)) after the student's decision (a) of 09/12/2026: the 8 pool C cases that read `body.price` by id are listed under known defects (178 IDs). The 20 calls ran in the workflow's order on one backend started once by `scripts/with_backend.sh` (fresh seed before the first call only), as the job does.

**Counts** (from [results.md](results.md), built from [report.json](report.json) with `--id-from assertion`): 10 executed, 0 passed, 10 failed, 0 without assertions. Newman: 11 iteration(s), 20 request(s), 40 assertion(s), 10 failed. Exit code 1 ([exit_code.txt](exit_code.txt)).

**Failures:**

| Case | First failure | `console.log` line |
| --- | --- | ---: |
| A-002 | A-002 status 400 (assumption): expected response to have status code 400 but got 404 | 14 |
| A-003 | A-003 no internal detail: internal detail patterns found: expected [ 'stack-frame line', …(3) ] to deeply equal [] | 35 |
| A-004 | A-004 status 400 (assumption): expected response to have status code 400 but got 404 | 58 |
| A-005 | A-005 status 400 (assumption): expected response to have status code 400 but got 404 | 80 |
| A-006 | A-006 status 400 (assumption): expected response to have status code 400 but got 404 | 102 |
| A-007 | A-007 status 400 (assumption): expected response to have status code 400 but got 404 | 124 |
| A-008 | A-008 status 400 (assumption): expected response to have status code 400 but got 404 | 146 |
| A-009 | A-009 status 400 (assumption): expected response to have status code 400 but got 404 | 168 |
| A-051 | A-051 status 400 (assumption): expected response to have status code 400 but got 404 | 207 |
| A-052 | A-052 status 400 (assumption): expected response to have status code 400 but got 404 | 229 |

**Passed:** none.

**Not run (skipped by the collection, as designed):** 1 cases of the other group, 2 `'skip', <ID>, 'known-defects'` lines in [console.log](console.log): A-010.

**Group check:** every executed case is in `knownDefectCases`.

**Not verified:** the same run on the GitHub runner: it runs only after the orchestrator pushes.
