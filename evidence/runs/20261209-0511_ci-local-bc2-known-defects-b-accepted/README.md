# Run evidence: 20261209-0511_ci-local-bc2-known-defects-b-accepted

| Item | Value |
| --- | --- |
| Run by | agent |
| Started / ended | 2026-12-09T05:11:43+07:00 / 2026-12-09T05:11:50+07:00 |
| Hostname | hg |
| Command | see [command.txt](command.txt) |
| Exit code | 1 |

## Files

| File | Size (bytes) |
| --- | ---: |
| [command.txt](command.txt) | 551 |
| [console.log](console.log) | 61424 |
| [environment.txt](environment.txt) | 330 |
| [exit_code.txt](exit_code.txt) | 2 |
| [report.html](report.html) | 2220945 |
| [report.json](report.json) | 4508072 |

## Results

**Purpose:** local copy of the CI job (`.github/workflows/api-tests.yml`, step named in [environment.txt](environment.txt)) after the student's decision (a) of 09/12/2026: the 8 pool C cases that read `body.price` by id are listed under known defects (178 IDs). The 20 calls ran in the workflow's order on one backend started once by `scripts/with_backend.sh` (fresh seed before the first call only), as the job does.

**Counts** (from [results.md](results.md), built from [report.json](report.json) with `--id-from assertion`): 12 executed, 0 passed, 12 failed, 0 without assertions. Newman: 12 iteration(s), 108 request(s), 216 assertion(s), 20 failed. Exit code 1 ([exit_code.txt](exit_code.txt)).

**Failures:**

| Case | First failure | `console.log` line |
| --- | --- | ---: |
| B-001 | B-001 read-back: GET /api/cart → body length == 0: expected [ { id: 1, …(3) } ] to have a length of +0 but got 1 | 55 |
| B-002 | B-002 read-back: GET /api/orders/my-orders → every body[*].total_amount == <cart total>: total_amount values [1] vs <cart total> 60000000: expected false to be true | 164 |
| B-003 | B-003 read-back: GET /api/orders/my-orders → every body[*].total_amount == <cart total>: total_amount values [null] vs <cart total> 60000000: expected false to be true | 272 |
| B-004 | B-004 read-back: GET /api/orders/my-orders → every body[*].total_amount == <cart total>: total_amount values [null] vs <cart total> 60000000: expected false to be true | 380 |
| B-005 | B-005 read-back: GET /api/orders/my-orders → every body[*].total_amount == <cart total>: total_amount values ["abc"] vs <cart total> 60000000: expected false to be true | 489 |
| B-006 | B-006 read-back: GET /api/orders/my-orders → every body[*].total_amount == <cart total>: total_amount values [0] vs <cart total> 60000000: expected false to be true | 597 |
| B-007 | B-007 read-back: GET /api/orders/my-orders → every body[*].total_amount == <cart total>: total_amount values [-200000] vs <cart total> 60000000: expected false to be true | 705 |
| B-014 | B-014 read-back: GET /api/cart → body length == 0: expected [ { id: 1, …(3) } ] to have a length of +0 but got 1 | 814 |
| B-037 | B-037 read-back: GET /api/cart → body length == 0: expected [ { id: 1, …(3) } ] to have a length of +0 but got 1 | 924 |
| B-042 | B-042 read-back: GET /api/cart → body length == 0: expected [ { id: 1, …(3) } ] to have a length of +0 but got 1 | 1034 |
| B-044 | B-044 read-back: GET /api/orders/my-orders → every body[*].total_amount == <cart total>: total_amount values [1] vs <cart total> 60000000: expected false to be true | 1144 |
| B-045 | B-045 read-back: GET /api/orders/my-orders → every body[*].total_amount == <cart total>: total_amount values [100000000000000000000] vs <cart total> 60000000: expected false to be true | 1253 |

**Passed:** none.

**Not run (skipped by the collection, as designed):** 0 cases of the other group, 0 `'skip', <ID>, 'known-defects'` lines in [console.log](console.log).

**Group check:** every executed case is in `knownDefectCases`.

**Not verified:** the same run on the GitHub runner: it runs only after the orchestrator pushes.
