# HW06-AI – API Testing on EShop

| Student name | Student ID | Class | Exercise |
| --- | --- | --- | --- |
| HỒ THÙY HƯƠNG | 23120046 | CQ2023/3 | HW06-AI |

**AI declaration:** I use AI tools for the following tasks, as recorded in the AI Audit Report (Appendix) and `prompt_log.md`.

## Table of Contents

1. Environment and tools
2. Selected APIs and test basis
3. Method: guiding the AI step by step
4. API A
5. API B
6. API C
7. Execution: Postman and Newman
8. CI/CD
9. Bugs
10. AI test generator and Agent Skills
11. Test summary
12. AI Critique
13. Appendix – AI Audit Report

## 1. Environment and tools

## 2. Selected APIs and test basis

## 3. Method: guiding the AI step by step

## 4. API A

**Pool A – FR-03 Forgot password and reset (two steps):** `POST /api/forgot-password` (step 1, get an OTP) and `POST /api/reset-password` (step 2, set a new password with the OTP) ([API] §1.3–1.4). Working files: [apis/pool-a/](apis/pool-a/). Test cases with labels and results: sheet "Pool A FR-03" of [test-cases/HW06_Test_Cases.xlsx](test-cases/HW06_Test_Cases.xlsx).

### 4.1 Generation

- **Test basis given to the AI:** [API] §1.2–1.4, [SRS] §1 (seed accounts), FR-01 (password rule), FR-02 (lockout), FR-03, SEC-01–SEC-07. Not given: the backend code, earlier bug reports, the OpenAPI file ([01_generation.md](apis/pool-a/01_generation.md) header).
- **Guided in six sub-steps, one prompt each,** by an orchestrator with one sub-agent per sub-step or batch (briefs and run records in [agent-runs/](apis/pool-a/agent-runs/)): input and output model → 53 equivalence classes and boundaries (14 for step 1, 39 for step 2) → domain cases in five batches → state transitions → security → schema and error responses with a coverage table. I reviewed the model and the class table before any case was written.
- **69 cases generated** (target ≥ 35, brief §6.1): domain A-001..A-043, state transitions A-044..A-050, security A-051..A-065, schema and errors A-066..A-069. By category: 18 happy path, 40 validation and bad input, 6 AuthN / AuthZ, 5 state and data errors.
- **Error codes:** neither [API] nor [SRS] states any 4xx or 5xx code, so every rejection code comes from the lecture's table ([SLIDE] p. 24) and is marked `[ASSUMPTION]`.

### 4.2 Audit

[02_audit.md](apis/pool-a/02_audit.md): every AI case labelled with its reason and the source it rests on.

| Label | Count | Cases |
| --- | ---: | --- |
| VALID | 63 | |
| INVALID | 0 | |
| INCOMPLETE | 6 | A-043 (status for an expired OTP), A-053, A-067, A-068 (flag closed by the decision on unknown fields), A-063 (same, plus a missing read-back of user1's new password), A-055 (one line joined two sources) – each with its corrected version |

The audit also holds my decisions on the gaps of the specification (§2): the status mapping for rejections, unknown body fields ignored, every field a string, the expired OTP.

### 4.3 Cases the AI missed

[03_extension.md](apis/pool-a/03_extension.md): six cases I added, A-070..A-075, each with "why the AI missed it".

| ID | What it tests | Result |
| --- | --- | --- |
| A-070 | New password equal to the current one | Pass |
| A-071 | Spaces around `email` (copy and paste) | Fail – specification gap (`404`, the assumed code is `400`) |
| A-072 | Spaces around `resetToken` | Fail – specification gap (error body uses `error`, not `message`) |
| A-073 | Reset while the account is locked by FR-02 | Fail – [BUG-05](bugs/BUG_REPORT.md#bug-05) (lock longer than 30 s) |
| A-074 | Confirmation message after a reset | Pass |
| A-075 | Body with no `Content-Type` header | Fail – [BUG-04](bugs/BUG_REPORT.md#bug-04) (`500` with a stack trace) |

### 4.4 Execution and bugs

- **Automation:** [04_execution.md](apis/pool-a/04_execution.md). 34 cases have their own requests and 40 run as data rows (11 for step 1, 29 for step 2) in [postman/HW06_EShop_API.postman_collection.json](postman/HW06_EShop_API.postman_collection.json). Every case registers its own accounts. Every request carries `X-Student-Id: 23120046`. A-043 is not automated (`[BLOCKED]`: no document gives the OTP lifetime).
- **Official run:** by me on 08/12/2026 at 13:57, against `localhost:3000`, system commit `85af3ba`, with a fresh backend. Three Newman calls, with evidence folders [main](evidence/runs/20261208-1357_official-pool-a-main/README.md), [forgot-data](evidence/runs/20261208-1357_official-pool-a-forgot-data/README.md) and [reset-data](evidence/runs/20261208-1357_official-pool-a-reset-data/README.md). Each folder holds the HTML report, `report.json`, the console and `results.md`.
- **Results: 74 executed, 39 passed, 35 failed** (`results.md` of the three runs).
- **Triage, with verdicts confirmed by me** (§3 of the execution file):
  - **24 failed cases are product defects, reported as six bugs** (BUG-01..BUG-05; BUG-06 comes from the responses).
  - **11 failed cases are specification-gap findings.** Ten answer `404` where the assumed code is `400`, and A-072's error body has no `message`. Their expected results stay as written, because observed behaviour is not a source of truth.
- **Classes not reached:** while step 1 returns 4-digit OTPs, some passes do not reach their class: A-025..A-028, A-050, A-065, and the valid resets (§4 of the execution file).

| Bug | Title | Found by | Severity (proposed) |
| --- | --- | --- | --- |
| [BUG-01](bugs/BUG_REPORT.md#bug-01) | Forgot-password returns a 4-digit OTP instead of 6 digits | AI cases A-001, A-011, A-045, A-053..A-055, A-066, A-067 | High |
| [BUG-02](bugs/BUG_REPORT.md#bug-02) | Reset accepts a `newPassword` that breaks FR-01 (also missing, `null`, empty) | AI cases A-029..A-033, A-035..A-039 | High |
| [BUG-03](bugs/BUG_REPORT.md#bug-03) | Reset accepts `resetToken` as a JSON number | AI case A-023 | Medium |
| [BUG-04](bugs/BUG_REPORT.md#bug-04) | Malformed JSON or no `Content-Type` returns a stack trace with server paths | AI cases A-003, A-014; my case A-075 | Medium |
| [BUG-05](bugs/BUG_REPORT.md#bug-05) | Account still locked 35 s after the 3rd failed login | My case A-073 (the AI missed it) | Medium |
| [BUG-06](bugs/BUG_REPORT.md#bug-06) | Login returns the password in clear text | Observed in the read-back responses; no case | Critical |

## 5. API B

**Pool B – FR-08 Checkout (order creation, initial FR-10 state `pending`):** `POST /api/checkout` ([API] §4.3), with `POST /api/login` and `POST /api/cart` for setup and `GET /api/cart`, `GET /api/orders/my-orders`, `GET /api/orders/:id` for the read-backs ([API] §1.2, §4.1–4.5). Working files: [apis/pool-b/](apis/pool-b/). Test cases with labels and results: sheet "Pool B FR-08" of [test-cases/HW06_Test_Cases.xlsx](test-cases/HW06_Test_Cases.xlsx).

### 5.1 Generation

- **Test basis given to the AI:** [API] §1.2, §4 (header note), §4.1–4.5; [SRS] §1 (seed accounts), FR-07 (cart), FR-08, FR-09 (coupon at checkout), FR-10 (initial state `pending`), FR-11 (own orders), SEC-01–SEC-07; my decisions on the open questions. Not given: the backend code, `code-facts.md`, earlier bug reports, the OpenAPI file and its audit ([01_generation.md](apis/pool-b/01_generation.md) header).
- **Guided in six sub-steps, one prompt each,** by an orchestrator with one sub-agent per sub-step or batch (briefs and run records in [agent-runs/](apis/pool-b/agent-runs/)): input and output model → 34 equivalence classes (no boundary rows: no source or decision gives a range for `total_amount` or a length for `shipping_address`) → domain cases in two batches → state transitions → security → schema and error responses with a coverage table. I reviewed the model and the class table, and decided their open questions, before any case was written.
- **41 cases generated** (target ≥ 35, brief §6.1): domain B-001..B-020 (13 on the body, 7 on the cart, its owner and the profile address), state transitions B-021..B-024, security B-025..B-037, schema and errors B-038..B-041. By category: 16 happy path, 11 validation and bad input, 9 AuthN / AuthZ, 5 state and data errors.
- **Error codes:** neither [API] nor [SRS] states any 4xx or 5xx code, so every rejection code comes from the lecture's tables ([SLIDE] p. 24; p. 17 for another user's order) and is marked `[ASSUMPTION]` (19 cases, plus B-035 on [OWASP-API] API3). The success of a checkout is asserted as the `2xx` class only, with read-backs of the new order and the cart.

### 5.2 Audit

[02_audit.md](apis/pool-b/02_audit.md): every AI case labelled with its reason and the source it rests on. I confirmed the labels on 09/12/2026.

| Label | Count | Cases |
| --- | ---: | --- |
| VALID | 29 | |
| INVALID | 0 | |
| INCOMPLETE | 12 | B-019, B-033, B-034 (a read-back sent with the other user's token was written in the buyer-token form, so two lines contradicted each other); B-025..B-029 (read-backs sent with the buyer's token while the case's own credential is missing or invalid); B-028 (also no test data for the expired token: signed with an `exp` in the past); B-031 (an admin read-back that could not fail); B-032 (order id field left open); B-037, B-041 (expected result rested on an open `[NEEDS_CONFIRMATION]`) – each with its corrected version |

The audit also holds my decisions on the gaps of the specification (§2): the client's `total_amount` is ignored and the backend recomputes the total from the catalogue prices; `shipping_address` is a required non-empty string (blank = empty), with no fallback to the profile address; an empty cart is refused and a refused checkout creates no order and keeps the cart; extra body fields are ignored; any valid token, the admin's too, may check out; the status mapping of the generation file is kept as `[ASSUMPTION]`.

### 5.3 Cases the AI missed

[03_extension.md](apis/pool-b/03_extension.md): nine cases I added, B-042..B-050, each with "why the AI missed it".

| ID | What it tests | Result |
| --- | --- | --- |
| B-042 | A real Vietnamese address with diacritics and `/` | Fail – [BUG-07](bugs/BUG_REPORT.md#bug-07) (cart not emptied; the address is stored unchanged) |
| B-043 | Spaces around `shipping_address` (copy and paste) | Fail – [BUG-07](bugs/BUG_REPORT.md#bug-07) |
| B-044 | `total_amount` as a JSON boolean (`true`) | Fail – [BUG-08](bugs/BUG_REPORT.md#bug-08) (stored as `1`), [BUG-07](bugs/BUG_REPORT.md#bug-07) |
| B-045 | `total_amount` beyond the safe integer range (`1e20`) | Fail – [BUG-08](bugs/BUG_REPORT.md#bug-08) (`1e20` stored), [BUG-07](bugs/BUG_REPORT.md#bug-07) |
| B-046 | An order, a new cart, then a checkout without `shipping_address` | Fail – precondition not met ([BUG-07](bugs/BUG_REPORT.md#bug-07)); its refusal part shows [BUG-09](bugs/BUG_REPORT.md#bug-09) |
| B-047 | The buyer reads their own order by id | Pass |
| B-048 | A line break inside `shipping_address` | Fail – [BUG-07](bugs/BUG_REPORT.md#bug-07) |
| B-049 | Empty-cart refusal, then items added, then a valid checkout | Fail – precondition not met ([BUG-10](bugs/BUG_REPORT.md#bug-10)) |
| B-050 | The new order is not in another user's order list | Fail – [BUG-07](bugs/BUG_REPORT.md#bug-07) (the FR-11 check itself passed) |

### 5.4 Execution and bugs

- **Automation:** [04_execution.md](apis/pool-b/04_execution.md). 29 cases have their own requests and 21 run as data rows (12 accepted bodies in [postman/data/fr08_accepted_bodies.json](postman/data/fr08_accepted_bodies.json), 9 rejected bodies in [postman/data/fr08_rejected_bodies.json](postman/data/fr08_rejected_bodies.json)), in the folder `Pool B – FR-08 Checkout` of [postman/HW06_EShop_API.postman_collection.json](postman/HW06_EShop_API.postman_collection.json): `FR-08 Setup` (reads P1, P2 once per run) and seven case folders. Every case registers its own buyer (and other user); only B-031 uses the seed admin. Every request carries `X-Student-Id: 23120046`. No case is left out. Before the requests were written, the orchestrator and its sub-agents pre-ran the risky mechanisms against a local listener, not the system (expired and forged tokens, `Bearer` with an empty token, no `Bearer` scheme, `Content-Type: text/plain`, the literal `1e20`, the `\n` escape, UTF-8): 11 points, all as planned ([postman/COLLECTION_DESIGN.md](postman/COLLECTION_DESIGN.md) §9.10).
- **Official run:** by me on 09/12/2026 at 03:31, against `localhost:3000`, system commit `85af3ba`, each call on a fresh backend. Three Newman calls, with evidence folders [main](evidence/runs/20261209-0331_official-pool-b-main/README.md), [accepted](evidence/runs/20261209-0331_official-pool-b-accepted/README.md) and [rejected](evidence/runs/20261209-0331_official-pool-b-rejected/README.md). Each folder holds the HTML report, `report.json`, the console and `results.md`. The results are the same as the agent's full dev runs of 03:26–03:27 (a `diff` of the `results.md` files finds no difference).
- **Results: 50 executed, 4 passed, 46 failed** (main 29 / 4 / 25, accepted 12 / 0 / 12, rejected 9 / 0 / 9; `results.md` of the three runs). The passes: B-025, B-029, B-030, B-047.
- **Triage, with verdicts confirmed by me** (§3 of the execution file):
  - **38 failed cases are product defects:** five new bugs (BUG-07..BUG-11), and B-008, B-039, B-041 on BUG-04 (the same missing error handler as pool A), added as a comment on that issue. BUG-09 and BUG-10 rest on my decisions (required address, empty cart refused), not on a sentence of [API] / [SRS]. I kept them as product defects, because the request is not refused at all and an order is created, so they fail whatever refusal code is chosen. B-041's `500` is part of BUG-04; its expected `400` is a specification gap.
  - **5 failed cases did not reach their class** (precondition not met): B-021, B-023, B-046 (the first checkout left the cart, BUG-07), B-022 (BUG-09), B-049 (BUG-10).
  - **3 failed cases are specification-gap findings:** B-026..B-028 answer `403` where the assumed code is `401`. Their expected results stay as written, because observed behaviour is not a source of truth.
  - Outside the cases: the password in clear text in every setup login → a comment on BUG-06; two cart rows for the same product (FR-07) → kept as an out-of-scope observation, not reported.
- **Classes not reached:** besides the five cases above, the total line of B-016..B-018 passes only because the client's total is stored (BUG-08), so a total recomputed over two rows or with the catalogue price is not shown; B-047's pass does not show an owner check (BUG-11); B-031's loop branch did not run (§4 of the execution file). These cases are rerun once BUG-07, BUG-09 and BUG-10 are fixed.

| Bug | Title | Found by | Severity |
| --- | --- | --- | --- |
| [BUG-07](bugs/BUG_REPORT.md#bug-07) ([#7](https://github.com/thhuon/hcmus-software-testing-hw06/issues/7)) | Checkout does not empty the cart after a successful order | AI cases B-001, B-014, B-016..B-019, B-024, B-031, B-033..B-037; my cases B-042, B-043, B-048, B-050 (precondition not met: B-021, B-023, B-046) | Medium |
| [BUG-08](bugs/BUG_REPORT.md#bug-08) ([#8](https://github.com/thhuon/hcmus-software-testing-hw06/issues/8)) | Checkout stores the client's `total_amount` instead of the cart total (`1`, `null`, `"abc"`, `0`, `-200000`) | AI cases B-002..B-007; my cases B-044, B-045 | High |
| [BUG-09](bugs/BUG_REPORT.md#bug-09) ([#9](https://github.com/thhuon/hcmus-software-testing-hw06/issues/9)) | Checkout accepts a missing, `null`, numeric, empty or blank `shipping_address` (also an array body and no body) and creates the order | AI cases B-009..B-013, B-020, B-038, B-040 (precondition not met: B-022); my case B-046 (refusal part) | Medium |
| [BUG-10](bugs/BUG_REPORT.md#bug-10) ([#10](https://github.com/thhuon/hcmus-software-testing-hw06/issues/10)) | Checkout with an empty cart is accepted and creates an order of total 0 | AI case B-015 (precondition not met: my case B-049) | Medium |
| [BUG-11](bugs/BUG_REPORT.md#bug-11) ([#11](https://github.com/thhuon/hcmus-software-testing-hw06/issues/11)) | `GET /api/orders/:id` returns another user's order | AI case B-032 | Critical |
| [BUG-04](bugs/BUG_REPORT.md#bug-04) (pool A, [comment](https://github.com/thhuon/hcmus-software-testing-hw06/issues/4#issuecomment-7531660712)) | Malformed JSON or `Content-Type: text/plain` on checkout returns an HTML page with a stack trace and server paths (`500` for `text/plain`) | AI cases B-008, B-039, B-041 | Medium |
| [BUG-06](bugs/BUG_REPORT.md#bug-06) (pool A, [comment](https://github.com/thhuon/hcmus-software-testing-hw06/issues/6#issuecomment-7531662161)) | Login returns the password in clear text | Observed in every setup login (e.g. `B-015 setup login buyer`); no case | Critical |

Severities as confirmed by me (BUG-07..BUG-11 on 09/12/2026, BUG-04 and BUG-06 on 08/12/2026; [bugs/BUG_REPORT.md](bugs/BUG_REPORT.md) §2).

---

## 6. API C

**Pool C – FR-15 Product management (CRUD):** `POST /api/products` (add), `PUT /api/products/:id` (edit) and `DELETE /api/products/:id` (delete) ([API] §3.3), with `GET /api/products/:id` and `GET /api/products?search=` as read-back ([API] §3.1–3.2). Working files: [apis/pool-c/](apis/pool-c/). Test cases with labels and results: sheet "Pool C FR-15" of [test-cases/HW06_Test_Cases.xlsx](test-cases/HW06_Test_Cases.xlsx).

### 6.1 Generation

- **Test basis given to the AI:** [API] §1.2, §3.1–3.4; [SRS] §1 (seed accounts), FR-05, FR-06 (read-back), FR-12 (admin access), FR-14 (categories), FR-15, SEC-01–SEC-07; my decisions on the open questions. Not given: the backend code, `code-facts.md`, earlier bug reports, the OpenAPI file and its audit ([01_generation.md](apis/pool-c/01_generation.md) header).
- **Guided in six sub-steps, one prompt each,** by an orchestrator with one sub-agent per sub-step or batch (briefs and run records in [agent-runs/](apis/pool-c/agent-runs/)): input and output model → 55 equivalence classes and boundaries (6 credential classes, 40 classes of the POST body fields, 2 PUT body rows that reuse them, 7 for the path id and the product state) → domain cases in seven batches → state transitions → security in two batches (auth matrix, other kinds) → schema and error responses with a coverage table. I reviewed the model and the class table before any case was written.
- **124 cases generated** (target ≥ 35, brief §6.1): domain C-001..C-081, state transitions C-082..C-087, security C-088..C-114 (auth matrix C-088..C-102, injection, HTML and data exposure C-103..C-114), schema and errors C-115..C-124. By category: 47 happy path, 56 validation and bad input, 15 AuthN / AuthZ, 6 state and data errors. No schema case: [API] documents no response body for the three endpoints, so success is asserted as the class `2xx` and the read-back checks the request's field names.
- **Error codes:** neither [API] nor [SRS] states any 4xx or 5xx code, so every rejection code comes from the lecture's table ([SLIDE] p. 24) and is marked `[ASSUMPTION]` (123 of the 124 cases carry an `[ASSUMPTION]`, for the status code or the read-back field names).

### 6.2 Audit

[02_audit.md](apis/pool-c/02_audit.md): every AI case labelled with its reason and the source it rests on. I confirmed the labels on 09/12/2026.

| Label | Count | Cases |
| --- | ---: | --- |
| VALID | 103 | |
| INVALID | 0 | |
| INCOMPLETE | 21 | C-001 (`description` and `imageUrl` sent but never read back), C-035, C-065 (open flag on the `id` read-back, closed by my decision), C-066 (values sent equal the setup values, so the read-back cannot show the PUT), C-071..C-074 (no full-list check that the values sent were stored nowhere), C-084 (read back by the updated name only), C-086, C-087 (deleted id reused, closed by my decision), C-091, C-096, C-101 (how to get an expired token), C-107, C-108 (HTML in a name or description), C-119, C-121..C-124 (a body that is not a JSON object or not declared as JSON) – each with its corrected version |

The audit also holds my decisions on the gaps of the specification (§2): the `[SLIDE]` status mapping (a case that fails only on an assumed code is a specification-gap finding), success as `2xx` with a read-back of the request fields, the product id found by a search on a unique name, a deleted id never reused, HTML stored as sent, a body that is not one JSON object refused. Full or partial `PUT` stays open, so C-066..C-070 (one field left out) keep their `[NEEDS_CONFIRMATION]`.

### 6.3 Cases the AI missed

[03_extension.md](apis/pool-c/03_extension.md): nine cases I added, C-125..C-133, each with "why the AI missed it" (seven model limitation, two prompt quality). My case 7, a POST → PUT → PUT → DELETE chain, was dropped before formatting because C-082 and C-084 already cover every transition in it.

| ID | What it tests | Result |
| --- | --- | --- |
| C-125 | A natural Vietnamese product name with diacritics, brackets and a unit | Pass |
| C-126 | A valid name with spaces at both ends | Pass |
| C-127 | `price` sent as the boolean `true` | Fail – [BUG-13](bugs/BUG_REPORT.md#bug-13) (stored with `price` `1`) |
| C-128 | `category_id` sent as the boolean `true` on PUT | Fail – [BUG-14](bugs/BUG_REPORT.md#bug-14) (product changed, `category_id` `1`) |
| C-129 | `description` sent as the boolean `true` | Fail – [BUG-14](bugs/BUG_REPORT.md#bug-14) (stored as `"1"`) |
| C-130 | `imageUrl` sent as the boolean `true` | Fail – [BUG-14](bugs/BUG_REPORT.md#bug-14) (stored as `"1"`) |
| C-131 | A line feed inside `name` | Pass |
| C-132 | A carriage return and line feed inside `description` | Pass |
| C-133 | `GET /api/products/:id` on the id just deleted | Fail – specification gap (`200` with `{}`, the assumed code is `404`) |

### 6.4 Execution and bugs

- **Automation:** [04_execution.md](apis/pool-c/04_execution.md). 63 cases have their own requests in the folder `FR-15 Main` (eight sub-folders), and 65 run as data rows: 29 POST, 27 PUT and 9 DELETE rejections, from [postman/data/fr15_post_rejections.json](postman/data/fr15_post_rejections.json), [fr15_put_rejections.json](postman/data/fr15_put_rejections.json) and [fr15_delete_rejections.json](postman/data/fr15_delete_rejections.json), in [postman/HW06_EShop_API.postman_collection.json](postman/HW06_EShop_API.postman_collection.json) ([postman/COLLECTION_DESIGN.md](postman/COLLECTION_DESIGN.md) §10).
  - Every case creates its own products with a run id in the name, and every request carries `X-Student-Id: 23120046`.
  - Before the requests were written, a pre-run against a local echo listener (not the system) checked 11 request mechanics: a `text/plain` body, broken JSON, an empty body, the expired and forged tokens and the folder order, among others. All of them worked (§10.10).
  - C-066..C-070 are not automated (`[NEEDS_CONFIRMATION]`: full or partial `PUT`).
- **Official run:** by me on 09/12/2026 at 03:37, against `localhost:3000`, system commit `85af3ba`, each call on a fresh backend. Four Newman calls, with evidence folders [main](evidence/runs/20261209-0337_official-pool-c-main/README.md), [post](evidence/runs/20261209-0337_official-pool-c-post/README.md), [put](evidence/runs/20261209-0337_official-pool-c-put/README.md) and [delete](evidence/runs/20261209-0337_official-pool-c-delete/README.md). Each folder holds the HTML report, `report.json`, the console and `results.md`. The results are the same as the agent's full dev run (`diff` of the `results.md` files).
- **Results: 128 executed, 39 passed, 89 failed** (`results.md` of the four runs: main 63 / 39 / 24, post 29 / 0 / 29, put 27 / 0 / 27, delete 9 / 0 / 9).
- **Triage, with verdicts confirmed by me** (§3 of the execution file):
  - **74 failed cases are product defects, reported as four new bugs (BUG-12..BUG-15)**, plus six cases that hit pool A's BUG-04. The missing values (BUG-13) and the wrong JSON types (BUG-14) share one root cause, but I chose two reports because BUG-14 rests on my own type decisions.
  - **15 failed cases are specification-gap findings:** C-071..C-075, C-077..C-081, C-086, C-087, C-113, C-114 and C-133 answer `200` where the assumed code is `400` or `404`, and their read-backs pass. Their expected results stay as written.
- **Classes not reached** (§4 of the execution file):
  - The read-back by id turns the price of an even id into a string. So the PUT cases that pass test "price stored as sent" for odd ids only, and a case can move between pass and fail when the ids change.
  - C-116 and C-118 fail on the status only; the null rows they stored are seen in `report.json`.
  - The DELETE cases C-077..C-079 cannot show whether another product was removed.
  - No product route checks a token, so the five credential classes reach the same code path. The forged and expired tokens were checked offline only.

| Bug | Title | Found by | Severity |
| --- | --- | --- | --- |
| [BUG-12](bugs/BUG_REPORT.md#bug-12) ([#12](https://github.com/thhuon/hcmus-software-testing-hw06/issues/12)) | `POST`, `PUT` and `DELETE /api/products` work with no token, a malformed, forged or expired token, or a `user` token | AI cases C-088..C-102 | Critical |
| [BUG-13](bugs/BUG_REPORT.md#bug-13) ([#13](https://github.com/thhuon/hcmus-software-testing-hw06/issues/13)) | `POST` and `PUT /api/products` store a product that breaks the FR-15 rules (missing, `null`, empty, blank or 256-character `name`; missing, zero, negative or non-numeric `price`; missing or unlisted `category_id`; array or empty body) | AI cases C-002, C-003, C-005, C-006, C-009, C-013, C-014, C-016..C-019, C-021..C-024, C-116, C-118 (POST), C-037, C-039, C-040, C-043, C-047, C-048, C-050..C-052, C-054..C-056, C-083, C-121, C-123 (PUT); my case C-127 | High |
| [BUG-14](bugs/BUG_REPORT.md#bug-14) ([#14](https://github.com/thhuon/hcmus-software-testing-hw06/issues/14)) | `POST` and `PUT /api/products` accept a field of the wrong JSON type and store it converted | AI cases C-004, C-020, C-025, C-029, C-034, C-038, C-053, C-057, C-060, C-064; my cases C-128, C-129, C-130 | Medium |
| [BUG-15](bugs/BUG_REPORT.md#bug-15) ([#15](https://github.com/thhuon/hcmus-software-testing-hw06/issues/15)) | `GET /api/products/:id` returns `price` as a string for an even id | AI cases C-042, C-045, C-046, C-058, C-061, C-063, C-105 | Medium |
| [BUG-04](bugs/BUG_REPORT.md#bug-04) ([#4 comment](https://github.com/thhuon/hcmus-software-testing-hw06/issues/4#issuecomment-7531661520)) | Malformed JSON, or a JSON body sent as `text/plain`, returns a stack trace with server paths (pool A's bug, also on `/api/products`) | AI cases C-115, C-117, C-119, C-120, C-122, C-124 | Medium |
| [BUG-06](bugs/BUG_REPORT.md#bug-06) ([#6 comment](https://github.com/thhuon/hcmus-software-testing-hw06/issues/6#issuecomment-7531662746)) | Login returns the password in clear text (pool A's bug, seen again in the seed admin's login) | Observed in the setup login `Pool C setup login admin`; no case | Critical |

## 7. Execution: Postman and Newman

### 7.1 `X-Student-Id` pre-request script

The collection-level pre-request script sets the header on every request and logs it with the resolved URL ([postman/COLLECTION_DESIGN.md](postman/COLLECTION_DESIGN.md) §3):

```js
pm.request.headers.upsert({ key: 'X-Student-Id', value: pm.variables.get('studentId') });
console.log('X-Student-Id:', pm.request.headers.get('X-Student-Id'),
            '->', pm.request.method, pm.variables.replaceIn(pm.request.url.toString()));
```

Evidence (my own runs on host `hg`, `localhost:3000`): the terminal of each official Newman run ([pool A](evidence/x-student-id/newman-console-x-student-id.png), [pool B](evidence/x-student-id/pool-b-newman-console-x-student-id.png), [pool C](evidence/x-student-id/pool-c-newman-console-x-student-id.png)) and the Postman Console in the Postman app ([postman-07-console-x-student-id.png](evidence/postman/postman-07-console-x-student-id.png)). Every `console.log` of the official runs has one `X-Student-Id: 23120046` line per request (README of each evidence folder).

### 7.2 Postman features used

Full list with evidence: [postman/POSTMAN_FEATURES.md](postman/POSTMAN_FEATURES.md). In short: a workspace, one collection with a folder per API and sub-folders per technique, collection, environment and local variables, collection- and request-level pre-request scripts, test scripts with read-backs, the Postman Console, the Collection Runner with a JSON data file (screenshots in [evidence/postman/](evidence/postman/)), seven data files, request settings for header control, Newman with the htmlextra reporter, and Newman in GitHub Actions. Monitor and mock server are not used: a monitor runs on the Postman cloud, which cannot reach `localhost`.

### 7.3 Newman report

Every official run has its own evidence folder with `report.html` (htmlextra), `report.json`, `console.log`, `command.txt`, `environment.txt` (run by, hostname, system commit) and `results.md` (one row per case, built from `report.json` by `newman_results.py`):

| API | Official run (by me) | HTML reports |
| --- | --- | --- |
| A – FR-03 | 08/12/2026 13:57 | [main](evidence/runs/20261208-1357_official-pool-a-main/report.html), [forgot-data](evidence/runs/20261208-1357_official-pool-a-forgot-data/report.html), [reset-data](evidence/runs/20261208-1357_official-pool-a-reset-data/report.html) |
| B – FR-08 | 09/12/2026 03:31 | [main](evidence/runs/20261209-0331_official-pool-b-main/report.html), [accepted](evidence/runs/20261209-0331_official-pool-b-accepted/report.html), [rejected](evidence/runs/20261209-0331_official-pool-b-rejected/report.html) |
| C – FR-15 | 09/12/2026 03:37 | [main](evidence/runs/20261209-0337_official-pool-c-main/report.html), [post](evidence/runs/20261209-0337_official-pool-c-post/report.html), [put](evidence/runs/20261209-0337_official-pool-c-put/report.html), [delete](evidence/runs/20261209-0337_official-pool-c-delete/report.html) |

## 8. CI/CD

Full report: [ci/CI_REPORT.md](ci/CI_REPORT.md). Pipeline: GitHub Actions, [.github/workflows/api-tests.yml](.github/workflows/api-tests.yml). The job checks out the system under test (`ttbhanh/eshop-sut` @ `85af3ba`), starts the backend on `localhost:3000`, runs the collection with Newman in ten calls per group (pool A 3, pool B 3, pool C 4, the same folders and data files as the official runs) and uploads the HTML and JSON reports as the artifact `api-test-reports`.

- **Two groups of cases:** the **gate** (74 cases: A 39, B 4, C 31) decides the job result; the **known defects** (178 cases: A 35, B 46, C 97) run with `continue-on-error`, so the reports still show their failed assertions. The list is `knownDefectCases` in [postman/environments/ci.postman_environment.json](postman/environments/ci.postman_environment.json); the collection-level script skips the other group's requests. No assertion is weakened.
- **Difference from the triage tables:** eight pool C cases that passed in the official run are listed as known defects, because their read-back by id passes only on an odd product id (BUG-15) and the ids shift when the known-defect cases are skipped (my decision of 09/12/2026, CI report §1).
- **Sample run with all cases passing:** commit `546507b`, run [48174194085](https://github.com/thhuon/hcmus-software-testing-hw06/actions/runs/48174194085), green, gate 74 / 74 passed ([screenshot](ci/screenshots/run-all-passing.png)).
- **Sample run with one failing case:** commit `7e9d14a` moves B-032 (BUG-11, reading another user's order) into the gate; run [48174786774](https://github.com/thhuon/hcmus-software-testing-hw06/actions/runs/48174786774) is red at the step "Gate – pool B main folders" with exactly one failed case, B-032 ([screenshot](ci/screenshots/run-one-failing.png)). Commit `12f1feb` puts B-032 back; its run [48175369218](https://github.com/thhuon/hcmus-software-testing-hw06/actions/runs/48175369218) is green.

## 9. Bugs

All bugs: [bugs/BUG_REPORT.md](bugs/BUG_REPORT.md), filed on the Issues page of this repository: <https://github.com/thhuon/hcmus-software-testing-hw06/issues> (#1–#6 for pool A, #7–#11 for pool B, #12–#15 for pool C). Each bug quotes the requirement it breaks and the evidence of the official run.

| API | Bugs | Of which the AI's cases found | Found only by my cases | Outside the cases |
| --- | ---: | ---: | ---: | ---: |
| A – FR-03 | 6 (BUG-01..BUG-06) | 4 (BUG-01..BUG-04) | 1 (BUG-05) | 1 (BUG-06) |
| B – FR-08 | 5 (BUG-07..BUG-11) | 5 (BUG-07..BUG-11) | 0 | 0 |
| C – FR-15 | 4 (BUG-12..BUG-15) | 4 (BUG-12..BUG-15) | 0 | 0 |
| **Total** | **15** | **13** | **1** | **1** |

Four of the six were already reported in the HW02 group tracker (BUG-01: #3, BUG-02: #2 and #8, BUG-05: #91, BUG-06: #121). The automated run confirms them on the API (Outcome column of the bug report).

For pool B I added the checkout evidence as comments on #4 (B-008, B-039, B-041) and #6 (the password in the setup login answer) instead of opening new issues. Four of the five new bugs were already reported in the HW02 group tracker (BUG-07: #14, BUG-08: #12 and #13, BUG-10: #116, BUG-11: #130); BUG-09 is new (Outcome column of the bug report).

Pool C also confirmed two of pool A's bugs, which I added as comments rather than new issues: BUG-04 on `/api/products` (AI cases C-115, C-117, C-119, C-120, C-122, C-124; [#4 comment](https://github.com/thhuon/hcmus-software-testing-hw06/issues/4#issuecomment-7531661520)) and BUG-06 in the seed admin's login ([#6 comment](https://github.com/thhuon/hcmus-software-testing-hw06/issues/6#issuecomment-7531662746)). Two of the four new bugs were already reported in the HW02 group tracker (BUG-12: #18, #19, #20; BUG-13: #21–#29, #32, #38, #39); BUG-14 and BUG-15 have no group issue (Outcome column of the bug report).

## 10. AI test generator and Agent Skills

- **Design:** [generator/DESIGN.md](generator/DESIGN.md) (input, output, design decisions, components and data flow, limitations) and [generator/pseudocode.md](generator/pseudocode.md). The generator is the process used for the three APIs: the Agent Skill `api-test-design` and its six Generate sub-steps (input and output model → equivalence classes and boundaries → domain cases in batches → state transitions → security → schema and coverage), run by an orchestrator with one sub-agent per sub-step or batch, a script self-check (`check_cases.py`) after every batch, and my review at fixed pause points.
- **Diagram:** [generator/diagram.png](generator/diagram.png), drawn by me (brief §11).
- **Agent Skills** ([skills/](skills/)): `api-test-design` (generate, audit, extend, workbook), `api-test-automation` (collection, requests, runs and triage, CI), `automation-bug-reporting`, `git-commit-conventions`, `ai-session-logging`. Every sub-agent run is recorded: the brief in `apis/pool-<x>/agent-runs/<NN>_<step>_brief.md`, the run record in `<NN>_<step>_output.md`.

## 11. Test summary

Numbers from [test-cases/HW06_Test_Cases.xlsx](test-cases/HW06_Test_Cases.xlsx) (Summary sheet, built by script) and the Newman runs.

| API | Generated by AI | VALID / INVALID / INCOMPLETE | Added by me | Final cases | Executed | Passed | Failed | Bugs |
| --- | ---: | --- | ---: | ---: | ---: | ---: | ---: | ---: |
| A – FR-03 | 69 | 63 / 0 / 6 | 6 | 75 | 74 | 39 | 35 | 6 |
| B – FR-08 | 41 | 29 / 0 / 12 | 9 | 50 | 50 | 4 | 46 | 5 |
| C – FR-15 | 124 | 103 / 0 / 21 | 9 | 133 | 128 | 39 | 89 | 4 |
| **Total** | **234** | **195 / 0 / 39** | **24** | **258** | **252** | **82** | **170** | **15** |

## 12. AI Critique

Also in [AI_Critique.md](AI_Critique.md), with the evidence of each claim.

The AI's cases were weakest where the test basis was silent. Neither the API specification nor the SRS states an error code, so every rejection code came from the lecture's table as an assumption, and 28 failures rested only on that guess: ten pool A cases got 404 instead of 400 (Artifact #18), B-026..B-028 got 403 instead of 401 and fifteen pool C cases got 200 (HW06_Report §5.4, §6.4). Several read-backs could not show their class: B-031's admin check passed even if no order was created, and C-071..C-073 read back a product the request never named (02_audit.md of pools B and C). The AI also kept to plain sample values: wrong types only as strings or numbers, addresses only in ASCII, so I added a Vietnamese address, a boolean, 1e20 and a line break as B-042, B-044, B-045, B-048 and C-127..C-131 (03_extension.md). Only my case A-073 found BUG-05; the AI could not, because my own decision Q8 told it not to model the lockout. The review had the same blind spot. The audit sub-agents labelled 0 of 234 cases INVALID, and the read-back line they added to C-071..C-073, like the one in C-074, checked a description that the setup product also carries, so it always failed; the orchestrator missed it too, and a request sub-agent caught it at run time (Artifact #46). The reviewer was another AI reading the same black-box text, and neither knew the running system: checkout never empties the cart (BUG-07), so B-021, B-023 and B-046 never reached their class. My principle: an AI output is a draft whose every value needs a named source, and a second AI review is not an independent check; a run against the real system and my own cases are.

## 13. Appendix – AI Audit Report

The full AI Audit Report (form AI-02, one row per AI artifact with the review and my corrections): [AI-02_AI_Audit_Report.md](AI-02_AI_Audit_Report.md) (PDF in [pdf/](pdf/)). The AI disclosure form and the privacy checklist: [AI-03_AI_Disclosure_Form.md](AI-03_AI_Disclosure_Form.md), [AI-05_AI_Privacy_Checklist.md](AI-05_AI_Privacy_Checklist.md). Every prompt of the work: [prompt_log.md](prompt_log.md); every sub-agent brief and run record: `apis/pool-<x>/agent-runs/`, `generator/agent-runs/`.
