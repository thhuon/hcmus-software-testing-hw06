# Run evidence: 20261209-0510_ci-local-bc2-gate-c-main

| Item | Value |
| --- | --- |
| Run by | agent |
| Started / ended | 2026-12-09T05:10:24+07:00 / 2026-12-09T05:10:31+07:00 |
| Hostname | hg |
| Command | see [command.txt](command.txt) |
| Exit code | 0 |

## Files

| File | Size (bytes) |
| --- | ---: |
| [command.txt](command.txt) | 445 |
| [console.log](console.log) | 65807 |
| [environment.txt](environment.txt) | 308 |
| [exit_code.txt](exit_code.txt) | 2 |
| [report.html](report.html) | 1802016 |
| [report.json](report.json) | 2802505 |

## Results

**Purpose:** local copy of the CI job (`.github/workflows/api-tests.yml`, step named in [environment.txt](environment.txt)) after the student's decision (a) of 09/12/2026: the 8 pool C cases that read `body.price` by id are listed under known defects (178 IDs). The 20 calls ran in the workflow's order on one backend started once by `scripts/with_backend.sh` (fresh seed before the first call only), as the job does.

**Counts** (from [results.md](results.md), built from [report.json](report.json) with `--id-from assertion`): 31 executed, 31 passed, 0 failed, 0 without assertions. Newman: 1 iteration(s), 90 request(s), 158 assertion(s), 0 failed. Exit code 0 ([exit_code.txt](exit_code.txt)).

**Failures:** none.

**Passed:** C-001, C-007, C-008, C-010, C-011, C-012, C-015, C-026, C-027, C-028, C-030, C-031, C-032, C-033, C-035, C-076, C-084, C-085, C-107, C-108, C-109, C-110, C-111, C-125, C-126, C-131, C-132, C-103, C-112, C-104, C-106.

**Not run (skipped by the collection, as designed):** 32 cases of the other group, 149 `'skip', <ID>, 'gate'` lines in [console.log](console.log): C-029, C-036, C-041, C-042, C-044, C-045, C-046, C-049, C-058, C-059, C-061, C-062, C-063, C-065, C-071, C-072, C-073, C-074, C-075, C-081, C-082, C-083, C-086, C-087, C-105, C-113, C-114, C-118, C-119, C-124, C-129, C-133.

**Group check:** no executed case is in `knownDefectCases`.

**Not verified:** the same run on the GitHub runner: it runs only after the orchestrator pushes.
