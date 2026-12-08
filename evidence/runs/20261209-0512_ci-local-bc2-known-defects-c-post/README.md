# Run evidence: 20261209-0512_ci-local-bc2-known-defects-c-post

| Item | Value |
| --- | --- |
| Run by | agent |
| Started / ended | 2026-12-09T05:12:04+07:00 / 2026-12-09T05:12:11+07:00 |
| Hostname | hg |
| Command | see [command.txt](command.txt) |
| Exit code | 1 |

## Files

| File | Size (bytes) |
| --- | ---: |
| [command.txt](command.txt) | 543 |
| [console.log](console.log) | 112810 |
| [environment.txt](environment.txt) | 330 |
| [exit_code.txt](exit_code.txt) | 2 |
| [report.html](report.html) | 3821485 |
| [report.json](report.json) | 12850044 |

## Results

**Purpose:** local copy of the CI job (`.github/workflows/api-tests.yml`, step named in [environment.txt](environment.txt)) after the student's decision (a) of 09/12/2026: the 8 pool C cases that read `body.price` by id are listed under known defects (178 IDs). The 20 calls ran in the workflow's order on one backend started once by `scripts/with_backend.sh` (fresh seed before the first call only), as the job does.

**Counts** (from [results.md](results.md), built from [report.json](report.json) with `--id-from assertion`): 29 executed, 0 passed, 29 failed, 0 without assertions. Newman: 29 iteration(s), 145 request(s), 319 assertion(s), 55 failed. Exit code 1 ([exit_code.txt](exit_code.txt)).

**Failures:**

| Case | First failure | `console.log` line |
| --- | --- | ---: |
| C-002 | C-002 status 400 (assumption): expected response to have status code 400 but got 200 | 49 |
| C-003 | C-003 status 400 (assumption): expected response to have status code 400 but got 200 | 113 |
| C-004 | C-004 status 400 (assumption): expected response to have status code 400 but got 200 | 177 |
| C-005 | C-005 status 400 (assumption): expected response to have status code 400 but got 200 | 242 |
| C-006 | C-006 status 400 (assumption): expected response to have status code 400 but got 200 | 307 |
| C-009 | C-009 status 400 (assumption): expected response to have status code 400 but got 200 | 372 |
| C-013 | C-013 status 400 (assumption): expected response to have status code 400 but got 200 | 441 |
| C-014 | C-014 status 400 (assumption): expected response to have status code 400 but got 200 | 506 |
| C-016 | C-016 status 400 (assumption): expected response to have status code 400 but got 200 | 571 |
| C-017 | C-017 status 400 (assumption): expected response to have status code 400 but got 200 | 635 |
| C-018 | C-018 status 400 (assumption): expected response to have status code 400 but got 200 | 700 |
| C-019 | C-019 status 400 (assumption): expected response to have status code 400 but got 200 | 765 |
| C-020 | C-020 status 400 (assumption): expected response to have status code 400 but got 200 | 830 |
| C-021 | C-021 status 400 (assumption): expected response to have status code 400 but got 200 | 895 |
| C-022 | C-022 status 400 (assumption): expected response to have status code 400 but got 200 | 960 |
| C-023 | C-023 status 400 (assumption): expected response to have status code 400 but got 200 | 1025 |
| C-024 | C-024 status 400 (assumption): expected response to have status code 400 but got 200 | 1090 |
| C-025 | C-025 status 400 (assumption): expected response to have status code 400 but got 200 | 1155 |
| C-034 | C-034 status 400 (assumption): expected response to have status code 400 but got 200 | 1220 |
| C-088 | C-088 status 401 (assumption): expected response to have status code 401 but got 200 | 1285 |
| C-089 | C-089 status 401 (assumption): expected response to have status code 401 but got 200 | 1350 |
| C-090 | C-090 status 401 (assumption): expected response to have status code 401 but got 200 | 1415 |
| C-091 | C-091 status 401 (assumption): expected response to have status code 401 but got 200 | 1480 |
| C-092 | C-092 status 403 (assumption): expected response to have status code 403 but got 200 | 1545 |
| C-115 | C-115 no internal detail: internal detail patterns found: expected [ 'stack-frame line', …(3) ] to deeply equal [] | 1610 |
| C-116 | C-116 status 400 (assumption): expected response to have status code 400 but got 200 | 1675 |
| C-117 | C-117 no internal detail: internal detail patterns found: expected [ 'stack-frame line', …(3) ] to deeply equal [] | 1740 |
| C-127 | C-127 status 400 (assumption): expected response to have status code 400 but got 200 | 1806 |
| C-130 | C-130 status 400 (assumption): expected response to have status code 400 but got 200 | 1871 |

**Passed:** none.

**Not run (skipped by the collection, as designed):** 0 cases of the other group, 0 `'skip', <ID>, 'known-defects'` lines in [console.log](console.log).

**Group check:** every executed case is in `knownDefectCases`.

**Not verified:** the same run on the GitHub runner: it runs only after the orchestrator pushes.
