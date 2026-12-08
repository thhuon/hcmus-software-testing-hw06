# Run evidence: 20261209-0235_dev-pool-b-R1

| Item | Value |
| --- | --- |
| Run by | agent |
| Started / ended | 2026-12-09T02:35:42+07:00 / 2026-12-09T02:35:46+07:00 |
| Hostname | hg |
| Command | see [command.txt](command.txt) |
| Exit code | 1 |

## Files

| File | Size (bytes) |
| --- | ---: |
| [command.txt](command.txt) | 352 |
| [console.log](console.log) | 25173 |
| [environment.txt](environment.txt) | 267 |
| [exit_code.txt](exit_code.txt) | 2 |
| [report.json](report.json) | 1659962 |

## Results

Dev run (agent run, not an official run) of pool B batch R1: folders `FR-08 Setup` and `FR-08 Domain – cart, owner, default address`, fresh backend started by `scripts/with_backend.sh` (re-seeded).

**Counts** (from [results.md](results.md) and the Newman summary in [console.log](console.log) l. 476–495): 45 requests, 79 assertions, 8 failed. `results.md` counts 7 "cases": the 6 cases B-015..B-020 plus a row `FR-08` that is not a case. The three setup requests were named `FR-08 Setup …`, and `newman_results.py` took `FR-08` as a case ID (its row: 0 / 6 failed, Pass). Real result: **6 cases executed, 0 passed, 6 failed**; setup 3 requests, 6 assertions, 0 failed. This naming is a test defect, fixed in the next run (setup requests renamed `Pool B setup …`).

**Failures** (every failure is in a case request or read-back; every setup precondition passed):

| Case | Failed test | Observed (console.log line) | Proposed verdict |
| --- | --- | --- | --- |
| B-015 | `B-015 status 400 (assumption)` | 200 (l. 73–74, l. 497–498) | Candidate product defect: an empty cart is accepted (2xx, not any 4xx: decision §1.1 Q3), so it is more than an assumed-code difference |
| B-015 | `B-015 read-back: GET /api/orders/my-orders → body length == 0` | 1 order (l. 82–83, l. 502–503) | Candidate product defect: an order is created from an empty cart ([SRS] FR-08 l. 105–106; decision §1.1 Q3, Q16) |
| B-016 | `B-016 read-back: GET /api/cart → body length == 0` | 2 rows (l. 164–165, l. 507–508) | Candidate product defect: cart not emptied after a successful checkout ([SRS] FR-08 l. 108) |
| B-017 | `B-017 read-back: GET /api/cart → body length == 0` | 2 rows (l. 238–239, l. 512–513) | Same as B-016 |
| B-018 | `B-018 read-back: GET /api/cart → body length == 0` | 1 row (l. 303–304, l. 517–518) | Same as B-016 |
| B-019 | `B-019 read-back: GET /api/cart → body length == 0` | 1 row (l. 397–398, l. 522–523) | Same as B-016 |
| B-020 | `B-020 status 400 (assumption)` | 200 (l. 455–456, l. 527–528) | Candidate product defect: a body without `shipping_address` is accepted (2xx, not any 4xx: decision §1.1 Q7) |
| B-020 | `B-020 read-back: GET /api/orders/my-orders → body length == 0` | 1 order (l. 464–465, l. 532–533) | Candidate product defect: an order is created without a shipping address (decision §1.1 Q7, Q16) |

Verdicts are proposals; the student decides them.

**Not run:** nothing; all 6 cases of the batch ran.

**Not verified:** nothing left open for this run. Response bodies were read from `report.json` for the triage only, never as expected values.
