# Run evidence: 20261209-0509_ci-local-bc2-gate-a-main

| Item | Value |
| --- | --- |
| Run by | agent |
| Started / ended | 2026-12-09T05:09:54+07:00 / 2026-12-09T05:10:00+07:00 |
| Hostname | hg |
| Command | see [command.txt](command.txt) |
| Exit code | 0 |

## Files

| File | Size (bytes) |
| --- | ---: |
| [command.txt](command.txt) | 683 |
| [console.log](console.log) | 43532 |
| [environment.txt](environment.txt) | 308 |
| [exit_code.txt](exit_code.txt) | 2 |
| [report.html](report.html) | 2081544 |
| [report.json](report.json) | 2474904 |

## Results

**Purpose:** local copy of the CI job (`.github/workflows/api-tests.yml`, step named in [environment.txt](environment.txt)) after the student's decision (a) of 09/12/2026: the 8 pool C cases that read `body.price` by id are listed under known defects (178 IDs). The 20 calls ran in the workflow's order on one backend started once by `scripts/with_backend.sh` (fresh seed before the first call only), as the job does.

**Counts** (from [results.md](results.md), built from [report.json](report.json) with `--id-from assertion`): 20 executed, 20 passed, 0 failed, 0 without assertions. Newman: 1 iteration(s), 109 request(s), 144 assertion(s), 0 failed. Exit code 0 ([exit_code.txt](exit_code.txt)).

**Failures:** none.

**Passed:** A-012, A-020, A-034, A-040, A-042, A-044, A-046, A-047, A-048, A-049, A-050, A-060, A-061, A-062, A-063, A-064, A-065, A-068, A-070, A-074.

**Not run (skipped by the collection, as designed):** 14 cases of the other group, 53 `'skip', <ID>, 'gate'` lines in [console.log](console.log): A-001, A-011, A-023, A-041, A-045, A-053, A-054, A-055, A-066, A-067, A-071, A-072, A-073, A-075.

**Group check:** no executed case is in `knownDefectCases`.

**Not verified:** the same run on the GitHub runner: it runs only after the orchestrator pushes.
