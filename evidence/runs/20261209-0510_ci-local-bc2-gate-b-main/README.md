# Run evidence: 20261209-0510_ci-local-bc2-gate-b-main

| Item | Value |
| --- | --- |
| Run by | agent |
| Started / ended | 2026-12-09T05:10:10+07:00 / 2026-12-09T05:10:15+07:00 |
| Hostname | hg |
| Command | see [command.txt](command.txt) |
| Exit code | 0 |

## Files

| File | Size (bytes) |
| --- | ---: |
| [command.txt](command.txt) | 701 |
| [console.log](console.log) | 44092 |
| [environment.txt](environment.txt) | 308 |
| [exit_code.txt](exit_code.txt) | 2 |
| [report.html](report.html) | 531077 |
| [report.json](report.json) | 1829840 |

## Results

**Purpose:** local copy of the CI job (`.github/workflows/api-tests.yml`, step named in [environment.txt](environment.txt)) after the student's decision (a) of 09/12/2026: the 8 pool C cases that read `body.price` by id are listed under known defects (178 IDs). The 20 calls ran in the workflow's order on one backend started once by `scripts/with_backend.sh` (fresh seed before the first call only), as the job does.

**Counts** (from [results.md](results.md), built from [report.json](report.json) with `--id-from assertion`): 4 executed, 4 passed, 0 failed, 0 without assertions. Newman: 1 iteration(s), 27 request(s), 47 assertion(s), 0 failed. Exit code 0 ([exit_code.txt](exit_code.txt)).

**Failures:** none.

**Passed:** B-025, B-029, B-030, B-047.

**Not run (skipped by the collection, as designed):** 25 cases of the other group, 189 `'skip', <ID>, 'gate'` lines in [console.log](console.log): B-015, B-016, B-017, B-018, B-019, B-020, B-021, B-022, B-023, B-024, B-026, B-027, B-028, B-031, B-032, B-033, B-034, B-035, B-036, B-041, B-043, B-046, B-048, B-049, B-050.

**Group check:** no executed case is in `knownDefectCases`.

**Not verified:** the same run on the GitHub runner: it runs only after the orchestrator pushes.
