# Run evidence: 20261209-0248_dev-pool-b-R3

| Item | Value |
| --- | --- |
| Run by | agent |
| Started / ended | 2026-12-09T02:49:01+07:00 / 2026-12-09T02:49:06+07:00 |
| Hostname | hg |
| Command | see [command.txt](command.txt) |
| Exit code | 1 |

## Files

| File | Size (bytes) |
| --- | ---: |
| [command.txt](command.txt) | 424 |
| [console.log](console.log) | 51200 |
| [environment.txt](environment.txt) | 267 |
| [exit_code.txt](exit_code.txt) | 2 |
| [report.json](report.json) | 3999994 |

## Results

Dev run of pool B batch R3 (agent run, not an official run): `FR-08 Setup` + folders 4–6 of `postman/COLLECTION_DESIGN.md` §9.1, fresh backend started by `scripts/with_backend.sh` (re-seeded). Results table: [results.md](results.md) (made by `newman_results.py --console` from `report.json`; not listed under Files because it was written after the wrapper ended).

**Counts** (from `results.md`, last lines; Newman summary in `console.log` l. 987–1000):

- 92 requests, 173 assertions, 20 failed (`results.md` run line).
- Cases: 12 executed, 1 passed (B-047), 11 failed, 0 without assertions (`results.md`).
- Requests without a case ID: 3 (`Pool B setup read …`), 0 failed. `FR-08 Setup` ran first (`console.log` l. 5–6).
- `X-Student-Id: 23120046` printed for every request: 92 lines for 92 requests (`grep -c "X-Student-Id:" console.log`).

**Failures first** (proposed verdicts; the verdict is the student's). Every request and assertion was checked against the final case (generation + audit correction + extension): none is a test defect.

| Case | First failure (`console.log` line) | Other failed tests (line) | What the system answered (`report.json`) | Proposed verdict |
| --- | --- | --- | --- | --- |
| B-032 | `B-032 status 403 (assumption)`: got 200 (l. 120) | `body.total_amount absent` (l. 122), `body.shipping_address absent` (l. 123) | `GET /api/orders/1` with the buyer token returns the other user's order: `{"id":1,"user_id":4,"total_amount":1,…,"shipping_address":"123 Le Loi, TP.HCM"}` | Candidate product defect (BOLA, [SRS] FR-11; the two `absent` tests do not rest on an assumption). The 403 vs another 4xx is a spec-gap point only once the access is refused |
| B-033 | `read-back: GET /api/cart → body length == 0`: got 1 (l. 207) | – | Checkout 200; cart still holds the row | Candidate product defect: cart not emptied after checkout ([SRS] FR-08 l. 108), as in R1 / R2 |
| B-034 | same, cart (l. 332) | – | as B-033 | Candidate product defect (cart not emptied) |
| B-035 | same, cart (l. 412) | – | as B-033; `password` / `token` absent passed | Candidate product defect (cart not emptied) |
| B-036 | same, cart (l. 477) | – | as B-033; `no internal detail` and the order read-backs passed | Candidate product defect (cart not emptied) |
| B-041 | `B-041 status 400 (assumption)`: got 500 (l. 520) | `B-041 no internal detail` (l. 521): patterns `stack-frame line` and 3 more | Request left with one `Content-Type: text/plain` (`report.json` request headers). Response 500, HTML page `TypeError: Cannot destructure property 'total_amount' of 'req.body' as it is undefined.` with a stack trace holding absolute paths and `node_modules` | Candidate product defect: internal detail exposed ([OWASP-API] API8, decision "`## 0` – `no internal detail`"). The 500 vs the assumed 400 alone would be a spec-gap finding; the read-backs (no order, cart kept) passed |
| B-043 | same, cart (l. 603) | – | as B-033 | Candidate product defect (cart not emptied) |
| B-046 | `B-046 status 400 (assumption)`: got 200 (l. 667) | orders `length == 1` (l. 680), `every total_amount == <cart total 1>` (l. 681), cart `length == 1` (l. 690) | Checkout without `shipping_address` returned `{"message":"Checkout successful","orderId":9}`; a second order with `shipping_address: null`, total 30000000; the cart holds 2 rows (the first checkout did not empty it) | Candidate product defect: a missing `shipping_address` is accepted ([SRS] / decision §1.1 Q7: `4xx`, no order), as R1's B-020 and R2's B-022 setup; plus cart not emptied |
| B-048 | same, cart (l. 821) | – | as B-033 | Candidate product defect (cart not emptied) |
| B-049 | `B-049 precondition: checkout with an empty cart refused (status 4xx)`: got 200 (l. 850) | orders `length == 1` (l. 883), `every total_amount == <cart total>` (l. 884), cart `length == 0` (l. 893) | Empty-cart checkout returned 200 and stored an order of total 0 (orders `[60000000, 0]`); the cart was not emptied | Precondition not met: the case's own sequence is not reached. Candidate product defects: empty cart accepted (decision §1.1 Q3, as R1's B-015) and cart not emptied |
| B-050 | same, cart (l. 977) | – | as B-033; the other user's `my-orders` length 0 passed | Candidate product defect (cart not emptied) |

**Not run:** none. All 12 cases of the batch ran (B-032..B-036, B-041, B-043, B-046..B-050).

**Not verified:**

- `Not verified: the exact rows of every failed cart read-back beyond the first item – only the Newman messages and the B-046 / B-049 bodies were opened.`
- No fix round was made, so no second dev run exists for this batch.
