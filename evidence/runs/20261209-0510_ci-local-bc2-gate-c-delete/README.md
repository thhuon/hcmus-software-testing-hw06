# Run evidence: 20261209-0510_ci-local-bc2-gate-c-delete

| Item | Value |
| --- | --- |
| Run by | agent |
| Started / ended | 2026-12-09T05:10:41+07:00 / 2026-12-09T05:10:44+07:00 |
| Hostname | hg |
| Command | see [command.txt](command.txt) |
| Exit code | 0 |

## Files

| File | Size (bytes) |
| --- | ---: |
| [command.txt](command.txt) | 524 |
| [console.log](console.log) | 14493 |
| [environment.txt](environment.txt) | 323 |
| [exit_code.txt](exit_code.txt) | 2 |
| [report.html](report.html) | 28108 |
| [report.json](report.json) | 1597871 |

## Results

**Purpose:** local copy of the CI job (`.github/workflows/api-tests.yml`, step named in [environment.txt](environment.txt)) after the student's decision (a) of 09/12/2026: the 8 pool C cases that read `body.price` by id are listed under known defects (178 IDs). The 20 calls ran in the workflow's order on one backend started once by `scripts/with_backend.sh` (fresh seed before the first call only), as the job does.

**Counts** (from [results.md](results.md), built from [report.json](report.json) with `--id-from assertion`): 0 executed, 0 passed, 0 failed, 0 without assertions. Newman: 9 iteration(s), 0 request(s), 0 assertion(s), 0 failed. Exit code 0 ([exit_code.txt](exit_code.txt)).

**Failures:** none.

**Passed:** none.

**Not run (skipped by the collection, as designed):** 9 cases of the other group, 63 `'skip', <ID>, 'gate'` lines in [console.log](console.log): C-077, C-078, C-079, C-080, C-098, C-099, C-100, C-101, C-102.

**Group check:** no executed case is in `knownDefectCases`.

**Not verified:** the same run on the GitHub runner: it runs only after the orchestrator pushes.
