# Run evidence: 20261209-0451_ci-local-bc-known-defects-c-main

| Item | Value |
| --- | --- |
| Run by | agent |
| Started / ended | 2026-12-09T04:51:40+07:00 / 2026-12-09T04:51:47+07:00 |
| Hostname | hg |
| Command | see [command.txt](command.txt) |
| Exit code | 1 |

## Files

| File | Size (bytes) |
| --- | ---: |
| [command.txt](command.txt) | 470 |
| [console.log](console.log) | 89203 |
| [environment.txt](environment.txt) | 317 |
| [exit_code.txt](exit_code.txt) | 2 |
| [report.html](report.html) | 2411141 |
| [report.json](report.json) | 6241681 |

## Results

**Purpose:** local copy of the CI job (`.github/workflows/api-tests.yml`, step named in [environment.txt](environment.txt)); the 20 calls ran in the workflow's order on one backend started once by `scripts/with_backend.sh` (fresh seed before the first call only), as the job does.

**Counts** (from [results.md](results.md), built from [report.json](report.json) with `--id-from assertion`): 24 executed, 3 passed, 21 failed, 0 without assertions. Newman: 1 iteration(s), 115 request(s), 166 assertion(s), 28 failed. Exit code 1 ([exit_code.txt](exit_code.txt)).

**Failures:**

| Case | First failure | `console.log` line |
| --- | --- | ---: |
| C-029 | C-029 status 400 (assumption): expected response to have status code 400 but got 200 | 195 |
| C-042 | C-042 read-back: GET /api/products/:id → body.price == 100000 (assumption): expected '100000' to deeply equal 100000 | 369 |
| C-058 | C-058 read-back: GET /api/products/:id → body.price == 100000 (assumption): expected '100000' to deeply equal 100000 | 547 |
| C-063 | C-063 read-back: GET /api/products/:id → body.price == 100000 (assumption): expected '100000' to deeply equal 100000 | 679 |
| C-071 | C-071 status 400 (assumption): expected response to have status code 400 but got 200 | 753 |
| C-072 | C-072 status 400 (assumption): expected response to have status code 400 but got 200 | 795 |
| C-073 | C-073 status 400 (assumption): expected response to have status code 400 but got 200 | 837 |
| C-074 | C-074 status 404 (assumption): expected response to have status code 404 but got 200 | 879 |
| C-075 | C-075 status 404 (assumption): expected response to have status code 404 but got 200 | 921 |
| C-081 | C-081 status 404 (assumption): expected response to have status code 404 but got 200 | 1017 |
| C-083 | C-083 status 400 (assumption): expected response to have status code 400 but got 200 | 1114 |
| C-086 | C-086 status 404 (assumption): expected response to have status code 404 but got 200 | 1255 |
| C-087 | C-087 status 404 (assumption): expected response to have status code 404 but got 200 | 1316 |
| C-118 | C-118 status 400 (assumption): expected response to have status code 400 but got 200 | 1494 |
| C-119 | C-119 status 400 (assumption): expected response to have status code 400 but got 500 | 1503 |
| C-124 | C-124 status 400 (assumption): expected response to have status code 400 but got 500 | 1520 |
| C-129 | C-129 status 400 (assumption): expected response to have status code 400 but got 200 | 1593 |
| C-133 | C-133 status 404 (assumption): expected response to have status code 404 but got 200 | 1639 |
| C-105 | C-105 read-back: GET /api/products/:id → body.price == 100000 (assumption): expected '100000' to deeply equal 100000 | 1734 |
| C-113 | C-113 status 400 (assumption): expected response to have status code 400 but got 200 | 1823 |
| C-114 | C-114 status 400 (assumption): expected response to have status code 400 but got 200 | 1890 |

**Passed:** C-045, C-046, C-061.

**Listed cases that passed here:** C-045, C-046, C-061. They failed in the official run only on the even-id string price (BUG-15); here their products got odd ids.

**Not run (skipped by the collection, as designed):** 39 cases of the other group, 124 `'skip', <ID>, 'known-defects'` lines in [console.log](console.log): C-001, C-007, C-008, C-010, C-011, C-012, C-015, C-026, C-027, C-028, C-030, C-031, C-032, C-033, C-035, C-036, C-041, C-044, C-049, C-059, C-062, C-065, C-076, C-082, C-084, C-085, C-103, C-104, C-106, C-107, C-108, C-109, C-110, C-111, C-112, C-125, C-126, C-131, C-132.

**Group check:** every executed case is in `knownDefectCases`.

**Not verified:** the same run on the GitHub runner: it runs only after the orchestrator pushes the workflow.
