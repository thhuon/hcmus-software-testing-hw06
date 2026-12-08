# Run evidence: 20261209-0327_dev-pool-b-full-accepted

| Item | Value |
| --- | --- |
| Run by | agent |
| Started / ended | 2026-12-09T03:27:36+07:00 / 2026-12-09T03:27:43+07:00 |
| Hostname | hg |
| Command | see [command.txt](command.txt) |
| Exit code | 1 |

## Files

| File | Size (bytes) |
| --- | ---: |
| [command.txt](command.txt) | 496 |
| [console.log](console.log) | 61425 |
| [environment.txt](environment.txt) | 298 |
| [exit_code.txt](exit_code.txt) | 2 |
| [report.html](report.html) | 2110044 |
| [report.json](report.json) | 3112481 |

## Results

Agent dev run of pool B (`FR-08 Setup` + `FR-08 Accepted bodies (data-driven)`, `-d postman/data/fr08_accepted_bodies.json`) on a fresh backend started by `scripts/with_backend.sh` (re-seeded). Not an official run. This task changed no request of this folder.

**Counts** ([results.md](results.md), last lines; run line): 12 iterations, 108 requests, 216 assertions, 20 failed; cases: 12 executed, 0 passed, 12 failed, 0 without assertions; 36 requests without a case ID (`Pool B setup …`, 3 per iteration), 0 failed. [console.log](console.log): 108 `X-Student-Id` lines for 108 requests, every URL `http://localhost:3000`. Exit code 1 ([exit_code.txt](exit_code.txt)).

**Failures** (first failure from [results.md](results.md); console line where the row starts):

| Case | First failure | Console line | Same as batch R4 (`postman/COLLECTION_DESIGN.md` §9.11)? |
| --- | --- | ---: | --- |
| B-001, B-014, B-037, B-042 | read-back cart length == 0: got 1 (only failure, 1 / 12) | 55, 814, 924, 1034 | Yes (cart not emptied) |
| B-002, B-003, B-004, B-005, B-006, B-007, B-044, B-045 | `every body[*].total_amount == <cart total>`: stored `1`, `null`, `null`, `"abc"`, `0`, `-200000`, `1`, `100000000000000000000` vs 60000000 (2 / 12, the cart line also fails) | 164, 272, 380, 489, 597, 705, 1144, 1253 | Yes (client total stored) |

No case changed its result against R4. No test defect found.

**Not run:** none. **Not verified:** none.
