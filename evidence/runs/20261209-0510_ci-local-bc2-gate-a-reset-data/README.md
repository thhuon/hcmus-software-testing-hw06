# Run evidence: 20261209-0510_ci-local-bc2-gate-a-reset-data

| Item | Value |
| --- | --- |
| Run by | agent |
| Started / ended | 2026-12-09T05:10:04+07:00 / 2026-12-09T05:10:10+07:00 |
| Hostname | hg |
| Command | see [command.txt](command.txt) |
| Exit code | 0 |

## Files

| File | Size (bytes) |
| --- | ---: |
| [command.txt](command.txt) | 517 |
| [console.log](console.log) | 35784 |
| [environment.txt](environment.txt) | 320 |
| [exit_code.txt](exit_code.txt) | 2 |
| [report.html](report.html) | 1409648 |
| [report.json](report.json) | 2255343 |

## Results

**Purpose:** local copy of the CI job (`.github/workflows/api-tests.yml`, step named in [environment.txt](environment.txt)) after the student's decision (a) of 09/12/2026: the 8 pool C cases that read `body.price` by id are listed under known defects (178 IDs). The 20 calls ran in the workflow's order on one backend started once by `scripts/with_backend.sh` (fresh seed before the first call only), as the job does.

**Counts** (from [results.md](results.md), built from [report.json](report.json) with `--id-from assertion`): 18 executed, 18 passed, 0 failed, 0 without assertions. Newman: 29 iteration(s), 72 request(s), 108 assertion(s), 0 failed. Exit code 0 ([exit_code.txt](exit_code.txt)).

**Failures:** none.

**Passed:** A-013, A-015, A-016, A-017, A-018, A-019, A-021, A-022, A-024, A-025, A-026, A-027, A-028, A-056, A-057, A-058, A-059, A-069.

**Not run (skipped by the collection, as designed):** 11 cases of the other group, 44 `'skip', <ID>, 'gate'` lines in [console.log](console.log): A-014, A-029, A-030, A-031, A-032, A-033, A-035, A-036, A-037, A-038, A-039.

**Group check:** no executed case is in `knownDefectCases`.

**Not verified:** the same run on the GitHub runner: it runs only after the orchestrator pushes.
