# Run evidence: 20261209-0511_ci-local-bc2-known-defects-b-main

| Item | Value |
| --- | --- |
| Run by | agent |
| Started / ended | 2026-12-09T05:11:35+07:00 / 2026-12-09T05:11:43+07:00 |
| Hostname | hg |
| Command | see [command.txt](command.txt) |
| Exit code | 1 |

## Files

| File | Size (bytes) |
| --- | ---: |
| [command.txt](command.txt) | 728 |
| [console.log](console.log) | 113104 |
| [environment.txt](environment.txt) | 317 |
| [exit_code.txt](exit_code.txt) | 2 |
| [report.html](report.html) | 3742059 |
| [report.json](report.json) | 7577487 |

## Results

**Purpose:** local copy of the CI job (`.github/workflows/api-tests.yml`, step named in [environment.txt](environment.txt)) after the student's decision (a) of 09/12/2026: the 8 pool C cases that read `body.price` by id are listed under known defects (178 IDs). The 20 calls ran in the workflow's order on one backend started once by `scripts/with_backend.sh` (fresh seed before the first call only), as the job does.

**Counts** (from [results.md](results.md), built from [report.json](report.json) with `--id-from assertion`): 25 executed, 0 passed, 25 failed, 0 without assertions. Newman: 1 iteration(s), 191 request(s), 343 assertion(s), 45 failed. Exit code 1 ([exit_code.txt](exit_code.txt)).

**Failures:**

| Case | First failure | `console.log` line |
| --- | --- | ---: |
| B-015 | B-015 status 400 (assumption): expected response to have status code 400 but got 200 | 52 |
| B-016 | B-016 read-back: GET /api/cart → body length == 0: expected [ { id: 1, …(3) }, { id: 2, …(3) } ] to have a length of +0 but got 2 | 101 |
| B-017 | B-017 read-back: GET /api/cart → body length == 0: expected [ { id: 1, …(3) }, { id: 1, …(3) } ] to have a length of +0 but got 2 | 175 |
| B-018 | B-018 read-back: GET /api/cart → body length == 0: expected [ { id: 1, …(3) } ] to have a length of +0 but got 1 | 249 |
| B-019 | B-019 read-back: GET /api/cart → body length == 0: expected [ { id: 1, …(3) } ] to have a length of +0 but got 1 | 314 |
| B-020 | B-020 status 400 (assumption): expected response to have status code 400 but got 200 | 416 |
| B-021 | B-021 precondition: cart emptied by the first checkout (body length == 0): expected [ { id: 1, …(3) } ] to have a length of +0 but got 1 | 484 |
| B-022 | B-022 precondition: checkout without shipping_address refused (status 4xx): expected 200 to be within 400..499 | 573 |
| B-023 | B-023 precondition: cart emptied by the first checkout (body length == 0): expected [ { id: 1, …(3) } ] to have a length of +0 but got 1 | 653 |
| B-024 | B-024 read-back: GET /api/cart → body length == 0: expected [ { id: 1, …(3) } ] to have a length of +0 but got 1 | 756 |
| B-026 | B-026 status 401 (assumption): expected response to have status code 401 but got 403 | 879 |
| B-027 | B-027 status 401 (assumption): expected response to have status code 401 but got 403 | 938 |
| B-028 | B-028 status 401 (assumption): expected response to have status code 401 but got 403 | 1004 |
| B-031 | B-031 read-back: GET /api/cart → body length == 0: expected [ { id: 1, …(3) } ] to have a length of +0 but got 1 | 1168 |
| B-032 | B-032 status 403 (assumption): expected response to have status code 403 but got 200 | 1250 |
| B-033 | B-033 read-back: GET /api/cart → body length == 0: expected [ { id: 1, …(3) } ] to have a length of +0 but got 1 | 1331 |
| B-034 | B-034 read-back: GET /api/cart → body length == 0: expected [ { id: 1, …(3) } ] to have a length of +0 but got 1 | 1423 |
| B-035 | B-035 read-back: GET /api/cart → body length == 0: expected [ { id: 1, …(3) } ] to have a length of +0 but got 1 | 1554 |
| B-036 | B-036 read-back: GET /api/cart → body length == 0: expected [ { id: 1, …(3) } ] to have a length of +0 but got 1 | 1620 |
| B-041 | B-041 status 400 (assumption): expected response to have status code 400 but got 500 | 1686 |
| B-043 | B-043 read-back: GET /api/cart → body length == 0: expected [ { id: 1, …(3) } ] to have a length of +0 but got 1 | 1746 |
| B-046 | B-046 precondition: cart emptied by the first checkout (body length == 0): expected [ { id: 1, …(3) } ] to have a length of +0 but got 1 | 1811 |
| B-048 | B-048 read-back: GET /api/cart → body length == 0: expected [ { id: 1, …(3) } ] to have a length of +0 but got 1 | 1948 |
| B-049 | B-049 precondition: checkout with an empty cart refused (status 4xx): expected 200 to be within 400..499 | 2013 |
| B-050 | B-050 read-back: GET /api/cart → body length == 0: expected [ { id: 1, …(3) } ] to have a length of +0 but got 1 | 2093 |

**Passed:** none.

**Not run (skipped by the collection, as designed):** 4 cases of the other group, 24 `'skip', <ID>, 'known-defects'` lines in [console.log](console.log): B-025, B-029, B-030, B-047.

**Group check:** every executed case is in `knownDefectCases`.

**Not verified:** the same run on the GitHub runner: it runs only after the orchestrator pushes.
