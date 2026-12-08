# Run evidence: 20261209-0452_ci-local-bc-known-defects-c-delete

| Item | Value |
| --- | --- |
| Run by | agent |
| Started / ended | 2026-12-09T04:52:04+07:00 / 2026-12-09T04:52:09+07:00 |
| Hostname | hg |
| Command | see [command.txt](command.txt) |
| Exit code | 1 |

## Files

| File | Size (bytes) |
| --- | ---: |
| [command.txt](command.txt) | 549 |
| [console.log](console.log) | 38785 |
| [environment.txt](environment.txt) | 332 |
| [exit_code.txt](exit_code.txt) | 2 |
| [report.html](report.html) | 1263262 |
| [report.json](report.json) | 2457303 |

## Results

**Purpose:** local copy of the CI job (`.github/workflows/api-tests.yml`, step named in [environment.txt](environment.txt)); the 20 calls ran in the workflow's order on one backend started once by `scripts/with_backend.sh` (fresh seed before the first call only), as the job does.

**Counts** (from [results.md](results.md), built from [report.json](report.json) with `--id-from assertion`): 9 executed, 0 passed, 9 failed, 0 without assertions. Newman: 9 iteration(s), 63 request(s), 108 assertion(s), 14 failed. Exit code 1 ([exit_code.txt](exit_code.txt)).

**Failures:**

| Case | First failure | `console.log` line |
| --- | --- | ---: |
| C-077 | C-077 status 400 (assumption): expected response to have status code 400 but got 200 | 50 |
| C-078 | C-078 status 400 (assumption): expected response to have status code 400 but got 200 | 127 |
| C-079 | C-079 status 400 (assumption): expected response to have status code 400 but got 200 | 204 |
| C-080 | C-080 status 404 (assumption): expected response to have status code 404 but got 200 | 281 |
| C-098 | C-098 status 401 (assumption): expected response to have status code 401 but got 200 | 358 |
| C-099 | C-099 status 401 (assumption): expected response to have status code 401 but got 200 | 435 |
| C-100 | C-100 status 401 (assumption): expected response to have status code 401 but got 200 | 512 |
| C-101 | C-101 status 401 (assumption): expected response to have status code 401 but got 200 | 589 |
| C-102 | C-102 status 403 (assumption): expected response to have status code 403 but got 200 | 666 |

**Passed:** none.

**Not run (skipped by the collection, as designed):** 0 cases of the other group, 0 `'skip', <ID>, 'known-defects'` lines in [console.log](console.log).

**Group check:** every executed case is in `knownDefectCases`.

**Not verified:** the same run on the GitHub runner: it runs only after the orchestrator pushes the workflow.
