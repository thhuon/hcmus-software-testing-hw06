# Pool B – FR-08 Checkout: AI-generated test cases

<!-- Generate step of api-test-design. One sub-step per prompt, one commit per sub-step, saved as generated.
     The AI gets the test basis only. The audit never edits this file.
     Case tables use the fixed case format of the skill (SKILL.md › Case format). -->

| Item | Value |
| --- | --- |
| Endpoint(s) | `POST /api/checkout` ([API] §4.3). Support for setup and read-back: `POST /api/login` ([API] §1.2), `GET /api/cart`, `POST /api/cart` ([API] §4.1–4.2), `GET /api/orders/my-orders`, `GET /api/orders/:id` ([API] §4.4–4.5) |
| Test basis given to the AI | [API] `eshop-sut/api_specification.md` §1.2, §4 (header note), §4.1–4.5; [SRS] `eshop-sut/README.md` §1 (seed accounts), FR-07 (cart), FR-08, FR-09 (coupon at checkout), FR-10 (initial state `pending`), FR-11 (own orders), SEC-01–SEC-07; source-of-truth rules in `CLAUDE.md` › Source of truth; the student's decisions on the open questions |
| Not given to the AI | Backend code (`eshop-sut/backend/`), `code-facts.md`, earlier bug reports (HW02–HW05 issues), `spec/eshop-openapi.yaml` and its audit |
| AI tool | Claude Code (claude-opus-5-5): orchestrator + one sub-agent per sub-step or batch; briefs and outputs in `agent-runs/` |
| Cases generated | 0 (target: ≥ 35, brief §6.1) |
| Open markers | `[BLOCKED]` 0 · `[NEEDS_CONFIRMATION]` 0 open (12 raised in §1.1 and 3 in §1.2, all decided by the student on 08–09/12/2026: `02_audit.md` §2) · `[ASSUMPTION]` 0 open (6 raised in §1.1 and 2 in §1.2, all accepted: `02_audit.md` §2) |

## 0. Conventions shared by the case batches (orchestrator, 09/12/2026)

Kept by the orchestrator, like the header. Every case batch of sections 1.3–4 uses them, so that the batches agree. Every status code here is an `[ASSUMPTION]` for the student's audit (`CLAUDE.md` › Source of truth, decision 1). Decisions are cited as `02_audit.md` §2 (§1.1 Qn) or (§1.2 Qn), after the table they belong to.

**Test accounts** (§1.1 Q9, Q17; §1.2 Q4). Registered in setup with `POST /api/register` ([API] §1.1 l. 11–21, body `name`, `email`, `password`) and logged in with `POST /api/login` ([API] §1.2 l. 23–32). The passwords are test data chosen by the orchestrator; they meet [SRS] FR-01 l. 34. Every login uses the right password: no case may lock an account ([SRS] FR-02 l. 42).

| Account | `name` | `email` | Password | Used for |
| --- | --- | --- | --- | --- |
| buyer (a fresh one per case) | `FR08 Buyer <case ID>` | `fr08.buyer.<case ID>.<run id>@example.com` | `Buyer123!` | Every case: its `GET /api/orders/my-orders` then holds only the orders of that case (§1.1 Q9) |
| other user | `FR08 Other <case ID>` | `fr08.other.<case ID>.<run id>@example.com` | `Other123!` | Cart-owner and object-level cases (§1.1 Q15, Q17) |
| admin | – | `admin@eshop.com` | `Admin123!` ([SRS] §1 l. 23) | The admin-token class (§1.1 Q12); adding P1, P2 when fewer than two products exist (§1.2 Q4) |

**Products and cart** (§1.1 Q4, Q14; §1.2 Q4). P1, P2 = the first two products of `GET /api/products` ([API] §3.1 l. 81); their catalogue price is read with `GET /api/products/:id` ([API] §3.2 l. 85). A cart item is added with `POST /api/cart` and body `{"id": <P1 id>, "name": "<P1 name>", "price": <P1 price>, "quantity": 2}` ([API] §4.2 l. 117–127). The **default cart** of a case is 2 × P1 (one row) unless the case targets the cart. `<cart total>` = Σ catalogue price × quantity of the cart, computed in setup.

**Default valid body** of `POST /api/checkout`: `{"total_amount": <cart total>, "shipping_address": "123 Le Loi, TP.HCM"}` ([API] §4.3 l. 133–136). A case changes one part of it only.

**Status codes for rejections.** Only [SLIDE] gives codes. p. 24 reads, verbatim: "400 Bad Request – malformed / invalid input", "401 Unauthorized – missing / invalid auth", "403 Forbidden – authenticated, not allowed (RBAC/BOLA)", "404 Not Found – resource does not exist"; p. 17 (auth matrix): "BOLA: A requests B's account -> must 403". Mapping (orchestrator judgement):

| Rejection | Expected status | Flag of the case |
| --- | --- | --- |
| No `Authorization` header; malformed, forged or expired token; `Bearer` with an empty token; a token without the `Bearer` scheme (§1.2 Q1) | `401` | `[ASSUMPTION] 401 – based on [SLIDE] p. 24 "missing / invalid auth"` |
| Invalid input: body not valid JSON; `shipping_address` missing, `null`, wrong type, empty or whitespace only (§1.1 Q7; §1.2 Q3) | `400` | `[ASSUMPTION] 400 – based on [SLIDE] p. 24 "malformed / invalid input"` |
| Empty cart (§1.1 Q3) | `400` | `[ASSUMPTION] 400 – based on [SLIDE] p. 24 "invalid input"; the request itself is well-formed, so another 4xx is the alternative` |
| Another user's order read with `GET /api/orders/:id` (security sub-step only) | `403` | `[ASSUMPTION] 403 – based on [SLIDE] p. 17 "BOLA: A requests B's account -> must 403"; 404 is the alternative` |
| `total_amount` of any value or missing; an extra body field (§1.1 Q1, Q2; §1.2 Q2) | as without it: `2xx` | none |
| Success of `POST /api/checkout` (§1.1 Q8) | `2xx` | none (a class, not a code) |

**Category of a case** (coverage checklist of the skill):

- valid classes, also an ignored `total_amount` or extra field: `Happy path`;
- body format and `shipping_address` errors: `Validation & bad input`;
- credential classes, another user's cart or order: `AuthN / AuthZ`;
- empty cart, a second checkout, cart state after a rejection: `State & data errors`.

**Expected assertions** (forms of the skill). The response bodies of checkout, the cart and the orders are not specified; the read-backs below follow §1.1 Q9, Q10, Q13, Q16 (the list shape and the order id field are named at the audit), so they are cited by those questions and need no marker.

| Case | Assertions | Source |
| --- | --- | --- |
| Checkout success | `read-back: GET /api/orders/my-orders → body length == 1`<br>`read-back: GET /api/orders/my-orders → every body[*].total_amount == <cart total>`<br>`read-back: GET /api/orders/my-orders → every body[*].status == "pending"`<br>`read-back: GET /api/cart → body length == 0` | [SRS] FR-08 l. 107–108; FR-10 l. 143–156; `02_audit.md` §2 (§1.1 Q9, Q10, Q13) |
| Checkout rejection | `no internal detail`<br>`read-back: GET /api/orders/my-orders → body length == 0`<br>`read-back: GET /api/cart → body length == <rows of the cart in setup>` (1 for the default cart) | [OWASP-API] API8; `02_audit.md` §2 (§1.1 Q16) |

- `body length ==` takes a number: write the row count of the case's cart (1 for the default cart, 2 for P1 + P2, 1 for the same product added twice).
- **Source** always holds at least one code in brackets, for example `[SRS] FR-08 l. 107; 02_audit.md §2 (§1.1 Q1)`.
- **A decision of the student is cited by its question** (`02_audit.md` §2 (§1.1 Q7)), never with the words "assumption" or "spec gap": those words make `check_cases.py` ask for a marker, although the point is decided.
- **IDs:** `B-001`, `B-002` … in one sequence across all batches.

## 1. Model and domain partitions

### 1.1 Input and output model

<!-- Sub-step 1. No cases. Reviewed by the human before 1.2. -->

| Endpoint | Input | Where (path / query / header / body / state) | Type and rules | Source |
| --- | --- | --- | --- | --- |
| `POST /api/checkout` | Credential | header | `Authorization: Bearer <token>`, the JWT returned by login. Required: "Chỉ người dùng **đã đăng nhập** mới tiến hành thanh toán được"; "Các API có tính bảo mật phải yêu cầu JWT Token hợp lệ". Transport and sample values: Auth transport table | [API] §4 l. 112; [API] §1.2 l. 32; [SRS] FR-02 l. 43; FR-08 l. 104; SEC-02 l. 279 |
| `POST /api/checkout` | Body format | body | JSON object. The media-type header is not named in [API] (not added) | [API] §4.3 l. 131–137 |
| `POST /api/checkout` | `total_amount` | body | Number in the example (`200000`). Required or optional, type and range: not stated (Open question 2). Rule: "Backend phải tự tính lại tổng tiền; không chấp nhận giá trị `total_amount` do client gửi lên", so the stored total must not come from this field. Whether "không chấp nhận" means ignore or reject: Open question 1 | [API] §4.3 l. 134; [SRS] FR-08 l. 107 |
| `POST /api/checkout` | `shipping_address` | body | String in the example (`"123 Le Loi, TP.HCM"`). Required or optional, empty value, maximum length, fallback to the profile address: not stated (Open question 7). The value is stored with the order, so SEC-05 applies: "Truy vấn CSDL phải dùng Parameterized Query, không nối chuỗi trực tiếp" | [API] §4.3 l. 135; [SRS] SEC-05 l. 282 |
| `POST /api/checkout` | Other body fields | body | None documented: the body lists only `total_amount` and `shipping_address`. No coupon field (Open question 6), no item list (the items come from the cart) | [API] §4.3 l. 133–136 |
| `POST /api/checkout` | Cart empty or not | state | The total is "tính tự động từ giỏ hàng". What checkout does with an empty cart: not stated (Open question 3) | [SRS] FR-08 l. 105; [API] §4.1 l. 115 |
| `POST /api/checkout` | Cart items: product `id`, `name`, unit `price`, `quantity` | state (built with `POST /api/cart`) | Item body `{"id": 1, "name": "Sản phẩm A", "price": 100000, "quantity": 2}` (number / string / number / number in the example). Adding the same product again "sẽ tăng số lượng, không tạo dòng mới". The backend recomputes the total from the cart (FR-08 l. 105, l. 107); formula `[ASSUMPTION]` (Open question 14). Which unit price it uses (cart or catalogue) and the validity rules of an item through the API: not stated (Open questions 4, 5) | [API] §4.2 l. 117–127; [SRS] FR-07 l. 95–96, l. 99; FR-08 l. 105, l. 107 |
| `POST /api/checkout` | Cart owner | state | The cart that checkout reads is the token user's own: §4.1 and §4.3 take no user or cart id, only the token. `[ASSUMPTION]` (Open question 15) | [API] §4 l. 112, §4.1 l. 115, §4.3 l. 130–137 |
| `POST /api/checkout` | User's default shipping address | state (profile, set with `PUT /api/users/me`) | "Địa chỉ giao hàng mặc định" is a profile field (`shipping_address` in the profile body). Whether checkout uses it when the body has no address: not stated (Open question 7) | [SRS] FR-04 l. 64; [API] §2.2 l. 64–74 (field l. 71) |
| `POST /api/checkout` | Coupon code | none documented | "Tại bước Checkout, người dùng có thể nhập mã giảm giá", but [API] §4.3 has no field for it (Open question 6) | [SRS] FR-09 l. 112; [API] §4.3 l. 133–136 |
| `POST /api/login` (setup) | `email`, `password` | body | Strings in the example. Values: the seed account `test@eshop.com` / `Test1234!` | [API] §1.2 l. 24–31; [SRS] §1 l. 24 |
| `GET /api/orders/:id` (read-back) | `id` | path | The order id. A user sees only their own orders: "Người dùng chỉ xem được đơn hàng của chính mình". Where the client gets the new order's id: Open question 9 | [API] §4.5 l. 143; [SRS] FR-11 l. 166 |

| Endpoint | Documented response | Status | Body | Source |
| --- | --- | --- | --- | --- |
| `POST /api/checkout` | Success (order placed) | `2xx` – `[NEEDS_CONFIRMATION] response not specified` (Open question 8) | `[NEEDS_CONFIRMATION] response not specified` | [API] §4.3 l. 129–137 (no response line) |
| `POST /api/checkout` | Rejection: no token, invalid token | 4xx – exact code per the project rule, decided when cases are written | Not specified | [SRS] FR-08 l. 104; SEC-02 l. 279 |
| `POST /api/checkout` | Rejection of an invalid request (empty cart, invalid body fields) | 4xx – exact code per the project rule, decided when cases are written; only if the student decides these are rejections (Open questions 1, 2, 3, 7) | Not specified | Not stated in [API] §4.3 l. 129–137 or [SRS] FR-08 l. 102–108 |
| `POST /api/login` | Success | 200 OK | "Trả về chuỗi JWT `token` và thông tin `user`"; the fields of `user` are not specified | [API] §1.2 l. 32 |
| `GET /api/cart` | Success | `[NEEDS_CONFIRMATION] response not specified` | `[NEEDS_CONFIRMATION] response not specified` | [API] §4.1 l. 114–115 |
| `POST /api/cart` | Success | `[NEEDS_CONFIRMATION] response not specified` | `[NEEDS_CONFIRMATION] response not specified` | [API] §4.2 l. 117–127 |
| `GET /api/orders/my-orders` | Success | `[NEEDS_CONFIRMATION] response not specified` | `[NEEDS_CONFIRMATION] response not specified`. Decided by the student on 08/12/2026: the read-back of a new order may assert its `total_amount` and `status`, `[ASSUMPTION]` based on [SRS] FR-13 l. 183 and FR-11 l. 167 | [API] §4.4 l. 139–140; [SRS] FR-13 l. 183, FR-11 l. 167 |
| `GET /api/orders/:id` | Success, own order | `[NEEDS_CONFIRMATION] response not specified` | `[NEEDS_CONFIRMATION] response not specified`. Same decision as the row above (`total_amount`, `status`) | [API] §4.5 l. 142–143; [SRS] FR-13 l. 183, FR-11 l. 167 |
| `GET /api/orders/:id` | Rejection: another user's order | 4xx – exact code per the project rule, decided when cases are written | Not specified | [SRS] FR-11 l. 166 |

| Endpoint | State read or changed | Side effect to read back | Read-back request |
| --- | --- | --- | --- |
| `POST /api/checkout` | Reads the token user's cart (items, quantities, prices) to compute the total ([SRS] FR-08 l. 105, l. 107; owner `[ASSUMPTION]`, Open question 15) | None (read only) | `GET /api/cart` before checkout to confirm the setup ([API] §4.1 l. 115) |
| `POST /api/checkout` | Empties the cart after success: "Sau thanh toán thành công, giỏ hàng được xóa" ([SRS] FR-08 l. 108) | The user's cart has no items; how an empty cart looks in the response: Open question 10 | `GET /api/cart` ([API] §4.1 l. 115) |
| `POST /api/checkout` | Creates a new order owned by the token user ([API] §4.3 l. 129–130 "Đặt hàng"; owner: [SRS] FR-11 l. 166, Open question 15) | The order appears in the user's history and not in another user's history | `GET /api/orders/my-orders` with the user's token and with the second user's token ([API] §4.4 l. 140) |
| `POST /api/checkout` | Initial state of the new order: `status` = `pending`, `[ASSUMPTION]` (Open question 13; [SRS] FR-10 l. 143–156) | `status` of the new order (read-back allowed by the student's decision of 08/12/2026) | `GET /api/orders/my-orders` ([API] §4.4 l. 140); `GET /api/orders/:id` ([API] §4.5 l. 143) |
| `POST /api/checkout` | Stored total: `total_amount` = the total recomputed from the cart, not the client value ([SRS] FR-08 l. 105, l. 107; formula `[ASSUMPTION]`, Open question 14; unit price: Open question 4) | `total_amount` of the new order (read-back allowed by the student's decision of 08/12/2026) | `GET /api/orders/my-orders`; `GET /api/orders/:id` |
| `POST /api/checkout` | Stored shipping address, from the body ([API] §4.3 l. 135) | Not readable through a documented field: the display list of FR-11 l. 167 has no address (Open question 9) | `GET /api/orders/:id` (response not specified) |
| `POST /api/checkout` | Rejected checkout: no order created, cart unchanged, `[ASSUMPTION]` (Open question 16) | Order count of the user unchanged; cart unchanged | `GET /api/orders/my-orders`; `GET /api/cart` |
| `POST /api/checkout` | Coupon use count per user ([SRS] FR-09 C5 l. 120), only if checkout applies a coupon (Open question 6) | None while Open question 6 is open | None documented |
| Out of scope | Later state changes of the order: cancel ([API] §4.6 l. 145–147) and the admin status update ([API] §6.2 l. 179–182) belong to other features | – | – |

| Endpoint | Auth transport (header, scheme) | Sample malformed / forged token | How an expired token is obtained | Source / marker |
| --- | --- | --- | --- | --- |
| `POST /api/checkout`, `GET /api/cart`, `POST /api/cart`, `GET /api/orders/my-orders`, `GET /api/orders/:id` | Header `Authorization`, scheme `Bearer`: `Authorization: Bearer <token>` (section note of [API] §4, covering §4.1–4.6) | Malformed: `Authorization: Bearer not-a-jwt` (not three dot-separated parts). Forged: the test user's real token with one character of its third dot-separated part (the signature) changed, sent as `Bearer <that token>`; no claim names are invented | `[NEEDS_CONFIRMATION] how to obtain an expired token` (Open question 11) | [API] §4 l. 112; [SRS] FR-02 l. 43; samples `[ASSUMPTION]` (Open question 18) |
| `POST /api/login` | None: §1 has no header note | – | – | [API] §1.2 l. 23–32 |
| Token of the test user | Log in with `test@eshop.com` / `Test1234!`; the response carries the JWT `token` | – | – | [SRS] §1 l. 24; [API] §1.2 l. 32 |
| Token of a second user (object-level cases: another user's cart or order) | Needed: FR-11 "Người dùng chỉ xem được đơn hàng của chính mình". [SRS] §1 lists one user account (`test@eshop.com`) and the admin (`admin@eshop.com`), so the second user is registered in setup with `POST /api/register` and then logs in, `[ASSUMPTION]` (Open question 17) | – | – | [SRS] FR-11 l. 166; §1 l. 21–24; [API] §1.1 l. 11–21 |

UI-only rules (not testable through the API):

- [SRS] FR-08 l. 105: "Tổng tiền thanh toán được tính tự động từ giỏ hàng và không cho phép người dùng chỉnh sửa trực tiếp". The non-editable total box is UI; the API side of this rule is FR-08 l. 107 (Inputs table, `total_amount`).
- [SRS] FR-08 l. 106: "Giao diện hiển thị đầy đủ danh sách sản phẩm đặt mua."
- [SRS] FR-07 l. 95: the cart table columns "**Sản phẩm**, **Đơn giá**, **Số lượng** (có nút +/- để chỉnh), **Thành tiền**, **Thao tác**"; l. 97 the delete confirmation dialog; l. 98 the "Tiếp tục mua sắm" button; l. 99 the total label "Tổng cộng"; l. 100 the empty-cart illustration and message. (FR-07 l. 96, same product increases the quantity, is cart state: Inputs table.)
- [SRS] FR-09 l. 112: the coupon input box at the checkout step (the API side is Open question 6).
- [SRS] FR-11 l. 167: the history shows "Mã đơn, Ngày đặt, Tổng tiền, Trạng thái hiện tại"; l. 168 "Trạng thái phải được dịch sang tiếng Việt rõ ràng và phân biệt màu sắc."
- [SRS] SEC-04 l. 281 and FR-18 l. 222: user data such as the shipping address must be escaped when displayed ("Địa chỉ giao hàng phải được hiển thị **an toàn**"). The display is not testable through the API; the stored value is an input of SEC-05 (Inputs table, `shipping_address`).

Open questions (each with its marker):

1. `[NEEDS_CONFIRMATION]` What must `POST /api/checkout` do with a client `total_amount` that differs from the cart total? [API] §4.3 l. 134 documents the field; [SRS] FR-08 l. 107 says "không chấp nhận giá trị `total_amount` do client gửi lên" – options: a) accept the request, ignore the value and store the recomputed total / b) reject the request with 4xx – recommended: a, because l. 107 first says "Backend phải tự tính lại tổng tiền", which needs no rejection; the read-back of `total_amount` then shows the outcome.
2. `[NEEDS_CONFIRMATION]` Is `total_amount` required, and what happens with a missing, non-numeric, zero or negative value? [API] §4.3 l. 134 gives only an example – options: a) not required; every value is ignored as in question 1 / b) required number, other values rejected with 4xx – recommended: a (consistent with [SRS] FR-08 l. 107).
3. `[NEEDS_CONFIRMATION]` What does checkout do with an empty cart? Neither [API] §4.3 l. 129–137 nor [SRS] FR-08 l. 102–108 says – options: a) reject with 4xx and create no order / b) create an order with total 0 – recommended: a (agent judgement: an empty cart has no "sản phẩm đặt mua", FR-08 l. 106).
4. `[NEEDS_CONFIRMATION]` Which unit price does the backend recompute with? `POST /api/cart` takes a client `price` ([API] §4.2 l. 124) and the product has a catalogue price ([API] §3.2 l. 85, §3.3 l. 95); [SRS] FR-08 l. 107 says only that the total is recomputed – options: a) the catalogue price of product `id` / b) the price stored in the cart – recommended: a, otherwise the client sets the total through the cart and FR-08 l. 107 has no effect.
5. `[NEEDS_CONFIRMATION]` Validation of cart items sent with `POST /api/cart` (quantity 0, negative or non-integer; unknown product `id`) is not stated for the API; [SRS] FR-06 l. 86 states "chỉ nhận số nguyên dương, tối thiểu là 1" for the UI quantity box only – options: a) the cart endpoint's own validation stays with FR-07; pool B builds valid carts only / b) model invalid cart items as checkout inputs (a negative quantity would lower the checkout total) – recommended: a.
6. `[NEEDS_CONFIRMATION]` Coupon at checkout: [SRS] FR-09 l. 112 says "Tại bước Checkout, người dùng có thể nhập mã giảm giá", but [API] §4.3 l. 133–136 has no coupon field, and the only coupon endpoint ([API] §5.1 l. 153–163) returns `discount_amount` / `final_amount` with no link to an order. Does checkout apply a coupon, through which field, is the stored total then `final_amount` (FR-09 l. 126), and when is a use counted (C5 l. 120)? – options: a) no coupon in the checkout cases: the stored total is the cart total; coupon rules stay with FR-09 and `POST /api/apply-coupon` / b) send a coupon field in the checkout body (not in [API]: it would be invented) – recommended: a.
7. `[NEEDS_CONFIRMATION]` Is `shipping_address` required, is there a length limit, and does a missing or empty value fall back to the default address of the profile ([SRS] FR-04 l. 64; [API] §2.2 l. 71)? [API] §4.3 l. 135 gives only an example – options: a) required non-empty string; missing or empty rejected with 4xx; no fallback / b) fall back to the profile address – recommended: a (agent judgement: [API] §4.3 lists the field in the body and neither source names a fallback).
8. `[NEEDS_CONFIRMATION]` The success status and response body of `POST /api/checkout` are not specified ([API] §4.3 l. 129–137) – options: a) assert the 2xx class only and check the outcome by read-back / b) assert an exact success code – recommended: a ([API] states "200 OK" only for §1.1–1.3, `CLAUDE.md` › Source of truth).
9. `[NEEDS_CONFIRMATION]` How is the new order's id found for `GET /api/orders/:id`, and may other order fields be read back (order id "Mã đơn" and date "Ngày đặt" of FR-11 l. 167, shipping address, items)? No response is specified for [API] §4.3–4.5; the student's decision of 08/12/2026 covers `total_amount` and `status` only – options: a) use a fresh user whose `my-orders` list holds only the new order; assert only `total_amount` and `status`; the id field is named at the audit / b) assert more fields now – recommended: a.
10. `[NEEDS_CONFIRMATION]` How does an emptied cart look in `GET /api/cart` ([SRS] FR-08 l. 108)? The response is not specified ([API] §4.1 l. 114–115) – options: a) assert "no items" with the shape named at the audit / b) check it indirectly with a second checkout, which depends on question 3 – recommended: a.
11. `[NEEDS_CONFIRMATION]` how to obtain an expired token – neither [API] nor [SRS] states a token lifetime ([SRS] FR-02 l. 43 says only that a JWT is returned) – options: a) keep the expired-token case, flagged, until the student gives the lifetime or a way to get an expired token / b) drop the case – recommended: a.
12. `[NEEDS_CONFIRMATION]` May an admin token place an order? [SRS] FR-08 l. 104 says "người dùng đã đăng nhập"; FR-12 l. 176–179 restricts the admin APIs, not checkout – options: a) any valid token (user or admin) may check out / b) only a token with the user role – recommended: a (only the validity of the token is stated).
13. `[ASSUMPTION]` A new order starts in `pending` – reason: FR-10 does not say it in words; `pending` is the only state of the diagram with no incoming transition – based on: [SRS] FR-10 l. 143–156.
14. `[ASSUMPTION]` Cart total = Σ (unit price × quantity) over the cart rows – reason: [SRS] gives no formula; FR-07 names the columns "Đơn giá", "Số lượng", "Thành tiền" and the total "Tổng cộng" – based on: [SRS] FR-07 l. 95, l. 99.
15. `[ASSUMPTION]` The cart that checkout reads and the order it creates belong to the token's user – reason: [API] §4.1 and §4.3 take no user or cart id – based on: [API] §4 l. 112, §4.1 l. 115, §4.3 l. 130–137; [SRS] FR-11 l. 166.
16. `[ASSUMPTION]` A rejected checkout creates no order and leaves the cart as it was – reason: no source states the side effects of a failed checkout – based on: agent judgement.
17. `[ASSUMPTION]` The second user is registered in setup with `POST /api/register` (unique email per run, a password that meets FR-01 l. 34) and then logs in – reason: [SRS] §1 l. 21–24 lists only one user account besides the admin – based on: [API] §1.1 l. 11–21; [SRS] FR-01 l. 32–34.
18. `[ASSUMPTION]` Malformed token sample `Bearer not-a-jwt`; forged token = the test user's real token with one signature character changed – reason: the sources give no samples – based on: agent judgement ([SRS] FR-02 l. 43: the token is a JWT).

Decided, not reopened: the read-back of a new order may assert `total_amount` and `status`, `[ASSUMPTION]` based on [SRS] FR-13 l. 183 and FR-11 l. 167 (student, 08/12/2026).

### 1.2 Equivalence classes and boundaries

<!-- Sub-step 2. No cases. Reviewed by the human before 1.3. -->

| Input | Class | Valid? | Representative | Source |
| --- | --- | --- | --- | --- |
| Credential (`Authorization` header) | No `Authorization` header | No | The request sent without the header | [SRS] FR-08 l. 104; SEC-02 l. 279; [API] §4 l. 112 |
| Credential | Malformed token | No | `Authorization: Bearer not-a-jwt` | [SRS] SEC-02 l. 279; `02_audit.md` §2 Q18 |
| Credential | Forged token (signature changed) | No | The `token` returned by `POST /api/login` for the buyer, with one character of its third dot-separated part changed | [SRS] SEC-02 l. 279; `02_audit.md` §2 Q18 |
| Credential | Expired token | No | An expired token of the buyer; how to obtain it is settled at the audit | [SRS] SEC-02 l. 279; `02_audit.md` §2 Q11 |
| Credential | Valid user token | Yes | The `token` returned by `POST /api/login` for the buyer | [API] §1.2 l. 32; [SRS] FR-02 l. 43; FR-08 l. 104; `02_audit.md` §2 Q12 |
| Credential | Valid admin token | Yes | The `token` returned by `POST /api/login` for `admin@eshop.com` / `Admin123!` | [SRS] §1 l. 23; `02_audit.md` §2 Q12 |
| Body format | JSON object | Yes | `{"total_amount": 200000, "shipping_address": "123 Le Loi, TP.HCM"}` | [API] §4.3 l. 131–137 |
| Body format | Not valid JSON | No | `{"total_amount": 200000, "shipping_address": "123 Le Loi, TP.HCM"` (closing brace missing; the fields themselves are valid) | [API] §4.3 l. 131 ("Body (JSON)") |
| `total_amount` | Equal to the recomputed cart total; the stored total is the recomputed one | Yes | For a cart of 2 × P1: 2 × the catalogue price of P1 read with `GET /api/products/:id` | [API] §4.3 l. 134; [SRS] FR-08 l. 107; `02_audit.md` §2 Q14 |
| `total_amount` | Different from the recomputed total; ignored: the stored total is still the recomputed one | Yes | `1` | [SRS] FR-08 l. 107; `02_audit.md` §2 Q1 |
| `total_amount` | Missing; ignored: the stored total is still the recomputed one | Yes | `{"shipping_address": "123 Le Loi, TP.HCM"}` | `02_audit.md` §2 Q2 |
| `total_amount` | `null`; ignored: the stored total is still the recomputed one | Yes | `"total_amount": null` | `02_audit.md` §2 Q2 |
| `total_amount` | Wrong type (non-numeric string); ignored: the stored total is still the recomputed one | Yes | `"total_amount": "abc"` | `02_audit.md` §2 Q2 |
| `total_amount` | Zero; ignored: the stored total is still the recomputed one | Yes | `0` | `02_audit.md` §2 Q2 |
| `total_amount` | Negative; ignored: the stored total is still the recomputed one | Yes | `-200000` | `02_audit.md` §2 Q2 |
| `shipping_address` | Non-empty string | Yes | `"123 Le Loi, TP.HCM"` | [API] §4.3 l. 135; `02_audit.md` §2 Q7 |
| `shipping_address` | Non-empty string holding SQL metacharacters; handled as data | Yes | `"123 Le Loi' OR '1'='1"` | [SRS] SEC-05 l. 282; `02_audit.md` §2 Q7 |
| `shipping_address` | Missing | No | `{"total_amount": 200000}` | `02_audit.md` §2 Q7 |
| `shipping_address` | `null` | No | `"shipping_address": null` | `02_audit.md` §2 Q7 |
| `shipping_address` | Wrong type (number) | No | `"shipping_address": 123` | `02_audit.md` §2 Q7 |
| `shipping_address` | Empty string | No | `""` | `02_audit.md` §2 Q7 |
| `shipping_address` | Whitespace only | No (recommended option of Open question 3) | `"   "` (three spaces) | `02_audit.md` §2 Q7; Open question 3 |
| Other body fields | None besides `total_amount` and `shipping_address` | Yes | `{"total_amount": 200000, "shipping_address": "123 Le Loi, TP.HCM"}` | [API] §4.3 l. 133–136 |
| Other body fields | An extra field not in [API] §4.3 (mass assignment); ignored: the new order still starts in `pending` | Yes (recommended option of Open question 2) | `"status": "delivered"` added to the valid body | [API] §4.3 l. 133–136; [SRS] FR-10 l. 143–156; `02_audit.md` §2 Q13; Open question 2 |
| Cart empty or not | Empty | No | Setup: the buyer makes no `POST /api/cart` call | `02_audit.md` §2 Q3; [SRS] FR-08 l. 106 |
| Cart empty or not | Not empty | Yes | Setup: any cart of the "Cart items" rows, for example 2 × P1 | [SRS] FR-08 l. 105; `02_audit.md` §2 Q3 |
| Cart items | One item | Yes | Setup: one `POST /api/cart` with `{"id": <P1>, "name": <P1's name>, "price": <catalogue price of P1>, "quantity": 2}` | [API] §4.2 l. 117–127; [SRS] FR-08 l. 105, l. 107; `02_audit.md` §2 Q14 |
| Cart items | Several items (different products) | Yes | Setup: two `POST /api/cart` calls, P1 with `"quantity": 1` and P2 with `"quantity": 3`, each with its catalogue price | [SRS] FR-07 l. 95, l. 99; `02_audit.md` §2 Q14 |
| Cart items | The same product added twice | Yes | Setup: two `POST /api/cart` calls for P1 with `"quantity": 1` each; the cart holds one row with quantity 2 | [SRS] FR-07 l. 96; `02_audit.md` §2 Q14 |
| Cart items | Client `price` different from the catalogue price; the stored total uses the catalogue price | Yes | Setup: one `POST /api/cart` with `{"id": <P1>, "name": <P1's name>, "price": 1, "quantity": 2}`; stored total = 2 × the catalogue price of P1, not 2 | [API] §4.2 l. 124; [SRS] FR-08 l. 107; `02_audit.md` §2 Q4 |
| Cart owner | Only the token user has a non-empty cart | Yes | Setup: the buyer's cart holds 2 × P1; no other user is set up | `02_audit.md` §2 Q15 |
| Cart owner | Another user also has a non-empty cart; checkout reads only the token user's cart | Yes | Setup: the buyer's cart holds 1 × P1; a second user (`buyerNN+1@example.com`, registered and logged in the same way) holds 3 × P2; checkout uses the buyer's token | `02_audit.md` §2 Q15, Q17; [SRS] FR-11 l. 166 |
| Default shipping address (profile) | Not set | Yes | The buyer as registered: `POST /api/register` takes no address ([API] §1.1 l. 15–18), and setup makes no `PUT /api/users/me` call | [SRS] FR-04 l. 64; `02_audit.md` §2 Q7 |
| Default shipping address (profile) | Set; never used in place of the body field (no fallback) | Yes | Setup: `PUT /api/users/me` with `{"name": "Buyer One", "shipping_address": "1 Nguyen Hue, TP.HCM", "phone": "0912345678"}`; checked with the body `shipping_address` missing | [SRS] FR-04 l. 64–65; [API] §2.2 l. 65–73; `02_audit.md` §2 Q7 |

Names used in the table: **buyer** = a fresh user registered in setup for each case with `POST /api/register` (e-mail `buyerNN@example.com`, a password that meets [SRS] FR-01 l. 34), then logged in (`02_audit.md` §2 Q9, Q17). **P1**, **P2** = the `id` of the first and the second product returned by `GET /api/products` ([API] §3.1 l. 81); their catalogue prices are read with `GET /api/products/:id` ([API] §3.2 l. 85) (Open question 4).

The credential classes are listed here; their cases are written in the security sub-step (§3).

The support endpoints (`POST /api/login`, `POST /api/register`, `GET` / `POST /api/cart`, `GET /api/orders/my-orders`, `GET /api/orders/:id`, and `PUT /api/users/me`, `GET /api/products`, `GET /api/products/:id` used in setup) are setup and read-back only: no classes for them.

No boundary rows: no source or decision states a range for `total_amount` (every value is ignored, `02_audit.md` §2 Q2) or a length for `shipping_address` (`02_audit.md` §2 Q7).

Not classed:

- Coupon code: no field in [API] §4.3 l. 133–136; no coupon in the checkout cases (`02_audit.md` §2 Q6).
- Invalid cart items (quantity 0, negative or not an integer; unknown product `id`): pool B builds valid carts only; the cart endpoint's validation stays with FR-07 (`02_audit.md` §2 Q5).
- Cart item `name`: no checkout rule reads it (the total is catalogue price × quantity, `02_audit.md` §2 Q4, Q14); setup sends the catalogue name.

Open questions:

1. `[NEEDS_CONFIRMATION]` Two more credential classes break the transport rule `Authorization: Bearer <token>` ([API] §4 l. 112; [SRS] FR-02 l. 43) but are not among the six credential classes of the brief: an empty token (`Authorization: Bearer` followed by one space and nothing else) and the buyer's valid token without the `Bearer` scheme (`Authorization: <token>`) – options: a) add both to the security sub-step's auth matrix / b) leave them out – recommended: a (both are cheap and sourced).
2. `[NEEDS_CONFIRMATION]` What does checkout do with a body field that [API] §4.3 l. 133–136 does not list (`"status": "delivered"`)? No source says – options: a) accepted, the field is ignored: the new order still starts in `pending` (Q13) and belongs to the token user (Q15) / b) rejected with 4xx and no order created – recommended: a (same treatment as the client `total_amount`, Q1; no source states a rejection). The table's Valid? follows a.
3. `[NEEDS_CONFIRMATION]` Is a whitespace-only `shipping_address` (`"   "`) empty? Q7 says "required non-empty string"; whether spaces are trimmed is not stated – options: a) treated as empty: rejected like `""` / b) a non-empty string: accepted – recommended: a (agent judgement: a blank address cannot be delivered). The table's Valid? follows a.
4. `[ASSUMPTION]` P1 and P2 are taken from `GET /api/products` and their catalogue prices from `GET /api/products/:id`, reading the fields `name` and `price` of the product body ([API] §3.3 l. 94–95) and an id field that the product body does not name; the catalogue holds at least two products, otherwise setup adds them as admin with `POST /api/products` ([API] §3.3 l. 88) – reason: [API] §3.1–3.2 give no response shape and [SRS] §1 lists no seed products; the field names are confirmed at the audit, like Q9 – based on: [API] §3.1 l. 81, §3.2 l. 85, §3.3 l. 88–99.
5. `[ASSUMPTION]` The cases of the `shipping_address` class with SQL metacharacters are written in the security sub-step with the credential cases – reason: the class tests a security requirement – based on: [SRS] SEC-05 l. 282; agent judgement.

### 1.3 Domain cases

<!-- Sub-step 3, one batch per prompt (at most 5 inputs or 15 cases per batch). Copy the batch block for each batch. -->

#### 1.3.a POST /api/checkout – body format, total_amount, shipping_address

| ID | Endpoint | Category | Technique | Target | Preconditions | Auth | Request data | Expected status | Expected assertions | Source | Flag |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| B-001 | `POST /api/checkout` | Happy path | Domain partition | Body format: JSON object; `total_amount` equal to the recomputed cart total; `shipping_address` non-empty string (valid classes) | buyer (fresh for this case) registered with `POST /api/register` and logged in with `POST /api/login`; P1 = first product of `GET /api/products`, catalogue price read with `GET /api/products/:id` (the admin adds products if fewer than two exist); cart: 2 × P1 added with one `POST /api/cart` (1 row); `<cart total>` = 2 × the catalogue price of P1; changes shared data: a new user, a new order of the buyer, the buyer's cart emptied | buyer token | body: {"total_amount": <cart total>, "shipping_address": "123 Le Loi, TP.HCM"} | 2xx | read-back: GET /api/orders/my-orders → body length == 1<br>read-back: GET /api/orders/my-orders → every body[*].total_amount == <cart total><br>read-back: GET /api/orders/my-orders → every body[*].status == "pending"<br>read-back: GET /api/cart → body length == 0 | [API] §4.3 l. 130–136; [SRS] FR-08 l. 107–108; FR-10 l. 143–156; 02_audit.md §2 (§1.1 Q8, Q9, Q10, Q13, Q14); 02_audit.md §2 (§1.1 Q7) |  |
| B-002 | `POST /api/checkout` | Happy path | Domain partition | `total_amount` different from the recomputed cart total (`1`): ignored, the stored total is the recomputed one | buyer (fresh for this case) registered with `POST /api/register` and logged in with `POST /api/login`; P1 = first product of `GET /api/products`, catalogue price read with `GET /api/products/:id` (the admin adds products if fewer than two exist); cart: 2 × P1 added with one `POST /api/cart` (1 row); `<cart total>` = 2 × the catalogue price of P1; changes shared data: a new user, a new order of the buyer, the buyer's cart emptied | buyer token | body: {"total_amount": 1, "shipping_address": "123 Le Loi, TP.HCM"} | 2xx | read-back: GET /api/orders/my-orders → body length == 1<br>read-back: GET /api/orders/my-orders → every body[*].total_amount == <cart total><br>read-back: GET /api/orders/my-orders → every body[*].status == "pending"<br>read-back: GET /api/cart → body length == 0 | [API] §4.3 l. 134; [SRS] FR-08 l. 107–108; FR-10 l. 143–156; 02_audit.md §2 (§1.1 Q8, Q9, Q10, Q13, Q14); 02_audit.md §2 (§1.1 Q1) |  |
| B-003 | `POST /api/checkout` | Happy path | Domain partition | `total_amount` missing: ignored, the stored total is the recomputed one | buyer (fresh for this case) registered with `POST /api/register` and logged in with `POST /api/login`; P1 = first product of `GET /api/products`, catalogue price read with `GET /api/products/:id` (the admin adds products if fewer than two exist); cart: 2 × P1 added with one `POST /api/cart` (1 row); `<cart total>` = 2 × the catalogue price of P1; changes shared data: a new user, a new order of the buyer, the buyer's cart emptied | buyer token | body: {"shipping_address": "123 Le Loi, TP.HCM"} | 2xx | read-back: GET /api/orders/my-orders → body length == 1<br>read-back: GET /api/orders/my-orders → every body[*].total_amount == <cart total><br>read-back: GET /api/orders/my-orders → every body[*].status == "pending"<br>read-back: GET /api/cart → body length == 0 | [API] §4.3 l. 134; [SRS] FR-08 l. 107–108; FR-10 l. 143–156; 02_audit.md §2 (§1.1 Q8, Q9, Q10, Q13, Q14); 02_audit.md §2 (§1.1 Q2) |  |
| B-004 | `POST /api/checkout` | Happy path | Domain partition | `total_amount` `null`: ignored, the stored total is the recomputed one | buyer (fresh for this case) registered with `POST /api/register` and logged in with `POST /api/login`; P1 = first product of `GET /api/products`, catalogue price read with `GET /api/products/:id` (the admin adds products if fewer than two exist); cart: 2 × P1 added with one `POST /api/cart` (1 row); `<cart total>` = 2 × the catalogue price of P1; changes shared data: a new user, a new order of the buyer, the buyer's cart emptied | buyer token | body: {"total_amount": null, "shipping_address": "123 Le Loi, TP.HCM"} | 2xx | read-back: GET /api/orders/my-orders → body length == 1<br>read-back: GET /api/orders/my-orders → every body[*].total_amount == <cart total><br>read-back: GET /api/orders/my-orders → every body[*].status == "pending"<br>read-back: GET /api/cart → body length == 0 | [API] §4.3 l. 134; [SRS] FR-08 l. 107–108; FR-10 l. 143–156; 02_audit.md §2 (§1.1 Q8, Q9, Q10, Q13, Q14); 02_audit.md §2 (§1.1 Q2) |  |
| B-005 | `POST /api/checkout` | Happy path | Domain partition | `total_amount` wrong type (non-numeric string `"abc"`): ignored, the stored total is the recomputed one | buyer (fresh for this case) registered with `POST /api/register` and logged in with `POST /api/login`; P1 = first product of `GET /api/products`, catalogue price read with `GET /api/products/:id` (the admin adds products if fewer than two exist); cart: 2 × P1 added with one `POST /api/cart` (1 row); `<cart total>` = 2 × the catalogue price of P1; changes shared data: a new user, a new order of the buyer, the buyer's cart emptied | buyer token | body: {"total_amount": "abc", "shipping_address": "123 Le Loi, TP.HCM"} | 2xx | read-back: GET /api/orders/my-orders → body length == 1<br>read-back: GET /api/orders/my-orders → every body[*].total_amount == <cart total><br>read-back: GET /api/orders/my-orders → every body[*].status == "pending"<br>read-back: GET /api/cart → body length == 0 | [API] §4.3 l. 134; [SRS] FR-08 l. 107–108; FR-10 l. 143–156; 02_audit.md §2 (§1.1 Q8, Q9, Q10, Q13, Q14); 02_audit.md §2 (§1.1 Q2) |  |
| B-006 | `POST /api/checkout` | Happy path | Domain partition | `total_amount` zero: ignored, the stored total is the recomputed one | buyer (fresh for this case) registered with `POST /api/register` and logged in with `POST /api/login`; P1 = first product of `GET /api/products`, catalogue price read with `GET /api/products/:id` (the admin adds products if fewer than two exist); cart: 2 × P1 added with one `POST /api/cart` (1 row); `<cart total>` = 2 × the catalogue price of P1; changes shared data: a new user, a new order of the buyer, the buyer's cart emptied | buyer token | body: {"total_amount": 0, "shipping_address": "123 Le Loi, TP.HCM"} | 2xx | read-back: GET /api/orders/my-orders → body length == 1<br>read-back: GET /api/orders/my-orders → every body[*].total_amount == <cart total><br>read-back: GET /api/orders/my-orders → every body[*].status == "pending"<br>read-back: GET /api/cart → body length == 0 | [API] §4.3 l. 134; [SRS] FR-08 l. 107–108; FR-10 l. 143–156; 02_audit.md §2 (§1.1 Q8, Q9, Q10, Q13, Q14); 02_audit.md §2 (§1.1 Q2) |  |
| B-007 | `POST /api/checkout` | Happy path | Domain partition | `total_amount` negative (`-200000`): ignored, the stored total is the recomputed one | buyer (fresh for this case) registered with `POST /api/register` and logged in with `POST /api/login`; P1 = first product of `GET /api/products`, catalogue price read with `GET /api/products/:id` (the admin adds products if fewer than two exist); cart: 2 × P1 added with one `POST /api/cart` (1 row); `<cart total>` = 2 × the catalogue price of P1; changes shared data: a new user, a new order of the buyer, the buyer's cart emptied | buyer token | body: {"total_amount": -200000, "shipping_address": "123 Le Loi, TP.HCM"} | 2xx | read-back: GET /api/orders/my-orders → body length == 1<br>read-back: GET /api/orders/my-orders → every body[*].total_amount == <cart total><br>read-back: GET /api/orders/my-orders → every body[*].status == "pending"<br>read-back: GET /api/cart → body length == 0 | [API] §4.3 l. 134; [SRS] FR-08 l. 107–108; FR-10 l. 143–156; 02_audit.md §2 (§1.1 Q8, Q9, Q10, Q13, Q14); 02_audit.md §2 (§1.1 Q2) |  |
| B-008 | `POST /api/checkout` | Validation & bad input | Domain partition | Body format: not valid JSON (closing brace missing on purpose; both fields valid) | buyer (fresh for this case) registered with `POST /api/register` and logged in with `POST /api/login`; P1 = first product of `GET /api/products`, catalogue price read with `GET /api/products/:id` (the admin adds products if fewer than two exist); cart: 2 × P1 added with one `POST /api/cart` (1 row); `<cart total>` = 2 × the catalogue price of P1; changes shared data: a new user and its cart row (no order expected) | buyer token | body: {"total_amount": <cart total>, "shipping_address": "123 Le Loi, TP.HCM" | 400 | no internal detail<br>read-back: GET /api/orders/my-orders → body length == 0<br>read-back: GET /api/cart → body length == 1 | [API] §4.3 l. 131; [SLIDE] p. 24; [OWASP-API] API8; 02_audit.md §2 (§1.1 Q16) | [ASSUMPTION] 400 – based on [SLIDE] p. 24 "malformed / invalid input" |
| B-009 | `POST /api/checkout` | Validation & bad input | Domain partition | `shipping_address` missing (required; no fallback, the profile address is not set) | buyer (fresh for this case) registered with `POST /api/register` and logged in with `POST /api/login`; P1 = first product of `GET /api/products`, catalogue price read with `GET /api/products/:id` (the admin adds products if fewer than two exist); cart: 2 × P1 added with one `POST /api/cart` (1 row); `<cart total>` = 2 × the catalogue price of P1; changes shared data: a new user and its cart row (no order expected) | buyer token | body: {"total_amount": <cart total>} | 400 | no internal detail<br>read-back: GET /api/orders/my-orders → body length == 0<br>read-back: GET /api/cart → body length == 1 | [API] §4.3 l. 135; [SLIDE] p. 24; [OWASP-API] API8; 02_audit.md §2 (§1.1 Q7, Q16) | [ASSUMPTION] 400 – based on [SLIDE] p. 24 "malformed / invalid input" |
| B-010 | `POST /api/checkout` | Validation & bad input | Domain partition | `shipping_address` `null` | buyer (fresh for this case) registered with `POST /api/register` and logged in with `POST /api/login`; P1 = first product of `GET /api/products`, catalogue price read with `GET /api/products/:id` (the admin adds products if fewer than two exist); cart: 2 × P1 added with one `POST /api/cart` (1 row); `<cart total>` = 2 × the catalogue price of P1; changes shared data: a new user and its cart row (no order expected) | buyer token | body: {"total_amount": <cart total>, "shipping_address": null} | 400 | no internal detail<br>read-back: GET /api/orders/my-orders → body length == 0<br>read-back: GET /api/cart → body length == 1 | [API] §4.3 l. 135; [SLIDE] p. 24; [OWASP-API] API8; 02_audit.md §2 (§1.1 Q7, Q16) | [ASSUMPTION] 400 – based on [SLIDE] p. 24 "malformed / invalid input" |
| B-011 | `POST /api/checkout` | Validation & bad input | Domain partition | `shipping_address` wrong type (number `123`) | buyer (fresh for this case) registered with `POST /api/register` and logged in with `POST /api/login`; P1 = first product of `GET /api/products`, catalogue price read with `GET /api/products/:id` (the admin adds products if fewer than two exist); cart: 2 × P1 added with one `POST /api/cart` (1 row); `<cart total>` = 2 × the catalogue price of P1; changes shared data: a new user and its cart row (no order expected) | buyer token | body: {"total_amount": <cart total>, "shipping_address": 123} | 400 | no internal detail<br>read-back: GET /api/orders/my-orders → body length == 0<br>read-back: GET /api/cart → body length == 1 | [API] §4.3 l. 135; [SLIDE] p. 24; [OWASP-API] API8; 02_audit.md §2 (§1.1 Q7, Q16) | [ASSUMPTION] 400 – based on [SLIDE] p. 24 "malformed / invalid input" |
| B-012 | `POST /api/checkout` | Validation & bad input | Domain partition | `shipping_address` empty string | buyer (fresh for this case) registered with `POST /api/register` and logged in with `POST /api/login`; P1 = first product of `GET /api/products`, catalogue price read with `GET /api/products/:id` (the admin adds products if fewer than two exist); cart: 2 × P1 added with one `POST /api/cart` (1 row); `<cart total>` = 2 × the catalogue price of P1; changes shared data: a new user and its cart row (no order expected) | buyer token | body: {"total_amount": <cart total>, "shipping_address": ""} | 400 | no internal detail<br>read-back: GET /api/orders/my-orders → body length == 0<br>read-back: GET /api/cart → body length == 1 | [API] §4.3 l. 135; [SLIDE] p. 24; [OWASP-API] API8; 02_audit.md §2 (§1.1 Q7, Q16) | [ASSUMPTION] 400 – based on [SLIDE] p. 24 "malformed / invalid input" |
| B-013 | `POST /api/checkout` | Validation & bad input | Domain partition | `shipping_address` whitespace only (three spaces), treated as empty | buyer (fresh for this case) registered with `POST /api/register` and logged in with `POST /api/login`; P1 = first product of `GET /api/products`, catalogue price read with `GET /api/products/:id` (the admin adds products if fewer than two exist); cart: 2 × P1 added with one `POST /api/cart` (1 row); `<cart total>` = 2 × the catalogue price of P1; changes shared data: a new user and its cart row (no order expected) | buyer token | body: {"total_amount": <cart total>, "shipping_address": "   "} | 400 | no internal detail<br>read-back: GET /api/orders/my-orders → body length == 0<br>read-back: GET /api/cart → body length == 1 | [API] §4.3 l. 135; [SLIDE] p. 24; [OWASP-API] API8; 02_audit.md §2 (§1.1 Q7, Q16; §1.2 Q3) | [ASSUMPTION] 400 – based on [SLIDE] p. 24 "malformed / invalid input" |

| Class or item from §1.2 | Case IDs |
| --- | --- |
| Body format › JSON object | B-001 |
| Body format › Not valid JSON | B-008 |
| `total_amount` › Equal to the recomputed cart total | B-001 |
| `total_amount` › Different from the recomputed total | B-002 |
| `total_amount` › Missing | B-003 |
| `total_amount` › `null` | B-004 |
| `total_amount` › Wrong type (non-numeric string) | B-005 |
| `total_amount` › Zero | B-006 |
| `total_amount` › Negative | B-007 |
| `shipping_address` › Non-empty string | B-001 |
| `shipping_address` › Missing | B-009 |
| `shipping_address` › `null` | B-010 |
| `shipping_address` › Wrong type (number) | B-011 |
| `shipping_address` › Empty string | B-012 |
| `shipping_address` › Whitespace only | B-013 |

#### 1.3.b POST /api/checkout – extra field, cart, cart owner, default address

| ID | Endpoint | Category | Technique | Target | Preconditions | Auth | Request data | Expected status | Expected assertions | Source | Flag |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| B-014 | `POST /api/checkout` | Happy path | Domain partition | Other body fields: an extra field not in [API] §4.3, `"status": "delivered"`, sent on purpose (mass assignment); ignored, the new order still starts in `pending` | buyer (fresh for this case) registered with `POST /api/register` and logged in with `POST /api/login`; P1 = first product of `GET /api/products`, catalogue price read with `GET /api/products/:id` (the admin adds products if fewer than two exist); cart: 2 × P1 added with one `POST /api/cart` (1 row); `<cart total>` = 2 × the catalogue price of P1; changes shared data: a new user, a new order of the buyer, the buyer's cart emptied | buyer token | body: {"total_amount": <cart total>, "shipping_address": "123 Le Loi, TP.HCM", "status": "delivered"} | 2xx | read-back: GET /api/orders/my-orders → body length == 1<br>read-back: GET /api/orders/my-orders → every body[*].total_amount == <cart total><br>read-back: GET /api/orders/my-orders → every body[*].status == "pending"<br>read-back: GET /api/cart → body length == 0 | [API] §4.3 l. 133–136; [SRS] FR-08 l. 107–108; FR-10 l. 143–156; 02_audit.md §2 (§1.1 Q8, Q9, Q10, Q13, Q14); 02_audit.md §2 (§1.2 Q2) |  |
| B-015 | `POST /api/checkout` | State & data errors | Domain partition | Cart empty: checkout with no item in the cart is rejected, no order created | buyer (fresh for this case) registered with `POST /api/register` and logged in with `POST /api/login`; no `POST /api/cart` call: the buyer's cart is empty (0 rows); `<cart total>` = 0 (Σ over an empty cart); changes shared data: a new user (no order expected) | buyer token | body: {"total_amount": <cart total>, "shipping_address": "123 Le Loi, TP.HCM"} | 400 | no internal detail<br>read-back: GET /api/orders/my-orders → body length == 0<br>read-back: GET /api/cart → body length == 0 | [SRS] FR-08 l. 105–106; [SLIDE] p. 24; [OWASP-API] API8; 02_audit.md §2 (§1.1 Q3, Q16) | [ASSUMPTION] 400 – based on [SLIDE] p. 24 "invalid input"; the request itself is well-formed, so another 4xx is the alternative |
| B-016 | `POST /api/checkout` | Happy path | Domain partition | Cart items: several items (different products); the stored total is Σ catalogue price × quantity over both rows | buyer (fresh for this case) registered with `POST /api/register` and logged in with `POST /api/login`; P1, P2 = first and second product of `GET /api/products`, catalogue prices read with `GET /api/products/:id` (the admin adds products if fewer than two exist); cart: 1 × P1 and 3 × P2 added with two `POST /api/cart` calls, each with its catalogue price (2 rows); `<cart total>` = 1 × the catalogue price of P1 + 3 × the catalogue price of P2; changes shared data: a new user, a new order of the buyer, the buyer's cart emptied | buyer token | body: {"total_amount": <cart total>, "shipping_address": "123 Le Loi, TP.HCM"} | 2xx | read-back: GET /api/orders/my-orders → body length == 1<br>read-back: GET /api/orders/my-orders → every body[*].total_amount == <cart total><br>read-back: GET /api/orders/my-orders → every body[*].status == "pending"<br>read-back: GET /api/cart → body length == 0 | [API] §4.2 l. 117–127; §4.3 l. 130–136; [SRS] FR-07 l. 95, l. 99; FR-08 l. 105, l. 107–108; FR-10 l. 143–156; 02_audit.md §2 (§1.1 Q4, Q8, Q9, Q10, Q13, Q14) |  |
| B-017 | `POST /api/checkout` | Happy path | Domain partition | Cart items: the same product added twice (one row, quantity 2); the stored total is 2 × the catalogue price | buyer (fresh for this case) registered with `POST /api/register` and logged in with `POST /api/login`; P1 = first product of `GET /api/products`, catalogue price read with `GET /api/products/:id` (the admin adds products if fewer than two exist); cart: 1 × P1 added with two `POST /api/cart` calls, each with the catalogue price (1 row with quantity 2, [SRS] FR-07 l. 96); `<cart total>` = 2 × the catalogue price of P1; changes shared data: a new user, a new order of the buyer, the buyer's cart emptied | buyer token | body: {"total_amount": <cart total>, "shipping_address": "123 Le Loi, TP.HCM"} | 2xx | read-back: GET /api/orders/my-orders → body length == 1<br>read-back: GET /api/orders/my-orders → every body[*].total_amount == <cart total><br>read-back: GET /api/orders/my-orders → every body[*].status == "pending"<br>read-back: GET /api/cart → body length == 0 | [API] §4.2 l. 117–127; §4.3 l. 130–136; [SRS] FR-07 l. 96; FR-08 l. 105, l. 107–108; FR-10 l. 143–156; 02_audit.md §2 (§1.1 Q4, Q8, Q9, Q10, Q13, Q14) |  |
| B-018 | `POST /api/checkout` | Happy path | Domain partition | Cart items: client `price` sent to the cart (`1`) differs from the catalogue price; the stored total uses the catalogue price, not 2 × 1 | buyer (fresh for this case) registered with `POST /api/register` and logged in with `POST /api/login`; P1 = first product of `GET /api/products`, catalogue price read with `GET /api/products/:id` (the admin adds products if fewer than two exist; the catalogue price of P1 is not 1); cart: one `POST /api/cart` with body {"id": <P1 id>, "name": "<P1 name>", "price": 1, "quantity": 2} (1 row); `<cart total>` = 2 × the catalogue price of P1; changes shared data: a new user, a new order of the buyer, the buyer's cart emptied | buyer token | body: {"total_amount": <cart total>, "shipping_address": "123 Le Loi, TP.HCM"} | 2xx | read-back: GET /api/orders/my-orders → body length == 1<br>read-back: GET /api/orders/my-orders → every body[*].total_amount == <cart total><br>read-back: GET /api/orders/my-orders → every body[*].status == "pending"<br>read-back: GET /api/cart → body length == 0 | [API] §4.2 l. 124; §4.3 l. 130–136; [SRS] FR-08 l. 107–108; FR-10 l. 143–156; 02_audit.md §2 (§1.1 Q4, Q8, Q9, Q10, Q13, Q14) |  |
| B-019 | `POST /api/checkout` | AuthN / AuthZ | Domain partition | Cart owner: another user also has a non-empty cart; checkout reads only the token user's cart, and the other user's cart is left unchanged | buyer (fresh for this case) registered with `POST /api/register` and logged in with `POST /api/login`; other user (fresh for this case) registered with `POST /api/register` and logged in with `POST /api/login`; P1, P2 = first and second product of `GET /api/products`, catalogue prices read with `GET /api/products/:id` (the admin adds products if fewer than two exist); buyer's cart: 1 × P1 added with one `POST /api/cart` with the buyer token (1 row); other user's cart: 3 × P2 added with one `POST /api/cart` with the other user's token (1 row); `<cart total>` = 1 × the catalogue price of P1; read-backs are sent with the buyer token, except the last `GET /api/cart` line of Expected assertions, sent with the other user's token (the other user's cart, 1 row, unchanged); changes shared data: two new users, a new order of the buyer, the buyer's cart emptied, the other user's cart row | buyer token | body: {"total_amount": <cart total>, "shipping_address": "123 Le Loi, TP.HCM"} | 2xx | read-back: GET /api/orders/my-orders → body length == 1<br>read-back: GET /api/orders/my-orders → every body[*].total_amount == <cart total><br>read-back: GET /api/orders/my-orders → every body[*].status == "pending"<br>read-back: GET /api/cart → body length == 0<br>read-back: GET /api/cart → body length == 1 | [API] §4 l. 112; §4.1 l. 115; §4.3 l. 130–136; [SRS] FR-08 l. 107–108; FR-10 l. 143–156; FR-11 l. 166; 02_audit.md §2 (§1.1 Q8, Q9, Q10, Q13, Q14, Q15, Q17) |  |
| B-020 | `POST /api/checkout` | Validation & bad input | Domain partition | Default shipping address (profile) set and body without `shipping_address`, combined on purpose (the one planned exception to single fault): no fallback to the profile address | buyer (fresh for this case) registered with `POST /api/register` and logged in with `POST /api/login`; profile address set with `PUT /api/users/me` with the buyer token and body {"name": "Buyer One", "shipping_address": "1 Nguyen Hue, TP.HCM", "phone": "0912345678"}; P1 = first product of `GET /api/products`, catalogue price read with `GET /api/products/:id` (the admin adds products if fewer than two exist); cart: 2 × P1 added with one `POST /api/cart` (1 row); `<cart total>` = 2 × the catalogue price of P1; changes shared data: a new user, its profile and its cart row (no order expected) | buyer token | body: {"total_amount": <cart total>} | 400 | no internal detail<br>read-back: GET /api/orders/my-orders → body length == 0<br>read-back: GET /api/cart → body length == 1 | [API] §2.2 l. 64–74; §4.3 l. 135; [SRS] FR-04 l. 64; [SLIDE] p. 24; [OWASP-API] API8; 02_audit.md §2 (§1.1 Q7, Q16; row of §1.2 "Default shipping address (profile) › Set") | [ASSUMPTION] 400 – based on [SLIDE] p. 24 "malformed / invalid input" |

| Class or item from §1.2 | Case IDs |
| --- | --- |
| Other body fields › None besides `total_amount` and `shipping_address` | B-001 |
| Other body fields › An extra field not in [API] §4.3 (mass assignment) | B-014 |
| Cart empty or not › Empty | B-015 |
| Cart empty or not › Not empty | B-001 |
| Cart items › One item | B-001 |
| Cart items › Several items (different products) | B-016 |
| Cart items › The same product added twice | B-017 |
| Cart items › Client `price` different from the catalogue price | B-018 |
| Cart owner › Only the token user has a non-empty cart | B-001 |
| Cart owner › Another user also has a non-empty cart | B-019 |
| Default shipping address (profile) › Not set | B-001 |
| Default shipping address (profile) › Set (no fallback) | B-020 |


## 2. State transitions

| From | Event (call) | Guard | To | Source |
| --- | --- | --- | --- | --- |

| ID | Endpoint | Category | Technique | Target | Preconditions | Auth | Request data | Expected status | Expected assertions | Source | Flag |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |

## 3. Security

| ID | Endpoint | Category | Technique | Target | Preconditions | Auth | Request data | Expected status | Expected assertions | Source | Flag |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |

## 4. Schema and error responses

| ID | Endpoint | Category | Technique | Target | Preconditions | Auth | Request data | Expected status | Expected assertions | Source | Flag |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |

## 5. Coverage

### 5.1 Checklist per endpoint

Every endpoint × every checklist item of the skill: case IDs, `N/A – <reason and source>`, or a marker.

| Endpoint | Category | Checklist item | Cases | Not applicable / marker |
| --- | --- | --- | --- | --- |

### 5.2 Model coverage

| Input / rule / transition / requirement | Cases |
| --- | --- |

Total: 0 cases (target: ≥ 35, brief §6.1).
