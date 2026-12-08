# Run evidence: 20261209-0256_dev-pool-b-R5

| Item | Value |
| --- | --- |
| Run by | agent |
| Started / ended | 2026-12-09T02:56:47+07:00 / 2026-12-09T02:56:52+07:00 |
| Hostname | hg |
| Command | see [command.txt](command.txt) |
| Exit code | 1 |

## Files

| File | Size (bytes) |
| --- | ---: |
| [command.txt](command.txt) | 381 |
| [console.log](console.log) | 45262 |
| [environment.txt](environment.txt) | 267 |
| [exit_code.txt](exit_code.txt) | 2 |
| [report.json](report.json) | 2690728 |

## Results

Dev run of pool B batch R5 (agent run, not an official run): `FR-08 Setup` + `FR-08 Rejected bodies (data-driven)` with `postman/data/fr08_rejected_bodies.json` (9 rows), fresh backend started by `scripts/with_backend.sh` (re-seeded). Per-case table: [results.md](results.md) (made with `newman_results.py --id-from assertion --console console.log`; added after the wrapper wrote this index).

**Counts** (from [results.md](results.md) and the Newman summary, `console.log` l. 938–956): 9 iterations, 81 requests, 153 assertions, 16 failed. Cases: 9 executed, 0 passed, 9 failed, 0 without assertions. Requests without a case ID (the 3 `FR-08 Setup` requests × 9 iterations): 27, 0 failed. Exit code 1 ([exit_code.txt](exit_code.txt)).

**Checks of the run:** `FR-08 Setup` ran first in every iteration (`console.log` l. 7 then l. 45 for iteration 1; 9 `FR-08 Setup` folder lines in all); 81 `X-Student-Id: 23120046` lines for 81 requests (`grep -c` on `console.log`); the case bodies sent are the data rows with `<CART_TOTAL>` replaced (`console.log` l. 86, 191, 294, 398, 501, 605, 709, 814, 916); B-040 left with `Content-Length: 0` and `Content-Type: application/json` (request of `FR-08 rejected bodies case request`, iteration 9, `report.json`). Every precondition (register, login, cart 2 × P1) passed.

**Failures:**

| Case | Failed assertion(s) | Observed (`report.json`, response of the case request / read-back) | `console.log` line | Proposed verdict |
| --- | --- | --- | ---: | --- |
| B-008 | `no internal detail` | `400` (status test passed) with an HTML error page: `SyntaxError: Expected ',' or '}' …` and a stack with `node_modules/body-parser` frames and absolute paths of the backend; patterns found: stack-frame line, `node_modules`, absolute file path, `Error:` followed by a stack. Read-backs passed (no order, cart 1 row) | 92 | candidate product defect (internal detail exposed, [OWASP-API] API8; `## 0` convention) |
| B-009 | status `400 (assumption)`; read-back orders length 0 | `200` `{"message":"Checkout successful","orderId":1}`; one `pending` order with `shipping_address` `null` | 195, 204 | candidate product defect (`shipping_address` required, `02_audit.md` §2 §1.1 Q7; no order on rejection, Q16). `200` against the assumed `400` alone would be a specification-gap point |
| B-010 | the same two | `200`; order stored with `shipping_address` `null` | 298, 307 | as B-009 |
| B-011 | the same two | `200`; order stored with `shipping_address` `"123"` (the number turned into a string) | 402, 411 | as B-009 |
| B-012 | the same two | `200`; order stored with `shipping_address` `""` | 505, 514 | as B-009 |
| B-013 | the same two | `200`; order stored with `shipping_address` `"   "` | 609, 618 | as B-009 (§1.2 Q3: whitespace only treated as empty) |
| B-038 | the same two | `200` for a JSON array body; order stored with `total_amount` `null` and `shipping_address` `null` | 714, 723 | as B-009 |
| B-039 | `no internal detail` | `400` (status test passed) with the same kind of HTML stack page (`SyntaxError: Unexpected token …`, body-parser strict mode); read-backs passed | 818 | as B-008 |
| B-040 | the same two as B-009 | `200` for an empty body; order stored with `total_amount` `null` and `shipping_address` `null` | 919, 928 | as B-009 |

Verdicts are proposals for the student's triage. No test defect found: each request and assertion matches the final case (`01_generation.md` §1.3.a and §4, all VALID with no correction in `02_audit.md` §1), so no fix round was made.

Observation for the triage, not an expected result: the `read-back: GET /api/cart → body length == 1` test passed in every row, also in the 7 rows where an order was created, because the cart is not emptied after a checkout (the same as the dev runs of the earlier batches).

**Not run:** nothing of the batch scope; the 9 rows ran.

**Not verified:** the CI group selection of the collection-level script for these data rows (`ciGroup` unset in this run).
