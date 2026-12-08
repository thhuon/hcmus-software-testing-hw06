# Run evidence: 20261209-0510_ci-local-bc2-gate-c-put

| Item | Value |
| --- | --- |
| Run by | agent |
| Started / ended | 2026-12-09T05:10:36+07:00 / 2026-12-09T05:10:41+07:00 |
| Hostname | hg |
| Command | see [command.txt](command.txt) |
| Exit code | 0 |

## Files

| File | Size (bytes) |
| --- | ---: |
| [command.txt](command.txt) | 512 |
| [console.log](console.log) | 38415 |
| [environment.txt](environment.txt) | 320 |
| [exit_code.txt](exit_code.txt) | 2 |
| [report.html](report.html) | 28234 |
| [report.json](report.json) | 1597876 |

## Results

**Purpose:** local copy of the CI job (`.github/workflows/api-tests.yml`, step named in [environment.txt](environment.txt)) after the student's decision (a) of 09/12/2026: the 8 pool C cases that read `body.price` by id are listed under known defects (178 IDs). The 20 calls ran in the workflow's order on one backend started once by `scripts/with_backend.sh` (fresh seed before the first call only), as the job does.

**Counts** (from [results.md](results.md), built from [report.json](report.json) with `--id-from assertion`): 0 executed, 0 passed, 0 failed, 0 without assertions. Newman: 27 iteration(s), 0 request(s), 0 assertion(s), 0 failed. Exit code 0 ([exit_code.txt](exit_code.txt)).

**Failures:** none.

**Passed:** none.

**Not run (skipped by the collection, as designed):** 27 cases of the other group, 189 `'skip', <ID>, 'gate'` lines in [console.log](console.log): C-037, C-038, C-039, C-040, C-043, C-047, C-048, C-050, C-051, C-052, C-053, C-054, C-055, C-056, C-057, C-060, C-064, C-093, C-094, C-095, C-096, C-097, C-120, C-121, C-122, C-123, C-128.

**Group check:** no executed case is in `knownDefectCases`.

**Not verified:** the same run on the GitHub runner: it runs only after the orchestrator pushes.
