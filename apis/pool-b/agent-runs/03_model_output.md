# Sub-agent run – pool B, Generate sub-step 1: input and output model

Brief: [03_model_brief.md](03_model_brief.md). Model: claude-opus-5-5. Started 16:45 08/12/2026, finished 16:50 08/12/2026 (from the sub-agent transcript).
Written by `extract_subagent_run.py`: the commands and the report are copied from the transcript, not retyped.

## Tool calls of the sub-agent

1. `Bash: grep -n "^#" skills/shared-rules.md | head -30; grep -n "^#\|Core rules" skills/api-test-design/SKILL.md; grep -n "^#" skills/SOURCES.md; grep -n "^#" CLAUDE.md`
2. `Bash: sed -n 5,32p skills/shared-rules.md; echo ----; sed -n 44,57p skills/api-test-design/SKILL.md; echo ----; sed -n 89,134p skills/api-test-design/SKILL.md | grep -n -i "auth" ; echo ---; sed -n 144,154p`
3. `Bash: cat -n eshop-sut/api_specification.md`
4. `Bash: cat -n eshop-sut/README.md`
5. `Bash: cat -n apis/pool-b/01_generation.md`
6. `Edit: /home/hg/source/software-testing/week06/apis/pool-b/01_generation.md`
7. `Edit: /home/hg/source/software-testing/week06/apis/pool-b/01_generation.md`
8. `Bash: awk '/^### 1.1/,/^### 1.2/' apis/pool-b/01_generation.md > /tmp/claude-1000/s/535116457231/scratchpad/s11.md 2>/dev/null || { mkdir -p /tmp/claude-1000/s/535116457231/scratchpad; awk '/^### 1.1/,/^###`
9. `Bash: cd /tmp/claude-1000/s/535116457231/scratchpad && awk -F'|' '/^\| /{print NF-2}' s11.md | uniq -c`
10. `Bash: cat /tmp/claude-1000/s/535116457231/scratchpad/s11.md`

## Final report (verbatim)

---

I filled §1.1 "Input and output model" of `/home/hg/source/software-testing/week06/apis/pool-b/01_generation.md` and changed nothing else in it: the header, the comment line and §1.2 onward are as they were. I wrote no test cases, made no commit, edited no other file, did not run the system and sent no request. The section has 12 input rows, 9 response rows, 9 state rows and 4 auth-transport rows, plus 6 UI-only rules and 18 open questions (12 `[NEEDS_CONFIRMATION]`, 6 `[ASSUMPTION]`, 0 `[BLOCKED]`). All rows of each table have the same number of columns. The header's "Open markers" counts are still 0; updating them is your job as orchestrator.

## 1. Files opened

- `skills/shared-rules.md`: only §1 (lines 5–32) read.
- `skills/api-test-design/SKILL.md`: only "Core rules" (l. 44–57), the "Auth" row of "Case format" and "Input and output model" (l. 144–154) read. Lines 89–134 were piped through `grep -i auth`, so the matching lines of the case format (the column header line and the Category, Auth and Request data rows) also reached me.
- `skills/SOURCES.md`: only "Source of truth by kind of fact" (l. 29 to end) read.
- `CLAUDE.md`: loaded automatically in full; I used only "Source of truth (student 08/12/2026)". I also printed l. 27–41 myself.
- `eshop-sut/api_specification.md`, whole file, with line numbers.
- `eshop-sut/README.md`, whole file, with line numbers.
- `apis/pool-b/01_generation.md`, read and edited.
- `/tmp/claude-1000/s/535116457231/scratchpad/s11.md`: my own copy of §1.1, written only to check it.

## 2. Exact text written into §1.1

(Copied in full from the file, between `### 1.1 Input and output model` and `### 1.2`.)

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

## 3. Markers raised

No `[BLOCKED]`. All locations are in `apis/pool-b/01_generation.md` › §1.1.

| # | Marker | Location | Question |
| --- | --- | --- | --- |
| OQ1 | `[NEEDS_CONFIRMATION]` | Open questions 1; Inputs › `total_amount` | When the client `total_amount` differs from the cart total: ignore it and store the recomputed total (recommended), or reject with 4xx? |
| OQ2 | `[NEEDS_CONFIRMATION]` | Open questions 2; Inputs › `total_amount` | Is `total_amount` required? What about a missing, non-numeric, zero or negative value? Recommended: not required, always ignored. |
| OQ3 | `[NEEDS_CONFIRMATION]` | Open questions 3; Inputs › Cart empty or not; Responses › invalid-request row | Checkout with an empty cart: reject with 4xx and create no order (recommended), or create an order with total 0? |
| OQ4 | `[NEEDS_CONFIRMATION]` | Open questions 4; Inputs › Cart items; State › stored total | Which unit price is used to recompute: the catalogue price (recommended) or the price the client sent to the cart? |
| OQ5 | `[NEEDS_CONFIRMATION]` | Open questions 5; Inputs › Cart items | Validation of cart items through the API. Recommended: it stays with FR-07, and pool B builds valid carts only. |
| OQ6 | `[NEEDS_CONFIRMATION]` | Open questions 6; Inputs › Coupon code, Other body fields; State › coupon use count | FR-09 l. 112 has a coupon at checkout, but [API] §4.3 has no field for it. Recommended: no coupon in the checkout cases. |
| OQ7 | `[NEEDS_CONFIRMATION]` | Open questions 7; Inputs › `shipping_address`, default shipping address | Is the address required, is there a length limit, and does a missing one fall back to the profile address? Recommended: required, no fallback. |
| OQ8 | `[NEEDS_CONFIRMATION]` | Open questions 8; Responses › checkout success | The success status and body are not specified. Recommended: assert the 2xx class only and check the result by read-back. |
| OQ9 | `[NEEDS_CONFIRMATION]` | Open questions 9; Inputs › `GET /api/orders/:id` `id`; State › stored shipping address | Where does the new order's id come from, and may fields other than `total_amount` / `status` be read back? Recommended: a fresh user per case, only the two decided fields. |
| OQ10 | `[NEEDS_CONFIRMATION]` | Open questions 10; State › cart emptied | What does an emptied cart look like in `GET /api/cart`? Recommended: assert "no items", with the shape named at the audit. |
| OQ11 | `[NEEDS_CONFIRMATION]` | Open questions 11; Auth transport › expired token | How to obtain an expired token: no token lifetime is stated. Recommended: keep the case, flagged. |
| OQ12 | `[NEEDS_CONFIRMATION]` | Open questions 12 | May an admin token place an order? Recommended: any valid token may. |
| — | `[NEEDS_CONFIRMATION] response not specified` | Responses › checkout success, `GET /api/cart`, `POST /api/cart`, `GET /api/orders/my-orders`, `GET /api/orders/:id` (own order) | [API] gives no response for these. |
| OQ13 | `[ASSUMPTION]` | Open questions 13; State › initial state | A new order starts in `pending`, taken from the FR-10 diagram (the only state with no incoming arrow). |
| OQ14 | `[ASSUMPTION]` | Open questions 14; Inputs › Cart items; State › stored total | Cart total = Σ (unit price × quantity), from the FR-07 column names. |
| OQ15 | `[ASSUMPTION]` | Open questions 15; Inputs › Cart owner; State › first and third rows | The cart and the new order belong to the token's user. |
| OQ16 | `[ASSUMPTION]` | Open questions 16; State › rejected checkout | A rejected checkout creates no order and leaves the cart unchanged (agent judgement). |
| OQ17 | `[ASSUMPTION]` | Open questions 17; Auth transport › second user | The second user is registered in setup with `POST /api/register`, because [SRS] §1 has only one user account. |
| OQ18 | `[ASSUMPTION]` | Open questions 18; Auth transport › samples | Malformed token sample `Bearer not-a-jwt`; forged token = the real token with one signature character changed. |
| — | `[ASSUMPTION]`, decided | Responses › `my-orders` and `:id`; last line of the section | The student's decision of 08/12/2026, cited and not raised again. |

## 4. Not verified

- Not verified: what the system actually does for any of the open questions (success status, response bodies, empty cart, `total_amount` handling, which price is used, coupon at checkout) – the brief forbids reading the code, `code-facts.md` and the OpenAPI file, and forbids running the system.
- Not verified: whether the forged and malformed token samples get past or fail the system's JWT parsing – the system was not run, and the signing algorithm and claim names are not in the sources.
- Not verified: the column count of the lecture's exact error codes – the lecture is not available to me, so I wrote no exact 4xx code, as instructed.
- Not verified: that §1.1 renders cleanly beyond the lint check – after my edit the IDE reported only two MD033 warnings, on the existing `#### 1.3.a <endpoint> – <inputs of this batch>` template line outside §1.1, which I left alone.

## Orchestrator review (orchestration-rules §7)

Written by the orchestrator after the run, not by the sub-agent.

| Item | Finding | Evidence | Action |
| --- | --- | --- | --- |
| Scope | Only §1.1 of `apis/pool-b/01_generation.md` changed (6 hunks, l. 24–99); header and other sections untouched | `git diff -U0 apis/pool-b/01_generation.md` | None |
| Access | Only permitted files opened: shared-rules §1, SKILL.md l. 44–57 and 89–134 (filtered), SOURCES.md, `CLAUDE.md` l. 27–41, [API], [SRS], the target file; no code, no `spec/` | Tool calls 1–10 | None |
| Report | Exact text of §1.1 copied in full; marker counts match the file (18 open questions: 12 `[NEEDS_CONFIRMATION]`, 6 `[ASSUMPTION]`, 0 `[BLOCKED]`) | Final report §2–3; count of the Open questions list | None |
| Citations | Every citation that sets a rule re-opened: [API] l. 11–32, 59–74, 112–147, 153–163, 179–182; [SRS] l. 21–24, 32–34, 43, 64, 86, 95–100, 102–108, 112, 120, 126, 141–162, 166–168, 176–179, 183, 222, 279–282. All support their facts | `cat -n` of both files | None |
| Inputs table | Two rows model support endpoints (`POST /api/login` body, `GET /api/orders/:id` path id) although the brief asked for the inputs of `POST /api/checkout`; both are marked setup / read-back and add no class | §1.1 Inputs, last two rows | None (kept; the class table will give them no classes) |
| Header | Open-marker counts left at 0 by the sub-agent, as the brief asked | Header row "Open markers" | Updated by the orchestrator: `[BLOCKED]` 0 · `[NEEDS_CONFIRMATION]` 12 · `[ASSUMPTION]` 6 |
| Self-verification | No cases, so `check_cases.py` was not run (skill: "no cases – not run") | – | None |
