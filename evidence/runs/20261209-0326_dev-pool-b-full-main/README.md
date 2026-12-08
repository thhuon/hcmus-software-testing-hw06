# Run evidence: 20261209-0326_dev-pool-b-full-main

| Item | Value |
| --- | --- |
| Run by | agent |
| Started / ended | 2026-12-09T03:27:05+07:00 / 2026-12-09T03:27:14+07:00 |
| Hostname | hg |
| Command | see [command.txt](command.txt) |
| Exit code | 1 |

## Files

| File | Size (bytes) |
| --- | ---: |
| [command.txt](command.txt) | 673 |
| [console.log](console.log) | 116832 |
| [environment.txt](environment.txt) | 294 |
| [exit_code.txt](exit_code.txt) | 2 |
| [report.html](report.html) | 4178795 |
| [report.json](report.json) | 7664234 |

## Results

Agent dev run of pool B (main: `FR-08 Setup` + folders 1–6) on a fresh backend started by `scripts/with_backend.sh` (re-seeded), after the request review decisions of 09/12/2026 were applied (`apis/pool-b/02_audit.md` §2, last row). Not an official run.

**Counts** ([results.md](results.md), last lines; run line of [report.json](report.json)): 1 iteration, 215 requests, 384 assertions, 45 failed; cases: 29 executed, 4 passed, 25 failed, 0 without assertions; 3 requests without a case ID (`Pool B setup …`), 0 failed. [console.log](console.log): 215 `X-Student-Id` lines for 215 requests, every URL `http://localhost:3000`. Exit code 1 ([exit_code.txt](exit_code.txt)).

**Passed:** B-025, B-029, B-030, B-047.

**Failures** (first failure from [results.md](results.md); the console line is where the case starts):

| Case | First failure | Console line | Same as the batch dev run (`postman/COLLECTION_DESIGN.md` §9.11)? |
| --- | --- | ---: | --- |
| B-015 | status 400 (assumption): got 200 | 44 | Yes (R1) |
| B-016, B-017, B-018, B-019 | read-back cart length == 0: got 2 / 2 / 1 / 1 | 93, 167, 241, 306 | Yes (R1, cart not emptied) |
| B-020 | status 400 (assumption): got 200 | 408 | Yes (R1) |
| B-021 | **new precondition** `cart emptied by the first checkout (body length == 0)`: got 1 (l. 524, 2314); `one order after the first checkout` passed (l. 532); then status 200, 2 orders, cart 1 row | 476 | Result yes (Fail); first failure now the precondition added by this task |
| B-022 | precondition `checkout without shipping_address refused (status 4xx)`: got 200; **new precondition** `no order after the refused checkout (body length == 0)`: got 1 (l. 613, 2339) | 565 | Yes (R2: setup precondition failed); one more failed precondition |
| B-023 | **new precondition** `cart emptied by the first checkout`: got 1 (l. 694, 2354); `one order after the first checkout` passed (l. 702); read-back cart 2 rows | 645 | Result yes (Fail); first failure now the new precondition |
| B-024 | read-back cart length == 0: got 1 (l. 826); **new precondition** `no order after the refused checkout` passed (l. 796) | 748 | Yes (R2, cart not emptied) |
| B-026, B-027, B-028 | status 401 (assumption): got 403 (B-028 l. 1076) | 888, 947, 1013 | Yes (R2, specification-gap finding). B-028's replaced precondition `expired token exp is in the past` passed on the decoded token sent (l. 1064–1067: `exp` 1796758030, now 1796761630) |
| B-031 | read-back cart length == 0: got 1 | 1213 | Yes (R2) |
| B-032 | status 403 (assumption): got 200 | 1293 | Yes (R3, candidate object-level access defect) |
| B-033, B-034, B-035, B-036, B-043, B-048, B-050 | read-back cart length == 0: got 1 | 1374, 1466, 1597, 1663, 1789, 2015, 2160 | Yes (R3) |
| B-041 | status 400 (assumption): got 500 | 1729 | Yes (R3) |
| B-046 | **new precondition** `cart emptied by the first checkout`: got 1 (l. 1903, 2439); then status 200, 2 orders, cart 2 rows | 1854 | Result yes (Fail); first failure now the new precondition |
| B-049 | precondition `checkout with an empty cart refused (status 4xx)`: got 200; **new precondition** `no order after the refused checkout`: got 1 (l. 2115, 2474) | 2080 | Yes (R3: setup precondition failed); one more failed precondition |

No case changed its result against its batch dev run. The new preconditions of B-021, B-023, B-046 (cart not emptied) and B-022, B-049 (order created by the call that should be refused) now show "precondition not met": the cases' own classes are not reached, as `postman/REQUEST_REVIEW.md` › Pool B findings #2–#3 expected. No test defect found, so no fix round.

**Not run:** B-031's extra-add loop request (`B-031 setup admin cart 1 x P1 (only when …)`): not in the request list of B-031 in [results.md](results.md), because the fresh admin had no earlier order.

**Not verified:** nothing else.
