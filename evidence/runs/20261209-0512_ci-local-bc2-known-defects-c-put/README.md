# Run evidence: 20261209-0512_ci-local-bc2-known-defects-c-put

| Item | Value |
| --- | --- |
| Run by | agent |
| Started / ended | 2026-12-09T05:12:11+07:00 / 2026-12-09T05:12:20+07:00 |
| Hostname | hg |
| Command | see [command.txt](command.txt) |
| Exit code | 1 |

## Files

| File | Size (bytes) |
| --- | ---: |
| [command.txt](command.txt) | 539 |
| [console.log](console.log) | 121570 |
| [environment.txt](environment.txt) | 329 |
| [exit_code.txt](exit_code.txt) | 2 |
| [report.html](report.html) | 3950327 |
| [report.json](report.json) | 4772373 |

## Results

**Purpose:** local copy of the CI job (`.github/workflows/api-tests.yml`, step named in [environment.txt](environment.txt)) after the student's decision (a) of 09/12/2026: the 8 pool C cases that read `body.price` by id are listed under known defects (178 IDs). The 20 calls ran in the workflow's order on one backend started once by `scripts/with_backend.sh` (fresh seed before the first call only), as the job does.

**Counts** (from [results.md](results.md), built from [report.json](report.json) with `--id-from assertion`): 27 executed, 0 passed, 27 failed, 0 without assertions. Newman: 27 iteration(s), 189 request(s), 351 assertion(s), 52 failed. Exit code 1 ([exit_code.txt](exit_code.txt)).

**Failures:**

| Case | First failure | `console.log` line |
| --- | --- | ---: |
| C-037 | C-037 status 400 (assumption): expected response to have status code 400 but got 200 | 50 |
| C-038 | C-038 status 400 (assumption): expected response to have status code 400 but got 200 | 131 |
| C-039 | C-039 status 400 (assumption): expected response to have status code 400 but got 200 | 213 |
| C-040 | C-040 status 400 (assumption): expected response to have status code 400 but got 200 | 295 |
| C-043 | C-043 status 400 (assumption): expected response to have status code 400 but got 200 | 377 |
| C-047 | C-047 status 400 (assumption): expected response to have status code 400 but got 200 | 463 |
| C-048 | C-048 status 400 (assumption): expected response to have status code 400 but got 200 | 545 |
| C-050 | C-050 status 400 (assumption): expected response to have status code 400 but got 200 | 627 |
| C-051 | C-051 status 400 (assumption): expected response to have status code 400 but got 200 | 709 |
| C-052 | C-052 status 400 (assumption): expected response to have status code 400 but got 200 | 791 |
| C-053 | C-053 status 400 (assumption): expected response to have status code 400 but got 200 | 873 |
| C-054 | C-054 status 400 (assumption): expected response to have status code 400 but got 200 | 955 |
| C-055 | C-055 status 400 (assumption): expected response to have status code 400 but got 200 | 1037 |
| C-056 | C-056 status 400 (assumption): expected response to have status code 400 but got 200 | 1119 |
| C-057 | C-057 status 400 (assumption): expected response to have status code 400 but got 200 | 1201 |
| C-060 | C-060 status 400 (assumption): expected response to have status code 400 but got 200 | 1283 |
| C-064 | C-064 status 400 (assumption): expected response to have status code 400 but got 200 | 1365 |
| C-093 | C-093 status 401 (assumption): expected response to have status code 401 but got 200 | 1447 |
| C-094 | C-094 status 401 (assumption): expected response to have status code 401 but got 200 | 1529 |
| C-095 | C-095 status 401 (assumption): expected response to have status code 401 but got 200 | 1611 |
| C-096 | C-096 status 401 (assumption): expected response to have status code 401 but got 200 | 1693 |
| C-097 | C-097 status 403 (assumption): expected response to have status code 403 but got 200 | 1775 |
| C-120 | C-120 no internal detail: internal detail patterns found: expected [ 'stack-frame line', …(3) ] to deeply equal [] | 1857 |
| C-121 | C-121 status 400 (assumption): expected response to have status code 400 but got 200 | 1939 |
| C-122 | C-122 no internal detail: internal detail patterns found: expected [ 'stack-frame line', …(3) ] to deeply equal [] | 2021 |
| C-123 | C-123 status 400 (assumption): expected response to have status code 400 but got 200 | 2104 |
| C-128 | C-128 status 400 (assumption): expected response to have status code 400 but got 200 | 2183 |

**Passed:** none.

**Not run (skipped by the collection, as designed):** 0 cases of the other group, 0 `'skip', <ID>, 'known-defects'` lines in [console.log](console.log).

**Group check:** every executed case is in `knownDefectCases`.

**Not verified:** the same run on the GitHub runner: it runs only after the orchestrator pushes.
