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
| Open markers | `[BLOCKED]` 0 · `[NEEDS_CONFIRMATION]` 0 open (10 raised in §1.1, all decided by the student on 08/12/2026: `02_audit.md` §2) · `[ASSUMPTION]` 0 open (13 raised in §1.1, all accepted: `02_audit.md` §2) |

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

### 1.3 Domain cases

<!-- Sub-step 3, one batch per prompt (at most 5 inputs or 15 cases per batch). Copy the batch block for each batch. -->

#### 1.3.a <endpoint> – <inputs of this batch>

| ID | Endpoint | Category | Technique | Target | Preconditions | Auth | Request data | Expected status | Expected assertions | Source | Flag |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |

| Class or item from §1.2 | Case IDs |
| --- | --- |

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
