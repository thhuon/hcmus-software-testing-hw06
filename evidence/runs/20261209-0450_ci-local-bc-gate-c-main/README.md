# Run evidence: 20261209-0450_ci-local-bc-gate-c-main

| Item | Value |
| --- | --- |
| Run by | agent |
| Started / ended | 2026-12-09T04:50:09+07:00 / 2026-12-09T04:50:16+07:00 |
| Hostname | hg |
| Command | see [command.txt](command.txt) |
| Exit code | 1 |

## Files

| File | Size (bytes) |
| --- | ---: |
| [command.txt](command.txt) | 443 |
| [console.log](console.log) | 75673 |
| [environment.txt](environment.txt) | 308 |
| [exit_code.txt](exit_code.txt) | 2 |
| [report.html](report.html) | 2548423 |
| [report.json](report.json) | 3942862 |

## Results

**Purpose:** local copy of the CI job (`.github/workflows/api-tests.yml`, step named in [environment.txt](environment.txt)); the 20 calls ran in the workflow's order on one backend started once by `scripts/with_backend.sh` (fresh seed before the first call only), as the job does.

**Counts** (from [results.md](results.md), built from [report.json](report.json) with `--id-from assertion`): 39 executed, 34 passed, 5 failed, 0 without assertions. Newman: 1 iteration(s), 127 request(s), 227 assertion(s), 5 failed. Exit code 1 ([exit_code.txt](exit_code.txt)).

**Failures:**

| Case | First failure | `console.log` line |
| --- | --- | ---: |
| C-036 | C-036 read-back: GET /api/products/:id → body.price == 100000 (assumption): expected '100000' to deeply equal 100000 (product id 22, even: read-back price returned as a string, BUG-15; the official run had an odd id) | 362 |
| C-041 | C-041 read-back: GET /api/products/:id → body.price == 100000 (assumption): expected '100000' to deeply equal 100000 (product id 24, even: read-back price returned as a string, BUG-15; the official run had an odd id) | 424 |
| C-049 | C-049 read-back: GET /api/products/:id → body.price == 0.5 (assumption): expected '0.5' to deeply equal 0.5 (product id 26, even: read-back price returned as a string, BUG-15; the official run had an odd id) | 593 |
| C-062 | C-062 read-back: GET /api/products/:id → body.price == 100000 (assumption): expected '100000' to deeply equal 100000 (product id 28, even: read-back price returned as a string, BUG-15; the official run had an odd id) | 724 |
| C-082 | C-082 read-back: GET /api/products/:id → body.price == 100000 (assumption): expected '100000' to deeply equal 100000 (product id 32, even: read-back price returned as a string, BUG-15; the official run had an odd id) | 1129 |

**Passed:** C-001, C-007, C-008, C-010, C-011, C-012, C-015, C-026, C-027, C-028, C-030, C-031, C-032, C-033, C-035, C-044, C-059, C-065, C-076, C-084, C-085, C-107, C-108, C-109, C-110, C-111, C-125, C-126, C-131, C-132, C-103, C-112, C-104, C-106.

**Not run (skipped by the collection, as designed):** 24 cases of the other group, 112 `'skip', <ID>, 'gate'` lines in [console.log](console.log): C-029, C-042, C-045, C-046, C-058, C-061, C-063, C-071, C-072, C-073, C-074, C-075, C-081, C-083, C-086, C-087, C-105, C-113, C-114, C-118, C-119, C-124, C-129, C-133.

**Group check:** no executed case is in `knownDefectCases`.

**Not verified:** the same run on the GitHub runner: it runs only after the orchestrator pushes the workflow.
