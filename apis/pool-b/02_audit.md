# Pool B – FR-08 Checkout: audit of the AI-generated cases

<!-- Audit step of api-test-design. One row per AI case of the generation file, which stays unchanged.
     Labels and gap decisions stay "(proposed)" until the human confirms them.
     Correction: "Field: new value" pairs separated by <br>; field = a column of the fixed case format (Endpoint … Flag); changed words in **bold**.
     A case that cannot be made valid: "Dropped: <reason>". -->

| Label | Count |
| --- | ---: |
| VALID | 0 |
| INVALID | 0 |
| INCOMPLETE | 0 |

## 1. Cases

| ID | Label | Reason | Correction |
| --- | --- | --- | --- |
| B-001 | VALID (proposed) | Every input in its valid class ([API] §4.3 l. 133–136; §2 (§1.1 Q7)); `2xx` class per §2 (§1.1 Q8); the read-backs check the recomputed total, the initial state `pending` and the emptied cart ([SRS] FR-08 l. 107–108; FR-10 l. 143–156; §2 (§1.1 Q9, Q10, Q13, Q14)); setup and changed data named. |  |
| B-002 | VALID (proposed) | A client `total_amount` of `1` is accepted and ignored; the read-back of `total_amount` shows the recomputed total ([SRS] FR-08 l. 107; §2 (§1.1 Q1)); `2xx` class per §2 (§1.1 Q8). |  |
| B-003 | VALID (proposed) | `total_amount` is not required; a missing value is ignored and the stored total is the recomputed one (§2 (§1.1 Q2); [SRS] FR-08 l. 107). Its own class of §1.2, so not a duplicate of B-002; `2xx` class per §2 (§1.1 Q8). |  |
| B-004 | VALID (proposed) | A `null` `total_amount` is ignored and the stored total is the recomputed one (§2 (§1.1 Q2); [SRS] FR-08 l. 107); own class of §1.2; `2xx` class per §2 (§1.1 Q8). |  |
| B-005 | VALID (proposed) | A non-numeric `total_amount` (`"abc"`) is ignored and the stored total is the recomputed one (§2 (§1.1 Q2); [SRS] FR-08 l. 107); own class of §1.2; `2xx` class per §2 (§1.1 Q8). |  |
| B-006 | VALID (proposed) | A zero `total_amount` is ignored and the stored total is the recomputed one (§2 (§1.1 Q2); [SRS] FR-08 l. 107); own class of §1.2; `2xx` class per §2 (§1.1 Q8). |  |
| B-007 | VALID (proposed) | A negative `total_amount` (`-200000`) is ignored and the stored total is the recomputed one (§2 (§1.1 Q2); [SRS] FR-08 l. 107); own class of §1.2; `2xx` class per §2 (§1.1 Q8). |  |
| B-008 | VALID (proposed) | [API] §4.3 l. 131 requires a JSON body; only the closing brace is missing, both fields are valid (one fault); no order and the cart kept per §2 (§1.1 Q16). Status per `## 0` [ASSUMPTION], to be confirmed with the mapping; `no internal detail` per `## 0` ([OWASP-API] API8). |  |
| B-009 | VALID (proposed) | `shipping_address` is required with no fallback (§2 (§1.1 Q7); [API] §4.3 l. 135); the profile address is not set, so one fault; no order and the cart kept per §2 (§1.1 Q16). Status per `## 0` [ASSUMPTION], to be confirmed with the mapping; `no internal detail` per `## 0` ([OWASP-API] API8). |  |
| B-010 | VALID (proposed) | `null` is not the required non-empty string (§2 (§1.1 Q7); [API] §4.3 l. 135); no order and the cart kept per §2 (§1.1 Q16). Status per `## 0` [ASSUMPTION], to be confirmed with the mapping; `no internal detail` per `## 0` ([OWASP-API] API8). |  |
| B-011 | VALID (proposed) | The number `123` is not the required string (§2 (§1.1 Q7); [API] §4.3 l. 135 gives a string); no order and the cart kept per §2 (§1.1 Q16). Status per `## 0` [ASSUMPTION], to be confirmed with the mapping; `no internal detail` per `## 0` ([OWASP-API] API8). |  |
| B-012 | VALID (proposed) | An empty `shipping_address` is refused (§2 (§1.1 Q7)); no order and the cart kept per §2 (§1.1 Q16). Status per `## 0` [ASSUMPTION], to be confirmed with the mapping; `no internal detail` per `## 0` ([OWASP-API] API8). |  |
| B-013 | VALID (proposed) | A whitespace-only `shipping_address` is treated as empty and refused (§2 (§1.2 Q3); §1.1 Q7); no order and the cart kept per §2 (§1.1 Q16). Status per `## 0` [ASSUMPTION], to be confirmed with the mapping; `no internal detail` per `## 0` ([OWASP-API] API8). |  |
| B-014 | VALID (proposed) | The extra field `status` (not in [API] §4.3 l. 133–136) is ignored (§2 (§1.2 Q2)); the read-back `status == "pending"` fails if the client value is stored ([SRS] FR-10 l. 143–156; §2 (§1.1 Q13)); `2xx` class per §2 (§1.1 Q8); category Happy path because the request is accepted (`## 0`). |  |
| B-015 | VALID (proposed) | An empty cart is refused and no order is created (§2 (§1.1 Q3, Q16); [SRS] FR-08 l. 105–106); `total_amount` 0 is ignored (§2 (§1.1 Q2)), so one fault; the cart read-back expects the 0 rows of the setup. Status per `## 0` [ASSUMPTION], to be confirmed with the mapping; `no internal detail` per `## 0` ([OWASP-API] API8). |  |
| B-016 | VALID (proposed) | Two rows, each sent with its catalogue price; the stored total is Σ catalogue price × quantity ([SRS] FR-07 l. 95, l. 99; FR-08 l. 107; §2 (§1.1 Q4, Q14)); P2 taken in setup per §2 (§1.2 Q4); `2xx` class per §2 (§1.1 Q8). |  |
| B-017 | VALID (proposed) | The same product added twice gives one row of quantity 2 ([SRS] FR-07 l. 96); the stored total 2 × the catalogue price follows §2 (§1.1 Q4, Q14); `2xx` class per §2 (§1.1 Q8). |  |
| B-018 | VALID (proposed) | The cart `price` `1` differs from the catalogue price, and the stored total must use the catalogue price (§2 (§1.1 Q4); [SRS] FR-08 l. 107); the precondition excludes a catalogue price of 1, so the check can fail; `2xx` class per §2 (§1.1 Q8). |  |
| B-019 | INCOMPLETE (proposed) | Right check: checkout reads only the token user's cart ([SRS] FR-11 l. 166; §2 (§1.1 Q15, Q17)). But the last read-back is written in the buyer-token form, so as written it contradicts the line before it (`GET /api/cart` length 0 and 1); it needs the other user's token in the form `read-back (<who> token): …` (skill "Case format"; §2 row "§1.3–§3 B-019, B-033"). | Expected assertions: read-back: GET /api/orders/my-orders → body length == 1<br>read-back: GET /api/orders/my-orders → every body[*].total_amount == <cart total><br>read-back: GET /api/orders/my-orders → every body[*].status == "pending"<br>read-back: GET /api/cart → body length == 0<br>read-back **(other user's token)**: GET /api/cart → body length == 1 |
| B-020 | VALID (proposed) | Profile address set and body without `shipping_address`, combined on purpose (§2 row "§1.2 row Default shipping address (profile) › Set"); no fallback, so the request is refused (§2 (§1.1 Q7)); the profile body follows [API] §2.2 l. 67–73 with a valid phone ([SRS] FR-04 l. 65); no order and the cart kept per §2 (§1.1 Q16). Status per `## 0` [ASSUMPTION], to be confirmed with the mapping; `no internal detail` per `## 0` ([OWASP-API] API8). |  |

## 2. Spec gaps

| Gap | Cases | Decision (expected result used) | Decided by | Reason |
| --- | --- | --- | --- | --- |
| §1.1 Q1 – client `total_amount` different from the cart total ([API] §4.3 l. 134; [SRS] FR-08 l. 107) | total_amount cases | Request accepted; the client value is ignored and the order stores the recomputed total, checked by the read-back of `total_amount` (option a) | Student, 08/12/2026 | FR-08 l. 107: "Backend phải tự tính lại tổng tiền" |
| §1.1 Q2 – `total_amount` missing, non-numeric, zero or negative | total_amount cases | Not required; every value is ignored as in Q1 (option a) | Student, 08/12/2026 | Same rule as Q1 |
| §1.1 Q3 – checkout with an empty cart ([SRS] FR-08 l. 102–108 silent) | empty-cart case | `4xx`, no order created; exact code per the project rule (`[ASSUMPTION]`, [SLIDE] p. 24) (option a) | Student, 08/12/2026 | Agent judgement accepted: an empty cart has no "sản phẩm đặt mua" (FR-08 l. 106) |
| §1.1 Q4 – unit price used to recompute the total ([API] §4.2 l. 124 client `price`; §3.2–3.3 catalogue price) | total and cart-price tampering cases | The catalogue price of the product `id` (option a) | Student, 08/12/2026 | Otherwise the client sets the total through the cart and FR-08 l. 107 has no effect |
| §1.1 Q5 – validation of cart items through `POST /api/cart` | – | Stays with FR-07; pool B builds valid carts only (option a) | Student, 08/12/2026 | FR-06 l. 86 is a UI rule; the cart endpoint is setup here |
| §1.1 Q6 – coupon at checkout ([SRS] FR-09 l. 112; no field in [API] §4.3 l. 133–136) | – | No coupon in the checkout cases; the stored total is the cart total (option a) | Student, 08/12/2026 | A coupon field would be invented |
| §1.1 Q7 – `shipping_address` required, length, fallback to the profile address ([SRS] FR-04 l. 64) | shipping_address cases | Required non-empty string; missing or empty → `4xx` (exact code per the project rule, `[ASSUMPTION]`); no fallback; no length boundary (option a) | Student, 08/12/2026 | Agent judgement accepted: [API] §4.3 lists the field and no source names a fallback |
| §1.1 Q8 – success status and body of checkout not specified ([API] §4.3 l. 129–137) | all successful checkout cases | Assert the `2xx` class only, plus the read-backs (option a) | Student, 08/12/2026 | [API] gives "200 OK" only for §1.1–1.3 |
| §1.1 Q9 – id of the new order; fields of the read-back | all read-back cases | A fresh user per case, so `GET /api/orders/my-orders` holds only the new order; only `total_amount` and `status` are asserted; the id field is named at the audit (option a) | Student, 08/12/2026 | Decision of 08/12/2026 on the read-back fields (`spec/openapi_audit.md` §4.4 decision 3) |
| §1.1 Q10 – how an emptied cart looks in `GET /api/cart` ([SRS] FR-08 l. 108) | cart-emptied case | Assert "no items"; the shape is named at the audit (option a) | Student, 08/12/2026 | [API] §4.1 gives no response |
| §1.1 Q11 – how to obtain an expired token | expired-token case | The case is written with Auth "expired token" and flagged; how to get the token is settled at the audit, when the code may be read (option a) | Student, 08/12/2026 | No token lifetime in [API] / [SRS] |
| §1.1 Q12 – may an admin token place an order ([SRS] FR-08 l. 104, FR-12 l. 176–179) | auth matrix | Any valid token may check out (option a) | Student, 08/12/2026 | Only the validity of the token is stated |
| §1.1 Q13 – `[ASSUMPTION]` a new order starts in `pending` | read-back of `status` | Accepted | Student, 08/12/2026 | [SRS] FR-10 l. 143–156: the only state with no incoming transition |
| §1.1 Q14 – `[ASSUMPTION]` cart total = Σ unit price × quantity | total cases | Accepted | Student, 08/12/2026 | [SRS] FR-07 l. 95, l. 99 |
| §1.1 Q15 – `[ASSUMPTION]` the cart and the new order belong to the token's user | all cases | Accepted | Student, 08/12/2026 | [API] §4.1, §4.3 take no user or cart id |
| §1.1 Q16 – `[ASSUMPTION]` a rejected checkout creates no order and leaves the cart as it was | negative cases | Accepted | Student, 08/12/2026 | Agent judgement |
| §1.1 Q17 – `[ASSUMPTION]` the second user is registered in setup with `POST /api/register` | object-level cases | Accepted | Student, 08/12/2026 | [SRS] §1 l. 21–24 has one user account |
| §1.1 Q18 – `[ASSUMPTION]` malformed token `Bearer not-a-jwt`; forged token = the real token with one signature character changed | auth matrix | Accepted | Student, 08/12/2026 | No sample in the sources |
| §1.2 Q1 – two more credential classes: `Authorization: Bearer ` with an empty token, and a valid token without the `Bearer` scheme | auth matrix | Both added to the security sub-step (option a) | Student, 09/12/2026 | [API] §4 l. 112; [SRS] FR-02 l. 43 |
| §1.2 Q2 – a body field not in [API] §4.3 (`"status": "delivered"`) | extra-field case | Ignored: the request succeeds and the new order still starts in `pending` (option a) | Student, 09/12/2026 | Same treatment as the client `total_amount` (Q1) |
| §1.2 Q3 – a whitespace-only `shipping_address` | whitespace case | Treated as empty: `4xx`, exact code per the project rule (option a) | Student, 09/12/2026 | Same answer as pool C Q7 |
| §1.2 Q4 – `[ASSUMPTION]` P1, P2 from `GET /api/products`, prices from `GET /api/products/:id`; the admin adds products if fewer than two exist | all cases with a cart | Accepted | Student, 09/12/2026 | [API] §3.1–3.3 |
| §1.2 Q5 – `[ASSUMPTION]` the SQL-metacharacter class of `shipping_address` is written in the security sub-step | security case | Accepted | Student, 09/12/2026 | [SRS] SEC-05 l. 282 |
| §1.2 row "Default shipping address (profile) › Set" – combined on purpose with a body without `shipping_address` | no-fallback case | Kept: one case, whose Target names the purpose (the no-fallback rule, Q7); the only planned exception to single fault | Student, 09/12/2026 | §1.1 Q7 |
| §1.3–§4 B-028 – how to obtain an expired token | B-028 | A token signed with the backend key and an `exp` in the past (`code-facts.md`, JWT row); Expected status unchanged (`401`, `## 0`); the `[NEEDS_CONFIRMATION]` is removed by the audit correction | Student, 09/12/2026 | No token lifetime in [API] / [SRS] (§1.1 Q11); the code is read for the precondition only |
| §3 B-037 – may the API refuse HTML / script in `shipping_address` | B-037 | Accepted and stored as sent: `2xx`; the escaping is a UI rule | Student, 09/12/2026 | [SRS] SEC-04 l. 281, FR-18 l. 222 |
| §4 B-041 – a JSON body sent with `Content-Type: text/plain` | B-041 | Refused: `400` per `## 0` (`[ASSUMPTION]`, [SLIDE] p. 24), no order, cart kept | Student, 09/12/2026 | [API] §4.3 l. 131 "Body (JSON)" |
| §1.3–§3 B-019, B-033 – a read-back that needs the other user's token | B-019, B-033 | Written with the form `read-back (<who> token): …` added to the skill on 09/12/2026, as an audit correction | Student, 09/12/2026 | Skill update approved by the student, 09/12/2026 |
| §1.1 Q9, Q10 – the list shape and the order id field, "named at the audit" | every read-back; B-032 | `GET /api/cart` and `GET /api/orders/my-orders` answer JSON arrays; the order id field is `id` (`code-facts.md`, read-back shapes of pool B). The forms `body length == n`, `every body[*].…` stand as written | Orchestrator, 09/12/2026, by the student's decisions Q9, Q10 | Read from the code for the read-back form only; the expected values still come from [SRS] FR-08, FR-10 |
