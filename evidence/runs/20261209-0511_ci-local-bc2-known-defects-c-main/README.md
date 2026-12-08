# Run evidence: 20261209-0511_ci-local-bc2-known-defects-c-main

| Item | Value |
| --- | --- |
| Run by | agent |
| Started / ended | 2026-12-09T05:11:55+07:00 / 2026-12-09T05:12:03+07:00 |
| Hostname | hg |
| Command | see [command.txt](command.txt) |
| Exit code | 1 |

## Files

| File | Size (bytes) |
| --- | ---: |
| [command.txt](command.txt) | 472 |
| [console.log](console.log) | 98493 |
| [environment.txt](environment.txt) | 317 |
| [exit_code.txt](exit_code.txt) | 2 |
| [report.html](report.html) | 3136690 |
| [report.json](report.json) | 6998603 |

## Results

**Purpose:** local copy of the CI job (`.github/workflows/api-tests.yml`, step named in [environment.txt](environment.txt)) after the student's decision (a) of 09/12/2026: the 8 pool C cases that read `body.price` by id are listed under known defects (178 IDs). The 20 calls ran in the workflow's order on one backend started once by `scripts/with_backend.sh` (fresh seed before the first call only), as the job does.

**Counts** (from [results.md](results.md), built from [report.json](report.json) with `--id-from assertion`): 32 executed, 8 passed, 24 failed, 0 without assertions. Newman: 1 iteration(s), 152 request(s), 235 assertion(s), 31 failed. Exit code 1 ([exit_code.txt](exit_code.txt)).

**Failures:**

| Case | First failure | `console.log` line |
| --- | --- | ---: |
| C-029 | C-029 status 400 (assumption): expected response to have status code 400 but got 200 | 195 |
| C-042 | C-042 read-back: GET /api/products/:id → body.price == 100000 (assumption): expected '100000' to deeply equal 100000 (read-back product id 46, even) | 388 |
| C-045 | C-045 read-back: GET /api/products/:id → body.price == 100000 (assumption): expected '100000' to deeply equal 100000 (read-back product id 48, even) | 464 |
| C-046 | C-046 read-back: GET /api/products/:id → body.price == 1 (assumption): expected '1' to deeply equal 1 (read-back product id 50, even) | 509 |
| C-058 | C-058 read-back: GET /api/products/:id → body.price == 100000 (assumption): expected '100000' to deeply equal 100000 (read-back product id 52, even) | 583 |
| C-061 | C-061 read-back: GET /api/products/:id → body.price == 100000 (assumption): expected '100000' to deeply equal 100000 (read-back product id 54, even) | 656 |
| C-063 | C-063 read-back: GET /api/products/:id → body.price == 100000 (assumption): expected '100000' to deeply equal 100000 (read-back product id 56, even) | 730 |
| C-071 | C-071 status 400 (assumption): expected response to have status code 400 but got 200 | 813 |
| C-072 | C-072 status 400 (assumption): expected response to have status code 400 but got 200 | 855 |
| C-073 | C-073 status 400 (assumption): expected response to have status code 400 but got 200 | 897 |
| C-074 | C-074 status 404 (assumption): expected response to have status code 404 but got 200 | 939 |
| C-075 | C-075 status 404 (assumption): expected response to have status code 404 but got 200 | 981 |
| C-081 | C-081 status 404 (assumption): expected response to have status code 404 but got 200 | 1077 |
| C-083 | C-083 status 400 (assumption): expected response to have status code 400 but got 200 | 1183 |
| C-086 | C-086 status 404 (assumption): expected response to have status code 404 but got 200 | 1324 |
| C-087 | C-087 status 404 (assumption): expected response to have status code 404 but got 200 | 1385 |
| C-118 | C-118 status 400 (assumption): expected response to have status code 400 but got 200 | 1563 |
| C-119 | C-119 status 400 (assumption): expected response to have status code 400 but got 500 | 1572 |
| C-124 | C-124 status 400 (assumption): expected response to have status code 400 but got 500 | 1589 |
| C-129 | C-129 status 400 (assumption): expected response to have status code 400 but got 200 | 1662 |
| C-133 | C-133 status 404 (assumption): expected response to have status code 404 but got 200 | 1708 |
| C-105 | C-105 read-back: GET /api/products/:id → body.price == 100000 (assumption): expected '100000' to deeply equal 100000 | 1803 |
| C-113 | C-113 status 400 (assumption): expected response to have status code 400 but got 200 | 1892 |
| C-114 | C-114 status 400 (assumption): expected response to have status code 400 but got 200 | 1959 |

**Passed:** C-036, C-041, C-044, C-049, C-059, C-062, C-065, C-082.

**Listed cases that passed here:** C-036 (read-back product id 43, odd), C-041 (read-back product id 45, odd), C-044 (read-back product id 47, odd), C-049 (read-back product id 51, odd), C-059 (read-back product id 53, odd), C-062 (read-back product id 55, odd), C-065 (read-back product id 57, odd), C-082 (read-back product id 65, odd). They are the 8 cases moved from the gate by the student's decision (a); they passed in the official run too, and their pass depends on the id parity (BUG-15), which `continue-on-error` makes harmless.

**Not run (skipped by the collection, as designed):** 31 cases of the other group, 87 `'skip', <ID>, 'known-defects'` lines in [console.log](console.log): C-001, C-007, C-008, C-010, C-011, C-012, C-015, C-026, C-027, C-028, C-030, C-031, C-032, C-033, C-035, C-076, C-084, C-085, C-103, C-104, C-106, C-107, C-108, C-109, C-110, C-111, C-112, C-125, C-126, C-131, C-132.

**Group check:** every executed case is in `knownDefectCases`.

**Not verified:** the same run on the GitHub runner: it runs only after the orchestrator pushes.
