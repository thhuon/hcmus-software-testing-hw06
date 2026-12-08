# Run evidence: 20261209-0510_ci-local-bc2-gate-c-post

| Item | Value |
| --- | --- |
| Run by | agent |
| Started / ended | 2026-12-09T05:10:31+07:00 / 2026-12-09T05:10:35+07:00 |
| Hostname | hg |
| Command | see [command.txt](command.txt) |
| Exit code | 0 |

## Files

| File | Size (bytes) |
| --- | ---: |
| [command.txt](command.txt) | 516 |
| [console.log](console.log) | 30310 |
| [environment.txt](environment.txt) | 321 |
| [exit_code.txt](exit_code.txt) | 2 |
| [report.html](report.html) | 28235 |
| [report.json](report.json) | 1597876 |

## Results

**Purpose:** local copy of the CI job (`.github/workflows/api-tests.yml`, step named in [environment.txt](environment.txt)) after the student's decision (a) of 09/12/2026: the 8 pool C cases that read `body.price` by id are listed under known defects (178 IDs). The 20 calls ran in the workflow's order on one backend started once by `scripts/with_backend.sh` (fresh seed before the first call only), as the job does.

**Counts** (from [results.md](results.md), built from [report.json](report.json) with `--id-from assertion`): 0 executed, 0 passed, 0 failed, 0 without assertions. Newman: 29 iteration(s), 0 request(s), 0 assertion(s), 0 failed. Exit code 0 ([exit_code.txt](exit_code.txt)).

**Failures:** none.

**Passed:** none.

**Not run (skipped by the collection, as designed):** 29 cases of the other group, 145 `'skip', <ID>, 'gate'` lines in [console.log](console.log): C-002, C-003, C-004, C-005, C-006, C-009, C-013, C-014, C-016, C-017, C-018, C-019, C-020, C-021, C-022, C-023, C-024, C-025, C-034, C-088, C-089, C-090, C-091, C-092, C-115, C-116, C-117, C-127, C-130.

**Group check:** no executed case is in `knownDefectCases`.

**Not verified:** the same run on the GitHub runner: it runs only after the orchestrator pushes.
