# Pool C – FR-15 Product management: AI-generated test cases

<!-- Generate step of api-test-design. One sub-step per prompt, one commit per sub-step, saved as generated.
     The AI gets the test basis only. The audit never edits this file.
     Case tables use the fixed case format of the skill (SKILL.md › Case format). -->

| Item | Value |
| --- | --- |
| Endpoint(s) | `POST /api/products`, `PUT /api/products/:id`, `DELETE /api/products/:id` ([API] §3.3). Support for setup and read-back: `POST /api/login` ([API] §1.2), `GET /api/products`, `GET /api/products/:id` ([API] §3.1–3.2), `GET /api/categories` ([API] §3.4) |
| Test basis given to the AI | [API] `eshop-sut/api_specification.md` §1.2, §3.1–3.4; [SRS] `eshop-sut/README.md` §1 (seed accounts), FR-05, FR-06 (read-back), FR-12 (admin access), FR-14 (categories), FR-15, SEC-01–SEC-07; source-of-truth rules in `CLAUDE.md` › Source of truth; the student's decisions on the open questions |
| Not given to the AI | Backend code (`eshop-sut/backend/`), `code-facts.md`, earlier bug reports (HW02–HW05 issues), `spec/eshop-openapi.yaml` and its audit |
| AI tool | Claude Code (claude-opus-5-5): orchestrator + one sub-agent per sub-step or batch; briefs and outputs in `agent-runs/` |
| Cases generated | 0 (target: ≥ 35, brief §6.1) |
| Open markers | `[BLOCKED]` 0 · `[NEEDS_CONFIRMATION]` 0 open (10 raised in §1.1 and 4 in §1.2, all decided by the student on 08–09/12/2026: `02_audit.md` §2) · `[ASSUMPTION]` 0 open (13 raised in §1.1 and 1 in §1.2, all accepted: `02_audit.md` §2) |

## 0. Conventions shared by the case batches (orchestrator, 09/12/2026)

Kept by the orchestrator, like the header. Every case batch of sections 1.3–4 uses them, so that the batches agree. Every status code here is an `[ASSUMPTION]` for the student's audit (`CLAUDE.md` › Source of truth, decision 1). Decisions are cited as `02_audit.md` §2 (§1.1 Qn) or (§1.2 Qn), after the table they belong to.

**Accounts** ([SRS] §1 l. 23–24; §1.1 Q17, Q19). Tokens from `POST /api/login` ([API] §1.2 l. 23–32), sent as `Authorization: Bearer <token>`. Every login uses the right password: no case may lock an account ([SRS] FR-02 l. 42).

| Account | `email` | Password | Used for |
| --- | --- | --- | --- |
| admin | `admin@eshop.com` | `Admin123!` | Every call that must pass the admin check, and every setup that creates a product |
| user | `test@eshop.com` | `Test1234!` | The non-admin token class only |

**Test data** (§1.1 Q3, Q22; §1.2 Q1, Q5).

- `<category id>` = the first id returned by `GET /api/categories` ([API] §3.4 l. 103); "not in the list" = the largest id returned + 1000.
- Every product a case creates gets a unique name and description with the run prefix: `name` = `HW06-C <case ID> <run id>`, `description` = `HW06-C <case ID> desc <run id>` (names need not be unique, §1.1 Q14, so the prefix is what makes the search read-back exact).
- **Default valid body** of POST and PUT: `{"name": "HW06-C <case ID> <run id>", "price": 100000, "description": "HW06-C <case ID> desc <run id>", "imageUrl": "http://example.com/hw06-c.png", "category_id": <category id>}` ([API] §3.3 l. 93–99). A case changes one field only.
- **Setup product** (PUT, DELETE and read-back cases): created with the admin token and the default valid body, name `HW06-C <case ID> setup <run id>`; its id is found with `GET /api/products?search=<that name>` (§1.1 Q3). A case that checks "other products unchanged" creates a second one, `… setup2 …`.
- Never-existed id: `999999999` (§1.2 Q5). Deleted id: the setup product's id after `DELETE /api/products/:id`.

**Status codes for rejections.** Only [SLIDE] p. 24 gives codes. It reads, verbatim: "400 Bad Request – malformed / invalid input", "401 Unauthorized – missing / invalid auth", "403 Forbidden – authenticated, not allowed (RBAC/BOLA)", "404 Not Found – resource does not exist". Mapping (orchestrator judgement):

| Rejection | Expected status | Flag of the case |
| --- | --- | --- |
| Invalid body: not valid JSON; `name` missing, `null`, a number, empty, whitespace only, 256 characters; `price` missing, `null`, `""`, `"abc"`, `"100000"`, 0, negative; `category_id` missing, `null`, `""`, a numeric string; `description` or `imageUrl` a number (§1.1 Q7, Q11; §1.2 Q2, Q3) | `400` | `[ASSUMPTION] 400 – based on [SLIDE] p. 24 "malformed / invalid input"` |
| `category_id` not in `GET /api/categories` (student, 08/12/2026: `spec/openapi_audit.md` §5.4 decision 4) | `400` | `[ASSUMPTION] 400 – based on [SLIDE] p. 24 "invalid input"` |
| Path `id` not numeric, fractional, or ≤ 0 (§1.1 Q4, Q5) | `400` | `[ASSUMPTION] 400 – based on [SLIDE] p. 24 "malformed / invalid input"; 404 is the alternative` |
| No token; malformed, forged or expired token | `401` | `[ASSUMPTION] 401 – based on [SLIDE] p. 24 "missing / invalid auth"` |
| Valid token without `role = 'admin'` | `403` | `[ASSUMPTION] 403 – based on [SLIDE] p. 24 "authenticated, not allowed (RBAC/BOLA)"` |
| PUT or DELETE on an id that never existed or was deleted (§1.1 Q4) | `404` | `[ASSUMPTION] 404 – based on [SLIDE] p. 24 "resource does not exist"` |
| An extra body field; `description` / `imageUrl` missing, empty, `null` or not a URL (§1.1 Q12, Q13, Q15; §1.2 Q3) | as without it: `2xx` | none |
| Success of POST, PUT, DELETE (§1.1 Q1) | `2xx` | none (a class, not a code) |
| PUT with one field left out (§1.1 Q6) | `2xx` | `[NEEDS_CONFIRMATION] full replacement or partial update – kept open by the student (§1.1 Q6)` |

**Category of a case** (coverage checklist of the skill):

- valid classes, also an ignored extra field: `Happy path`;
- body errors and malformed path ids: `Validation & bad input`;
- credential and role classes: `AuthN / AuthZ`;
- an id that never existed or was deleted, a second delete: `State & data errors`.

**Expected assertions** (forms of the skill). The response bodies are not specified. The read-back checks the request's field names with the values sent; by decision §1.1 Q2 **each case with such a check carries the Flag** `[ASSUMPTION] read-back field names name, price, description, imageUrl, category_id – based on [API] §3.3 l. 94–98; 02_audit.md §2 (§1.1 Q2)` (after the status marker, separated by `; `, when the case has one).

| Case | Assertions | Source |
| --- | --- | --- |
| POST success | `read-back: GET /api/products?search=<name> → some body[*].name == "<name>"`<br>`read-back: GET /api/products?search=<name> → some body[*].price == <price>`<br>`read-back: GET /api/products?search=<name> → some body[*].category_id == <category id>` | [SRS] FR-15 l. 193; [API] §3.1 l. 82 |
| PUT success | `read-back: GET /api/products/:id → body.<field> == <value sent>` for each field sent; a second setup product: `read-back: GET /api/products/:id → body.name == "<setup2 name>"` (only in the case that targets [SRS] FR-15 l. 198) | [SRS] FR-15 l. 193, 198; [API] §3.2 l. 85 |
| DELETE success | `read-back: GET /api/products?search=<setup name> → none body[*].name == "<setup name>"` | [SRS] FR-15 l. 193 |
| POST rejection | `no internal detail`<br>`read-back: GET /api/products → none body[*].description == "<description sent>"` | [OWASP-API] API8; `02_audit.md` §2 (§1.1 Q21) |
| PUT rejection | `no internal detail`<br>`read-back: GET /api/products/:id → body.name == "<setup name>"` | [OWASP-API] API8; `02_audit.md` §2 (§1.1 Q21) |
| DELETE rejection | `no internal detail`<br>`read-back: GET /api/products?search=<setup name> → some body[*].name == "<setup name>"` | [OWASP-API] API8; `02_audit.md` §2 (§1.1 Q21) |

- The 1-character name (§1.2 Q4): the POST case asserts the status only (plus `no internal detail`); the PUT case reads it back with `GET /api/products/:id`.
- **Source** always holds at least one code in brackets, for example `[SRS] FR-15 l. 195; 02_audit.md §2 (§1.1 Q7)`.
- **A decision of the student is cited by its question**, never with the words "assumption" or "spec gap" outside the Flag: those words make `check_cases.py` ask for a marker.
- **IDs:** `C-001`, `C-002` … in one sequence across all batches.

## 1. Model and domain partitions

### 1.1 Input and output model

<!-- Sub-step 1. No cases. Reviewed by the human before 1.2. -->

| Endpoint | Input | Where (path / query / header / body / state) | Type and rules | Source |
| --- | --- | --- | --- | --- |
| `POST /api/products` | Credential (role in the caller's token) | header | JWT. Must be valid ("Token JWT hợp lệ") and carry `role = 'admin'` ("`role = 'admin'` trong Token"). The role check reads the role in the token, "không chỉ kiểm tra sự tồn tại của Token". States used later: none, admin token, non-admin token, malformed, forged, expired. Transport: Auth transport table | [SRS] FR-12 l. 176–179; SEC-02 l. 279; SEC-03 l. 280; [API] §3.3 l. 87 ("Dành cho Admin") |
| `POST /api/products` | `name` | body | String (example `"Tên sản phẩm"`). Required and not empty; at most 255 characters: "Tên sản phẩm: bắt buộc, tối đa 255 ký tự" | [API] §3.3 l. 94; [SRS] FR-15 l. 195; not empty: student decision 1 (08/12/2026), by analogy with [SRS] FR-14 l. 189 and FR-16 l. 208 |
| `POST /api/products` | `price` | body | Number (example `100000`). Required, positive: "Giá: bắt buộc, phải là số **dương** (> 0)". No upper limit, no integer-only rule and no rule on numeric strings stated (Open questions) | [API] §3.3 l. 95; [SRS] FR-15 l. 196 |
| `POST /api/products` | `description` | body | String (example `"Mô tả"`). Optional. No length or content rule stated | [API] §3.3 l. 96; optional: student decision 2 ([SRS] FR-15 l. 195–197 lists only name, price and category as required) |
| `POST /api/products` | `imageUrl` | body | String (example `"http://..."`). Optional. No format or length rule stated (Open questions) | [API] §3.3 l. 97; optional: student decision 2 |
| `POST /api/products` | `category_id` | body | Integer (example `1`). Required, chosen from the existing list: "Danh mục: bắt buộc, phải chọn từ danh sách có sẵn". The list is what `GET /api/categories` returns. A value that is not in that list is invalid input | [API] §3.3 l. 98, §3.4 l. 103; [SRS] FR-15 l. 197; FR-14 l. 188; student decision 4 |
| `POST /api/products` | Category list | state | Which `category_id` values exist at call time, read with `GET /api/categories`. [SRS] names no seed categories | [API] §3.4 l. 103; [SRS] FR-14 l. 188; [SRS] §1 l. 21–24 (accounts only) |
| `POST /api/products` | `name`, `description`, `imageUrl` as database input | body | User input that reaches the database: "Truy vấn CSDL phải dùng Parameterized Query, không nối chuỗi trực tiếp" | [SRS] SEC-05 l. 282 |
| `PUT /api/products/:id` | Credential (role in the caller's token) | header | Same rule as `POST /api/products`: valid JWT with `role = 'admin'` | [SRS] FR-12 l. 176–179; SEC-02 l. 279; SEC-03 l. 280; [API] §3.3 l. 87 |
| `PUT /api/products/:id` | `id` | path | Product id. Type not stated: `[ASSUMPTION] positive integer – reason: [API] shows only ":id" – based on: the numeric ids in the [API] examples (`"id": 1` l. 21, `"category_id": 1` l. 98)`. Names the product to edit ("Sửa") | [API] §3.3 l. 89; [SRS] FR-15 l. 193 |
| `PUT /api/products/:id` | Product with this `id` | state | Exists / never existed / was deleted earlier. Only an existing product can be edited; the outcome for the other two states is not stated (Open questions) | [SRS] FR-15 l. 193 |
| `PUT /api/products/:id` | `name`, `price`, `description`, `imageUrl`, `category_id` | body | Same body as POST ("Body khi Thêm/Sửa"). The input constraints of FR-15 l. 194–197 are listed for product CRUD, which includes "Sửa" (l. 193), so they apply to the values PUT carries: `name` not empty and ≤ 255 characters, `price` > 0, `category_id` from the list. **No required list for PUT**: full replacement or partial update is not stated (student decision 3) | [API] §3.3 l. 91–100; [SRS] FR-15 l. 193–197; decisions 1, 2, 4; decision 3 |
| `PUT /api/products/:id` | Category list | state | As for POST | [API] §3.4 l. 103; [SRS] FR-15 l. 197 |
| `PUT /api/products/:id` | `name`, `description`, `imageUrl` as database input | body | As for POST | [SRS] SEC-05 l. 282 |
| `DELETE /api/products/:id` | Credential (role in the caller's token) | header | Same rule as `POST /api/products`: valid JWT with `role = 'admin'` | [SRS] FR-12 l. 176–179; SEC-02 l. 279; SEC-03 l. 280; [API] §3.3 l. 87 |
| `DELETE /api/products/:id` | `id` | path | Product id; same type assumption as PUT. Names the product to delete ("Xóa") | [API] §3.3 l. 90; [SRS] FR-15 l. 193 |
| `DELETE /api/products/:id` | Product with this `id` | state | Exists / never existed / already deleted. The outcome for the last two states is not stated (Open questions) | [SRS] FR-15 l. 193 |
| `DELETE /api/products/:id` | Body | body | None: [API] gives a body only "khi Thêm/Sửa" | [API] §3.3 l. 91 |

SEC-01 (passwords), SEC-06 (profile `role` field) and SEC-07 (OTP) do not concern these three endpoints ([SRS] l. 278, 283, 284). SEC-04 (escaping on display) is a UI-only rule (list below).

| Endpoint | Documented response | Status | Body | Source |
| --- | --- | --- | --- | --- |
| `POST /api/login` (setup) | Login succeeds | 200 | JWT string `token` and `user` object ("Trả về chuỗi JWT `token` và thông tin `user`"); fields of `user` not stated | [API] §1.2 l. 23–32 |
| `POST /api/products` | Product added | `[NEEDS_CONFIRMATION] response not specified` (2xx) | `[NEEDS_CONFIRMATION] response not specified` | [API] §3.3 l. 88 (no response given); [SRS] FR-15 l. 193 |
| `PUT /api/products/:id` | Product updated | `[NEEDS_CONFIRMATION] response not specified` (2xx) | `[NEEDS_CONFIRMATION] response not specified` | [API] §3.3 l. 89 (no response given); [SRS] FR-15 l. 193 |
| `DELETE /api/products/:id` | Product deleted | `[NEEDS_CONFIRMATION] response not specified` (2xx) | `[NEEDS_CONFIRMATION] response not specified` | [API] §3.3 l. 90 (no response given); [SRS] FR-15 l. 193 |
| `POST /api/products`, `PUT /api/products/:id` | Body breaks a rule of FR-15 (`name` empty or > 255 characters, `price` ≤ 0 or missing on POST, `category_id` missing on POST or not in the list) | 4xx – exact code per the project rule, decided when cases are written | `[NEEDS_CONFIRMATION] response not specified` | [SRS] FR-15 l. 195–197; decisions 1, 4; `CLAUDE.md` › Source of truth |
| `POST`, `PUT`, `DELETE /api/products…` | No token, or a token that is not a valid JWT (malformed, forged, expired) | 4xx – exact code per the project rule, decided when cases are written | `[NEEDS_CONFIRMATION] response not specified` | [SRS] FR-12 l. 177–178; SEC-02 l. 279 |
| `POST`, `PUT`, `DELETE /api/products…` | Valid token without `role = 'admin'` | 4xx – exact code per the project rule, decided when cases are written | `[NEEDS_CONFIRMATION] response not specified` | [SRS] FR-12 l. 179; SEC-03 l. 280 |
| `PUT /api/products/:id`, `DELETE /api/products/:id` | `id` of a product that never existed or was deleted | `[NEEDS_CONFIRMATION] response not specified` (Open questions) | `[NEEDS_CONFIRMATION] response not specified` | Neither [API] §3.3 l. 87–100 nor [SRS] FR-15 l. 191–198 states it |
| `GET /api/products` (read-back) | Product list; optional `?search=keyword` searches by name | `[NEEDS_CONFIRMATION] response not specified` | `[NEEDS_CONFIRMATION] response not specified`. The UI shows per product: "Ảnh", "Tên sản phẩm", "Giá" ([SRS] FR-05 l. 76) | [API] §3.1 l. 80–82 |
| `GET /api/products/:id` (read-back) | One product | `[NEEDS_CONFIRMATION] response not specified` | `[NEEDS_CONFIRMATION] response not specified`. The UI shows "Ảnh lớn, Tên, Giá, Mô tả, Danh mục" ([SRS] FR-06 l. 85) | [API] §3.2 l. 84–85 |
| `GET /api/categories` (setup) | Category list | `[NEEDS_CONFIRMATION] response not specified` | `[NEEDS_CONFIRMATION] response not specified` | [API] §3.4 l. 102–103 |

| Endpoint | State read or changed | Side effect to read back | Read-back request |
| --- | --- | --- | --- |
| `POST /api/products` | Product list: one product added ("Thêm", [SRS] FR-15 l. 193). Category list: read only ([SRS] FR-15 l. 197) | The new product is listed and shows the values sent ([API] §3.3 l. 94–98). Field names of the read-back are not specified (Open questions) | `GET /api/products?search=<unique name>` ([API] §3.1 l. 82); `GET /api/products/:id` with the new id ([API] §3.2 l. 85) |
| `POST /api/products` (rejected) | Product list: unchanged. `[ASSUMPTION] a rejected request stores nothing – reason: the values break FR-15 l. 195–197 – based on: agent judgement` | No product with the sent name appears | `GET /api/products?search=<sent name>` ([API] §3.1 l. 82) |
| `PUT /api/products/:id` | The product with `id`: its fields take the values sent ("Sửa", [SRS] FR-15 l. 193) | `GET` of that id shows the new values; what is kept for fields not sent depends on decision 3 (open) | `GET /api/products/:id` ([API] §3.2 l. 85) |
| `PUT /api/products/:id` | Other products: unchanged, "Khi Sửa một sản phẩm, chỉ sản phẩm đó bị thay đổi — các sản phẩm khác giữ nguyên" ([SRS] FR-15 l. 198) | A second product created in setup keeps all its values | `GET /api/products/:id` of the second product; `GET /api/products` ([API] §3.1–3.2 l. 81, 85) |
| `PUT /api/products/:id` (rejected) | The product with `id`: unchanged. `[ASSUMPTION] a rejected request changes nothing – reason: the values break FR-15 l. 195–197 or the caller is not admin (FR-12 l. 177–179) – based on: agent judgement` | `GET` of that id shows the values from before the call | `GET /api/products/:id` ([API] §3.2 l. 85) |
| `DELETE /api/products/:id` | Product list: the product with `id` removed ("Xóa", [SRS] FR-15 l. 193); the id moves to the state "deleted", an input of later PUT / DELETE calls | The product is no longer listed; `GET` of its id no longer returns it (response not specified, Open questions) | `GET /api/products?search=<its name>`; `GET /api/products/:id` ([API] §3.1–3.2 l. 82, 85) |
| `DELETE /api/products/:id` | Other products: unchanged. `[ASSUMPTION] other products stay unchanged on delete – reason: [SRS] FR-15 l. 198 states it for "Sửa" only – based on: [SRS] FR-15 l. 198` | A second product created in setup is still listed with its values | `GET /api/products/:id` of the second product ([API] §3.2 l. 85) |
| `DELETE /api/products/:id` (rejected) | The product with `id`: still present. `[ASSUMPTION] a rejected request changes nothing – reason: the caller is not admin (FR-12 l. 177–179) – based on: agent judgement` | The product is still listed with its values | `GET /api/products/:id` ([API] §3.2 l. 85) |
| All three | Shared data: every case reads and changes the same product list. [SRS] §1 l. 21–24 lists accounts only, no seed products or categories. `[ASSUMPTION] each case creates the product it needs in setup (POST /api/products with the admin token, category_id read from GET /api/categories) – reason: no seed product is documented – based on: [API] §3.3 l. 88, §3.4 l. 103` | – | `GET /api/categories` ([API] §3.4 l. 103) |

| Endpoint | Auth transport (header, scheme) | Sample malformed / forged token | How an expired token is obtained | Source / marker |
| --- | --- | --- | --- | --- |
| `POST /api/products` | `[ASSUMPTION] Authorization: Bearer <token> – reason: [API] §3.3 l. 87–100 shows no header, while [SRS] FR-12 l. 177–179 requires a valid JWT with role = 'admin' – based on: [SRS] FR-02 l. 43 ("gửi kèm tất cả các yêu cầu có xác thực qua header Authorization: Bearer <token>"), [API] §2 l. 59, §4 l. 112, §5.2 l. 167, §6 l. 173` | Malformed: `Authorization: Bearer not-a-jwt` (not three dot-separated parts). Forged: the non-admin token with its payload's `role` changed to `"admin"` and re-encoded, original signature kept (signature no longer matches). `[ASSUMPTION] these two samples – reason: the sources give no sample – based on: agent judgement; claim name role from [SRS] FR-12 l. 179, SEC-03 l. 280` | `[NEEDS_CONFIRMATION] how to obtain an expired token` (Open questions) | Token from `POST /api/login`, field `token` ([API] §1.2 l. 32) |
| `PUT /api/products/:id` | Same `[ASSUMPTION]` as `POST /api/products` (same sources) | Same samples as `POST /api/products` | `[NEEDS_CONFIRMATION] how to obtain an expired token` | [API] §3.3 l. 87, 89; [SRS] FR-12 l. 177–179 |
| `DELETE /api/products/:id` | Same `[ASSUMPTION]` as `POST /api/products` (same sources) | Same samples as `POST /api/products` | `[NEEDS_CONFIRMATION] how to obtain an expired token` | [API] §3.3 l. 87, 90; [SRS] FR-12 l. 177–179 |

Accounts for the credential ([SRS] §1 l. 21–24):

- Admin token: `admin@eshop.com` / `Admin123!` ([SRS] §1 l. 23), via `POST /api/login` ([API] §1.2 l. 24–32).
- Non-admin token: `test@eshop.com` / `Test1234!` ([SRS] §1 l. 24). `[ASSUMPTION] this account's role is not 'admin' – reason: [SRS] calls it "User test" without stating its role – based on: [SRS] §1 l. 23–24`.
- Setup must log in with the right passwords only: "Nếu đăng nhập sai từ **3 lần trở lên** liên tiếp, tài khoản bị tạm khóa **30 giây**" ([SRS] FR-02 l. 42).

UI-only rules (not testable through the API):

- Category chosen from a list on screen: "phải chọn từ danh sách có sẵn" ([SRS] FR-15 l. 197). Through the API only the value check remains (`category_id` in `GET /api/categories`, decision 4).
- The Admin module itself (Web Admin screens) is only for `role = 'admin'` ([SRS] FR-12 l. 176); the API part is l. 177–179.
- Product grid on the home page; per product "**Ảnh** (tỷ lệ chuẩn, có alt text mô tả), **Tên sản phẩm**, **Giá** (đơn vị: ₫, định dạng phân cách hàng nghìn)" ([SRS] FR-05 l. 75–76).
- The search keyword "phải được **hiển thị an toàn** (không render HTML)"; loading state; empty state; exactly one `<h1>` ([SRS] FR-05 l. 77–81).
- Product detail screen: "Ảnh lớn, Tên, Giá, Mô tả, Danh mục"; quantity box (positive integer, minimum 1); "Thêm vào giỏ hàng" with toast or badge ([SRS] FR-06 l. 85–87).
- Escaping of user data on display, no direct `innerHTML` ([SRS] SEC-04 l. 281): a product `name` or `description` with HTML can be stored through the API, but whether it is escaped is seen only in the UI.

Open questions (each with its marker):

- `[NEEDS_CONFIRMATION] success status of POST, PUT and DELETE /api/products – [API] §3.3 l. 87–100 gives no response – options: assert the class 2xx / assert an exact code – recommended: 2xx class (skills/SOURCES.md: success status not given → 2xx + marker)`
- `[NEEDS_CONFIRMATION] response shape of POST, PUT, DELETE /api/products and of the read-backs GET /api/products, GET /api/products/:id, GET /api/categories – [API] §3.1–3.4 l. 80–106 give none – options: assert no body field / assert the field names of the request body (name, price, description, imageUrl, category_id) on the read-back – recommended: the read-back checks the request field names of [API] §3.3 l. 94–98, each such check flagged with this marker`
- `[NEEDS_CONFIRMATION] how a case gets the id of the product it created – the POST response is not specified – options: id from the POST response / search GET /api/products?search=<unique name> ([API] §3.1 l. 82) – recommended: search by a unique name, which does not depend on the unspecified response`
- `[NEEDS_CONFIRMATION] outcome of PUT or DELETE on an id that never existed, on an already deleted id, and on a non-numeric id – neither [API] §3.3 nor [SRS] FR-15 l. 191–198 states it – options: rejected with 4xx / accepted as a no-op with 2xx – recommended: rejected with 4xx (exact code per the project rule, decided when cases are written)`
- `[ASSUMPTION] path id is a positive integer – reason: [API] §3.3 l. 89–90 show only ":id" – based on: the numeric ids in the [API] examples (`"id": 1` l. 21, `"category_id": 1` l. 98)`
- `[NEEDS_CONFIRMATION] PUT is a full replacement or a partial update – kept open by the student's decision 3 (08/12/2026); no required list for PUT – options: full replacement (fields not sent are rejected or cleared) / partial update (fields not sent keep their values) – recommended: PUT cases send the full body unless a case targets a missing field; such cases carry this marker`
- `[NEEDS_CONFIRMATION] whether a name of only spaces counts as empty – decision 1 reads "bắt buộc" as not empty, but [SRS] FR-15 l. 195 does not say whether whitespace is trimmed – options: rejected as empty / accepted – recommended: rejected as empty, by analogy with "không được để trống" ([SRS] FR-14 l. 189)`
- `[ASSUMPTION] the 255 limit counts characters, Vietnamese letters with diacritics as one character each – reason: "tối đa 255 ký tự" says characters, not bytes – based on: [SRS] FR-15 l. 195`
- `[NEEDS_CONFIRMATION] whether price may have a fractional part (e.g. 0.5) – [SRS] FR-15 l. 196 says only "số dương (> 0)"; the example 100000 ([API] §3.3 l. 95) and the ₫ display ([SRS] FR-05 l. 76) suggest whole numbers – options: accepted / rejected – recommended: accepted, since FR-15 states no integer rule`
- `[ASSUMPTION] price has no upper limit – reason: [SRS] FR-15 l. 196 states only the lower bound – based on: [SRS] FR-15 l. 196`
- `[NEEDS_CONFIRMATION] numeric fields sent as JSON strings (price "100000", category_id "1") – [API] §3.3 l. 95, 98 show JSON numbers, no rule says whether strings are converted – options: rejected / converted and accepted – recommended: rejected, as the documented type is a number`
- `[ASSUMPTION] imageUrl has no format or length rule – reason: [SRS] FR-15 l. 195–197 give none and decision 2 makes it optional – based on: [API] §3.3 l. 97`
- `[ASSUMPTION] description has no length rule – reason: [SRS] FR-15 l. 195–197 give none and decision 2 makes it optional – based on: [API] §3.3 l. 96`
- `[ASSUMPTION] product names need not be unique – reason: [SRS] FR-15 l. 195 states no uniqueness, unlike coupon code ("duy nhất", FR-17 l. 216) – based on: [SRS] FR-15 l. 195`
- `[NEEDS_CONFIRMATION] body fields not in [API] §3.3 l. 93–99 (for example "id") – no source says whether they are ignored or rejected – options: ignored and not stored / rejected – recommended: ignored and not stored; a case that sends one says so in its Target`
- `[NEEDS_CONFIRMATION] how to obtain an expired token – neither [API] §1.2 l. 32 nor [SRS] FR-02 l. 43 states the token lifetime or how a token expires – options: write the expired-token cases now and settle how to get the token in the audit step, when the code may be read / leave the expired-token cases [BLOCKED] – recommended: write them now with Auth "expired token" and settle it in the audit step`
- `[ASSUMPTION] Authorization: Bearer <token> on POST, PUT, DELETE /api/products – reason: [API] §3.3 l. 87–100 shows no header, [SRS] FR-12 l. 177–179 requires a valid admin JWT – based on: [SRS] FR-02 l. 43; [API] §2 l. 59, §4 l. 112, §5.2 l. 167, §6 l. 173`
- `[ASSUMPTION] GET /api/products, GET /api/products/:id and GET /api/categories are read without a token – reason: [API] §3.1, §3.2, §3.4 l. 80–103 show no header, and FR-12 l. 177 names only POST/PUT/DELETE of products and categories – based on: [API] §3.1–3.4; [SRS] FR-12 l. 177; FR-05 l. 75`
- `[ASSUMPTION] test@eshop.com is not an admin – reason: [SRS] §1 l. 24 calls it "User test" without its role – based on: [SRS] §1 l. 23–24`
- `[ASSUMPTION] other products stay unchanged on DELETE – reason: [SRS] FR-15 l. 198 states it for "Sửa" only – based on: [SRS] FR-15 l. 198`
- `[ASSUMPTION] a rejected POST, PUT or DELETE changes no data – reason: no source states it – based on: agent judgement`
- `[ASSUMPTION] each case creates its own product in setup – reason: [SRS] §1 l. 21–24 lists no seed products or categories – based on: [API] §3.3 l. 88, §3.4 l. 103`
- `[ASSUMPTION] malformed and forged token samples (Auth transport table) – reason: the sources give none – based on: agent judgement; claim name role from [SRS] FR-12 l. 179`

### 1.2 Equivalence classes and boundaries

<!-- Sub-step 2. No cases. Reviewed by the human before 1.3. -->

| Input | Class | Valid? | Representative | Source |
| --- | --- | --- | --- | --- |
| Credential (POST, PUT, DELETE) | Valid JWT with `role = 'admin'` | Yes | The `token` returned by `POST /api/login` for `admin@eshop.com` / `Admin123!`, sent as `Authorization: Bearer <token>` | [SRS] FR-12 l. 177–179; SEC-02 l. 279; SEC-03 l. 280; [SRS] §1 l. 23; `02_audit.md` §2 Q17 |
| Credential (POST, PUT, DELETE) | No token | No | No `Authorization` header | [SRS] FR-12 l. 178 ("Token JWT hợp lệ"); SEC-02 l. 279 |
| Credential (POST, PUT, DELETE) | Malformed token (not a JWT) | No | `Authorization: Bearer not-a-jwt` | [SRS] FR-12 l. 178; SEC-02 l. 279; `02_audit.md` §2 Q23 |
| Credential (POST, PUT, DELETE) | Forged token (signature does not match) | No | The `token` returned by `POST /api/login` for `test@eshop.com`, payload `role` changed to `"admin"` and re-encoded, original signature kept | [SRS] FR-12 l. 178; SEC-02 l. 279; SEC-03 l. 280; `02_audit.md` §2 Q23 |
| Credential (POST, PUT, DELETE) | Expired token | No | An expired token of `admin@eshop.com` (how to obtain it is settled at the audit) | [SRS] FR-12 l. 178; SEC-02 l. 279; `02_audit.md` §2 Q16 |
| Credential (POST, PUT, DELETE) | Valid JWT without `role = 'admin'` | No | The `token` returned by `POST /api/login` for `test@eshop.com` / `Test1234!` | [SRS] FR-12 l. 179; SEC-03 l. 280; [SRS] §1 l. 24; `02_audit.md` §2 Q19 |
| POST `name` | Non-empty string, 2–254 characters | Yes | `HW06-C name-valid <run id>` | [API] §3.3 l. 94; [SRS] FR-15 l. 195 |
| POST `name` | Missing | No | Body without the `name` key | [SRS] FR-15 l. 195 ("bắt buộc") |
| POST `name` | `null` | No | `"name": null` | [SRS] FR-15 l. 195 ("bắt buộc") |
| POST `name` | Wrong type (number) | No | `"name": 12345` | [API] §3.3 l. 94 (string); `[NEEDS_CONFIRMATION]` Open questions |
| POST `name` | Empty string (length 0 = min − 1) | No | `"name": ""` | [SRS] FR-15 l. 195; not empty: §1.1 `name` row (student decision 1) |
| POST `name` | Whitespace only | No | `"name": "   "` (3 spaces) | `02_audit.md` §2 Q7 |
| POST `name` | Length 1 (min) | Yes | `"name": "X"` (the run prefix does not fit; read-back: Open questions) | [SRS] FR-15 l. 195; §1.1 `name` row (decision 1) |
| POST `name` | Length 255 (max) | Yes | `HW06-C name-255 <run id> ` padded with `x` to exactly 255 characters | [SRS] FR-15 l. 195 ("tối đa 255 ký tự") |
| POST `name` | Length 256 (max + 1) | No | `HW06-C name-256 <run id> ` padded with `x` to exactly 256 characters | [SRS] FR-15 l. 195 |
| POST `name` | Length 255 with multi-byte characters | Yes | `HW06-C name-255-vi <run id> ` padded with `ệ` (U+1EC7, precomposed, 3 bytes in UTF-8) to exactly 255 characters | [SRS] FR-15 l. 195; `02_audit.md` §2 Q8 |
| POST `name` | Same name as an existing product | Yes | The name of a product created in setup (found by `?search=`) | `02_audit.md` §2 Q14 |
| POST `price` | Positive whole number | Yes | `"price": 100000` | [API] §3.3 l. 95; [SRS] FR-15 l. 196 |
| POST `price` | Smallest valid value next to 0 (boundary) | Yes | `"price": 1` (precision: Open questions) | [SRS] FR-15 l. 196 ("> 0"); `[NEEDS_CONFIRMATION]` Open questions |
| POST `price` | Zero (boundary) | No | `"price": 0` | [SRS] FR-15 l. 196 ("số **dương** (> 0)") |
| POST `price` | Negative | No | `"price": -100000` | [SRS] FR-15 l. 196 |
| POST `price` | Positive with a fractional part | Yes | `"price": 0.5` | [SRS] FR-15 l. 196; `02_audit.md` §2 Q9 |
| POST `price` | Missing | No | Body without the `price` key | [SRS] FR-15 l. 196 ("bắt buộc") |
| POST `price` | `null` | No | `"price": null` | [SRS] FR-15 l. 196 ("bắt buộc") |
| POST `price` | Empty string | No | `"price": ""` | [SRS] FR-15 l. 196 ("phải là số"); [API] §3.3 l. 95 (number) |
| POST `price` | Wrong type (non-numeric string) | No | `"price": "abc"` | [SRS] FR-15 l. 196 ("phải là số"); [API] §3.3 l. 95 |
| POST `price` | Numeric string | No | `"price": "100000"` | [API] §3.3 l. 95; `02_audit.md` §2 Q11 |
| POST `category_id` | Id in the category list | Yes | An id from `GET /api/categories` | [API] §3.3 l. 98, §3.4 l. 103; [SRS] FR-15 l. 197 |
| POST `category_id` | Integer not in the category list | No | The largest id returned by `GET /api/categories` + 1000 | [SRS] FR-15 l. 197 ("phải chọn từ danh sách có sẵn"); §1.1 `category_id` row (student decision 4) |
| POST `category_id` | Missing | No | Body without the `category_id` key | [SRS] FR-15 l. 197 ("bắt buộc") |
| POST `category_id` | `null` | No | `"category_id": null` | [SRS] FR-15 l. 197 ("bắt buộc") |
| POST `category_id` | Empty string | No | `"category_id": ""` | [API] §3.3 l. 98 (number); [SRS] FR-15 l. 197 |
| POST `category_id` | Numeric string | No | `"category_id": "<an id from GET /api/categories>"` (the same id as a JSON string) | [API] §3.3 l. 98; `02_audit.md` §2 Q11 |
| POST `description` | Non-empty string | Yes | `"description": "Mô tả HW06-C"` | [API] §3.3 l. 96 |
| POST `description` | Missing | Yes | Body without the `description` key | §1.1 `description` row (student decision 2, optional) |
| POST `description` | Empty string | Yes | `"description": ""` | `02_audit.md` §2 Q13 |
| POST `description` | `null` | Yes | `"description": null` | §1.1 `description` row (decision 2); `[NEEDS_CONFIRMATION]` Open questions |
| POST `description` | Wrong type (number) | No | `"description": 12345` | [API] §3.3 l. 96 (string); `[NEEDS_CONFIRMATION]` Open questions |
| POST `imageUrl` | URL string | Yes | `"imageUrl": "http://example.com/hw06-c.png"` | [API] §3.3 l. 97 |
| POST `imageUrl` | Missing | Yes | Body without the `imageUrl` key | §1.1 `imageUrl` row (student decision 2, optional) |
| POST `imageUrl` | Empty string | Yes | `"imageUrl": ""` | `02_audit.md` §2 Q12 |
| POST `imageUrl` | String that is not a URL | Yes | `"imageUrl": "not a url"` | `02_audit.md` §2 Q12 (no format rule) |
| POST `imageUrl` | `null` | Yes | `"imageUrl": null` | §1.1 `imageUrl` row (decision 2); `[NEEDS_CONFIRMATION]` Open questions |
| POST `imageUrl` | Wrong type (number) | No | `"imageUrl": 12345` | [API] §3.3 l. 97 (string); `[NEEDS_CONFIRMATION]` Open questions |
| POST, PUT field outside the [API] body | Extra field (ignored, not stored) | Yes | `"id": 999999` added to a valid body (on PUT: an id other than the path id) | [API] §3.3 l. 93–99; `02_audit.md` §2 Q15 |
| POST, PUT category list (state) | List holds at least one category | Yes | The list returned by `GET /api/categories` in setup | [API] §3.4 l. 103; [SRS] FR-15 l. 197; FR-14 l. 188 |
| PUT body (`name`, `price`, `description`, `imageUrl`, `category_id`) | Every POST class above of these five fields, except the three "Missing" classes of `name`, `price`, `category_id` | As on POST | The POST representative, sent with the id of a product created in setup (found by `?search=`) | [API] §3.3 l. 91; [SRS] FR-15 l. 193–197; §1.1 PUT body row |
| PUT body | Full valid body with one field left out | Yes | A valid body without `price` (each of the five fields can be left out the same way, one at a time) | §1.1 PUT body row; `02_audit.md` §2 Q6 (`[NEEDS_CONFIRMATION]` full replacement or partial update, kept open) |
| PUT, DELETE path `id` | Positive integer | Yes | The id of a product created in setup (found by `?search=`) | [API] §3.3 l. 89–90; `02_audit.md` §2 Q5 |
| PUT, DELETE path `id` | Integer ≤ 0 | No | `0` | `02_audit.md` §2 Q5, Q4 |
| PUT, DELETE path `id` | Number with a fractional part | No | `1.5` | `02_audit.md` §2 Q5, Q4 |
| PUT, DELETE path `id` | Non-numeric | No | `abc` | `02_audit.md` §2 Q4, Q5 |
| PUT, DELETE product with this `id` (state) | Exists | Yes | The id of a product created in setup (found by `?search=`) | [SRS] FR-15 l. 193 |
| PUT, DELETE product with this `id` (state) | Never existed | No | `999999999` (`[ASSUMPTION]` Open questions) | `02_audit.md` §2 Q4 |
| PUT, DELETE product with this `id` (state) | Deleted earlier | No | The id of a product created in setup (found by `?search=`) and then deleted with `DELETE /api/products/:id` | `02_audit.md` §2 Q4 |

Every representative is sent in a request that is valid in all other inputs: the admin token, a valid body (`name` `HW06-C <class> <run id>`, `price` `100000`, `category_id` an id from `GET /api/categories`) and, for PUT and DELETE, the id of a product created in setup.

The cases of the credential classes are written in the security sub-step.

The support endpoints `POST /api/login`, `GET /api/products`, `GET /api/products/:id` and `GET /api/categories` are setup and read-back only: no classes.

Not classed:

- `name`, `description`, `imageUrl` as database input ([SRS] SEC-05 l. 282): injection strings are written in the security sub-step; as values they fall in the valid string classes above.
- Length of `description`, format and length of `imageUrl`: no rule, so no boundary (`02_audit.md` §2 Q12, Q13).
- Upper limit of `price`: none, so no boundary (`02_audit.md` §2 Q10).
- Path `id` missing or empty (`PUT /api/products/`): a different path, not an endpoint of [API] §3.3 l. 88–90.
- DELETE body: [API] gives a body only "khi Thêm/Sửa" ([API] §3.3 l. 91).
- Empty category list: it cannot be set up with the support endpoints, and [SRS] names no seed categories ([SRS] §1 l. 21–24). If `GET /api/categories` returns no category, every class that needs a valid `category_id` cannot be run.
- Boundary pair 0 / 1 of the path `id`: the valid side depends on which ids exist, and no seed product is documented (`02_audit.md` §2 Q22); 0 stays an invalid class.

Open questions:

- `[NEEDS_CONFIRMATION] smallest valid price next to the boundary 0 – [SRS] FR-15 l. 196 states no precision and fractional prices are valid (02_audit.md §2 Q9) – options: 1 (whole đồng, the unit of the example 100000 at [API] §3.3 l. 95 and of the ₫ display at [SRS] FR-05 l. 76) / 0.01 (two decimals) – recommended: 1 as the boundary pair 0 / 1, with the fractional class 0.5 covering values between 0 and 1`
- `[NEEDS_CONFIRMATION] name sent as a JSON number – Q11 covers only price and category_id; [API] §3.3 l. 94 shows a string – options: rejected / converted to text and accepted – recommended: rejected, by analogy with Q11`
- `[NEEDS_CONFIRMATION] description and imageUrl sent as null or as a number – decision 2 makes them optional, Q12 and Q13 give no rule, no source states their type rule – options: null accepted as "no value" and number rejected / both accepted / both rejected – recommended: null accepted, number rejected (by analogy with Q11; [API] §3.3 l. 96–97 show strings)`
- `[NEEDS_CONFIRMATION] read-back of the 1-character name – the run prefix does not fit, so the search by unique name (Q3) cannot find the product – options: send the 1-character name with PUT on a product created with a unique name and read it back with GET /api/products/:id / send it with POST and search ?search=X among the products of earlier runs – recommended: PUT for the read-back; a POST with the 1-character name asserts the status only`
- `[ASSUMPTION] no product has the id 999999999 – reason: each case creates its own products (02_audit.md §2 Q22) and no seed product is documented – based on: agent judgement`

### 1.3 Domain cases

<!-- Sub-step 3, one batch per prompt (at most 5 inputs or 15 cases per batch). Copy the batch block for each batch. -->

#### 1.3.a POST /api/products – name

| ID | Endpoint | Category | Technique | Target | Preconditions | Auth | Request data | Expected status | Expected assertions | Source | Flag |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| C-001 | `POST /api/products` | Happy path | Domain partition | `name` non-empty string, 2–254 characters (valid); admin token; category list not empty; `<name>` = the name sent, `HW06-C C-001 <run id>` | admin logged in (`POST /api/login` as `admin@eshop.com`); `GET /api/categories` returns at least one category, `<category id>` = its first id; shared data: adds one product `HW06-C C-001 <run id>` | admin token | body: {"name": "HW06-C C-001 <run id>", "price": 100000, "description": "HW06-C C-001 desc <run id>", "imageUrl": "http://example.com/hw06-c.png", "category_id": <category id>} | 2xx | read-back: GET /api/products?search=<name> → some body[*].name == "HW06-C C-001 <run id>"<br>read-back: GET /api/products?search=<name> → some body[*].price == 100000<br>read-back: GET /api/products?search=<name> → some body[*].category_id == <category id> | [API] §3.3 l. 88, 93–99; [SRS] FR-15 l. 193, 195; FR-12 l. 177–179; [SRS] §1 l. 23; [API] §3.1 l. 82, §3.4 l. 103; 02_audit.md §2 (§1.1 Q1, Q2, Q3, Q17) | [ASSUMPTION] read-back field names name, price, description, imageUrl, category_id – based on [API] §3.3 l. 94–98; 02_audit.md §2 (§1.1 Q2) |
| C-002 | `POST /api/products` | Validation & bad input | Domain partition | `name` missing (required) | admin logged in (`POST /api/login` as `admin@eshop.com`); `GET /api/categories` returns at least one category, `<category id>` = its first id; shared data: none changed (a rejected POST stores nothing, §1.1 Q21) | admin token | body: {"price": 100000, "description": "HW06-C C-002 desc <run id>", "imageUrl": "http://example.com/hw06-c.png", "category_id": <category id>} | 400 | no internal detail<br>read-back: GET /api/products → none body[*].description == "HW06-C C-002 desc <run id>" | [SRS] FR-15 l. 195 ("bắt buộc"); [API] §3.3 l. 94; [SLIDE] p. 24; [OWASP-API] API8; 02_audit.md §2 (§1.1 Q21) | [ASSUMPTION] 400 – based on [SLIDE] p. 24 "malformed / invalid input"; [ASSUMPTION] read-back field names name, price, description, imageUrl, category_id – based on [API] §3.3 l. 94–98; 02_audit.md §2 (§1.1 Q2) |
| C-003 | `POST /api/products` | Validation & bad input | Domain partition | `name` null (required) | admin logged in (`POST /api/login` as `admin@eshop.com`); `GET /api/categories` returns at least one category, `<category id>` = its first id; shared data: none changed (a rejected POST stores nothing, §1.1 Q21) | admin token | body: {"name": null, "price": 100000, "description": "HW06-C C-003 desc <run id>", "imageUrl": "http://example.com/hw06-c.png", "category_id": <category id>} | 400 | no internal detail<br>read-back: GET /api/products → none body[*].description == "HW06-C C-003 desc <run id>" | [SRS] FR-15 l. 195 ("bắt buộc"); [API] §3.3 l. 94; [SLIDE] p. 24; [OWASP-API] API8; 02_audit.md §2 (§1.1 Q21) | [ASSUMPTION] 400 – based on [SLIDE] p. 24 "malformed / invalid input"; [ASSUMPTION] read-back field names name, price, description, imageUrl, category_id – based on [API] §3.3 l. 94–98; 02_audit.md §2 (§1.1 Q2) |
| C-004 | `POST /api/products` | Validation & bad input | Domain partition | `name` wrong type: JSON number | admin logged in (`POST /api/login` as `admin@eshop.com`); `GET /api/categories` returns at least one category, `<category id>` = its first id; shared data: none changed (a rejected POST stores nothing, §1.1 Q21) | admin token | body: {"name": 12345, "price": 100000, "description": "HW06-C C-004 desc <run id>", "imageUrl": "http://example.com/hw06-c.png", "category_id": <category id>} | 400 | no internal detail<br>read-back: GET /api/products → none body[*].description == "HW06-C C-004 desc <run id>" | [API] §3.3 l. 94 (string); [SLIDE] p. 24; [OWASP-API] API8; 02_audit.md §2 (§1.2 Q2; §1.1 Q21) | [ASSUMPTION] 400 – based on [SLIDE] p. 24 "malformed / invalid input"; [ASSUMPTION] read-back field names name, price, description, imageUrl, category_id – based on [API] §3.3 l. 94–98; 02_audit.md §2 (§1.1 Q2) |
| C-005 | `POST /api/products` | Validation & bad input | Boundary value | `name` empty string, length 0 (min − 1) | admin logged in (`POST /api/login` as `admin@eshop.com`); `GET /api/categories` returns at least one category, `<category id>` = its first id; shared data: none changed (a rejected POST stores nothing, §1.1 Q21) | admin token | body: {"name": "", "price": 100000, "description": "HW06-C C-005 desc <run id>", "imageUrl": "http://example.com/hw06-c.png", "category_id": <category id>} | 400 | no internal detail<br>read-back: GET /api/products → none body[*].description == "HW06-C C-005 desc <run id>" | [SRS] FR-15 l. 195; not empty: §1.1 `name` row (student decision 1); [SLIDE] p. 24; [OWASP-API] API8; 02_audit.md §2 (§1.1 Q21) | [ASSUMPTION] 400 – based on [SLIDE] p. 24 "malformed / invalid input"; [ASSUMPTION] read-back field names name, price, description, imageUrl, category_id – based on [API] §3.3 l. 94–98; 02_audit.md §2 (§1.1 Q2) |
| C-006 | `POST /api/products` | Validation & bad input | Domain partition | `name` whitespace only (counts as empty) | admin logged in (`POST /api/login` as `admin@eshop.com`); `GET /api/categories` returns at least one category, `<category id>` = its first id; shared data: none changed (a rejected POST stores nothing, §1.1 Q21) | admin token | body: {"name": "   ", "price": 100000, "description": "HW06-C C-006 desc <run id>", "imageUrl": "http://example.com/hw06-c.png", "category_id": <category id>} (name = 3 spaces, U+0020) | 400 | no internal detail<br>read-back: GET /api/products → none body[*].description == "HW06-C C-006 desc <run id>" | [SRS] FR-15 l. 195; FR-14 l. 189; [SLIDE] p. 24; [OWASP-API] API8; 02_audit.md §2 (§1.1 Q7, Q21) | [ASSUMPTION] 400 – based on [SLIDE] p. 24 "malformed / invalid input"; [ASSUMPTION] read-back field names name, price, description, imageUrl, category_id – based on [API] §3.3 l. 94–98; 02_audit.md §2 (§1.1 Q2) |
| C-007 | `POST /api/products` | Happy path | Boundary value | `name` length 1 (min, valid) | admin logged in (`POST /api/login` as `admin@eshop.com`); `GET /api/categories` returns at least one category, `<category id>` = its first id; shared data: adds one product named `X`, which the search read-back cannot single out (§1.2 Q4) | admin token | body: {"name": "X", "price": 100000, "description": "HW06-C C-007 desc <run id>", "imageUrl": "http://example.com/hw06-c.png", "category_id": <category id>} | 2xx | no internal detail | [SRS] FR-15 l. 195; §1.1 `name` row (student decision 1); [API] §3.3 l. 94; 02_audit.md §2 (§1.1 Q1; §1.2 Q4: status only, the read-back is in the PUT batch) |  |
| C-008 | `POST /api/products` | Happy path | Boundary value | `name` length 255 (max, valid); `<name>` = the 255-character name sent | admin logged in (`POST /api/login` as `admin@eshop.com`); `GET /api/categories` returns at least one category, `<category id>` = its first id; shared data: adds one product with the 255-character name | admin token | body: {"name": "<'HW06-C C-008 <run id> ' padded with 'x' to exactly 255 characters>", "price": 100000, "description": "HW06-C C-008 desc <run id>", "imageUrl": "http://example.com/hw06-c.png", "category_id": <category id>} | 2xx | read-back: GET /api/products?search=<name> → some body[*].name == "<name>"<br>read-back: GET /api/products?search=<name> → some body[*].price == 100000<br>read-back: GET /api/products?search=<name> → some body[*].category_id == <category id> | [SRS] FR-15 l. 195 ("tối đa 255 ký tự"); [API] §3.3 l. 94; [API] §3.1 l. 82; 02_audit.md §2 (§1.1 Q1, Q2, Q3, Q8) | [ASSUMPTION] read-back field names name, price, description, imageUrl, category_id – based on [API] §3.3 l. 94–98; 02_audit.md §2 (§1.1 Q2) |
| C-009 | `POST /api/products` | Validation & bad input | Boundary value | `name` length 256 (max + 1) | admin logged in (`POST /api/login` as `admin@eshop.com`); `GET /api/categories` returns at least one category, `<category id>` = its first id; shared data: none changed (a rejected POST stores nothing, §1.1 Q21) | admin token | body: {"name": "<'HW06-C C-009 <run id> ' padded with 'x' to exactly 256 characters>", "price": 100000, "description": "HW06-C C-009 desc <run id>", "imageUrl": "http://example.com/hw06-c.png", "category_id": <category id>} | 400 | no internal detail<br>read-back: GET /api/products → none body[*].description == "HW06-C C-009 desc <run id>" | [SRS] FR-15 l. 195 ("tối đa 255 ký tự"); [SLIDE] p. 24; [OWASP-API] API8; 02_audit.md §2 (§1.1 Q8, Q21) | [ASSUMPTION] 400 – based on [SLIDE] p. 24 "malformed / invalid input"; [ASSUMPTION] read-back field names name, price, description, imageUrl, category_id – based on [API] §3.3 l. 94–98; 02_audit.md §2 (§1.1 Q2) |
| C-010 | `POST /api/products` | Happy path | Boundary value | `name` length 255 with multi-byte characters (max, counted in characters); `<name>` = the 255-character name sent | admin logged in (`POST /api/login` as `admin@eshop.com`); `GET /api/categories` returns at least one category, `<category id>` = its first id; shared data: adds one product with the 255-character multi-byte name | admin token | body: {"name": "<'HW06-C C-010 <run id> ' padded with 'ệ' (U+1EC7, precomposed, 3 bytes in UTF-8) to exactly 255 characters>", "price": 100000, "description": "HW06-C C-010 desc <run id>", "imageUrl": "http://example.com/hw06-c.png", "category_id": <category id>} | 2xx | read-back: GET /api/products?search=<name> → some body[*].name == "<name>"<br>read-back: GET /api/products?search=<name> → some body[*].price == 100000<br>read-back: GET /api/products?search=<name> → some body[*].category_id == <category id> | [SRS] FR-15 l. 195 ("tối đa 255 ký tự"); [API] §3.3 l. 94; [API] §3.1 l. 82; 02_audit.md §2 (§1.1 Q1, Q2, Q3, Q8) | [ASSUMPTION] read-back field names name, price, description, imageUrl, category_id – based on [API] §3.3 l. 94–98; 02_audit.md §2 (§1.1 Q2) |
| C-011 | `POST /api/products` | Happy path | Domain partition | `name` same as an existing product (names need not be unique); `<name>` = the setup product's name, `HW06-C C-011 setup <run id>` | admin logged in (`POST /api/login` as `admin@eshop.com`); `GET /api/categories` returns at least one category, `<category id>` = its first id; setup product created with the admin token and the default valid body, name `HW06-C C-011 setup <run id>`; shared data: adds a second product with that name | admin token | body: {"name": "HW06-C C-011 setup <run id>", "price": 100000, "description": "HW06-C C-011 desc <run id>", "imageUrl": "http://example.com/hw06-c.png", "category_id": <category id>} | 2xx | read-back: GET /api/products?search=<name> → body length == 2<br>read-back: GET /api/products?search=<name> → every body[*].name == "<name>" | [SRS] FR-15 l. 193, 195; [API] §3.3 l. 94; [API] §3.1 l. 82; 02_audit.md §2 (§1.1 Q1, Q2, Q3, Q14) | [ASSUMPTION] read-back field names name, price, description, imageUrl, category_id – based on [API] §3.3 l. 94–98; 02_audit.md §2 (§1.1 Q2) |

| Class or item from §1.2 | Case IDs |
| --- | --- |
| Credential (POST, PUT, DELETE) – Valid JWT with `role = 'admin'` | C-001, C-002, C-003, C-004, C-005, C-006, C-007, C-008, C-009, C-010, C-011 |
| POST, PUT category list (state) – List holds at least one category | C-001, C-002, C-003, C-004, C-005, C-006, C-007, C-008, C-009, C-010, C-011 |
| POST `name` – Non-empty string, 2–254 characters | C-001, C-011 |
| POST `name` – Missing | C-002 |
| POST `name` – `null` | C-003 |
| POST `name` – Wrong type (number) | C-004 |
| POST `name` – Empty string (length 0 = min − 1) | C-005 |
| POST `name` – Whitespace only | C-006 |
| POST `name` – Length 1 (min) | C-007 |
| POST `name` – Length 255 (max) | C-008 |
| POST `name` – Length 256 (max + 1) | C-009 |
| POST `name` – Length 255 with multi-byte characters | C-010 |
| POST `name` – Same name as an existing product | C-011 |

#### 1.3.b POST /api/products – price, category_id

| ID | Endpoint | Category | Technique | Target | Preconditions | Auth | Request data | Expected status | Expected assertions | Source | Flag |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| C-012 | `POST /api/products` | Happy path | Boundary value | `price` = 1, smallest valid value next to the boundary 0 (valid side of the pair 0 / 1); `<name>` = the name sent, `HW06-C C-012 <run id>` | admin logged in (`POST /api/login` as `admin@eshop.com`); `GET /api/categories` returns at least one category, `<category id>` = its first id; shared data: adds one product `HW06-C C-012 <run id>` | admin token | body: {"name": "HW06-C C-012 <run id>", "price": 1, "description": "HW06-C C-012 desc <run id>", "imageUrl": "http://example.com/hw06-c.png", "category_id": <category id>} | 2xx | read-back: GET /api/products?search=<name> → some body[*].name == "HW06-C C-012 <run id>"<br>read-back: GET /api/products?search=<name> → some body[*].price == 1<br>read-back: GET /api/products?search=<name> → some body[*].category_id == <category id> | [SRS] FR-15 l. 193, 196 ("> 0"); [API] §3.3 l. 95; [SRS] FR-05 l. 76; [API] §3.1 l. 82; 02_audit.md §2 (§1.1 Q1, Q2, Q3; §1.2 Q1) | [ASSUMPTION] read-back field names name, price, description, imageUrl, category_id – based on [API] §3.3 l. 94–98; 02_audit.md §2 (§1.1 Q2) |
| C-013 | `POST /api/products` | Validation & bad input | Boundary value | `price` = 0, boundary (invalid side of the pair 0 / 1) | admin logged in (`POST /api/login` as `admin@eshop.com`); `GET /api/categories` returns at least one category, `<category id>` = its first id; shared data: none changed (a rejected POST stores nothing, §1.1 Q21) | admin token | body: {"name": "HW06-C C-013 <run id>", "price": 0, "description": "HW06-C C-013 desc <run id>", "imageUrl": "http://example.com/hw06-c.png", "category_id": <category id>} | 400 | no internal detail<br>read-back: GET /api/products → none body[*].description == "HW06-C C-013 desc <run id>" | [SRS] FR-15 l. 196 ("số dương (> 0)"); [API] §3.3 l. 95; [SLIDE] p. 24; [OWASP-API] API8; 02_audit.md §2 (§1.2 Q1; §1.1 Q21) | [ASSUMPTION] 400 – based on [SLIDE] p. 24 "malformed / invalid input"; [ASSUMPTION] read-back field names name, price, description, imageUrl, category_id – based on [API] §3.3 l. 94–98; 02_audit.md §2 (§1.1 Q2) |
| C-014 | `POST /api/products` | Validation & bad input | Domain partition | `price` negative | admin logged in (`POST /api/login` as `admin@eshop.com`); `GET /api/categories` returns at least one category, `<category id>` = its first id; shared data: none changed (a rejected POST stores nothing, §1.1 Q21) | admin token | body: {"name": "HW06-C C-014 <run id>", "price": -100000, "description": "HW06-C C-014 desc <run id>", "imageUrl": "http://example.com/hw06-c.png", "category_id": <category id>} | 400 | no internal detail<br>read-back: GET /api/products → none body[*].description == "HW06-C C-014 desc <run id>" | [SRS] FR-15 l. 196 ("số dương (> 0)"); [API] §3.3 l. 95; [SLIDE] p. 24; [OWASP-API] API8; 02_audit.md §2 (§1.1 Q21) | [ASSUMPTION] 400 – based on [SLIDE] p. 24 "malformed / invalid input"; [ASSUMPTION] read-back field names name, price, description, imageUrl, category_id – based on [API] §3.3 l. 94–98; 02_audit.md §2 (§1.1 Q2) |
| C-015 | `POST /api/products` | Happy path | Domain partition | `price` positive with a fractional part (valid); `<name>` = the name sent, `HW06-C C-015 <run id>` | admin logged in (`POST /api/login` as `admin@eshop.com`); `GET /api/categories` returns at least one category, `<category id>` = its first id; shared data: adds one product `HW06-C C-015 <run id>` | admin token | body: {"name": "HW06-C C-015 <run id>", "price": 0.5, "description": "HW06-C C-015 desc <run id>", "imageUrl": "http://example.com/hw06-c.png", "category_id": <category id>} | 2xx | read-back: GET /api/products?search=<name> → some body[*].name == "HW06-C C-015 <run id>"<br>read-back: GET /api/products?search=<name> → some body[*].price == 0.5<br>read-back: GET /api/products?search=<name> → some body[*].category_id == <category id> | [SRS] FR-15 l. 193, 196; [API] §3.3 l. 95; [API] §3.1 l. 82; 02_audit.md §2 (§1.1 Q1, Q2, Q3, Q9; §1.2 Q1) | [ASSUMPTION] read-back field names name, price, description, imageUrl, category_id – based on [API] §3.3 l. 94–98; 02_audit.md §2 (§1.1 Q2) |
| C-016 | `POST /api/products` | Validation & bad input | Domain partition | `price` missing (required) | admin logged in (`POST /api/login` as `admin@eshop.com`); `GET /api/categories` returns at least one category, `<category id>` = its first id; shared data: none changed (a rejected POST stores nothing, §1.1 Q21) | admin token | body: {"name": "HW06-C C-016 <run id>", "description": "HW06-C C-016 desc <run id>", "imageUrl": "http://example.com/hw06-c.png", "category_id": <category id>} | 400 | no internal detail<br>read-back: GET /api/products → none body[*].description == "HW06-C C-016 desc <run id>" | [SRS] FR-15 l. 196 ("bắt buộc"); [API] §3.3 l. 95; [SLIDE] p. 24; [OWASP-API] API8; 02_audit.md §2 (§1.1 Q21) | [ASSUMPTION] 400 – based on [SLIDE] p. 24 "malformed / invalid input"; [ASSUMPTION] read-back field names name, price, description, imageUrl, category_id – based on [API] §3.3 l. 94–98; 02_audit.md §2 (§1.1 Q2) |
| C-017 | `POST /api/products` | Validation & bad input | Domain partition | `price` null (required) | admin logged in (`POST /api/login` as `admin@eshop.com`); `GET /api/categories` returns at least one category, `<category id>` = its first id; shared data: none changed (a rejected POST stores nothing, §1.1 Q21) | admin token | body: {"name": "HW06-C C-017 <run id>", "price": null, "description": "HW06-C C-017 desc <run id>", "imageUrl": "http://example.com/hw06-c.png", "category_id": <category id>} | 400 | no internal detail<br>read-back: GET /api/products → none body[*].description == "HW06-C C-017 desc <run id>" | [SRS] FR-15 l. 196 ("bắt buộc"); [API] §3.3 l. 95; [SLIDE] p. 24; [OWASP-API] API8; 02_audit.md §2 (§1.1 Q21) | [ASSUMPTION] 400 – based on [SLIDE] p. 24 "malformed / invalid input"; [ASSUMPTION] read-back field names name, price, description, imageUrl, category_id – based on [API] §3.3 l. 94–98; 02_audit.md §2 (§1.1 Q2) |
| C-018 | `POST /api/products` | Validation & bad input | Domain partition | `price` empty string | admin logged in (`POST /api/login` as `admin@eshop.com`); `GET /api/categories` returns at least one category, `<category id>` = its first id; shared data: none changed (a rejected POST stores nothing, §1.1 Q21) | admin token | body: {"name": "HW06-C C-018 <run id>", "price": "", "description": "HW06-C C-018 desc <run id>", "imageUrl": "http://example.com/hw06-c.png", "category_id": <category id>} | 400 | no internal detail<br>read-back: GET /api/products → none body[*].description == "HW06-C C-018 desc <run id>" | [SRS] FR-15 l. 196 ("phải là số"); [API] §3.3 l. 95 (number); [SLIDE] p. 24; [OWASP-API] API8; 02_audit.md §2 (§1.1 Q21) | [ASSUMPTION] 400 – based on [SLIDE] p. 24 "malformed / invalid input"; [ASSUMPTION] read-back field names name, price, description, imageUrl, category_id – based on [API] §3.3 l. 94–98; 02_audit.md §2 (§1.1 Q2) |
| C-019 | `POST /api/products` | Validation & bad input | Domain partition | `price` wrong type: non-numeric string | admin logged in (`POST /api/login` as `admin@eshop.com`); `GET /api/categories` returns at least one category, `<category id>` = its first id; shared data: none changed (a rejected POST stores nothing, §1.1 Q21) | admin token | body: {"name": "HW06-C C-019 <run id>", "price": "abc", "description": "HW06-C C-019 desc <run id>", "imageUrl": "http://example.com/hw06-c.png", "category_id": <category id>} | 400 | no internal detail<br>read-back: GET /api/products → none body[*].description == "HW06-C C-019 desc <run id>" | [SRS] FR-15 l. 196 ("phải là số"); [API] §3.3 l. 95 (number); [SLIDE] p. 24; [OWASP-API] API8; 02_audit.md §2 (§1.1 Q21) | [ASSUMPTION] 400 – based on [SLIDE] p. 24 "malformed / invalid input"; [ASSUMPTION] read-back field names name, price, description, imageUrl, category_id – based on [API] §3.3 l. 94–98; 02_audit.md §2 (§1.1 Q2) |
| C-020 | `POST /api/products` | Validation & bad input | Domain partition | `price` numeric string (JSON string, not a number) | admin logged in (`POST /api/login` as `admin@eshop.com`); `GET /api/categories` returns at least one category, `<category id>` = its first id; shared data: none changed (a rejected POST stores nothing, §1.1 Q21) | admin token | body: {"name": "HW06-C C-020 <run id>", "price": "100000", "description": "HW06-C C-020 desc <run id>", "imageUrl": "http://example.com/hw06-c.png", "category_id": <category id>} | 400 | no internal detail<br>read-back: GET /api/products → none body[*].description == "HW06-C C-020 desc <run id>" | [API] §3.3 l. 95 (number); [SRS] FR-15 l. 196; [SLIDE] p. 24; [OWASP-API] API8; 02_audit.md §2 (§1.1 Q11, Q21) | [ASSUMPTION] 400 – based on [SLIDE] p. 24 "malformed / invalid input"; [ASSUMPTION] read-back field names name, price, description, imageUrl, category_id – based on [API] §3.3 l. 94–98; 02_audit.md §2 (§1.1 Q2) |
| C-021 | `POST /api/products` | Validation & bad input | Domain partition | `category_id` integer not in the category list | admin logged in (`POST /api/login` as `admin@eshop.com`); `GET /api/categories` returns at least one category, `<category id>` = its first id; `<largest category id + 1000>` = the largest id returned by that `GET /api/categories` + 1000; shared data: none changed (a rejected POST stores nothing, §1.1 Q21) | admin token | body: {"name": "HW06-C C-021 <run id>", "price": 100000, "description": "HW06-C C-021 desc <run id>", "imageUrl": "http://example.com/hw06-c.png", "category_id": <largest category id + 1000>} | 400 | no internal detail<br>read-back: GET /api/products → none body[*].description == "HW06-C C-021 desc <run id>" | [SRS] FR-15 l. 197 ("phải chọn từ danh sách có sẵn"); [API] §3.3 l. 98, §3.4 l. 103; §1.1 `category_id` row (student decision 4); [SLIDE] p. 24; [OWASP-API] API8; 02_audit.md §2 (§1.1 Q21) | [ASSUMPTION] 400 – based on [SLIDE] p. 24 "invalid input"; [ASSUMPTION] read-back field names name, price, description, imageUrl, category_id – based on [API] §3.3 l. 94–98; 02_audit.md §2 (§1.1 Q2) |
| C-022 | `POST /api/products` | Validation & bad input | Domain partition | `category_id` missing (required) | admin logged in (`POST /api/login` as `admin@eshop.com`); `GET /api/categories` returns at least one category, `<category id>` = its first id; shared data: none changed (a rejected POST stores nothing, §1.1 Q21) | admin token | body: {"name": "HW06-C C-022 <run id>", "price": 100000, "description": "HW06-C C-022 desc <run id>", "imageUrl": "http://example.com/hw06-c.png"} | 400 | no internal detail<br>read-back: GET /api/products → none body[*].description == "HW06-C C-022 desc <run id>" | [SRS] FR-15 l. 197 ("bắt buộc"); [API] §3.3 l. 98; [SLIDE] p. 24; [OWASP-API] API8; 02_audit.md §2 (§1.1 Q21) | [ASSUMPTION] 400 – based on [SLIDE] p. 24 "malformed / invalid input"; [ASSUMPTION] read-back field names name, price, description, imageUrl, category_id – based on [API] §3.3 l. 94–98; 02_audit.md §2 (§1.1 Q2) |
| C-023 | `POST /api/products` | Validation & bad input | Domain partition | `category_id` null (required) | admin logged in (`POST /api/login` as `admin@eshop.com`); `GET /api/categories` returns at least one category, `<category id>` = its first id; shared data: none changed (a rejected POST stores nothing, §1.1 Q21) | admin token | body: {"name": "HW06-C C-023 <run id>", "price": 100000, "description": "HW06-C C-023 desc <run id>", "imageUrl": "http://example.com/hw06-c.png", "category_id": null} | 400 | no internal detail<br>read-back: GET /api/products → none body[*].description == "HW06-C C-023 desc <run id>" | [SRS] FR-15 l. 197 ("bắt buộc"); [API] §3.3 l. 98; [SLIDE] p. 24; [OWASP-API] API8; 02_audit.md §2 (§1.1 Q21) | [ASSUMPTION] 400 – based on [SLIDE] p. 24 "malformed / invalid input"; [ASSUMPTION] read-back field names name, price, description, imageUrl, category_id – based on [API] §3.3 l. 94–98; 02_audit.md §2 (§1.1 Q2) |
| C-024 | `POST /api/products` | Validation & bad input | Domain partition | `category_id` empty string | admin logged in (`POST /api/login` as `admin@eshop.com`); `GET /api/categories` returns at least one category, `<category id>` = its first id; shared data: none changed (a rejected POST stores nothing, §1.1 Q21) | admin token | body: {"name": "HW06-C C-024 <run id>", "price": 100000, "description": "HW06-C C-024 desc <run id>", "imageUrl": "http://example.com/hw06-c.png", "category_id": ""} | 400 | no internal detail<br>read-back: GET /api/products → none body[*].description == "HW06-C C-024 desc <run id>" | [API] §3.3 l. 98 (number); [SRS] FR-15 l. 197; [SLIDE] p. 24; [OWASP-API] API8; 02_audit.md §2 (§1.1 Q21) | [ASSUMPTION] 400 – based on [SLIDE] p. 24 "malformed / invalid input"; [ASSUMPTION] read-back field names name, price, description, imageUrl, category_id – based on [API] §3.3 l. 94–98; 02_audit.md §2 (§1.1 Q2) |
| C-025 | `POST /api/products` | Validation & bad input | Domain partition | `category_id` numeric string: the same id as `<category id>`, sent as a JSON string | admin logged in (`POST /api/login` as `admin@eshop.com`); `GET /api/categories` returns at least one category, `<category id>` = its first id; shared data: none changed (a rejected POST stores nothing, §1.1 Q21) | admin token | body: {"name": "HW06-C C-025 <run id>", "price": 100000, "description": "HW06-C C-025 desc <run id>", "imageUrl": "http://example.com/hw06-c.png", "category_id": "<category id>"} | 400 | no internal detail<br>read-back: GET /api/products → none body[*].description == "HW06-C C-025 desc <run id>" | [API] §3.3 l. 98 (number); [SRS] FR-15 l. 197; [SLIDE] p. 24; [OWASP-API] API8; 02_audit.md §2 (§1.1 Q11, Q21) | [ASSUMPTION] 400 – based on [SLIDE] p. 24 "malformed / invalid input"; [ASSUMPTION] read-back field names name, price, description, imageUrl, category_id – based on [API] §3.3 l. 94–98; 02_audit.md §2 (§1.1 Q2) |

| Class or item from §1.2 | Case IDs |
| --- | --- |
| Credential (POST, PUT, DELETE) – Valid JWT with `role = 'admin'` | C-012, C-013, C-014, C-015, C-016, C-017, C-018, C-019, C-020, C-021, C-022, C-023, C-024, C-025 |
| POST, PUT category list (state) – List holds at least one category | C-012, C-013, C-014, C-015, C-016, C-017, C-018, C-019, C-020, C-021, C-022, C-023, C-024, C-025 |
| POST `price` – Positive whole number | C-001 |
| POST `price` – Smallest valid value next to 0 (boundary) | C-012 |
| POST `price` – Zero (boundary) | C-013 |
| POST `price` – Negative | C-014 |
| POST `price` – Positive with a fractional part | C-015 |
| POST `price` – Missing | C-016 |
| POST `price` – `null` | C-017 |
| POST `price` – Empty string | C-018 |
| POST `price` – Wrong type (non-numeric string) | C-019 |
| POST `price` – Numeric string | C-020 |
| POST `category_id` – Id in the category list | C-001, C-012, C-015 |
| POST `category_id` – Integer not in the category list | C-021 |
| POST `category_id` – Missing | C-022 |
| POST `category_id` – `null` | C-023 |
| POST `category_id` – Empty string | C-024 |
| POST `category_id` – Numeric string | C-025 |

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
