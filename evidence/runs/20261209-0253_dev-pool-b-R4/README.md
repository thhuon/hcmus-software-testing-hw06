# Run evidence: 20261209-0253_dev-pool-b-R4

| Item | Value |
| --- | --- |
| Run by | agent |
| Started / ended | 2026-12-09T02:53:19+07:00 / 2026-12-09T02:53:25+07:00 |
| Hostname | hg |
| Command | see [command.txt](command.txt) |
| Exit code | 1 |

## Files

| File | Size (bytes) |
| --- | ---: |
| [command.txt](command.txt) | 381 |
| [console.log](console.log) | 61425 |
| [environment.txt](environment.txt) | 267 |
| [exit_code.txt](exit_code.txt) | 2 |
| [results.md](results.md) | – |
| [report.json](report.json) | 2855862 |

## Results

Dev run of pool B batch R4 (agent run, not an official run): `FR-08 Setup` + `FR-08 Accepted bodies (data-driven)` with `postman/data/fr08_accepted_bodies.json` (12 rows), fresh backend started by `scripts/with_backend.sh` (re-seeded). Per-case table: [results.md](results.md) (made with `newman_results.py --id-from assertion --console console.log`; added after the wrapper wrote this index).

**Counts** (from [results.md](results.md) and the Newman summary, `console.log` l. 1315–1323): 12 iterations, 108 requests, 216 assertions, 20 failed. Cases: 12 executed, 0 passed, 12 failed, 0 without assertions. Requests without a case ID (the 3 `FR-08 Setup` requests × 12 iterations): 36, 0 failed. Exit code 1 ([exit_code.txt](exit_code.txt)).

**Checks of the run:** `FR-08 Setup` ran first in every iteration (`console.log` l. 7 then l. 45 for iteration 1; the same in every iteration); 108 `X-Student-Id: 23120046` lines for 108 requests (`grep -c` on `console.log`); the case bodies sent are the data rows with `<CART_TOTAL>` replaced (`console.log` l. 86 … l. 1284; B-045 left as the literal `1e20`, l. 1284; B-042 with its diacritics, request body in `report.json`). Every checkout answered `200` (`report.json`, response of `FR-08 accepted bodies case request`).

**Failures** (every failed assertion is a read-back; status, `body length == 1` and `status == "pending"` passed in every row):

| Case | Failed assertion(s) | Observed (assertion message) | `console.log` line | Proposed verdict |
| --- | --- | --- | ---: | --- |
| B-001 | read-back cart length 0 | cart still holds 1 row | 112 | candidate product defect (cart not emptied, [SRS] FR-08 l. 108) |
| B-002 | read-back orders total; read-back cart length 0 | stored `total_amount` `1` vs `<cart total>` 60000000; cart 1 row | 212, 221 | candidate product defect (client total stored, [SRS] FR-08 l. 107; cart not emptied) |
| B-003 | the same two | stored `null` | 320, 329 | as B-002 |
| B-004 | the same two | stored `null` | 428, 437 | as B-002 |
| B-005 | the same two | stored `"abc"` | 537, 546 | as B-002 |
| B-006 | the same two | stored `0` | 645, 654 | as B-002 |
| B-007 | the same two | stored `-200000` | 753, 762 | as B-002 |
| B-014 | read-back cart length 0 | cart 1 row (`status` read back `pending`: passed) | 872 | as B-001 |
| B-037 | read-back cart length 0 | cart 1 row | 982 | as B-001 |
| B-042 | read-back cart length 0 | cart 1 row | 1092 | as B-001 |
| B-044 | read-back orders total; read-back cart length 0 | stored `1` (sent `true`) | 1192, 1201 | as B-002 |
| B-045 | read-back orders total; read-back cart length 0 | stored `100000000000000000000` (sent `1e20`) | 1301, 1310 | as B-002 |

Verdicts are proposals for the student's triage. No test defect found: each request and assertion matches the final case (`01_generation.md` §1.3.a–b, §3 with the `02_audit.md` §1 B-037 correction, `03_extension.md`), so no fix round was made.

**Not run:** nothing of the batch scope; the 12 rows ran.

**Not verified:** the CI group selection of the collection-level script for these data rows (`ciGroup` unset in this run).
