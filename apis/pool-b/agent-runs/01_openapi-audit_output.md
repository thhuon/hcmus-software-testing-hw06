# Sub-agent run – pool B, contract audit: OpenAPI elements of FR-08 checkout

Brief: [01_openapi-audit_brief.md](01_openapi-audit_brief.md). Model: claude-opus-5-5. Started 15:40 08/12/2026, finished 15:46 08/12/2026 (from the sub-agent transcript).
Written by `extract_subagent_run.py`: the commands and the report are copied from the transcript, not retyped.

## Tool calls of the sub-agent

1. `Bash: grep -n "^#" skills/shared-rules.md | head -40; grep -n "^#" skills/api-test-design/SKILL.md; grep -n "^#" skills/SOURCES.md; grep -n "^#" spec/openapi_audit.md; wc -l spec/eshop-openapi.yaml eshop-su`
2. `Bash: sed -n 1,32p skills/shared-rules.md; echo ----; sed -n 71,84p skills/api-test-design/SKILL.md; echo ----; cat skills/api-test-design/templates/contract-audit.md; echo ----; sed -n '29,$p' skills/SOURC`
3. `Bash: grep -n "^#" CLAUDE.md; awk '/^## Source of truth/,0' CLAUDE.md | head -60`
4. `Bash: cat -n spec/openapi_audit.md`
5. `Bash: cat -n spec/eshop-openapi.yaml`
6. `Bash: cat -n eshop-sut/api_specification.md`
7. `Bash: cat -n eshop-sut/README.md`
8. `Bash: ls *.pdf 2>/dev/null; f="EN.API Testing (Redesigned) — Requirements, Techniques, Examples.pdf"; ls "$f" ../*.pdf 2>/dev/null | head; pdftotext -f 24 -l 24 -layout "$f" - 2>&1 | head -60`
9. `Bash: f="EN.API Testing (Redesigned) — Requirements, Techniques, Examples.pdf"; for p in 10 11 12 13 22; do echo "=== p$p"; pdftotext -f $p -l $p -layout "$f" - | grep -v '^\s*$' | head -40; done`
10. `Bash: mkdir -p /tmp/claude-1000/s/535116457231/scratchpad/pool-b && ls /tmp/claude-1000/s/535116457231/scratchpad/pool-b`
11. `Write: /tmp/claude-1000/s/535116457231/scratchpad/pool-b/openapi_audit_section.md`
12. `Edit: /tmp/claude-1000/s/535116457231/scratchpad/pool-b/openapi_audit_section.md`
13. `Bash: cat /tmp/claude-1000/s/535116457231/scratchpad/pool-b/openapi_audit_section.md; awk -F'|' '/^\| [0-9]+ \|/{print $4}' /tmp/claude-1000/s/535116457231/scratchpad/pool-b/openapi_audit_section.md | sort `
14. `Bash: sed -n 26p /tmp/claude-1000/s/535116457231/scratchpad/pool-b/openapi_audit_section.md | cut -c 500-600`
15. `Bash: for n in $(seq 7 28); do c=$(sed -n ${n}p /tmp/claude-1000/s/535116457231/scratchpad/pool-b/openapi_audit_section.md | tr -cd ''' | wc -c); [ $((c%2)) -ne 0 ] && echo "line $n odd: $c"; done; echo don`
16. `Bash: sed -n 26p /tmp/claude-1000/s/535116457231/scratchpad/pool-b/openapi_audit_section.md | grep -oP ''[^']*'' | grep -nP '^' |[ ]'$'`

## Final report (verbatim)

---

## Pool B OpenAPI audit: draft written

I audited the pool B elements of `spec/eshop-openapi.yaml`: 22 elements, 11 VALID, 1 INVALID, 10 INCOMPLETE (labels are proposals). The draft is in `/tmp/claude-1000/s/535116457231/scratchpad/pool-b/openapi_audit_section.md`. Nothing else was created or edited, nothing was committed, and the system was not run.

The findings that most affect pool B's tests:
- **Row 15, the only INVALID:** `CartItem.quantity` `minimum: 1` cites [SRS] FR-06 l. 86 as its source, but that line is about the UI quantity box, not the API.
- **Row 9, `GET /api/cart`:** it uses an assumed `200` and an invented array-of-`CartItem` body. The project rule is `2XX` plus `x-spec-gap`. I put the label choice (INCOMPLETE or INVALID) to the student as a marker.
- **Row 2, checkout `x-spec-gap`:** item 4 says order reading is not specified, but [API] §4.4–4.5 l. 139–143 do give the endpoints. Only their response is missing. Two gaps are also missing: whether a missing address falls back to the profile address (FR-04 l. 64, [API] §2.2 l. 71), and whether a failed checkout leaves the cart unchanged.
- **Row 5, `shipping_address`:** it has no `x-risk`, although SEC-04 / FR-18 point to stored XSS and SEC-05 applies. This is the same kind of finding as §1 row 3.
- **Row 14, `CartItem.id`:** what this id refers to (product id or cart-line id) is not stated and not marked.
- **Missing elements (rows 10, 20, 21, 22):** the cart `401`, `GET /api/orders/my-orders`, `GET /api/orders/{id}` and the coupon-at-checkout gap. All four are called for by the decisions in §3.1.

One thing for you outside pool B's scope: pool C's support endpoints (`GET /api/products`, `/api/products/{id}`, `/api/categories`) use the same assumed-`200`-plus-assumed-body pattern as row 9. Pass it to the pool C audit.

### 1. Files opened
- `skills/shared-rules.md` §1 (lines 1–32)
- `skills/api-test-design/SKILL.md`, section "Contract (optional)" (lines 71–84)
- `skills/api-test-design/templates/contract-audit.md`
- `skills/SOURCES.md`, from "Source of truth by kind of fact" to the end of the file
- `CLAUDE.md`: I also listed its headings and printed it from "Source of truth" onward. The audit uses only "Source of truth" and "Selected APIs".
- `spec/openapi_audit.md` (whole file, read-only)
- `spec/eshop-openapi.yaml` (whole file, read-only)
- `eshop-sut/api_specification.md` and `eshop-sut/README.md` (whole files, with line numbers)
- The lecture PDF, pages 10, 11, 12, 13, 22 and 24 (text extracted with `pdftotext`)
- I also listed the headings of the skill files before reading their sections, and ran `ls` in week06 to find the PDF.

### 2. Content of the draft file

```
## 4. Pool B – FR-08 checkout

### 4.1 Elements

| # | Element (as generated) | Label (proposed) | Reason | Fix | Student |
| ---: | --- | --- | --- | --- | --- |
| 1 | `POST /api/checkout` operation: path, `operationId: checkout`, tag, `x-source`, `description` (yaml l. 100–109) | VALID | Path and method from [API] §4.3 l. 129–130; every sentence of the description copies [SRS] FR-08: logged-in only (l. 104 "Chỉ người dùng **đã đăng nhập** mới tiến hành thanh toán được"), total from the cart (l. 105), backend recomputes and rejects the client's `total_amount` (l. 107), cart emptied (l. 108). `pending` as the state of a new order is read from the FR-10 diagram (l. 145–149: `pending` is the first state, no transition leads into it); FR-10 has no sentence saying it, but the student's decision in §3.1 reads it the same way. Every `x-source` entry checked: [API] §4.3 l. 129–137, §4 header l. 112, FR-08 l. 102–108, FR-10 l. 141–162 | – | |
| 2 | `POST /api/checkout` `x-spec-gap`, 4 items (yaml l. 110–114) | INCOMPLETE | Items 1–3 are right: [API] §4.3 l. 129–137 gives only the body; FR-08 l. 102–108 says nothing about an empty cart; no rule for `shipping_address` (FR-18 l. 222 is about display only). Item 4 is misstated: [API] §4.4–4.5 l. 139–143 **do** give the order-reading endpoints. What is open is their response (whether it shows the stored total and the state). Missing items: a missing `shipping_address` may or may not fall back to the profile's default address (FR-04 l. 64, [API] §2.2 l. 71); [API] / [SRS] do not say whether a failed checkout leaves the cart unchanged. The coupon gap is row 22 | Proposed: item 4 → "- [API] §4.4–4.5 give the order-reading endpoints but no response: whether the order shows its stored `total_amount` and `status` is not specified."; add "- Whether a missing `shipping_address` falls back to the profile address (FR-04, [API] §2.2) is not specified." and "- Whether a failed checkout leaves the cart unchanged is not specified." | |
| 3 | `POST /api/checkout` `security: bearerAuth` (yaml l. 115–116) | VALID | [API] §4 l. 112 "Yêu cầu Header: `Authorization: Bearer <token>`"; [SRS] FR-08 l. 104 (logged-in only), FR-02 l. 43, SEC-02 l. 279 | – | |
| 4 | Request body `CheckoutRequest`: `total_amount` (number), `shipping_address` (string), no `required` list, `x-spec-gap` "Required fields are not stated", example (yaml l. 117–125, 447–457) | VALID | Fields and example copy [API] §4.3 l. 133–136; the `total_amount` description copies FR-08 l. 107 ("không chấp nhận giá trị `total_amount` do client gửi lên"); the required list is left open and marked, since [API] shows an example only. `x-source` checked: [API] §4.3, FR-08 l. 107, FR-18 l. 222 | – | |
| 5 | `CheckoutRequest.shipping_address`: description "displayed safely … a UI rule", no `x-risk` (yaml l. 453–455) | INCOMPLETE | FR-18 l. 222 and SEC-04 l. 281 are correctly cited. But a security requirement points to a risk here and no `x-risk` records it (same finding as §1 row 3). The address goes from this API to the admin order list (FR-18 l. 220–222): an HTML payload that is accepted and stored is a stored-XSS risk for the UI. The field is also written to the database (SEC-05 l. 282). API cases can only show that the value is accepted and read back as plain text | Proposed: add `x-risk: "SEC-04 / FR-18: the address is stored and shown in the admin order list; an HTML payload is a stored-XSS risk for the UI. SEC-05: stored by a DB query. API cases check it is stored and read back as plain text."` | |
| 6 | `2XX` response "Order created in state `pending` … cart is empty afterwards", `x-spec-gap` (yaml l. 127–129) | VALID | [API] §4.3 l. 129–137 gives no success response, so `2XX` + `x-spec-gap` is the rule for unspecified success codes (§3.4 "`2XX` is correct for unspecified codes"); the description copies FR-08 l. 107–108 and FR-10 l. 145–149 | – | |
| 7 | `401` response "Missing or invalid token", `x-source`, `x-assumption` 401 from [SLIDE] p. 24 (yaml l. 130–133) | INCOMPLETE | The token requirement is sourced ([API] §4 l. 112, FR-08 l. 104, SEC-02 l. 279). The code follows the project rule: [SLIDE] p. 24 "401 Unauthorized – missing / invalid auth", marked `x-assumption`. As in §1 row 5, the error body is unknown ([API] / [SRS] give none), and the element does not say so. No error schema is to be invented (§3.4) | Proposed: add `x-spec-gap: "Error body not specified in [API] / [SRS]; negative cases check the status and that no stack trace is returned."` | |
| 8 | `GET /api/cart` operation: `operationId: getCart`, tag Support, `x-source`, `security: bearerAuth` (yaml l. 316–322) | VALID | [API] §4.1 l. 114–115; header from [API] §4 l. 112 | – | |
| 9 | `GET /api/cart` `200` response, body `array` of `CartItem`, two `x-assumption`s ("200 from [SLIDE] p. 24", "an array of the items added") (yaml l. 323–333) | INCOMPLETE | [API] §4.1 l. 114–115 gives no response. The project rule for an unspecified success status is `2XX` (skill Contract "Unspecified success codes stay `2XX`"; `CLAUDE.md` › Source of truth: [SLIDE] p. 24 is the source for **error** codes only; §3.4). The rule for an unspecified response shape is `x-spec-gap` ("never fill a gap"). The file marks both values, so nothing is silent, but the wrong marker turns an invented array schema into something a schema case could check. The same file uses `2XX` + `x-spec-gap` for checkout and `POST /api/cart`. `[NEEDS_CONFIRMATION] label – options: INCOMPLETE (values are marked, wrong marker kind) / INVALID (the marked values break the success-status and response-shape rules) – recommended: INCOMPLETE` | Proposed: `'200'` → `'2XX'`; delete its `content` (array of `CartItem`) and both `x-assumption`s; add `x-spec-gap: "Exact status and body not specified in [API] §4.1 (also how an empty cart is shown)."` | |
| 10 | (missing) `401` on `GET /api/cart` and `POST /api/cart` | INCOMPLETE | [API] §4 l. 112 requires the header for the whole Cart & Orders section, and SEC-02 l. 279 requires a valid JWT. The checkout operation has a `401` but the cart operations do not. Decision §3.1: add it; no `400` for `quantity < 1` | Proposed: under `get` and `post` of `/api/cart` add `'401': { description: Missing or invalid token, x-source: "[API] §4; SEC-02", x-assumption: "Status 401 from [SLIDE] p. 24." }` | |
| 11 | `POST /api/cart` operation: `operationId: addToCart`, tag Support, `x-source`, `security`, request body `CartItem` with the [API] example (yaml l. 334–351) | VALID | Path, body fields and example copy [API] §4.2 l. 117–126; header from [API] §4 l. 112; FR-07 l. 93–100 in `x-source` is the cart rule (l. 96) | – | |
| 12 | `POST /api/cart` `2XX` response "adding the same product again increases the quantity", `x-spec-gap` (yaml l. 352–355) | VALID | [API] §4.2 gives no response; `2XX` + `x-spec-gap` per the rule; the description copies FR-07 l. 96 ("Thêm cùng một sản phẩm vào giỏ sẽ tăng số lượng, không tạo dòng mới") | – | |
| 13 | `CartItem` schema: `id` integer, `name` string, `price` number, `quantity` integer, no `required` list, `x-spec-gap` (required fields; client `price` / `name` trusted?) (yaml l. 459–473) | VALID | Field names and types match the [API] §4.2 example l. 121–126. The required list is left open and marked. The client-sent `price` is a real gap: FR-08 l. 107 rejects the client's `total_amount`, but [API] / [SRS] do not say where the cart price comes from. Decision §3.1: "light", no change. `x-source` [API] §4.2 checked | – | |
| 14 | `CartItem.id`: no description of what the id identifies (yaml l. 462–463) | INCOMPLETE | [API] §4.2 l. 122 shows `"id": 1` with no meaning. It reads as the product's id (FR-07 l. 96 "cùng một sản phẩm" needs a product identity; `GET /api/products/:id`, [API] §3.2 l. 84–85), but it could also be a cart-line id. The cart setup of every pool B case depends on it, and the file does not mark it | Proposed: append to the `CartItem` `x-spec-gap`: "`id` is not described: the product's id ([API] §3.2) or a cart-line id; FR-07 'cùng một sản phẩm' needs the product id." | |
| 15 | `CartItem.quantity` `minimum: 1` with `x-source: "[SRS] FR-06 (positive integer, at least 1)"` (yaml l. 468–471) | INVALID | The cited line does not support an API rule. FR-06 l. 86 is about the UI input box on the product page: "Có ô nhập **Số lượng** (chỉ nhận số nguyên dương, tối thiểu là 1)". [API] §4.2 l. 117–126 states no rule for the field, so the constraint is stated as sourced when it is not. Decision §3.1: change to `x-assumption`; no `400` for `quantity < 1` | Proposed: replace the `x-source` line with `x-assumption: "minimum 1 from [SRS] FR-06, a rule of the UI quantity box; [API] §4.2 states no rule; no error status is assumed for quantity < 1."` | |
| 16 | `POST /api/login` operation: tag Support, `operationId: login`, summary (user token for FR-08, admin token for FR-15), `x-source` (yaml l. 295–306) | VALID | Path, body and success code from [API] §1.2 l. 23–32; FR-02 l. 38–44 is the login rule. No error responses: support endpoint, no negative login case in pool B. The lockout (FR-02 l. 41–42) is handled in the execution step (§3.3) | – | |
| 17 | `LoginRequest`: `required: [email, password]`, `email` → `Email` (`format: email`), `password` string, `x-source: "[API] §1.2"` (yaml l. 426–434) | INCOMPLETE | Field names copy [API] §1.2 l. 24–31, but [API] states neither the required list nor the e-mail format. Both have a source in [SRS] that the element does not cite or mark: FR-02 l. 40 ("Người dùng nhập Email và Mật khẩu"), and FR-02 l. 44 / FR-01 l. 33 for the e-mail format (a UI `type="email"` rule). Low impact: a support endpoint used only with the seed accounts ([SRS] §1 l. 23–24) | Proposed: `x-source: "[API] §1.2; [SRS] FR-02"`; add `x-assumption: "Both fields required (FR-02: the user enters e-mail and password); e-mail format from FR-01 / FR-02, a UI rule."` | |
| 18 | `200` response `LoginResponse` (`required: [token, user]`, `user` object with `x-spec-gap`) (yaml l. 307–313, 436–445) | VALID | `200` is stated in [API] §1.2 l. 32; the `x-source` quote matches l. 32 verbatim ("Trả về chuỗi JWT `token` và thông tin `user`"); the unknown fields of `user` are marked `x-spec-gap` | – | |
| 19 | `components.securitySchemes.bearerAuth` (`http`, `bearer`, `bearerFormat: JWT`) (yaml l. 358–363) | VALID | [API] §2 l. 59 and §4 l. 112 (`Authorization: Bearer <token>`); FR-02 l. 43 (JWT sent in that header); SEC-02 l. 279 (valid JWT). Every `x-source` entry checked | – | |
| 20 | (missing) `GET /api/orders/my-orders` (support, read-back of the new order) | INCOMPLETE | The endpoint is in [API] §4.4 l. 139–140 (header l. 112). [SRS] FR-11 l. 166–167: a user sees only their own orders, shown with "Mã đơn, Ngày đặt, Tổng tiền, Trạng thái" (a UI list). Pool B needs it to read back the new order (state `pending`, recomputed total, FR-08 l. 107, FR-10). Decision §3.1: add it, not cancel ([API] §4.6) or admin status ([API] §6.2). No response is given. [NEEDS_CONFIRMATION] read-back fields – options: assert `total_amount` and `status` on the order as an [ASSUMPTION] based on FR-13 l. 183 (orders have `total_amount` and `status`) and FR-11 l. 167 / keep the whole response as a spec gap and read back by eye – recommended: the [ASSUMPTION] | Proposed: add `/api/orders/my-orders: get:` with tag Support, `x-source: "[API] §4.4; [SRS] FR-11"`, `security: bearerAuth`, `'2XX'` + `x-spec-gap: "Status and body not specified in [API] §4.4."`, `'401'` + `x-assumption: "Status 401 from [SLIDE] p. 24."` | |
| 21 | (missing) `GET /api/orders/{id}` (support, read-back of one order) | INCOMPLETE | The endpoint is in [API] §4.5 l. 142–143 (header l. 112); FR-11 l. 166 lets a user read only their own orders. The id type is not stated. The status for another user's order or an unknown id is not stated either, and the checkout response gives no order id (row 6), so the id must come from row 20. Decision §3.1: add as support | Proposed: add `/api/orders/{id}: get:` with path `id` (`x-assumption: "integer; [API] examples use numeric ids"`), tag Support, `x-source: "[API] §4.5; [SRS] FR-11"`, `security: bearerAuth`, `'2XX'` + `x-spec-gap: "Body, and status for another user's or an unknown order, not specified."`, `'401'` + `x-assumption: "[SLIDE] p. 24"` | |
| 22 | (missing) coupon at checkout, `x-spec-gap` of `POST /api/checkout` | INCOMPLETE | [SRS] FR-09 l. 112: "Tại bước Checkout, người dùng có thể nhập mã giảm giá", and FR-08 l. 107 requires the backend to recompute the total. But the [API] §4.3 body (l. 133–136) has no coupon field. [API] §5.1 l. 153–163 `POST /api/apply-coupon` only computes `discount_amount` / `final_amount` from a client-sent `total_amount` and `user_id`, and [API] / [SRS] do not say whether a coupon reaches the stored order total. Decision §3.1: new `x-spec-gap` | Proposed: add to the checkout `x-spec-gap`: "- [SRS] FR-09 lets the user enter a coupon at checkout and FR-08 requires the backend to recompute the total, but the [API] §4.3 body has no coupon field; whether a coupon changes the stored total is not specified." | |

Summary (pool B, proposed): 22 elements – 11 VALID, 1 INVALID, 10 INCOMPLETE.

### 4.2 Spec gaps that are audit findings (pool B)

| Gap | Where it matters |
| --- | --- |
| No success response of `POST /api/checkout` (status, order id, state of the new order), [API] §4.3 l. 129–137 | Schema case of checkout; positive cases can assert only `2XX` plus a read-back |
| No error status or body for checkout or the cart (only `401` is assumed, [SLIDE] p. 24) | Every negative case of pool B |
| Checkout with an empty cart: behaviour not stated (FR-08 l. 102–108); also a second checkout right after a successful one | Domain case "empty cart"; state-transition case (cart → empty → checkout again) |
| `shipping_address` rules: required, length, format, empty string; fallback to the profile's default address (FR-04 l. 64, [API] §2.2 l. 71) | Domain and boundary cases on `shipping_address`; security cases (HTML / SQL payload, SEC-04, SEC-05) |
| `total_amount` sent missing, zero, negative, non-numeric or different from the cart total: FR-08 l. 107 says it must not be accepted, but not whether the request is rejected or the value is ignored | Domain cases on `total_amount`; security case (price tampering): expected result = the order's total equals the cart total |
| Coupon at checkout: FR-09 l. 112 vs no coupon field in [API] §4.3 l. 133–136 | No checkout-with-coupon case can be written from [API] §4.3; any coupon expectation stays open |
| Order-reading responses ([API] §4.4–4.5 l. 139–143): fields not shown; FR-13 l. 183 names the order's `total_amount` and `status`, FR-11 l. 167 the displayed columns | Read-back of the new order (`pending`, recomputed total): the side-effect assertions of every positive case |
| `GET /api/cart` response ([API] §4.1 l. 114–115): shape, and how an empty cart is shown | Precondition check before checkout; the "cart is emptied" case (FR-08 l. 108) |
| Cart item: meaning of `id`; whether the server trusts the client's `price` / `name` ([API] §4.2 l. 121–126); no API rule for `quantity` (FR-06 l. 86 is UI) | Cart setup of every case; security case "cart price tampered, then checkout" (the recomputed total is only as trustworthy as the cart price) |
| No API to remove an item or empty the cart: [API] §4 lists only `GET` / `POST /api/cart`, though FR-07 l. 95–97 has +/- and delete buttons | Test isolation: a known cart state needs a successful checkout or a backend restart between cases |
| Whether a failed checkout leaves the cart unchanged | State-transition case "invalid checkout, cart still holds the items" |
| Reading another user's order, or an unknown id, via `GET /api/orders/:id` (FR-11 l. 166 forbids the first; no status given) | Read-back helper only; a BOLA case on orders would have no stated expected status |

### 4.3 Review comments of §3.1 and §3.3: how each is handled

| Comment | Row of §4.1 | Handling (proposed) |
| --- | --- | --- |
| §3.1 Order-reading endpoints missing | 20, 21 (and 2, item 4) | Add `GET /api/orders/my-orders` and `GET /api/orders/{id}` as support, with `2XX` + `x-spec-gap` and an assumed `401`; no cancel ([API] §4.6) or admin status ([API] §6.2). Item 4 of the checkout gap is reworded: the endpoints exist, their response is the gap |
| §3.1 Coupon at checkout | 22 | New item in the checkout `x-spec-gap`; no coupon field is added to `CheckoutRequest` |
| §3.1 Checkout negative responses | 2, 7 | Kept as `x-spec-gap` (empty cart, address rules, plus address fallback and the cart after a failed checkout); no `400` added; the `401` gets an error-body gap, no error schema (§3.4) |
| §3.1 Cart `401` | 10 | Add `401` (assumed, [SLIDE] p. 24) to `GET` and `POST /api/cart`; no `400` for `quantity < 1` |
| §3.1 `quantity: minimum: 1` cites FR-06 as `x-source` | 15 | `x-source` replaced by `x-assumption` (FR-06 is the UI quantity box) |
| §3.1 `CartItem` has no required fields | 13 (and 14) | No change (light); the client-sent `price` risk stays the existing `x-spec-gap`. Separate finding: the meaning of `id` is added to that gap (row 14) |
| §3.3 Login lockout (FR-02: 3 wrong passwords → 30 s) and the pool A reset changing a seed password | 16 | No spec change; handled by the test-data plan in `PLAN.md` (execution step). Pool B logs in with a correct password only for setup; a case that sends a wrong password must not use the account whose token the other cases use (agent judgement) |
| §3.3 `X-Student-Id` header in the spec | none (not a spec element) | No change: not part of the EShop contract; set by the collection pre-request script |
```

### 3. Markers raised
1. `[NEEDS_CONFIRMATION]`, §4.1 row 9 (`GET /api/cart` `200` response). Which label? The wrongly assumed `200` and body are marked, but with the wrong marker kind. Options: INCOMPLETE / INVALID. Recommended: INCOMPLETE.
2. `[NEEDS_CONFIRMATION]`, §4.1 row 20 (missing `GET /api/orders/my-orders`); also affects row 21 and the order-reading gap in §4.2. Can read-back cases assert `total_amount` and `status` on the order as an `[ASSUMPTION]`, based on [SRS] FR-13 l. 183 and FR-11 l. 167? Or does the whole response stay a spec gap, checked by eye? Recommended: the `[ASSUMPTION]`.

No `[BLOCKED]` items. The `[ASSUMPTION]` / `x-assumption` texts inside the Fix cells are proposed YAML content, not markers raised here.

### 4. Not verified
- Not verified: that the proposed YAML changes parse and every `$ref` resolves – the YAML was not to be edited, and no structural check was run on the proposals.
- Not verified: [SLIDE] p. 9 (read back side effects) and p. 19 (idempotency) – outside the allowed pages. The draft cites p. 9 only through the decision recorded in §3.1 and does not cite p. 19. The "second checkout" gap is agent judgement.
- Not verified: two IDE lint warnings on the draft file. MD041 (no top-level heading) is expected, since the file is one section of a larger document. MD038 (spaces in a code span, line 26 = row 20) looks like a false alarm: every row has a balanced number of backticks, and I found no code span that starts or ends with a space.

## Orchestrator review (orchestration-rules §7)

Written by the orchestrator after the run, not by the sub-agent.

| Item | Finding | Evidence | Action |
| --- | --- | --- | --- |
| Scope | The sub-agent wrote only its draft; `spec/`, `apis/` and the shared files are unchanged | Tool calls 10–16 write only to the scratchpad draft; `git status` showed only the untracked `agent-runs/` folders | None |
| Access | Only permitted files opened. `CLAUDE.md` was read from "Source of truth" to the end (more than the two named sections; the file is loaded for every agent anyway) | Tool calls 1–9 | None |
| Counts | 22 rows: 11 VALID, 1 INVALID, 10 INCOMPLETE, same as the draft's summary line | `awk` count of the Label column | None |
| Citations | Every citation that sets a label re-opened: [API] l. 23–32, 59, 112–143, 153–163; [SRS] l. 33, 40–44, 64, 86, 96, 102–108, 112, 141–162, 166–167, 183, 220–222, 279–282; [SLIDE] p. 24 (401 "missing / invalid auth"); YAML l. 100–133, 316–363, 426–473. All support their facts | `cat -n`, `pdftotext -f 24` | None |
| Row 2 | "Item 4 is misstated" overstates it: the generated item itself points to [API] §4.4–4.5 ("needs an order-reading endpoint, e.g. [API] §4.4–4.5", YAML l. 114); it is vague, not wrong | YAML l. 114 | Fixed by the orchestrator in the uncommitted draft: "Item 4 is vague: …" |
| Rows 9, 20 | Two `[NEEDS_CONFIRMATION]` markers (label of the assumed `200` of `GET /api/cart`; read-back fields of the order) | Draft rows 9, 20 | Turned into decisions for the student |
| Pool C | The sub-agent notes that pool C's support `GET`s use the same assumed `200` + assumed body as row 9 | Report, "outside pool B's scope" | Checked in the pool C review |
