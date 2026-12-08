# Run evidence: 20261209-0327_dev-pool-b-full-rejected

| Item | Value |
| --- | --- |
| Run by | agent |
| Started / ended | 2026-12-09T03:27:49+07:00 / 2026-12-09T03:27:54+07:00 |
| Hostname | hg |
| Command | see [command.txt](command.txt) |
| Exit code | 1 |

## Files

| File | Size (bytes) |
| --- | ---: |
| [command.txt](command.txt) | 496 |
| [console.log](console.log) | 45262 |
| [environment.txt](environment.txt) | 298 |
| [exit_code.txt](exit_code.txt) | 2 |
| [report.html](report.html) | 1587628 |
| [report.json](report.json) | 2817380 |

## Results

Agent dev run of pool B (`FR-08 Setup` + `FR-08 Rejected bodies (data-driven)`, `-d postman/data/fr08_rejected_bodies.json`) on a fresh backend started by `scripts/with_backend.sh` (re-seeded). Not an official run. This task changed no request of this folder.

**Counts** ([results.md](results.md), last lines; run line): 9 iterations, 81 requests, 153 assertions, 16 failed; cases: 9 executed, 0 passed, 9 failed, 0 without assertions; 27 requests without a case ID (`Pool B setup …`), 0 failed. [console.log](console.log): 81 `X-Student-Id` lines for 81 requests, every URL `http://localhost:3000`. Exit code 1 ([exit_code.txt](exit_code.txt)).

**Failures** (first failure from [results.md](results.md); console line where the row starts):

| Case | First failure | Console line | Same as batch R5 (`postman/COLLECTION_DESIGN.md` §9.11)? |
| --- | --- | ---: | --- |
| B-008, B-039 | `no internal detail`: patterns found (stack-frame line and 3 more); status 400 (1 / 11) | 55, 783 | Yes (HTML error page with a stack) |
| B-009, B-010, B-011, B-012, B-013, B-038, B-040 | status 400 (assumption): got 200; the orders read-back also fails (2 / 11) | 160, 263, 367, 470, 574, 678, 885 | Yes (accepted, an order created) |

No case changed its result against R5. No test defect found.

**Not run:** none. **Not verified:** none.
