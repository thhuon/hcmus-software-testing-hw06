# Run evidence: 20261209-0326_dev-pool-c-full-post

| Item | Value |
| --- | --- |
| Run by | agent |
| Started / ended | 2026-12-09T03:26:46+07:00 / 2026-12-09T03:26:54+07:00 |
| Hostname | hg |
| Command | see [command.txt](command.txt) |
| Exit code | 1 |

## Files

| File | Size (bytes) |
| --- | ---: |
| [command.txt](command.txt) | 488 |
| [console.log](console.log) | 112787 |
| [environment.txt](environment.txt) | 294 |
| [exit_code.txt](exit_code.txt) | 2 |
| [report.html](report.html) | 3278507 |
| [report.json](report.json) | 6032752 |

## Results

Full dev run of pool C, data folder D1 (`FR-15 Setup` + `FR-15 POST rejections (data-driven)`, `-d postman/data/fr15_post_rejections.json`). Run by the agent on a fresh backend through `scripts/with_backend.sh`; not an official run.

**Counts** ([results.md](results.md), from [report.json](report.json), `--id-from assertion`): 29 iterations, 145 requests, 319 assertions, 55 failed. Cases (rows): 29 executed, 0 passed, 29 failed, 0 without assertions. 87 requests without a case ID (the setup folder of each row), 0 failed. `console.log`: 145 `X-Student-Id` lines for 145 requests.

**Failures** (first failure from `results.md`; console line where the row starts in `results.md`):

- C-002..C-006, C-009, C-013, C-014, C-016..C-025, C-034, C-127, C-130: status 400 (assumption), got 200; 2 of 5 assertions fail (status and the full-list read-back: the invalid product is stored). Candidate product defects ([SRS] FR-15 l. 195–197), as R6.
- C-088..C-091 (401) and C-092 (403): got 200 and the product is created; 2 of 5 fail. Candidate product defects (access control), as R6.
- C-115, C-117: 400 with an HTML `SyntaxError` stack: only `no internal detail` fails (1 / 5). Candidate product defect (internal detail), as R6.
- C-116: status 400 (assumption), got 200; only the status fails (1 / 5), the read-back cannot see the stored null row (`postman/REQUEST_REVIEW.md` Pool C finding 4). As R6.

**Compared with the batch dev run** R6 (`postman/COLLECTION_DESIGN.md` §10.11): same result for every row (29 failed); same request count (145). No request of this folder was changed in this step.

**Not run:** nothing of this folder.

**Not verified:** `Not verified: the stored values of each row – only the results.md rows were read for this summary.`
