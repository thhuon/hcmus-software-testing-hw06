# Appendix A.2 – Prompt Log (HW06-AI)

<!-- Record EVERY prompt sent to EVERY AI tool, in chronological order.
     Timestamp: "HH:MM dd/mm/yyyy" (24h, to the minute) for BOTH the time the prompt was sent AND the time the output was received.
     Paste the prompt and the output verbatim (taken from the session transcript).
     Each question-answer turn in the same chat session = 1 separate entry.
     The `logging-ai-prompts` skill can extract entries automatically from a Claude Code session; check them yourself afterwards. -->

| Student name | Student ID | Exercise |
| --- | --- | --- |
| HỒ THÙY HƯƠNG | 23120046 | HW06-AI |

---
<!-- Sample entry:

## PromptNNN – Claude Code (claude-opus-5-5)

- **Prompt sent:** HH:MM dd/mm/yyyy
- **Output received:** HH:MM dd/mm/yyyy
- **Task / step:** API A – AI generates the domain partition cases
- **Purpose:** …
- **Prompt (verbatim):**

```text
…
```

- **AI output (verbatim):**

```text
…
```
-->

## Prompt001 – Claude Code (claude-opus-5-5)

- **Prompt sent:** 10:35 07/12/2026
- **Output received:** 10:36 07/12/2026
- **Task / step:** OpenAPI audit – first review of the AI-generated spec (file only, no project context)
- **Purpose:** Review `spec/eshop-openapi.yaml` on its own and list the problems
- **Prompt (verbatim):**

```text
review file openapi được viết cho eshop, phase 1 chưa cần biết context của folder,, chỉ cần scan file và đưa ra nhận xét
```

- **AI output (verbatim):**

```text
Bash Read the EShop OpenAPI spec with line numbers
Bash Validate the spec with available OpenAPI linters
Bash Parse the YAML and list operations
Mình đã đọc hết [eshop-openapi.yaml](week06/spec/eshop-openapi.yaml) (520 dòng, 12 operation). File parse YAML được và operationId không trùng. Mình chưa chạy validator OpenAPI: máy không cài `openapi-spec-validator`, còn lệnh `npx @redocly/cli` tải từ mạng thì bị chặn quyền. Nếu bạn muốn kiểm cú pháp chắc chắn thì cần cho phép một trong hai cách đó.

## Điểm tốt

- Mỗi phần tử đều ghi nguồn. Ba extension `x-source` / `x-assumption` / `x-spec-gap` tách rõ ba loại: cái lấy từ tài liệu, cái tự giả định, và cái tài liệu còn bỏ ngỏ. Status code nào tự chọn đều ghi là lấy từ slide.
- Ràng buộc FR-15 viết đúng cú pháp OAS 3.0: `exclusiveMinimum: true` dạng boolean, `maxLength: 255`. Ràng buộc FR-01 (password) và OTP 6 số cũng chuyển thành `pattern` hợp lệ.
- Đã ghi lại các gap quan trọng: không có trường confirm password, client gửi `total_amount` mà server không được tin, không rõ PUT là thay toàn bộ hay sửa một phần.

## Vấn đề nên sửa

**Mức nặng: test oracle bị thiếu**

1. **Thiếu endpoint đọc order.** [Dòng 114](week06/spec/eshop-openapi.yaml#L114) tự ghi là cần §4.4–4.5 để kiểm tổng tiền đã lưu, nhưng phần Support không khai báo endpoint này. Vì vậy hai expected result chính của FR-08 và FR-10 ("tổng tiền do server tính lại", "trạng thái `pending`") không kiểm được qua API.
2. **Lỗi không có body schema.** Tất cả response 400/401/403/404 chỉ có `description`, nên test chỉ assert được status code. Nên thêm `components/schemas/Error` (ví dụ `{ message }`), gắn `x-assumption`, rồi `$ref` vào mọi response lỗi.
3. **Schema `Product` dùng cho response quá chặt.** Nó `allOf` từ `ProductInput` ([dòng 500–508](week06/spec/eshop-openapi.yaml#L500-L508)), nên response cũng bị bắt buộc `category_id`, `price > 0` và có `minLength`. Nếu backend trả `price` dạng string (cột DECIMAL qua driver MySQL thường trả về như vậy), hoặc trả `category` / `image_url` thay cho `category_id` / `imageUrl`, thì mọi response validation đều fail vì giả định của chính spec chứ không phải vì bug. Nên viết một schema response riêng, lỏng hơn, chỉ yêu cầu `id` và `name`.

**Mức vừa: các response chưa nhất quán**

4. **`/api/login` không có response lỗi** (sai mật khẩu, thiếu field). Các operation khác đều có 400/401 dạng giả định, riêng login thì không.
5. **`/api/cart` có `security` nhưng không khai báo 401.** POST cũng thiếu 400 cho `quantity < 1`, dù schema đã có `minimum: 1`.
6. **`/api/checkout` thiếu 400.** Giỏ trống và `shipping_address` sai đều là gap đã ghi, nhưng chưa có response nào để test negative dựa vào.
7. **Giả định 404 ở forgot-password ([dòng 65–67](week06/spec/eshop-openapi.yaml#L65-L67)) đang khóa cứng một hành vi lộ thông tin tài khoản** (user enumeration). Chính phần mô tả thừa nhận "200 chung chung cũng thỏa SRS", vậy thì đây nên là `x-spec-gap` chứ không phải response chính thức. Nếu giữ nguyên, test sẽ đánh fail một backend làm đúng về bảo mật.
8. **OTP nằm trong response body** ([dòng 61](week06/spec/eshop-openapi.yaml#L61)) nghĩa là ai cũng reset được mật khẩu của bất kỳ email nào. SRS gọi đây là "demo", nhưng spec nên ghi rõ thành một rủi ro bảo mật (`x-risk` hoặc `x-spec-gap`) theo hướng SEC-07, để không ai hiểu nhầm đây là hành vi đúng.
9. **Body của PUT** dùng nguyên `ProductInput` với ba field bắt buộc, tức là đã ngầm chọn "thay toàn bộ". Điều này mâu thuẫn với gap ở [dòng 226](week06/spec/eshop-openapi.yaml#L226). Nên thêm một `x-assumption` nói rõ lựa chọn này.

**Mức nhẹ**

10. **`CartItem` vừa dùng làm request vừa làm response.** Chưa rõ `id` là id của product hay của dòng giỏ hàng, và không có field nào bắt buộc. Nên đánh dấu `id` + `quantity` là required, kèm `x-assumption`.
11. **Không có giới hạn trên** cho `price`, `quantity` (tồn kho?), độ dài `shipping_address`, độ dài password. Nên ghi thành `x-spec-gap` để phần BVA sau này biết là biên trên chưa xác định.
12. **Path param `ProductId`** chỉ có 404. Chưa nói id = 0, id âm hay `abc` thì trả 400 hay 404. Nên ghi thành gap.
13. **Range `2XX`** hợp lệ trong OAS 3.0, nhưng một số tool (Postman import, Prism mock, Schemathesis) xử lý không đều. Cần biết điều này nếu file được đưa vào tool.
14. **Ví dụ:** `imageUrl: http://...` không phải URL hợp lệ. Ví dụ checkout có `total_amount` khớp đúng giỏ hàng. Nếu đổi thành một giá trị bị sửa (ví dụ `1`) thì ví dụ sẽ minh họa đúng ý của FR-08.
15. **Tên field trộn camelCase (`imageUrl`, `resetToken`) với snake_case (`category_id`, `total_amount`).** Cách đặt tên này có sẵn trong tài liệu API nên giữ nguyên là đúng, nhưng nên ghi một dòng trong `info.description` để không ai "sửa" cho đồng nhất.

**Thứ tự ưu tiên:** 1 → 2 → 3 → 7, vì đây là những chỗ làm test cho kết quả sai, hoặc không kiểm được expected result. Các mục còn lại chủ yếu là cho nhất quán và đủ thông tin cho BVA.
```

- **Used in:** Not used directly: its 15 comments were rechecked against the test basis in the next prompt of this session (prompt 10:38 07/12/2026) and reached `spec/openapi_audit.md` through that review

---

## Prompt002 – Claude Code (claude-opus-5-5)

- **Prompt sent:** 10:38 07/12/2026
- **Output received:** 10:40 07/12/2026
- **Task / step:** OpenAPI audit – second review of the spec against the test basis ([API], [SRS], slides, brief)
- **Purpose:** Read the project context, review the spec again and recheck the 15 comments of the first review
- **Prompt (verbatim):**

```text
phase 2: đọc context folder rồi review lại, check lại các nhận xét vừa rồi một lần nữa
```

- **AI output (verbatim):**

```text
Bash List week06 folder and locate EShop sources
Bash Read week06 CLAUDE.md, PLAN.md and the EShop API spec
Bash Look at the pool folders, README and audit references
Bash Check pool file progress and recent commits
Bash Locate FR and SEC lines in the SRS
Bash Read the functional requirements section of the SRS
Bash Find OpenAPI and schema requirements in the brief
Bash Extract lecture slide pages on contracts, errors and status codes
Mình đã đối chiếu từng nhận xét ở lượt trước với các nguồn mà file OpenAPI dựa vào: [api_specification.md](week06/eshop-sut/api_specification.md) ([API]), [README.md](week06/eshop-sut/README.md) ([SRS], SEC-01–07), slide bài giảng trang 10–13, 22, 24, đề §6 và §14, cùng [CLAUDE.md](week06/CLAUDE.md) và [PLAN.md](week06/PLAN.md).

**Code backend vẫn chưa đọc.** CLAUDE.md quy định bước sinh test là hộp đen. Các file `apis/pool-*/01_generation.md` mới là khung, nên nếu mình đọc `server.js` trong phiên này thì phần sinh test và phần "vì sao AI bỏ sót" về sau sẽ không còn khách quan. Những chỗ chỉ code mới trả lời được, mình ghi là "kiểm khi audit".

## 1. Kiểm lại 15 nhận xét ở lượt trước

| # | Nhận xét lượt trước | Kết luận | Căn cứ |
| --- | --- | --- | --- |
| 1 | Thiếu endpoint đọc order | **Giữ, nặng hơn** | [API] §4.4 `GET /api/orders/my-orders` và §4.5 `GET /api/orders/:id` có trong tài liệu. File tự ghi là cần ở [dòng 114](week06/spec/eshop-openapi.yaml#L114) nhưng không khai báo. Ngoài ra pool B phải có ca chuyển trạng thái FR-10 (CLAUDE.md, phần pipeline). Muốn đi tiếp sau khi tạo đơn `pending` thì cần thêm §4.6 `PUT /api/orders/:id/cancel` và §6.2 `PUT /api/admin/orders/:id/status`. Spec chưa có cả hai. |
| 2 | Lỗi không có body schema | **Giữ** | Slide tr. 22 yêu cầu body lỗi chuẩn hóa (code + message). Đề §6.1 yêu cầu kiểm schema của response. [API] không cho body lỗi nào, nên schema `Error` phải ghi là `x-assumption`. Nên để schema lỏng (một object có `message` hoặc `error`), đừng chép nguyên mẫu `traceId` của slide. |
| 3 | Schema `Product` dùng cho response quá chặt | **Giữ ý, sửa lý do** | Lượt trước mình viện dẫn "DECIMAL qua driver MySQL trả string". **Lý do đó sai**: SUT dùng SQLite (CLAUDE.md). Phần còn đúng: [API] §3.1–3.2 không cho hình dạng response, vậy mà response lại thừa hưởng ràng buộc của input (`price > 0`, `maxLength`, `category_id` bắt buộc). FR-06 chỉ nói trang chi tiết hiển thị "Danh mục", có thể là tên danh mục chứ không phải id. Hạ xuống mức vừa. Tên field thật thì kiểm khi audit. |
| 4 | Login thiếu response lỗi | **Giữ, nặng hơn** | FR-02: sai từ 3 lần trở lên liên tiếp thì tài khoản bị **khóa 30 giây**, và thông báo không được lộ nguyên nhân. Login là bước chuẩn bị cho cả pool B và C. Nếu ca test nào làm sai mật khẩu 3 lần với tài khoản seed, các ca sau sẽ fail vì không lấy được token. Spec nên ghi 401 và cơ chế khóa (`x-source: FR-02`). |
| 5 | Cart thiếu 401 và 400 | **Giữ 401, hạ 400** | 401: [API] §4 yêu cầu header. 400 cho `quantity < 1`: FR-06 là quy tắc của **ô nhập trên UI**, chưa chắc áp cho API, nên chỉ là giả định. |
| 6 | Checkout thiếu 400 | **Giữ** | Giỏ rỗng và địa chỉ giao hàng sai đã được ghi là gap nhưng chưa có response nào để ca negative dựa vào. |
| 7 | 404 ở forgot-password gây lộ tài khoản | **Hạ mức** | Spec đã gắn nhãn giả định và ghi "decide in the audit" ([dòng 67](week06/spec/eshop-openapi.yaml#L67)). [SRS] FR-03 không cấm lộ tài khoản; câu "không để lộ chi tiết nguyên nhân" nằm ở FR-02 (login). Đây là quyết định của bạn, không phải lỗi. Đề xuất chuyển 404 sang `x-spec-gap`. |
| 8 | OTP nằm trong response body | **Hạ mức** | [SRS] FR-03 cho phép bản demo hiển thị OTP trên màn hình, [API] §1.3 trả OTP trong body, và test pool A cần đọc OTP từ đây. Chỉ nên thêm một dòng ghi chú rủi ro (SEC-07) cho môi trường production. |
| 9 | Body của PUT ngầm chọn "thay toàn bộ" | **Giữ** | Body của PUT `$ref` tới `ProductInput` có 3 field bắt buộc, mâu thuẫn với gap ở [dòng 226](week06/spec/eshop-openapi.yaml#L226). |
| 10 | `CartItem` không có field bắt buộc | **Giữ, nhẹ** | Ví dụ ở [API] §4.2 (`id: 1, name: "Sản phẩm A"`) cho thấy `id` là id sản phẩm. Client tự gửi `price`, và đây là ca bảo mật chính của pool B (FR-08). |
| 11 | Thiếu giới hạn trên | **Giữ, nhẹ** | Chỉ có độ dài `name` (≤ 255, FR-15) là có biên trên. |
| 12 | Path id thiếu 400 | **Giữ, nhẹ** | Không có thay đổi. |
| 13 | Range `2XX` | **Giữ, sửa lý do** | Công cụ chính là Postman + Newman (CLAUDE.md), không phải Schemathesis, nên ảnh hưởng nhỏ. Slide tr. 24 không có 201, nên dùng `2XX` là hợp lý. Mình chưa kiểm Postman import `2XX` ra sao. |
| 14 | Ví dụ chưa tốt | **Giữ, nhẹ** | Không có thay đổi. |
| 15 | Tên field trộn camelCase và snake_case | **Giữ, nhẹ** | Cách đặt tên này có sẵn trong [API] §3.3 và §4.3. |

Ngoài ra, các `x-source` mình rà lại đều trỏ đúng mục của [API] và [SRS], và các status code ghi "[SLIDE] p. 24" khớp với bảng ở slide tr. 24. Chỉ có một chỗ gắn nhãn sai, ghi ở mục A dưới đây.

## 2. Nhận xét mới (chỉ thấy được khi có context)

A. **Gắn nhãn sai nguồn.** `quantity: minimum: 1` ([dòng 470–471](week06/spec/eshop-openapi.yaml#L470-L471)) ghi `x-source: FR-06`, nhưng FR-06 là quy tắc của ô nhập trên UI. Đây nên là `x-assumption`.

B. **Thiếu header `X-Student-Id`.** Đề §6.4 và §11 (theo CLAUDE.md) yêu cầu mọi request gửi header này. Nếu sau này dùng spec để sinh collection hoặc request, header sẽ bị thiếu. Nên thêm một header parameter dùng chung, hoặc ít nhất ghi trong `info.description`.

C. **Coupon tại checkout (FR-09) chưa được ghi là gap.** SRS nói người dùng nhập mã giảm giá ở bước checkout, nhưng body ở [API] §4.3 không có field coupon, còn §5.1 là endpoint riêng và nhận `total_amount` từ client. Với FR-08 ("backend tự tính lại tổng"), chưa rõ tổng được tính lại có trừ giảm giá hay không. Nên thêm vào `x-spec-gap` của checkout.

D. **Kiểm field nhạy cảm trong response.** Theo PLAN, bước sinh schema phải kiểm "không thừa field nhạy cảm". `LoginResponse.user` đang là object rỗng. Có thể thêm `not: { required: [password] }`, căn cứ SEC-01 và FR-19 "không lộ mật khẩu" (đây là đề xuất của mình).

E. **Phần lớn response thành công không có schema để so.** Đề §6.1 yêu cầu "response shape exactly matches the spec", nhưng [API] chỉ cho body thành công của forgot-password (và một phần của login). Reset-password, checkout, và POST/PUT/DELETE sản phẩm đều để `2XX` không có body. Vậy ca schema của pool B và C sẽ không có gì để so. Spec nên ghi rõ: hình dạng response sẽ chốt ở bước audit, sau khi đọc code hoặc quan sát response thật. Vấn đề này đã được nêu trong PLAN §1 nhưng file spec chưa phản ánh.

## 3. Thứ tự sửa đề xuất

1 (thêm endpoint order, cancel, admin status) → 4 (ghi lỗi và cơ chế khóa của login) → 2 và E (schema lỗi, ghi rõ phần response chưa chốt) → 3, 9, A, B, C → các mục nhẹ.

Mình chưa sửa file và chưa tạo `spec/openapi_audit.md`. Các nhãn và mức độ ở trên là đề xuất, bạn quyết định. Nếu bạn duyệt, mình sẽ viết `openapi_audit.md` theo bảng trên và thêm dòng AI-02 trong cùng lượt. Phần kiểm bằng code (tên field thật, status thật) nên làm sau bước sinh test của cả 3 pool, hoặc trong một phiên riêng.
```

- **Used in:** Pasted by the student into the main session (prompt 10:51 07/12/2026), where it was reviewed again; input of `spec/openapi_audit.md` (header row "Inputs to this audit") and of AI-02 Artifact #5

---
