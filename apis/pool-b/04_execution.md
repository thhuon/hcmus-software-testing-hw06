# Pool B – FR-08 Checkout: execution with Postman + Newman

<!-- Run and triage step of api-test-automation (brief §6.4). Every request carries X-Student-Id: 23120046 (collection pre-request script).
     Results come only from the Newman reports, through newman_results.py. Never type a result by hand and never edit a report. -->

| Item | Value |
| --- | --- |
| Collection | `postman/HW06_EShop_API.postman_collection.json`, folder `Pool B – FR-08 Checkout`; environment `postman/environments/local.postman_environment.json` |
| Newman commands | Three calls, each in its own evidence folder (exact command in each `command.txt`): **main** – the folders `FR-08 Setup`, `FR-08 Domain – cart, owner, default address`, `FR-08 State transitions`, `FR-08 Security – auth matrix`, `FR-08 Security – object level, exposure, injection`, `FR-08 Schema and errors`, `FR-08 Added cases`; **accepted** – `FR-08 Setup`, `FR-08 Accepted bodies (data-driven)` with `-d postman/data/fr08_accepted_bodies.json`; **rejected** – `FR-08 Setup`, `FR-08 Rejected bodies (data-driven)` with `-d postman/data/fr08_rejected_bodies.json`. All with `-r cli,json,htmlextra` |
| Run | 09/12/2026, main 03:31:43–03:31:52, accepted 03:31:53–03:31:58, rejected 03:31:59–03:32:03 (+07:00); **run by the student** (`run by: human`), hostname `hg`, base URL `http://localhost:3000`, system commit `85af3ba`, Newman 6.2.3 (each `environment.txt`). Restarted before each call: yes – each started on a fresh backend through `scripts/with_backend.sh` (each `README.md`), and the first order of each run has `orderId` 1 (`report.json`: main `B-015 checkout with an empty cart`, accepted row B-001, rejected row B-009) |
| Evidence folders | [main](../../evidence/runs/20261209-0331_official-pool-b-main/README.md), [accepted](../../evidence/runs/20261209-0331_official-pool-b-accepted/README.md), [rejected](../../evidence/runs/20261209-0331_official-pool-b-rejected/README.md) (each: README index, command, environment, `console.log`, exit code, `report.json`, `report.html`, `results.md`) |
| HTML reports | [main](../../evidence/runs/20261209-0331_official-pool-b-main/report.html), [accepted](../../evidence/runs/20261209-0331_official-pool-b-accepted/report.html), [rejected](../../evidence/runs/20261209-0331_official-pool-b-rejected/report.html) (htmlextra) |
| `X-Student-Id` screenshots | [pool-b-newman-console-x-student-id.png](../../evidence/x-student-id/pool-b-newman-console-x-student-id.png) (the student's terminal during the main run) and [pool-b-newman-summary-rejected.png](../../evidence/x-student-id/pool-b-newman-summary-rejected.png) (summary of the rejected run). Every request of the three runs logs its `X-Student-Id: 23120046` line: 215, 108 and 81 lines for 215, 108 and 81 requests (`console.log` of each run; request counts in the Newman summary, main l. 2257, accepted l. 1317, rejected l. 943) |
| Cases executed / passed / failed | **50 / 4 / 46** (main 29 / 4 / 25, accepted 12 / 0 / 12, rejected 9 / 0 / 9; run line and last lines of each `results.md`). Assertions failed / total: main 45 / 384 (`console.log` l. 2263), accepted 20 / 216 (l. 1323), rejected 16 / 153 (l. 949). 0 cases without assertions (`results.md`); 0 failed test or pre-request scripts and no `ECONNREFUSED` (Newman summary table in each `console.log`). Exit code 1 in each run (`exit_code.txt`) |
| Agent's full dev runs | [`20261209-0326_dev-pool-b-full-main`](../../evidence/runs/20261209-0326_dev-pool-b-full-main/README.md), [`20261209-0327_dev-pool-b-full-accepted`](../../evidence/runs/20261209-0327_dev-pool-b-full-accepted/README.md), [`20261209-0327_dev-pool-b-full-rejected`](../../evidence/runs/20261209-0327_dev-pool-b-full-rejected/README.md) (`run by: agent`): same results. A `diff` of each dev `results.md` against the official one, run line left out, finds no difference: every case has the same result, the same first failure and the same console line |

## 1. Results

Result per case, copied from the official runs' `results.md` files by a script (case ID and Result columns; the request name from the Requests column, the folder from the `❏` header above it in `console.log`). "Automated request" is the case's own request; its setup and read-back requests are in the same folder, named with its ID. A data-driven case is a row of the data file sent through the folder's shared requests (`FR-08 accepted bodies …`, `FR-08 rejected bodies …`). The Bug column is filled in the bug-reporting step, after the student decides the triage.

### 1.1 Main run ([evidence](../../evidence/runs/20261209-0331_official-pool-b-main/README.md), [results.md](../../evidence/runs/20261209-0331_official-pool-b-main/results.md)): 29 / 4 / 25

| ID | Automated request | Result | Bug |
| --- | --- | --- | --- |
| B-015 | `FR-08 Domain – cart, owner, default address` › `B-015 checkout with an empty cart` | Fail |  |
| B-016 | `FR-08 Domain – cart, owner, default address` › `B-016 checkout with two different products` | Fail |  |
| B-017 | `FR-08 Domain – cart, owner, default address` › `B-017 checkout with the same product added twice` | Fail |  |
| B-018 | `FR-08 Domain – cart, owner, default address` › `B-018 checkout after a cart price of 1` | Fail |  |
| B-019 | `FR-08 Domain – cart, owner, default address` › `B-019 checkout while another user has a cart` | Fail |  |
| B-020 | `FR-08 Domain – cart, owner, default address` › `B-020 checkout without shipping_address, profile address set` | Fail |  |
| B-021 | `FR-08 State transitions` › `B-021 checkout again on the emptied cart` | Fail |  |
| B-022 | `FR-08 State transitions` › `B-022 valid checkout after a rejected one` | Fail |  |
| B-023 | `FR-08 State transitions` › `B-023 second checkout after a new cart` | Fail |  |
| B-024 | `FR-08 State transitions` › `B-024 checkout with the token after a refusal without one` | Fail |  |
| B-025 | `FR-08 Security – auth matrix` › `B-025 checkout without Authorization` | Pass |  |
| B-026 | `FR-08 Security – auth matrix` › `B-026 checkout with a malformed token` | Fail |  |
| B-027 | `FR-08 Security – auth matrix` › `B-027 checkout with a forged token` | Fail |  |
| B-028 | `FR-08 Security – auth matrix` › `B-028 checkout with an expired token` | Fail |  |
| B-029 | `FR-08 Security – auth matrix` › `B-029 checkout with Bearer and an empty token` | Pass |  |
| B-030 | `FR-08 Security – auth matrix` › `B-030 checkout with the token without Bearer` | Pass |  |
| B-031 | `FR-08 Security – auth matrix` › `B-031 checkout with the admin token` | Fail |  |
| B-032 | `FR-08 Security – object level, exposure, injection` › `B-032 buyer reads the other user's order` | Fail |  |
| B-033 | `FR-08 Security – object level, exposure, injection` › `B-033 checkout with user_id of the other user` | Fail |  |
| B-034 | `FR-08 Security – object level, exposure, injection` › `B-034 checkout with id of the other user's order` | Fail |  |
| B-035 | `FR-08 Security – object level, exposure, injection` › `B-035 checkout response holds no password and no token` | Fail |  |
| B-036 | `FR-08 Security – object level, exposure, injection` › `B-036 checkout with SQL metacharacters in the address` | Fail |  |
| B-041 | `FR-08 Schema and errors` › `B-041 checkout with Content-Type text/plain` | Fail |  |
| B-043 | `FR-08 Added cases` › `B-043 checkout with spaces around the address` | Fail |  |
| B-046 | `FR-08 Added cases` › `B-046 checkout without shipping_address after an order` | Fail |  |
| B-047 | `FR-08 Added cases` › `B-047 buyer reads their own order` | Pass |  |
| B-048 | `FR-08 Added cases` › `B-048 checkout with a line break in the address` | Fail |  |
| B-049 | `FR-08 Added cases` › `B-049 checkout after an empty-cart refusal` | Fail |  |
| B-050 | `FR-08 Added cases` › `B-050 checkout, order not in the other user's list` | Fail |  |

### 1.2 Accepted bodies run ([evidence](../../evidence/runs/20261209-0331_official-pool-b-accepted/README.md), [results.md](../../evidence/runs/20261209-0331_official-pool-b-accepted/results.md)): 12 / 0 / 12

| ID | Automated request | Result | Bug |
| --- | --- | --- | --- |
| B-001 | `FR-08 Accepted bodies (data-driven)` › data row B-001 | Fail |  |
| B-002 | `FR-08 Accepted bodies (data-driven)` › data row B-002 | Fail |  |
| B-003 | `FR-08 Accepted bodies (data-driven)` › data row B-003 | Fail |  |
| B-004 | `FR-08 Accepted bodies (data-driven)` › data row B-004 | Fail |  |
| B-005 | `FR-08 Accepted bodies (data-driven)` › data row B-005 | Fail |  |
| B-006 | `FR-08 Accepted bodies (data-driven)` › data row B-006 | Fail |  |
| B-007 | `FR-08 Accepted bodies (data-driven)` › data row B-007 | Fail |  |
| B-014 | `FR-08 Accepted bodies (data-driven)` › data row B-014 | Fail |  |
| B-037 | `FR-08 Accepted bodies (data-driven)` › data row B-037 | Fail |  |
| B-042 | `FR-08 Accepted bodies (data-driven)` › data row B-042 | Fail |  |
| B-044 | `FR-08 Accepted bodies (data-driven)` › data row B-044 | Fail |  |
| B-045 | `FR-08 Accepted bodies (data-driven)` › data row B-045 | Fail |  |

### 1.3 Rejected bodies run ([evidence](../../evidence/runs/20261209-0331_official-pool-b-rejected/README.md), [results.md](../../evidence/runs/20261209-0331_official-pool-b-rejected/results.md)): 9 / 0 / 9

| ID | Automated request | Result | Bug |
| --- | --- | --- | --- |
| B-008 | `FR-08 Rejected bodies (data-driven)` › data row B-008 | Fail |  |
| B-009 | `FR-08 Rejected bodies (data-driven)` › data row B-009 | Fail |  |
| B-010 | `FR-08 Rejected bodies (data-driven)` › data row B-010 | Fail |  |
| B-011 | `FR-08 Rejected bodies (data-driven)` › data row B-011 | Fail |  |
| B-012 | `FR-08 Rejected bodies (data-driven)` › data row B-012 | Fail |  |
| B-013 | `FR-08 Rejected bodies (data-driven)` › data row B-013 | Fail |  |
| B-038 | `FR-08 Rejected bodies (data-driven)` › data row B-038 | Fail |  |
| B-039 | `FR-08 Rejected bodies (data-driven)` › data row B-039 | Fail |  |
| B-040 | `FR-08 Rejected bodies (data-driven)` › data row B-040 | Fail |  |

## 2. Cases not automated

None: all 50 final cases (`01_generation.md` with the `02_audit.md` §1 corrections, plus `03_extension.md`) have a request or a data row (29 single cases in the main run, 12 + 9 data rows; `postman/REQUEST_REVIEW.md` › Pool B – FR-08, check 1).

## 3. Failure triage

Verdicts **confirmed by the student on 09/12/2026** (points below: 1–5 option a, 6 as written under the table); before that they were the orchestrator's proposals. "Spec gap": the failing assertion rests only on an `[ASSUMPTION]` status code (`01_generation.md` `## 0`; `CLAUDE.md` › Source of truth), so it goes back to the audit, not to a bug report. "Precondition not met (n)": the case's setup failed on candidate product defect (n), so its own class was not reached. Evidence lines are the numbered failure lines of the named run's `console.log`; the response bodies are in that run's `report.json` (request named in the Reason). Root causes come from reading `eshop-sut/backend/server.js` at commit `85af3ba`, to explain the failure only; no expected result was changed.

**Candidate product defects:**

| # | Defect | Rule | Root cause (`server.js`) | Cases (verdict) | Other failing lines from the same root |
| --- | --- | --- | --- | --- | --- |
| (1) | The cart is not emptied after a successful checkout | [SRS] FR-08 l. 108 ("Sau thanh toán thành công, giỏ hàng được xóa") | The checkout handler (l. 297–309) inserts the order and answers (l. 306) without touching the in-memory cart `userCarts[userId]` (l. 14, l. 284–295) | B-001, B-014, B-016, B-017, B-018, B-019, B-024, B-031, B-033, B-034, B-035, B-036, B-037, B-042, B-043, B-048, B-050; precondition not met: B-021, B-023, B-046 | Cart line of B-002..B-007, B-044, B-045 (accepted), B-022 (l. 643), B-049 (l. 2158) |
| (2) | The client's `total_amount` is stored instead of a total recomputed from the cart | [SRS] FR-08 l. 105, l. 107 ("Backend phải tự tính lại tổng tiền; không chấp nhận giá trị `total_amount` do client gửi lên"); decisions `02_audit.md` §2 §1.1 Q1, Q2, Q4 | l. 299 takes `total_amount` from `req.body` and l. 302–303 inserts it as sent; the handler never reads the cart | B-002, B-003, B-004, B-005, B-006, B-007, B-044, B-045 | Hides the class of B-016, B-017, B-018 (§4) |
| (3) | `shipping_address` is not validated: missing, `null`, a number, empty, whitespace only, or a body with no top-level object is accepted and an order is created | [API] §4.3 l. 133–136 (the only documented body holds `shipping_address`); decisions `02_audit.md` §2 §1.1 Q7 (required non-empty string, no fallback), §1.2 Q3 (whitespace = empty), §1.1 Q16 (a refused checkout creates no order) | l. 299 destructures `shipping_address` from `req.body` and l. 303 inserts it as sent (`null` when absent); no check before the insert | B-009, B-010, B-011, B-012, B-013, B-020, B-038, B-040; precondition not met: B-022 | B-046's own refusal lines (l. 1924, l. 1937–1938) |
| (4) | A checkout with an empty cart is accepted and creates an order (total 0) | Decisions `02_audit.md` §2 §1.1 Q3 (empty cart → `4xx`, no order; based on [SRS] FR-08 l. 106) and Q16 | The handler (l. 297–309) never reads the cart, so an empty cart is not refused | B-015; precondition not met: B-049 | – |
| (5) | Error answers expose internal detail: an HTML error page with the exception, a stack trace and absolute file paths | [OWASP-API] API8, the `no internal detail` convention of `01_generation.md` `## 0` (kept by the student, `02_audit.md` §2 l. 101) | No error-handling middleware in `server.js` (none between `app.use(bodyParser.json())` l. 12 and `app.listen` l. 570), so the parser's `SyntaxError` (l. 12) and the handler's `TypeError` (l. 299 destructures an undefined `req.body` when the body is not JSON) reach the framework's default error page | B-008, B-039; B-041 (with a spec gap on its status) | – |
| (6) | Object-level access: any user reads another user's order by its id | [SRS] FR-11 l. 166 ("Người dùng chỉ xem được đơn hàng của chính mình"); SEC-02 l. 279; [OWASP-API] API1 | `GET /api/orders/:id` (l. 344) has no `authenticateToken`, and l. 345 selects `WHERE id = ?` with no owner filter (the cancel route, l. 323, filters by `user_id`) | B-032 | – |

The status of every spec-gap row comes from `authenticateToken`: `401` only when no token follows the first space of the header (l. 101–103), `403` for every `jwt.verify` error (l. 105–106: malformed, bad signature, expired).

| ID | First failure | Evidence (file, line) | Verdict | Reason | Action |
| --- | --- | --- | --- | --- | --- |
| B-001 | B-001 read-back: GET /api/cart → body length == 0: expected [ { id: 1, …(3) } ] to have a length of +0 but got 1 | `accepted` `console.log` l. 112 | Product defect (1) | One `pending` order with the cart total 60000000 (passed), but the cart still holds its row (`report.json` row B-001, `read-back cart`); [SRS] FR-08 l. 108 | to be reported |
| B-002 | B-002 read-back: GET /api/orders/my-orders → every body[*].total_amount == <cart total>: total_amount values [1] vs <cart total> 60000000: expected false to be true | `accepted` `console.log` l. 212 (cart line l. 221) | Product defect (2) | The client's `1` is stored as the order total (`report.json` row B-002, `read-back orders`); [SRS] FR-08 l. 107, decision Q1. The cart line fails on (1) | to be reported |
| B-003 | B-003 read-back: … every body[*].total_amount == <cart total>: total_amount values [null] vs <cart total> 60000000 | `accepted` `console.log` l. 320 (cart l. 329) | Product defect (2) | No `total_amount` sent: the order total is `null`, not the cart total; [SRS] FR-08 l. 107, decision Q2. Cart line: (1) | to be reported |
| B-004 | B-004 read-back: … total_amount values [null] vs <cart total> 60000000 | `accepted` `console.log` l. 428 (cart l. 437) | Product defect (2) | `null` sent and stored; [SRS] FR-08 l. 107, decision Q2. Cart line: (1) | to be reported |
| B-005 | B-005 read-back: … total_amount values ["abc"] vs <cart total> 60000000 | `accepted` `console.log` l. 537 (cart l. 546) | Product defect (2) | The string `"abc"` is stored as the order total; [SRS] FR-08 l. 107, decision Q2. Cart line: (1) | to be reported |
| B-006 | B-006 read-back: … total_amount values [0] vs <cart total> 60000000 | `accepted` `console.log` l. 645 (cart l. 654) | Product defect (2) | `0` stored; [SRS] FR-08 l. 107, decision Q2. Cart line: (1) | to be reported |
| B-007 | B-007 read-back: … total_amount values [-200000] vs <cart total> 60000000 | `accepted` `console.log` l. 753 (cart l. 762) | Product defect (2) | A negative total `-200000` stored; [SRS] FR-08 l. 107, decision Q2. Cart line: (1) | to be reported |
| B-008 | B-008 no internal detail: internal detail patterns found: expected [ 'stack-frame line', …(3) ] to deeply equal [] | `rejected` `console.log` l. 92 | Product defect (5) | Malformed JSON answers `400` (the status test passed, l. 91) with an HTML page `SyntaxError: Expected ',' or '}' … at JSON.parse` and a body-parser stack with absolute paths (`report.json` row B-008). No order, cart kept (passed) | to be reported |
| B-009 | B-009 status 400 (assumption): status 200, expected 400: expected false to be true | `rejected` `console.log` l. 195, 204 | Product defect (3) | No `shipping_address`: `200 Checkout successful` and an order with `shipping_address` `null` (`report.json` row B-009). The `400` is an `[ASSUMPTION]`, but the request is not refused at all and the orders line (not a status) fails too; decision Q7, Q16 | to be reported |
| B-010 | B-010 status 400 (assumption): status 200, expected 400 | `rejected` `console.log` l. 298, 307 | Product defect (3) | `null` address accepted, order created with `null`; decision Q7, Q16 | to be reported |
| B-011 | B-011 status 400 (assumption): status 200, expected 400 | `rejected` `console.log` l. 402, 411 | Product defect (3) | The number `123` accepted, stored as `"123"`; decision Q7, Q16 | to be reported |
| B-012 | B-012 status 400 (assumption): status 200, expected 400 | `rejected` `console.log` l. 505, 514 | Product defect (3) | Empty string accepted, order with `""`; decision Q7, Q16 | to be reported |
| B-013 | B-013 status 400 (assumption): status 200, expected 400 | `rejected` `console.log` l. 609, 618 | Product defect (3) | Three spaces accepted, order with `"   "`; decision §1.2 Q3, Q7, Q16 | to be reported |
| B-014 | B-014 read-back: GET /api/cart → body length == 0: expected [ { id: 1, …(3) } ] to have a length of +0 but got 1 | `accepted` `console.log` l. 872 | Product defect (1) | The extra `"status": "delivered"` is ignored (order `pending`, passed; l. 303 writes `"pending"`); only the cart line fails | to be reported |
| B-015 | B-015 status 400 (assumption): expected response to have status code 400 but got 200 | `main` `console.log` l. 74, 83 | Product defect (4) | Empty cart: `200` and an order `pending` of total 0 (`report.json` `B-015 read-back orders`). The `400` is an `[ASSUMPTION]`, but the request is not refused at all and the orders line fails too; decision Q3, Q16 | to be reported |
| B-016 | B-016 read-back: GET /api/cart → body length == 0: expected [ { id: 1, …(3) }, { id: 2, …(3) } ] to have a length of +0 but got 2 | `main` `console.log` l. 165 | Product defect (1) | Order created (total line passed, see §4); both cart rows kept (`report.json` `B-016 read-back cart`) | to be reported |
| B-017 | B-017 read-back: GET /api/cart → body length == 0: expected [ { id: 1, …(3) }, { id: 1, …(3) } ] to have a length of +0 but got 2 | `main` `console.log` l. 239 | Product defect (1) | Cart kept after the checkout (2 rows; see §5 for the rows); total line passed (§4) | to be reported |
| B-018 | B-018 read-back: GET /api/cart → body length == 0: expected [ { id: 1, …(3) } ] to have a length of +0 but got 1 | `main` `console.log` l. 304 | Product defect (1) | Cart kept; the total line passed only because the client total is stored (§4) | to be reported |
| B-019 | B-019 read-back: GET /api/cart → body length == 0: expected [ { id: 1, …(3) } ] to have a length of +0 but got 1 | `main` `console.log` l. 398 | Product defect (1) | The order holds only the buyer's total and the other user's cart is unchanged (passed); the buyer's cart is kept | to be reported |
| B-020 | B-020 status 400 (assumption): expected response to have status code 400 but got 200 | `main` `console.log` l. 456, 465 | Product defect (3) | Profile address set, body without `shipping_address`: `200` and an order with `shipping_address` `null` (`report.json` `B-020 read-back orders`), so there is neither a refusal nor a fallback; decision Q7 (no fallback), Q16. The `400` is an `[ASSUMPTION]`; the orders line fails too | to be reported |
| B-021 | B-021 precondition: cart emptied by the first checkout (body length == 0): expected [ { id: 1, …(3) } ] to have a length of +0 but got 1 | `main` `console.log` l. 524 | Precondition not met (1) | The first checkout left the cart, so the second checkout ran on a full cart (`200`, a second order: l. 540, 553); the class "checkout again on the emptied cart" was not reached | to be reported under (1); rerun when the cart is emptied |
| B-022 | B-022 precondition: checkout without shipping_address refused (status 4xx): expected 200 to be within 400..499 | `main` `console.log` l. 605 | Precondition not met (3) | The setup checkout without `shipping_address` was accepted (an order with `null` address, l. 613), so the read-backs saw 2 orders (l. 633); the class "valid checkout after a refused one" was not reached. Cart line l. 643: (1) | to be reported under (3); rerun when (3) is fixed |
| B-023 | B-023 precondition: cart emptied by the first checkout (body length == 0): expected [ { id: 1, …(3) } ] to have a length of +0 but got 1 | `main` `console.log` l. 694 | Precondition not met (1) | The second cart held 2 rows (l. 746); the class "second order holds only the new cart's total" was not reached, and its `some total_amount` passes are not evidence for it (§4) | to be reported under (1); rerun when the cart is emptied |
| B-024 | B-024 read-back: GET /api/cart → body length == 0: expected [ { id: 1, …(3) } ] to have a length of +0 but got 1 | `main` `console.log` l. 826 | Product defect (1) | The refusal without a token held (`401`, no order: preconditions l. 788, 796); the next checkout created one order with the cart total, but the cart was not emptied | to be reported |
| B-026 | B-026 status 401 (assumption): expected response to have status code 401 but got 403 | `main` `console.log` l. 928 | Spec gap | Malformed token refused with `403 {"error":"Forbidden"}`; no order, cart kept, no internal detail (passed). Only the `401` of `[ASSUMPTION]` [SLIDE] p. 24 fails; no document gives the code (root: l. 106) | Back to the audit: the student decides the code |
| B-027 | B-027 status 401 (assumption): expected response to have status code 401 but got 403 | `main` `console.log` l. 994 | Spec gap | Forged signature refused with `403`; every other test passed. Only the assumed `401` fails (l. 106) | Back to the audit: the student decides the code |
| B-028 | B-028 status 401 (assumption): expected response to have status code 401 but got 403 | `main` `console.log` l. 1076 | Spec gap | Expired token refused with `403`; the control token signed the same way was accepted (l. 1068), so only `exp` made the difference. Only the assumed `401` fails (l. 106) | Back to the audit: the student decides the code |
| B-031 | B-031 read-back: GET /api/cart → body length == 0: expected [ { id: 1, …(3) } ] to have a length of +0 but got 1 | `main` `console.log` l. 1290 | Product defect (1) | An admin order was created (`user_id` 1, passed); the admin cart was not emptied | to be reported |
| B-032 | B-032 status 403 (assumption): expected response to have status code 403 but got 200 | `main` `console.log` l. 1369, 1371, 1372 | Product defect (6) | With the buyer's token, `GET /api/orders/15` answers `200` with the other user's order (`user_id` 21, `total_amount`, `shipping_address`; `report.json` `B-032 buyer reads the other user's order`). The `403` is an `[ASSUMPTION]` (404 the alternative, `## 0`), but the two `absent` tests fail whatever refusal code is chosen; [SRS] FR-11 l. 166 | to be reported |
| B-033 | B-033 read-back: GET /api/cart → body length == 0: expected [ { id: 1, …(3) } ] to have a length of +0 but got 1 | `main` `console.log` l. 1456 | Product defect (1) | The client `user_id` is ignored (order of the buyer, other user's list empty: passed); only the cart line fails | to be reported |
| B-034 | B-034 read-back: GET /api/cart → body length == 0: expected [ { id: 1, …(3) } ] to have a length of +0 but got 1 | `main` `console.log` l. 1581 | Product defect (1) | The client `id` is ignored (new order 18, the other user's order 17 unchanged: passed); only the cart line fails | to be reported |
| B-035 | B-035 read-back: GET /api/cart → body length == 0: expected [ { id: 1, …(3) } ] to have a length of +0 but got 1 | `main` `console.log` l. 1661 | Product defect (1) | The response `{"message":"Checkout successful","orderId":19}` holds no password and no token (passed); only the cart line fails | to be reported |
| B-036 | B-036 read-back: GET /api/cart → body length == 0: expected [ { id: 1, …(3) } ] to have a length of +0 but got 1 | `main` `console.log` l. 1726 | Product defect (1) | The SQL metacharacters are stored as data (parameterised insert, l. 302–303; order read back, passed); only the cart line fails | to be reported |
| B-037 | B-037 read-back: GET /api/cart → body length == 0: expected [ { id: 1, …(3) } ] to have a length of +0 but got 1 | `accepted` `console.log` l. 982 | Product defect (1) | Accepted and stored as sent (decision "§3 B-037", passed); only the cart line fails | to be reported |
| B-038 | B-038 status 400 (assumption): status 200, expected 400 | `rejected` `console.log` l. 714, 723 | Product defect (3) | A JSON array body is accepted: an order with `total_amount` `null` and `shipping_address` `null` (`report.json` row B-038); decision Q7, Q16 | to be reported |
| B-039 | B-039 no internal detail: internal detail patterns found: expected [ 'stack-frame line', …(3) ] to deeply equal [] | `rejected` `console.log` l. 818 | Product defect (5) | A JSON string body answers `400` (passed, l. 817) with an HTML `SyntaxError … is not valid JSON` page and a stack with absolute paths (`report.json` row B-039). No order, cart kept (passed) | to be reported |
| B-040 | B-040 status 400 (assumption): status 200, expected 400 | `rejected` `console.log` l. 919, 928 | Product defect (3) | No body: an order with `total_amount` `null` and `shipping_address` `null` (`report.json` row B-040); decision Q7, Q16 | to be reported |
| B-041 | B-041 status 400 (assumption): expected response to have status code 400 but got 500 | `main` `console.log` l. 1769, 1770 | Product defect (5) + spec gap | `text/plain` body: `500` with an HTML page `TypeError: Cannot destructure property 'total_amount' of 'req.body' as it is undefined.` and a stack with absolute paths (`report.json` `B-041 checkout with Content-Type text/plain`): (5). The `400` rests on the `[ASSUMPTION]` of decision "§4 B-041", so the code is a spec gap; a `5xx` for a client request is named for the student. No order, cart kept (passed) | to be reported under (5) |
| B-042 | B-042 read-back: GET /api/cart → body length == 0: expected [ { id: 1, …(3) } ] to have a length of +0 but got 1 | `accepted` `console.log` l. 1092 | Product defect (1) | The UTF-8 address is stored unchanged and the order is right (passed); only the cart line fails | to be reported |
| B-043 | B-043 read-back: GET /api/cart → body length == 0: expected [ { id: 1, …(3) } ] to have a length of +0 but got 1 | `main` `console.log` l. 1852 | Product defect (1) | Accepted, one `pending` order, no internal detail (passed); only the cart line fails | to be reported |
| B-044 | B-044 read-back: … every body[*].total_amount == <cart total>: total_amount values [1] vs <cart total> 60000000 | `accepted` `console.log` l. 1192 (cart l. 1201) | Product defect (2) | `true` is stored as `1`; [SRS] FR-08 l. 107, decision Q2. Cart line: (1) | to be reported |
| B-045 | B-045 read-back: … total_amount values [100000000000000000000] vs <cart total> 60000000 | `accepted` `console.log` l. 1301 (cart l. 1310) | Product defect (2) | `1e20` is stored as the order total; [SRS] FR-08 l. 107, decision Q2. Cart line: (1) | to be reported |
| B-046 | B-046 precondition: cart emptied by the first checkout (body length == 0): expected [ { id: 1, …(3) } ] to have a length of +0 but got 1 | `main` `console.log` l. 1903 | Precondition not met (1) | The first checkout left the cart, so the case did not start from "an order + a new cart of 1 row". Its refusal part was still observed: `200` and a second order with `shipping_address` `null` (l. 1924, 1937–1938), which is (3); the cart line l. 1947 is (1) | to be reported under (1) and (3); rerun when the cart is emptied |
| B-048 | B-048 read-back: GET /api/cart → body length == 0: expected [ { id: 1, …(3) } ] to have a length of +0 but got 1 | `main` `console.log` l. 2078 | Product defect (1) | Accepted with the line feed stored, no internal detail (passed); only the cart line fails | to be reported |
| B-049 | B-049 precondition: checkout with an empty cart refused (status 4xx): expected 200 to be within 400..499 | `main` `console.log` l. 2107 | Precondition not met (4) | The empty-cart setup checkout was accepted (an order of total 0, l. 2115), so the read-backs saw 2 orders (l. 2148–2149); the class "valid checkout after an empty-cart refusal" was not reached. Cart line l. 2158: (1) | to be reported under (4); rerun when (4) is fixed |
| B-050 | B-050 read-back: GET /api/cart → body length == 0: expected [ { id: 1, …(3) } ] to have a length of +0 but got 1 | `main` `console.log` l. 2242 | Product defect (1) | The order is not in the other user's list (passed); only the cart line fails | to be reported |

Count by verdict (confirmed 09/12/2026): Product defect (1) 17, (2) 8, (3) 8, (4) 1, (5) 2, (5) + spec gap 1 (B-041), (6) 1; Precondition not met 5 ((1) B-021, B-023, B-046; (3) B-022; (4) B-049); Spec gap 3 (B-026, B-027, B-028); Test defect 0; Environment 0. Total 46 = the failed cases of the three `results.md` files.

**Points for the student (triage step):**

| # | Point | Options | Recommended (agent judgement) |
| --- | --- | --- | --- |
| 1 | Candidate product defects (1)–(6) | (a) Confirm each as a bug report and an issue; (b) change a verdict | (a) |
| 2 | (3) and (4) rest on the student's decisions (§1.1 Q3, Q7, Q16; §1.2 Q3), not on a sentence of [API] / [SRS] that says "required" or "refuse an empty cart" | (a) Product defects: the request is not refused at all and an order is created, so they fail whatever refusal code is chosen; (b) Spec gaps: the documents do not state the rule | (a), with the decision cited in the report |
| 3 | (5) has the same root (no error-handling middleware, the default error page with a stack) as pool A's candidate (4), reported as BUG-04 (`apis/pool-a/04_execution.md` §3) | (a) Add the pool B evidence (B-008, B-039, B-041) as a comment on that issue; (b) a new bug for the checkout endpoint | (a) |
| 4 | B-041's `500` | (a) Part of (5); (b) a separate bug | (a) |
| 5 | The 3 spec-gap findings (`403` for the assumed `401`) | (a) Keep the expected results: the cases keep failing and are reported as specification-gap findings; (b) change the assumed code | (a): observed behaviour is not a source of truth |
| 6 | The observations of §5 | Report or not, each | Student's choice |

**Decisions (student, 09/12/2026, "từ mục 1 - 11 mình chọn a hết"):** points 1–5 option a. Point 6: the plain-text password of the login answer → a comment with this evidence on the BUG-06 issue of pool A, no new issue; the two cart rows for the same product (FR-07) → kept in §5 as an out-of-scope observation only, no bug report and no issue (outside FR-08 and FR-15). The other observations of §5 are not reported.

## 4. Passes and fails that do not reach their class

Notes from `postman/REQUEST_REVIEW.md` › Pool B – FR-08 ("Classes the dev runs could not test", notes 4–12) and `postman/COLLECTION_DESIGN.md` §9.10–§9.11, checked against the official runs. They say what a result does **not** show; the result itself stays as the report gives it.

| Case | Note | Source |
| --- | --- | --- |
| B-021, B-023, B-046 | Failed at the setup check "cart emptied by the first checkout" (main `console.log` l. 524, 694, 1903): their own class (a checkout on an emptied cart; a second order holding only the new cart; a refusal after an order and a new cart) was not tested. B-023's two `some body[*].total_amount` lines passed only because the client total is stored, (2). B-046's refusal part did run and failed on (3) | Review notes 4, 6, 7; request review decision (`02_audit.md` §2 l. 102) |
| B-022, B-049 | Failed at the setup check "refused (status 4xx)" (l. 605, 2107): the first call was accepted, so "valid checkout after a refusal" was not tested | Review notes 5, 8 |
| B-016, B-017, B-018 | The total line `every body[*].total_amount == <cart total>` passed, but these cases send the correct `<cart total>` and the backend stores the client value (defect (2), B-002..B-007, B-044, B-045). So the pass does not show a recomputed sum over two rows (B-016), over a product added twice (B-017), or with the catalogue price instead of the cart price `1` (B-018: cart row `"price":1`, stored total 60000000 = the value sent; `report.json` `B-018 read-back cart`, `B-018 read-back orders`). The same holds for the total line of every success case that sends the correct total | Review note 9 |
| Rejection cases with `read-back: GET /api/cart → body length == 1` (B-008..B-013, B-020, B-025..B-030, B-038..B-041) | The "cart kept" line passed in every row, also where an order was created (B-009..B-013, B-020, B-038, B-040), because the cart is never emptied (1). It does not discriminate on this system; the orders line (`length == 0`) does | Review note 10 |
| B-029 | Passed (`401`). Newman sends `Authorization: Bearer ` with the trailing space (§9.10 P1), but a Node HTTP server trims it, so the backend sees `Bearer`: `split(" ")[1]` is `undefined` and l. 103 answers `401`. The pass shows the refusal of `Bearer` with nothing after it, as the server parses it. With the space kept, the token would be `""`, which is not `== null`, and `jwt.verify` would answer `403` (l. 105–106; code reading, not run) | Review note 12; `COLLECTION_DESIGN.md` §9.10 P1 |
| B-031 | The loop branch `B-031 setup admin cart 1 x P1 (only when the total equals an earlier admin order total)` did not run: the fresh admin had no earlier order (main `console.log` l. 1232, `'B-031 earlier admin order totals', '[]'`; no request of that name in the run) | Review note 11 |
| B-047 | Passed: the buyer reads their own order. Because `GET /api/orders/:id` has no owner check (defect (6), `server.js` l. 344–345), the pass does not show that an owner check exists (agent judgement) | `03_extension.md` l. 14 (B-047); defect (6) |

These cases are rerun once (1), (3) and (4) are fixed; until then their class is open.

## 5. Observations outside the cases

Seen in the responses of the official runs while checking the triage; no case asserts them. Reporting decided by the student on 09/12/2026 (§3, point 6).

| Observation | Evidence | Rule |
| --- | --- | --- |
| The login answer returns the whole user record, with `password` in plain text (`"password":"Buyer123!"`) | main `report.json`, response of `B-015 setup login buyer` (`console.log` l. 56) | Same observation as pool A's BUG-06 (`apis/pool-a/04_execution.md` §5); [OWASP-API] API3. **Reported as a comment on the BUG-06 issue** (student 09/12/2026) |
| Adding the same product twice gives two cart rows of quantity 1, not one row of quantity 2 | main `report.json` `B-017 read-back cart` (two rows `{"id":1,…,"quantity":1}`); setup adds at `console.log` l. 192, 202 | [SRS] FR-07 l. 96 ("Thêm cùng một sản phẩm vào giỏ sẽ tăng số lượng, không tạo dòng mới"); outside FR-08 (decision §1.1 Q5 leaves cart validation to FR-07). **Out of scope: observation only, no bug report, no issue** (student 09/12/2026) |
| The cart keeps the client's `price` (`1` in B-018) | main `report.json` `B-018 read-back cart` | Decision §1.1 Q4 (the catalogue price counts); shows once (2) is fixed |
| The checkout answer returns `orderId`, numbered in one sequence for all users (1 … 28 in the main run), so with (6) every order can be read by counting ids (agent judgement) | main `report.json`, the `orderId` of each checkout response | [OWASP-API] API1 (with defect (6)) |
| Addresses are stored exactly as sent: with the outer spaces (B-043), a line feed (B-048), `<script>` (B-037) | main / accepted `report.json`, `read-back orders` of these cases | Accepted by decisions "§3 B-043", "§3 B-048", "§3 B-037"; escaping on display is [SRS] SEC-04 l. 281, a UI rule not visible through the API |

## 6. Not verified

- `Not verified: the loop branch of B-031 – the fresh admin had no earlier order, so the branch did not run (§4).`
- `Not verified: B-029 with the trailing space kept – a Node HTTP server trims it before the backend reads it; the "403" outcome in §4 is code reading only.`
- `Not verified: GET /api/orders/:id with no token at all – no case sends it; the route has no authenticateToken (server.js l. 344), so it probably answers, but no run shows it.`
- `Not verified: the content of the two X-Student-Id screenshots and of the HTML reports – the files exist (evidence/x-student-id/, report.html of each run), but they were not opened in this step.`
