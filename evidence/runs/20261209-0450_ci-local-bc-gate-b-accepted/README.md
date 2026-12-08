# Run evidence: 20261209-0450_ci-local-bc-gate-b-accepted

| Item | Value |
| --- | --- |
| Run by | agent |
| Started / ended | 2026-12-09T04:50:01+07:00 / 2026-12-09T04:50:05+07:00 |
| Hostname | hg |
| Command | see [command.txt](command.txt) |
| Exit code | 0 |

## Files

| File | Size (bytes) |
| --- | ---: |
| [command.txt](command.txt) | 522 |
| [console.log](console.log) | 22179 |
| [environment.txt](environment.txt) | 321 |
| [exit_code.txt](exit_code.txt) | 2 |
| [report.html](report.html) | 28111 |
| [report.json](report.json) | 1597828 |

## Results

**Purpose:** local copy of the CI job (`.github/workflows/api-tests.yml`, step named in [environment.txt](environment.txt)); the 20 calls ran in the workflow's order on one backend started once by `scripts/with_backend.sh` (fresh seed before the first call only), as the job does.

**Counts** (from [results.md](results.md), built from [report.json](report.json) with `--id-from assertion`): 0 executed, 0 passed, 0 failed, 0 without assertions. Newman: 12 iteration(s), 0 request(s), 0 assertion(s), 0 failed. Exit code 0 ([exit_code.txt](exit_code.txt)).

**Failures:** none.

**Passed:** none.

**Not run (skipped by the collection, as designed):** 12 cases of the other group, 108 `'skip', <ID>, 'gate'` lines in [console.log](console.log): B-001, B-002, B-003, B-004, B-005, B-006, B-007, B-014, B-037, B-042, B-044, B-045.

**Group check:** no executed case is in `knownDefectCases`.

**Not verified:** the same run on the GitHub runner: it runs only after the orchestrator pushes the workflow.
