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

## Prompt003 – Claude Code (claude-opus-5-5)

- **Prompt sent:** 21:36 06/12/2026
- **Output received:** 21:44 06/12/2026
- **Task / step:** Setup – brief to Markdown, project profile, folder skeleton, skill suggestions
- **Purpose:** Convert the brief, create every folder and file the deliverables need, suggest skills, use the remote with one commit per change
- **Prompt (verbatim):**

```text
đọc file yêu cầu được đặt trong folder week06, chuyển sang file md và thêm một bản tạm bằng tiếng việt để tôi có thể đọc
dựa vào các yêu cầu về các báo cáo, docs cần nộp và các task cần thực hiện tạo các folder, file cần thiết 
gợi ý các skill cần được viết cho bài tập này
tôi đã tạo remote trên repo này git@github-home.com:thhuon/hcmus-software-testing-hw06.git, từng thay đổi tương ứng với 1 commit, ko dồn nhiều thay đổi vào 1 commit
```

- **AI output (verbatim):**

```text
Bash ls -la && ls -la week06 && ls week05 2>/dev/null | head -50
Skill
Bash cd /home/hg/source/software-testing/week06 && pdfinfo "2026.HW06.API Testing_En.pdf" | head -20 && p
Bash cd /home/hg/source/software-testing/week05 && git remote -v; git log --oneline | head -30; cat CLAUD
Bash cd /home/hg/.claude/projects/-home-hg-source-software-testing/memory/ && cat commit-messages-no-step
Bash grep -n -A3 -i "github-home" ~/.ssh/config; ls -la .claude .claude/*; ls "AI Templates" "AI Template
Đã đọc xong đề HW06 (8 trang PDF). Đang xem cấu trúc HW05 để làm theo cùng quy ước, rồi sẽ tạo repo week06.
Bash ls ../hw05-local 2>/dev/null; sed -n 1,60p week05/PLAN.md; ls week05/eshop-sut | head; cd week05/esh
Bash timeout 20 git ls-remote https://github.com/ttbhanh/eshop-sut HEAD; git remote -v; grep -n "SEC-0" a
Bash grep -rn "SEC-0" --include=*.md . | grep -v node_modules | head -20; cat api_specification.md | sed
Bash cd /tmp && timeout 30 gh api repos/angquoc/software-testing-2026-HW02-group/contents/README.md --jq
Bash cd /tmp && timeout 30 gh api repos/angquoc/software-testing-2026-HW02-group/contents/README.md --jq
Bash which node npm newman postman gh pandoc 2>&1; node -v; ls ~/.local/bin | head -30; find /home/hg/sou
Đang xem các form AI-02/03/05 của HW05 để làm khung cho HW06, rồi sẽ viết bản Markdown của đề.
Bash cd /home/hg/source/software-testing/week05 && sed -n 1,45p AI-02_AI_Audit_Report.md; echo; grep -n "
Bash sed -n 41,60p AI-02_AI_Audit_Report.md; sed -n 120,170p AI-02_AI_Audit_Report.md; echo =====; sed -n
Đã đủ bối cảnh. Bắt đầu viết bản Markdown tiếng Anh của đề và bản đọc tiếng Việt.
Write /home/hg/source/software-testing/week06/2026.HW06.API Testing_En.md
Write /home/hg/source/software-testing/week06/2026.HW06.API Testing_Vi.md
Giờ khởi tạo repo git và commit đầu tiên (`.gitignore`).
Bash cd /home/hg/source/software-testing && cat .gitconfig; cd week06 && git init -b master -q && git con
Bash git -C eshop-sut checkout -- backend/database.sqlite && git -C eshop-sut status --short && cat > .gi
Bash sed -i 's#^newman/$#/newman/#' .gitignore && tail -3 .gitignore && git commit -qam "[setup] Limit th
Tiếp theo là `CLAUDE.md` (hồ sơ dự án cho agent). Đang đọc nhanh các route trong backend để ghi đúng thông tin SUT.
Bash cd /home/hg/source/software-testing/week06/eshop-sut/backend && grep -n -E "app\.(get|post|put|delet
Viết `CLAUDE.md` cho HW06.
Write /home/hg/source/software-testing/week06/CLAUDE.md
Bash cd /home/hg/source/software-testing/week06 && git add CLAUDE.md && git commit -q -m "[setup] Add pro
Viết `PLAN.md` (tiếng Việt) — thứ tự làm bài và bảng đối chiếu với danh mục nộp §14.
Write /home/hg/source/software-testing/week06/PLAN.md
Bash git add PLAN.md && git commit -q -m "[setup] Add work plan" && git push -q 2>&1 | tail -1; git log -
Tạo khung thư mục 3 API (mỗi API 4 file theo 4 bước).
Bash for p in a b c; do P=$(echo $p | tr a-z A-Z); d=apis/pool-$p; mkdir -p $d
Tiếp: khung Postman (environment, danh sách tính năng).
Bash mkdir -p postman/environments postman/data && cat > postman/environments/local.postman_environment.j
Bash cd /home/hg/source/software-testing/week05 && sed -n 1,30p bugs/BUG_REPORT.md; echo ====; cat AI_Cri
Bash cd /home/hg/source/software-testing/week06 && mkdir -p ci/screenshots && touch ci/screenshots/.gitke
Tiếp: README, báo cáo chính và AI Critique.
Bash cat > README.md <<'EOF'
Tiếp theo là các form AI (AI-02, AI-03, AI-05) và prompt log. Đang xem form HW05 để chép cấu trúc.
Bash cd /home/hg/source/software-testing/week05 && sed -n 60,168p AI-03_AI_Disclosure_Form.md; echo =====
Bash cd /home/hg/source/software-testing/week06 && W5=../week05 &&
Bash W5=../week05 && {
Bash sed -n '/^<!-- Sample entry/,/^-->/p' ../week05/prompt_log.md | sed 's/Task 1 – AI generates the Loa
Form đã xong. Giờ viết bản đọc tiếng Việt của `CLAUDE.md` (chỉ trên máy), rồi thêm dòng AI-02 cho phiên này.
Write /home/hg/source/software-testing/week06/CLAUDE.vi.md
Bash date '+%H:%M %d/%m/%Y'; f=$(ls -t ~/.claude/projects/-home-hg-source-software-testing/*.jsonl | head
Bash python3 - <<'EOF'
Bash git status -sb | head -2; git status --short --ignored | head; git check-ignore -v "2026.HW06.API Te
Đã chuyển đề sang Markdown, tạo khung thư mục và file nộp cho HW06, và commit từng thay đổi riêng lên `master` (15 commit, đã push, local khớp remote).

## 1. Đề bài
- `week06/2026.HW06.API Testing_En.md`: bản Markdown của PDF 8 trang, đủ 17 mục, giữ nguyên câu chữ.
- `week06/2026.HW06.API Testing_Vi.md`: bản dịch tạm để đọc. Chỗ nào nghĩa khác nhau thì theo bản tiếng Anh.
- Cả hai bản, file PDF và bản đọc `CLAUDE.vi.md` chỉ nằm trên máy. Chúng có trong `.gitignore` nên không bị commit: tài liệu môn học và bản tiếng Việt không được nộp.

**Hai điểm cần biết:**
- Remote anh/chị gửi là `github-home.com`, nhưng trong `~/.ssh/config` alias tên là `github-home`. Tôi dùng `git@github-home:thhuon/hcmus-software-testing-hw06.git`, giống HW05.
- Đề §4 nói SEC-01–SEC-07 nằm trong `api_specification.md`. Trong repo EShop chúng thật ra nằm ở `README.md`, mục "Yêu cầu Bảo mật". Tôi đã ghi lại điều này trong `CLAUDE.md`.

## 2. Khung thư mục và file

| File / thư mục | Dùng cho |
| --- | --- |
| `CLAUDE.md`, `PLAN.md` | Hồ sơ dự án cho agent; kế hoạch bằng tiếng Việt, có bảng đối chiếu với danh mục nộp §14 |
| `apis/pool-{a,b,c}/01_generation … 04_execution.md` | 4 bước của đề §6 cho mỗi API: sinh, audit, mở rộng, thực thi |
| `postman/` (environment, `POSTMAN_FEATURES.md`, `data/`) | Collection, chạy theo file dữ liệu, danh sách tính năng Postman |
| `reports/newman/`, `evidence/{x-student-id,newman,postman}/` | Newman HTML và bằng chứng chống gian lận (§11) |
| `ci/CI_REPORT.md` | Báo cáo CI/CD với 2 lần chạy mẫu |
| `generator/DESIGN.md` | Thiết kế bộ sinh test; sơ đồ anh/chị **tự vẽ**, tôi không vẽ |
| `test-cases/` | File Excel, sinh bằng script từ các file Markdown |
| `bugs/BUG_REPORT.md`, README, `HW06_Report.md`, `AI_Critique.md`, AI-02/03/05, `prompt_log.md` | Báo cáo và các form; AI-02 đã có dòng Artifact #1 cho phiên này |

Tôi đề xuất một quy tắc trong `CLAUDE.md`: ở bước sinh, AI chỉ được xem đặc tả API và README, không đọc code backend hay issue cũ. Như vậy phần audit và phần "vì sao AI bỏ sót" mới có ý nghĩa.

## 3. Cần anh/chị quyết định (`PLAN.md` §1)

**Chọn 3 API, mỗi pool A, B, C một API**
- Vấn đề: nhóm chưa có bảng hay mục HW06 trong README nhóm, mà đề §5 cấm hai người trùng cùng bộ 3 API.
- Vì sao anh/chị quyết: việc chọn cần thống nhất với nhóm.
- Đề xuất: chọn API có trạng thái hoặc có phân quyền để phủ được phần chuyển trạng thái và bảo mật. Ví dụ FR-02 login (khóa tài khoản), FR-10 hủy đơn, FR-18 admin đổi trạng thái đơn.

**Nơi báo bug**
- Vấn đề: HW04 và HW05 báo bug trên repo nhóm HW02, còn đề ghi "your GitHub Issues page".
- Lựa chọn: repo nhóm (giữ nhất quán với các bài trước) hoặc Issues của repo `hcmus-software-testing-hw06`.
- Đề xuất: hỏi nhóm trước. Nếu nhóm không thêm mục HW06 thì dùng Issues của repo cá nhân.

**Quy ước commit**
- Đề xuất: `[A-FRxx][generate|audit|extend|execute|bugs] …`, theo README nhóm §3.
- Các commit setup đã dùng `[setup]`, `[report]`, `[forms]`, nên hợp với cả hai cách.

## 4. Gợi ý skill (viết chung theo chủ đề, không gắn riêng HW06)

| Skill | Mới hay dùng lại | Nội dung |
| --- | --- | --- |
| **`api-testing`** | Mới, quan trọng nhất | Sinh test case từ đặc tả qua nhiều bước: mô hình input/output → phân hoạch miền → chuyển trạng thái → bảo mật → schema. Sau đó audit (VALID / INVALID / INCOMPLETE), mở rộng kèm lý do AI bỏ sót, và script sinh file Excel. Phần sinh chính là bộ sinh test của đề §7, nên dùng được cho video demo |
| **`postman-newman-automation`** | Mới | Chuyển test case thành collection, pre-request script cho `X-Student-Id`, chạy theo dữ liệu, Newman HTML, GitHub Actions với 2 lần chạy mẫu, danh sách tính năng Postman |
| `writing-bug-reports` / `automation-bug-reporting` | Dùng lại, bổ sung | Thêm bằng chứng kiểu API: lệnh `curl`, dòng trong Newman, ảnh issue |
| `logging-ai-prompts`, `writing-test-reports`, `git-commit-conventions` | Dùng lại | Prompt log, README, report, AI-02, commit |
| `recording-test-demo-videos`, `editing-demo-videos` | Dùng lại (tùy chọn) | Video demo skill sinh test cho 1 API |

**Thứ tự nên làm (giống HW05):**
1. Làm API A bằng các prompt từng bước.
2. Rút kinh nghiệm từ API A rồi mới viết `api-testing`.
3. Dùng skill đó cho API B và C.

Skill bộ sinh test phải theo thiết kế và sơ đồ anh/chị tự quyết định, nên chỉ viết sau khi có `generator/DESIGN.md`.

Newman chưa được cài, và việc cài nằm trong bước Chuẩn bị của `PLAN.md`. Các tính năng workspace, monitor và mock server cần tài khoản Postman của anh/chị.
```

- **Used in:** `2026.HW06.API Testing_En.md` / `_Vi.md` (local), `CLAUDE.md`, `PLAN.md`, `apis/`, `postman/`, `ci/`, `generator/`, `bugs/`, README, report and form skeletons; AI-02 Artifact #1

---

## Prompt004 – Claude Code (claude-opus-5-5)

- **Prompt sent:** 21:49 06/12/2026
- **Output received:** 21:51 06/12/2026
- **Task / step:** Setup – Newman install and backend smoke test
- **Purpose:** Install Newman and try the backend
- **Prompt (verbatim):**

```text
cài newman và chạy thử backend
```

- **AI output (verbatim):**

```text
Bash npm view newman version && npm view newman-reporter-htmlextra version && npm view newman engines
Bash cat > package.json <<'EOF'
Bash npm audit --json 2>/dev/null | python3 -c "
Các bản "sửa" mà npm audit đề xuất đều là hạ cấp xuống newman 4.6.1 (bản cũ), nên tôi giữ bản mới nhất. Commit phần cài đặt:
Bash git status --short && git add package.json package-lock.json && git commit -q -m "[setup] Add Newman
Giờ khởi động backend và gọi thử.
Bash cd /home/hg/source/software-testing/week06/eshop-sut/backend
Bash cd /home/hg/source/software-testing/week06/eshop-sut && grep -n -i -E "admin@eshop|test@eshop|mật kh
Bash B=http://localhost:3000; H='X-Student-Id: 23120046'
Backend chạy tốt. Giờ thử Newman với một collection tạm (chỉ trong scratchpad, không commit) để kiểm pre-request script `X-Student-Id` và reporter htmlextra.
Bash S=/tmp/claude-1000/s/511220597062/scratchpad; W=/home/hg/source/software-testing/week06; cat > $S/sm
Bash grep -o -i "x-student-id[^<]\{0,80\}" /tmp/claude-1000/s/511220597062/scratchpad/smoke.html | head -
Bash grep -o -i -A3 "X-Student-Id" /tmp/claude-1000/s/511220597062/scratchpad/smoke.html | head -8; cd /h
Bash cd /home/hg/source/software-testing/week06 && git -C eshop-sut checkout -- backend/database.sqlite &
Bash grep -c replaceIn CLAUDE.vi.md CLAUDE.md && python3 - <<'EOF'
Cuối cùng là dòng AI-02 cho bước này (commit riêng).
Bash python3 - <<'EOF'
Newman đã cài xong, backend chạy thử ổn: 8 request `curl` và một lần chạy Newman thử đều cho kết quả đúng. Đã có 4 commit mới, đều đã push.

## Newman
- Cài Newman 6.2.3 và reporter htmlextra 1.23.1 vào `package.json` của repo, chạy bằng `npx newman`.
- `npm audit` báo 21 lỗ hổng nằm trong các gói Newman tự kéo theo. Cách sửa npm đề xuất là hạ xuống Newman 4.6.1, một bản cũ, nên tôi giữ bản mới nhất. Newman chỉ chạy trên máy với `localhost` nên rủi ro thấp.

## Chạy thử backend
Backend khởi động, cơ sở dữ liệu được nạp lại dữ liệu mẫu (2 tài khoản, 3 danh mục, 5 sản phẩm, các coupon, 0 đơn). Request nào cũng có header `X-Student-Id: 23120046`.

| Request | Kết quả |
| --- | --- |
| `GET /api/products`, `GET /api/categories` | 200 (5 sản phẩm, 3 danh mục) |
| `POST /api/login` bằng user test và admin | 200, trả về token |
| `GET /api/users/me` có token / không token | 200 / 401 |
| `GET /api/admin/orders`, `GET /api/coupons` bằng token admin | 200 |

Newman chạy một collection tạm, không commit:
- Script chạy trước mỗi request (pre-request script, đặt ở cấp collection) gắn header `X-Student-Id` đúng, 3/3 kiểm tra đều pass.
- Report HTML xuất được và có header `X-Student-Id`.

Backend đã được dừng, cổng 3000 trống.

**Cần sửa khi làm collection thật:** dòng `console.log` đang in `{{baseUrl}}` thay vì URL thật. Anh/chị sẽ chụp màn hình console này làm bằng chứng (đề §11), nên cần in URL đã thay biến. Tôi đã ghi cách sửa vào `CLAUDE.md`.

**Một điều thấy khi chạy:** response của login và của `/api/users/me` trả về cả mật khẩu dạng chữ thường (`"password":"Test1234!"`). Tôi chưa ghi điều này vào file nào, để bước AI sinh test case vẫn chỉ dựa vào đặc tả. Anh/chị tự quyết có đưa nó vào phần mở rộng hay báo bug không.

## Commit
- `5867019 [setup] Add Newman and the htmlextra reporter`
- `ea59825 [setup] Record the Newman version and the pre-request logging note`
- `e8acba6 [setup] Mark the Newman install and the backend smoke test as done`
- `bcd8735 [forms] Add AI-02 row for the Newman install and the backend smoke test`

Bản đọc `CLAUDE.vi.md` (chỉ trên máy) cũng đã cập nhật theo.

**Còn lại ở bước Chuẩn bị (anh/chị tự làm):**
- Cài Postman desktop và tạo workspace HW06.
- Chọn 3 API và kiểm không trùng với nhóm.
- Quyết nơi báo bug.
```

- **Used in:** `package.json`, `CLAUDE.md` › Postman / Newman, `PLAN.md` stage 0; AI-02 Artifact #2

---

## Prompt005 – Claude Code (claude-opus-5-5)

- **Prompt sent:** 22:00 06/12/2026
- **Output received:** 22:01 06/12/2026
- **Task / step:** Setup – read the lecture slides, propose the skills again
- **Purpose:** Read the added lecture and re-propose the skills; no Excel selection file
- **Prompt (verbatim):**

```text
tôi vừa thêm slide bài giảng vào, đọc tài liệu đó và đề xuất lại các skill cần có
ko cần làm file xlxs nữa, xóa file hiện tại nếu có
```

- **AI output (verbatim):**

```text
Bash cd /home/hg/source/software-testing && find week06 materials -newer week06/PLAN.md -type f -not -pat
Chưa có file xlsx nào được tạo nên không có gì cần xóa. Giờ đọc slide bài giảng.
Bash cd /home/hg/source/software-testing/week06 && F="EN.API Testing (Redesigned) — Requirements, Techniq
Read /tmp/claude-1000/s/511220597062/scratchpad/slide.txt
Đọc xong slide (35 trang). Trước khi đề xuất, cần cho slide vào `.gitignore` (tài liệu môn học, không commit) và ghi nguồn `[SLIDE]` vào hồ sơ dự án.
Bash python3 - <<'EOF'
Bash python3 - <<'EOF'
Tôi đã đọc slide (35 trang) và đề xuất lại bộ skill bên dưới. File Excel chọn API chưa được tạo vì anh/chị dừng trước bước đó, nên không có gì để xóa.

Slide đã được thêm vào `.gitignore` (không commit, không nộp). `CLAUDE.md` có thêm mục dẫn `[SLIDE] tr. N` theo từng chủ đề, AI-02 đã ghi lại. Có 3 commit mới, đều đã push.

## Slide thay đổi đề xuất thế nào

| Nội dung slide | Ảnh hưởng tới skill |
| --- | --- |
| tr. 6, tr. 9: assert status + schema + giá trị và đọc lại thay đổi dữ liệu sau request, "not just 200"; EP và BVA trên input | Thêm vào bước sinh test, và thành tiêu chí audit: test chỉ kiểm 200 là INCOMPLETE |
| tr. 10–13, tr. 23: kiểm theo hợp đồng (contract testing), schema chính là yêu cầu, kiểm response theo OpenAPI | Bước kiểm schema dựa trên OpenAPI, nên làm luôn mục OpenAPI tùy chọn của đề §14 |
| tr. 17, tr. 26: ma trận xác thực (không token / hết hạn / sai quyền), BOLA, OWASP API Top 10 (2023) | Bước bảo mật đối chiếu SEC-01–07 với OWASP API1–API10 |
| tr. 19, 20, 22, 24: idempotency, rate limiting, xử lý lỗi, mã HTTP | Thêm các nhóm test phi chức năng hợp với API này: gửi lặp, gửi dồn dập, đúng mã lỗi, không lộ thông tin lỗi |
| tr. 8: dữ liệu mẫu cố định, gọi thử từng endpoint trước khi chạy cả bộ | Bước chuẩn bị môi trường |
| tr. 31, tr. 34: test do AI sinh "là bản nháp cần review"; sinh test từ spec là phần định hướng, fuzzing và phân tích lỗi là phần kiểm tra lại | Cơ sở cho bước audit và thiết kế bộ sinh test (đề §7) |
| tr. 30, tr. 33: Postman Monitors; pipeline Push → Newman → Schemathesis → k6 smoke → chặn merge | Skill tự động hóa và CI |

## Bộ skill đề xuất (viết chung theo chủ đề, không gắn riêng HW06)

| Skill | Mới hay dùng lại | Các bước |
| --- | --- | --- |
| **`api-testing`** | **Mới, quan trọng nhất** | 1) Cơ sở kiểm thử và môi trường: đọc spec, chuyển sang OpenAPI (tùy chọn, có audit), gọi thử từng endpoint (tr. 8, 10). 2) **Sinh test từ spec**, mỗi bước một prompt: mô hình input/output → EP/BVA từng tham số → chuyển trạng thái + kiểm thay đổi dữ liệu → bảo mật (ma trận xác thực, BOLA, OWASP Top 10 ↔ SEC) → schema/contract → xử lý lỗi và mã HTTP → idempotency, rate limit nếu áp dụng được. 3) **Audit** theo rubric VALID / INVALID / INCOMPLETE. 4) **Mở rộng** kèm lý do AI bỏ sót. 5) Script xuất Excel. Bước 2 chính là **bộ sinh test của đề §7** (dùng cho video demo) |
| **`api-test-automation`** | **Mới** | Từ test case ra Postman collection, đặt từng loại kiểm tra theo tr. 6 (status, body, schema, header, thời gian, đọc lại dữ liệu); script trước request gắn `X-Student-Id` và in log; biến, environment, chạy theo file dữ liệu, mock server, monitor; Newman htmlextra; GitHub Actions theo tr. 33, có bước chặn merge và 2 lần chạy mẫu; phân tích test fail (tr. 34) |
| `automation-bug-reporting` | Dùng lại (week04), bổ sung | Test fail do lỗi sản phẩm → tìm issue đã có → bình luận hoặc tạo issue mới. Thêm bằng chứng kiểu API: request/response, lệnh `curl` để tái hiện, ảnh Newman report |
| `logging-ai-prompts`, `writing-test-reports`, `git-commit-conventions` | Dùng lại | Prompt log; README, report, AI-02, AI Critique; commit |
| `recording-test-demo-videos`, `editing-demo-videos` | Dùng lại (tùy chọn) | Video demo bộ sinh test trên 1 API |

**Không đề xuất:**
- Skill riêng cho contract testing: phần schema đã nằm trong `api-testing`, phần kiểm schema khi chạy nằm trong `api-test-automation`.
- Bộ test đủ 9 NFR (ý tưởng ở tr. 35): đề §6 chỉ yêu cầu phân hoạch miền, chuyển trạng thái, bảo mật và schema. Hiệu năng (NFR 1–2) đã làm ở HW05.
- Availability và logging: không kiểm được từ bên ngoài với backend demo này.

## Thứ tự nên làm
1. Làm API A bằng các prompt từng bước, để có kinh nghiệm thực tế.
2. **Anh/chị tự thiết kế và tự vẽ sơ đồ bộ sinh test** (đề §11 cấm AI vẽ), dựa trên những gì rút ra từ API A.
3. Viết `api-testing` theo đúng thiết kế đó, rồi dùng cho API B và C.
4. Viết `api-test-automation` khi chạy API A, sau đó dùng cho B, C và CI.

Mỗi skill có kèm `review-rubric.md` như HW05.

Nếu anh/chị đồng ý bộ skill này, tôi sẽ ghi vào `PLAN.md` Giai đoạn 5. Việc chọn 3 API vẫn đang chờ anh/chị quyết định.
```

- **Used in:** `CLAUDE.md` › Lecture page map, `.gitignore`; AI-02 Artifact #1 (addendum)

---

## Prompt006 – Claude Code (claude-opus-5-5)

- **Prompt sent:** 22:07 06/12/2026
- **Output received:** 22:09 06/12/2026
- **Task / step:** API selection – check FR-03, FR-08, FR-15 against the brief
- **Purpose:** Check the chosen features against the brief, not the group CSV summary
- **Prompt (verbatim):**

```text
ko xưng anh/chị nữa, trở về bình thường coi
tôi vừa bổ sung 2 file csv để thống nhất phần chọn fr giữa các thành viên trong nhóm -> check lại feature tôi chọn đã đáp ứng đúng yêu cầu đề bài chưa, chú ý là yêu cầu đề bài mới quan trọng chứ ko phải yêu cầu được tóm tắt bên trong file csv
```

- **AI output (verbatim):**

```text
Bash ls -la *.csv; for f in *.csv; do echo "===== $f"; cat "$f"; echo; done
Write /home/hg/.claude/projects/-home-hg-source-software-testing/memory/no-anh-chi-address.md
Bash cd /home/hg/.claude/projects/-home-hg-source-software-testing/memory/ && echo '- [No "anh/chị" in re
Đã ghi nhớ, từ giờ không xưng "anh/chị" nữa. Giờ đối chiếu 3 feature đã chọn với đề.
Bash cd /home/hg/source/software-testing/week06 && sed -n '/^## 1. Việc cần SV quyết định/,/^## 2/p' PLAN
Bash git add "HW06_Chon_feature_Nhom.xlsx - Chọn feature.csv" "HW06_Chon_feature_Nhom.xlsx - Hướng dẫn.cs
Bộ 3 feature bạn chọn (**A: FR-03, B: FR-08, C: FR-15**) đáp ứng đúng yêu cầu của đề. Có 2 điểm nên xử lý thêm, ghi ở cuối.

## Đối chiếu với đề

| Yêu cầu của đề | FR-03 quên / đặt lại mật khẩu | FR-08 thanh toán | FR-15 quản lý sản phẩm |
| --- | --- | --- | --- |
| §5: đúng pool A / B / C theo danh sách §4 | ✓ Pool A | ✓ Pool B (§5 lấy "checkout / order creation (FR-08, FR-10)" làm ví dụ) | ✓ Pool C (§5 lấy "admin product … with a state change (FR-15…)" làm ví dụ) |
| §4–5: endpoint có trong `api_specification.md` | ✓ §1.3, §1.4 | ✓ §4.3 | ✓ §3.3 (POST / PUT / DELETE, đọc lại bằng GET) |
| §5: không trùng bộ 3 API với thành viên khác | ✓ Ngọc chọn FR-01 / FR-07 / FR-18; An chưa chọn | | |
| §6.1 phân hoạch miền cho mọi tham số | ✓ email, resetToken, newPassword (luật mật khẩu của FR-01) | ✓ total_amount, shipping_address, nội dung giỏ, token | ✓ name ≤ 255, price > 0, category_id, description, imageUrl, id |
| §6.1 chuyển trạng thái | ✓ mạnh: OTP chưa cấp → đã cấp → đã dùng / hết hạn; OTP của email khác | ~ vừa: giỏ có hàng → đơn `pending` → giỏ bị xóa | ✓ tạo → sửa (chỉ sản phẩm đó đổi) → xóa |
| §6.1 bảo mật SEC-01–07 | ✓ SEC-07 nhắm thẳng vào FR này, cùng SEC-01, SEC-05 | ✓ SEC-02, sửa total từ client, SEC-05 | ✓ SEC-02, SEC-03 (FR-12 yêu cầu quyền admin), SEC-05 |
| §6.1 schema khớp chính xác đặc tả | ~ chỉ response của forgot-password có trong đặc tả | ✗ đặc tả không mô tả response | ✗ đặc tả không mô tả response |

## 2 điểm nên xử lý

**1. Schema không có căn cứ trong đặc tả.** Đề yêu cầu "the response shape exactly matches the spec", nhưng đặc tả chỉ ghi request body của reset-password, checkout và CRUD sản phẩm. Vấn đề này cũng có ở hầu hết các FR khác, nên không phải lý do để đổi feature. Đề xuất:
- Làm file OpenAPI cho 3 API (mục tùy chọn của §14). Khung response trong đó chỉ lấy từ những gì đặc tả và SRS ghi.
- Ghi những chỗ đặc tả còn thiếu thành phát hiện trong phần audit.

**2. Phần chuyển trạng thái của FR-08 chỉ ở mức vừa.** Ví dụ trạng thái trong §6.1 là FR-10, mà gói của bạn không có FR nào chạm tới máy trạng thái đơn hàng. FR-08 vẫn đạt, và chính §5 lấy nó làm ví dụ.
- **Giữ FR-08 (đề xuất):** đơn mới tạo phải ở `pending` (bước đầu của FR-10), giỏ bị xóa sau khi thanh toán, và thử thanh toán lần hai với giỏ rỗng (idempotency, [SLIDE] tr. 19).
- **Đổi sang FR-10 hủy đơn:** chưa ai chọn và bạn đã làm ở HW02 Pool D. Phần trạng thái mạnh hơn và có IDOR, nhưng chỉ có 1 tham số (`id`) nên phần phân hoạch miền mỏng hơn.

## Chỗ file CSV khác đề (cần theo đề)
- CSV ghi "khoảng 35 test case", đề ghi target **≥ 35** cho mỗi API.
- CSV không nhắc các yêu cầu sau của đề:
  - Audit phải **có lý do và có bản sửa** cho case INVALID / INCOMPLETE (§6.2).
  - Phải **giải thích vì sao AI bỏ sót** (§6.3).
  - **Mỗi issue phải có ảnh** (§6.5).
  - Phải nộp **Newman HTML report** (§6.4).
- SEC-04 là yêu cầu escape khi **hiển thị trên UI**. Qua API chỉ kiểm được dữ liệu có được lưu nguyên văn hay không, nên đừng ghi SEC-04 là đã test đầy đủ.
- CSV ghi báo bug ở repo nhóm HW02, còn đề ghi "your GitHub Issues page". Vẫn ổn, miễn là issue do chính bạn tạo và có ảnh.

## Commit (đã push)
- `cce14ba [setup] Add the group feature selection sheet` (2 file CSV của bạn)
- `06fb959 [setup] Record the feature check against the brief in the plan` (kết quả kiểm ở `PLAN.md` §1)
- `4ad0f97 [forms] Add AI-02 row for the feature check against the brief`

Bạn chốt giữ FR-08 hay đổi sang FR-10, và có làm OpenAPI không. Sau đó mình ghi 3 API vào `CLAUDE.md`, README §1 và tiêu đề các file trong `apis/pool-*`.
```

- **Used in:** `PLAN.md` §1; AI-02 Artifact #3

---

## Prompt007 – Claude Code (claude-opus-5-5)

- **Prompt sent:** 22:15 06/12/2026
- **Output received:** 22:18 06/12/2026
- **Task / step:** OpenAPI – description of the three APIs
- **Purpose:** Keep FR-08, write the OpenAPI file, answer whether the brief requires it
- **Prompt (verbatim):**

```text
giữ FR-08, làm OpenAPI cho 3 API
đề có yêu cầu làm openapi cho các api đã chọn ko
```

- **AI output (verbatim):**

```text
Đầu tiên ghi 3 API đã chốt vào các file dự án, sau đó viết OpenAPI.
Bash python3 -c "import openapi_spec_validator,sys;print('osv',openapi_spec_validator.__version__ if hasa
Bash python3 - <<'EOF'
Write /home/hg/source/software-testing/week06/spec/eshop-openapi.yaml
Bash cd /tmp/claude-1000/s/511220597062/scratchpad && python3 -c "import yaml;d=yaml.safe_load(open('/hom
Bash python3 - <<'EOF'
Bash git add spec/eshop-openapi.yaml && git commit -q -m "[spec] Add the OpenAPI description of the three
Đề **không bắt buộc** làm OpenAPI. Mình đã giữ FR-08, ghi 3 API đã chốt vào các file dự án và viết OpenAPI cho 3 API theo yêu cầu.

## Đề nói gì về OpenAPI
Chỉ có một dòng ở §14: *"Optionally, the API specification converted to OpenAPI (.yaml / .json); if AI-generated, audit it as well."*
- Đây là mục **tùy chọn**. Đề cũng không nói phải làm cho các API đã chọn hay cho cả đặc tả.
- Nếu file do AI sinh thì **bắt buộc phải audit**, giống như audit test case.

Vẫn nên làm, vì §6.1 yêu cầu response "exactly matches the spec", mà `api_specification.md` không mô tả response của reset-password, checkout và CRUD sản phẩm. OpenAPI là chỗ để chốt khung response làm căn cứ kiểm schema, và slide tr. 10, 23 coi schema chính là yêu cầu.

## Đã làm (4 commit, đã push)
- `867a15f [setup] Record the three selected APIs`: ghi A FR-03, B FR-08, C FR-15 vào `CLAUDE.md`, README §1, `PLAN.md` §1 và tiêu đề các file trong `apis/pool-*`. Phạm vi commit từ giờ là `[A-FR03]`, `[B-FR08]`, `[C-FR15]`, còn OpenAPI dùng `[spec]`.
- `05f08ea [spec] Add the OpenAPI description of the three APIs as generated`: file `spec/eshop-openapi.yaml`, lưu nguyên bản AI sinh để audit sau.
  - Có 12 operation: các endpoint của 3 API, cộng các endpoint hỗ trợ dùng để chuẩn bị dữ liệu và đọc lại kết quả (login, giỏ hàng, GET sản phẩm, danh mục).
  - Chỉ viết từ đặc tả API và SRS, không đọc code backend.
  - Mỗi phần tử ghi rõ nguồn gốc:
    - `x-source`: dòng tương ứng trong đặc tả hoặc SRS.
    - `x-assumption`: giá trị đặc tả không ghi, kèm lý do. Hầu hết mã lỗi 400/401/403/404 thuộc loại này, lấy theo bảng mã HTTP ở slide tr. 24.
    - `x-spec-gap`: chỗ đặc tả bỏ ngỏ, ví dụ response thành công của reset-password, checkout và CRUD sản phẩm; checkout khi giỏ rỗng; thời hạn OTP; PUT sửa toàn phần hay một phần.
- `0d0152d [forms] Add AI-02 row for the OpenAPI description`.

**Kiểm tra mới chỉ được một phần:** file đọc được như YAML, 14 tham chiếu `$ref` đều trỏ đúng chỗ, `operationId` không trùng. Lệnh lint chuẩn OpenAPI bằng Spectral qua `npx` bị hệ thống chặn quyền nên chưa chạy. Muốn lint thật thì bạn cho phép lệnh đó, hoặc tự chạy `npx @stoplight/spectral-cli lint spec/eshop-openapi.yaml`.

## Bước tiếp theo
Audit OpenAPI (`spec/openapi_audit.md`): mình đề xuất nhãn VALID / INVALID / INCOMPLETE cho từng phần tử, bạn duyệt. Phần cần bạn quyết nhiều nhất là các mã lỗi giả định từ slide, ví dụ forgot-password với email chưa đăng ký trả 404 hay trả 200 chung để không lộ tài khoản có tồn tại hay không.
```

- **Used in:** `spec/eshop-openapi.yaml`, `CLAUDE.md` › Selected APIs, README §1; AI-02 Artifact #4

---

## Prompt008 – Claude Code (claude-opus-5-5)

- **Prompt sent:** 10:29 07/12/2026
- **Output received:** 10:30 07/12/2026
- **Task / step:** API selection – confirm the choice and remove the selection sheet
- **Purpose:** Confirm the choice meets the brief and delete the group sheet files
- **Prompt (verbatim):**

```text
quyết định chọn API cho từng pool theo file xlxs là đáp ứng đủ yêu cầu đề bài đúng ko, nếu đã quyết định xong ko có chỉnh sửa gì nữa thì hãy xóa đi các file xlxs
```

- **AI output (verbatim):**

```text
Bash cd /home/hg/source/software-testing/week06 && git status --short; git diff --stat; find . -iname "*.
Bash git rm -q "HW06_Chon_feature_Nhom.xlsx - Chọn feature.csv" "HW06_Chon_feature_Nhom.xlsx - Hướng dẫn.
Bash python3 - <<'EOF'
Đúng, bộ 3 API bạn chọn trong file Excel đáp ứng đủ yêu cầu của đề.

| Yêu cầu của đề | Kết quả |
| --- | --- |
| §5: mỗi pool A, B, C một API, không dùng Pool D | ✓ A: FR-03, B: FR-08, C: FR-15 |
| §5: tìm endpoint trong `api_specification.md` | ✓ có ở §1.3–1.4, §4.3, §3.3 |
| §5: không trùng bộ 3 API với thành viên khác | ✓ Ngọc chọn FR-01 / FR-07 / FR-18, An chưa chọn. Luật nhóm còn chặt hơn đề: mỗi FR chỉ một người |
| §6.1: mỗi API có đủ phân hoạch miền, chuyển trạng thái, bảo mật, schema | ✓ |

Phần trạng thái của FR-08 chỉ ở mức vừa, nhưng đề không yêu cầu phải mạnh và bạn đã chốt giữ FR-08. Phần schema cần OpenAPI làm căn cứ vì đặc tả thiếu response; file này đã có, chỉ còn bước audit.

**Đã xóa:** repo không có file `.xlsx` nào, chỉ có 2 file CSV xuất từ file Excel của nhóm, nên mình xóa 2 file CSV đó. `CLAUDE.md` và `PLAN.md` vẫn ghi tên file nhóm, kèm ghi chú lựa chọn của các thành viên lúc chốt, để làm bằng chứng không trùng. Bản đọc `CLAUDE.vi.md` cũng đã cập nhật.

**Commit (đã push):**
- `a955402 [setup] Remove the group feature selection sheet after the final choice`
- `c06e5cf [forms] Record the final API choice in AI-02`

Nếu An chọn sau và trùng bộ thì cần kiểm lại. Theo luật mỗi FR một người của nhóm thì việc trùng không xảy ra được.
```

- **Used in:** Commit a955402 (sheet removed), `CLAUDE.md`, `PLAN.md`; AI-02 Artifact #3, column 5

---

## Prompt009 – Claude Code (claude-opus-5-5)

- **Prompt sent:** 10:51 07/12/2026
- **Output received:** 10:52 07/12/2026
- **Task / step:** OpenAPI audit – review of a pasted review
- **Purpose:** Check the pasted review comments, re-prioritise them and review the review
- **Prompt (verbatim):**

```text
<pasted_content id="b685">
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
</pasted_content id="b685">

check lại các nhận xét này, nếu có nhận xét nào ko cần thiết ngay thì đưa vị trí ưu tiên ra sau, chưa cần sửa, review lại review này
```

- **AI output (verbatim):**

```text
Bash cd /home/hg/source/software-testing/week06 && git status --short; git log --oneline -5; git diff HEA
Bash cd /home/hg/source/software-testing/week06/spec && for n in 60 67 114 226 470; do echo "--- L$n"; se
Mình chưa sửa file nào. Dưới đây là kết quả review lại bản review đó. Mình đã đối chiếu các số dòng nó dẫn (67, 114, 226, 470–471), [API], [SRS], slide và `CLAUDE.md`.

## 1. Bản review đúng ở đâu và sai ở đâu

**Đúng:**
- Các số dòng đều trỏ đúng chỗ.
- Nó tự sửa đúng lý do sai về MySQL ở mục 3 (SUT dùng SQLite).
- Nó giữ đúng quy tắc sinh test kiểu hộp đen.

**Bốn chỗ sai hoặc quá tay:**

| Mục | Vấn đề |
| --- | --- |
| **1 "Giữ, nặng hơn"** | Đọc sai `CLAUDE.md`. File ghi chuyển trạng thái FR-10 chỉ áp dụng *"where the API touches them"*, và FR-08 chỉ chạm tới bước tạo đơn `pending`. Thêm hủy đơn (§4.6) là FR-10 (chưa ai chọn), thêm admin đổi trạng thái (§6.2) là FR-18 của Ngọc: cả hai kéo phạm vi sang FR khác. **Chỉ cần thêm GET `/api/orders/my-orders` và `/api/orders/:id`** để đọc lại đơn sau checkout (kiểm `pending` và tổng tiền tự tính lại, slide tr. 9). Mức đúng là vừa, không phải "nặng hơn". |
| **4 "nặng hơn"** | Login chỉ là endpoint hỗ trợ, không nằm trong 3 API được test. Rủi ro khóa tài khoản là chuyện **thứ tự chạy test**, không phải lỗi của spec. Bản review còn bỏ sót rủi ro lớn hơn: ca reset-password của pool A **đổi mật khẩu tài khoản seed**, nên login của pool B, C sau đó sẽ fail. Việc này thuộc bước Thực thi (dùng tài khoản riêng hoặc khởi động lại backend), không thuộc OpenAPI. |
| **E "file spec chưa phản ánh"** | Sai sự thật. Mọi response `2XX` đều đã có `x-spec-gap: "Exact status and body not specified"`. Đề xuất "chốt hình dạng response sau khi đọc code hoặc quan sát response thật" còn **sai về phương pháp**: nếu lấy khung response từ chính hệ thống thì ca schema kiểm hệ thống với chính nó, và không bao giờ tìm ra lỗi. Chỗ đặc tả thiếu phải ghi thành **phát hiện của audit**, không được lấp bằng hành vi thật. |
| **B thêm `X-Student-Id` vào spec** | Header này là yêu cầu của đề đối với người test, không thuộc hợp đồng API của EShop. Đưa vào OpenAPI là mô tả sai API. Header đã được gắn bằng pre-request script cấp collection (`CLAUDE.md`). Nhiều nhất chỉ nên thêm một dòng trong `info.description`. |

**Ba chỗ nguồn còn lỏng:**
- **D:** SEC-01 nói về việc **lưu** mật khẩu, không nói về response. FR-19 nói về danh sách user của admin. Đưa `not required password` vào login cần dẫn nguồn đúng hơn là OWASP API3 (slide tr. 26) và ghi là giả định. Hơn nữa login không phải API được test.
- **2:** Body lỗi chuẩn hóa ở slide tr. 22 là mục tiêu NFR của slide, EShop không yêu cầu. Một schema `Error` giả định không thể làm căn cứ cho "khớp chính xác đặc tả". Chỉ nên ghi là gap, còn ca negative thì kiểm status và "không lộ stack trace".
- **11–15 ghi "Giữ, nhẹ"** nhưng không có hành động cụ thể nào. Mục 15 còn tự mâu thuẫn: nó thừa nhận cách đặt tên lấy từ [API], tức là OpenAPI làm đúng, vậy kết luận phải là bỏ chứ không phải giữ.

**Bản review bỏ sót một quyết định cần chốt trước:** OpenAPI có được đưa cho AI ở bước sinh test không?
- Nếu có, các status giả định lấy từ slide sẽ thành kết quả mong đợi trong test case, và phải audit OpenAPI xong trước khi sinh pool A.
- Đề xuất: **không đưa**. Bước sinh chỉ dùng [API] + [SRS] như `CLAUDE.md` đang ghi. OpenAPI dùng ở bước Audit và Thực thi, làm căn cứ kiểm schema.

## 2. Thứ tự ưu tiên lại

| Thời điểm | Mục | Hành động khi sửa |
| --- | --- | --- |
| **Ngay bây giờ, trước khi sinh pool A** | Vai trò của OpenAPI trong bước sinh (mục bản review bỏ sót) | Bạn quyết định. Đề xuất: không đưa vào bước sinh |
| | 7: forgot-password với email chưa đăng ký | Đổi 404 thành `x-spec-gap`; bạn chốt kết quả mong đợi ở bước audit của pool A |
| | 8: OTP nằm trong body | Thêm một dòng ghi chú rủi ro SEC-07 (nhẹ) |
| **Khi bắt đầu pool B** | 1 (chỉ thêm GET order), C (coupon ở checkout là gap thật: FR-09 nói nhập mã ở checkout, FR-08 bắt tính lại tổng, mà body §4.3 không có field coupon), 6 (giữ là gap, không tự đặt ra 400), 5 (401 cho cart), A (`quantity ≥ 1` đổi thành `x-assumption`), 10 | |
| **Khi bắt đầu pool C** | 9 (body của PUT bắt 3 field, mâu thuẫn với gap "sửa toàn phần hay một phần"), 3 (schema `Product` cho response chặt quá) | |
| **Bước Thực thi, không sửa spec** | 4 + rủi ro đổi mật khẩu seed, B | Ghi vào `PLAN.md` phần Thực thi: tài khoản riêng cho pool A, khởi động lại backend giữa các lượt chạy, thứ tự folder |
| **Bỏ, không làm** | 2, 11, 12, 13, 14, 15, E (đã có sẵn), D (endpoint hỗ trợ, để lại nếu sau này cần) | |

## 3. Về file `openapi_audit.md`
Bản review định viết file audit "theo bảng trên", tức là theo từng nhận xét. Đề §14 yêu cầu audit **bản OpenAPI do AI sinh**. Vì vậy bảng audit nên đi theo **từng phần tử** (operation, schema), mỗi dòng có nhãn VALID / INVALID / INCOMPLETE, lý do và bản sửa, giống cách audit test case. Các nhận xét được giữ lại ở trên sẽ thành lý do trong những dòng đó.

Lint Spectral vẫn chưa chạy được vì lần trước bị chặn quyền. Nên chạy khi sửa spec.

Nếu bạn đồng ý thứ tự này, lượt sau mình chỉ sửa nhóm "ngay bây giờ", viết phần audit tương ứng và thêm dòng AI-02. Các nhóm còn lại để tới lúc làm pool B, C.
```

- **Used in:** Reply in chat; decisions later recorded in `spec/openapi_audit.md` §3; AI-02 Artifact #5

---

## Prompt010 – Claude Code (claude-opus-5-5)

- **Prompt sent:** 11:09 07/12/2026
- **Output received:** 11:12 07/12/2026
- **Task / step:** OpenAPI audit – apply the agreed fixes and audit the pool A elements
- **Purpose:** Apply the agreed order, keep the OpenAPI file out of generation, make the fixes
- **Prompt (verbatim):**

```text
tôi đồng ý với thứ tự trên
ko đưa file cho agent trong quá trình sinh test cho API
thựic hiện chỉnh sửa các điểm cần chỉnh sửa đã được xác định ở bên trên
```

- **AI output (verbatim):**

```text
Bắt đầu với quyết định không đưa OpenAPI vào bước sinh test: ghi vào `CLAUDE.md` và `PLAN.md`.
Bash cd /home/hg/source/software-testing/week06 && grep -n "Black-box generation" CLAUDE.md; grep -n "Opt
Bash python3 - <<'EOF'
Giờ sửa 2 điểm của pool A trong spec, mỗi điểm một commit.
Bash python3 - <<'EOF'
Thêm `x-risk` vào danh sách extension ở phần mô tả đầu file cho đồng bộ, rồi kiểm lại cấu trúc file:
Bash python3 - <<'EOF'
Viết file audit `spec/openapi_audit.md`: chấm các phần tử của pool A, các nhóm còn lại ghi vào danh sách chờ.
Write /home/hg/source/software-testing/week06/spec/openapi_audit.md
Bash git add spec/openapi_audit.md && git commit -q -m "[spec] Add the audit of the pool A elements of th
Bash python3 - <<'EOF'
Bash python3 - <<'EOF'
Mình đã sửa xong các điểm thuộc nhóm "ngay bây giờ", viết audit cho phần pool A và ghi lại các nhóm chờ. Có 7 commit, đều đã push.

## Đã làm
1. **Không đưa OpenAPI cho AI lúc sinh test** (`3a6510c`). Đã ghi quy tắc này vào `CLAUDE.md` và `PLAN.md`, kèm nguyên tắc: chỗ nào đặc tả bỏ trống thì giữ là `x-spec-gap` và coi là phát hiện của audit, không lấp bằng code hay response thật.
2. **Sửa spec cho pool A:**
   - `5a5ada8`: bỏ response `404` của forgot-password. Trường hợp email chưa đăng ký chuyển thành `x-spec-gap`, vì SRS không nói câu trả lời có được lộ tài khoản hay không.
   - `3ee3e83`, `72e6e66`: thêm `x-risk` SEC-07 cho việc OTP nằm trong response body, và liệt kê `x-risk` ở phần mô tả đầu file.
3. **`spec/openapi_audit.md`** (`c72a0cd`):
   - Bảng audit theo từng phần tử của pool A: 12 phần tử, đề xuất 8 VALID, 1 INVALID, 3 INCOMPLETE. Cột "Student" để trống cho bạn xác nhận. INVALID là `404` (không có nguồn); INCOMPLETE là OTP chưa ghi rủi ro, và `400` có status giả định nhưng chưa biết body lỗi.
   - Bảng các chỗ đặc tả bỏ trống, ghi là phát hiện của audit.
   - Danh sách nhận xét đang chờ, xếp theo lúc làm: pool B, pool C, bước Thực thi, và nhóm bỏ kèm lý do. Sau này không phải review lại từ đầu.
4. **`PLAN.md` Giai đoạn 4** (`e1768be`), ghi kế hoạch dữ liệu test dùng chung giữa các pool:
   - Pool A dùng tài khoản riêng, vì ca reset sẽ đổi mật khẩu tài khoản seed.
   - Tránh khóa tài khoản 30 giây (FR-02) trên tài khoản mà pool B, C cần dùng để lấy token.
   - Khởi động lại backend trước mỗi lượt chạy chính thức.
   - Xếp thứ tự folder trong collection: lấy token trước, các ca làm đổi trạng thái tài khoản chạy sau cùng.
5. **AI-02** (`f9126f4`): thêm dòng Artifact #5 và cập nhật cột "SV sửa" của Artifact #4.

## Còn mở
- Bạn cần xác nhận nhãn audit pool A, và chốt kết quả mong đợi cho email chưa đăng ký (404 hay 200 chung). Việc chốt này làm ở bước audit test case của pool A.
- Lint Spectral chưa chạy vì lệnh `npx` bị chặn quyền. Hiện file mới chỉ được kiểm là đọc được như YAML và mọi `$ref` trỏ đúng chỗ.
- File `CLAUDE.vi.md` không còn trên máy (chắc bạn đã đọc xong và xóa), nên mình không tạo lại.

Bước tiếp theo theo `PLAN.md` là sinh test cho pool A. Bước con đầu tiên là mô hình input/output của forgot-password và reset-password, chỉ dựa trên đặc tả và SRS.
```

- **Used in:** `spec/eshop-openapi.yaml` (fixes), `spec/openapi_audit.md`, `CLAUDE.md` › Black-box generation, `PLAN.md` stage 4; AI-02 Artifacts #4, #5

---

## Prompt011 – Claude Code (claude-opus-5-5)

- **Prompt sent:** 11:49 07/12/2026
- **Output received:** 11:49 07/12/2026
- **Task / step:** Brief check – adapting the spec to the API, and using skills
- **Purpose:** Answer whether the spec may follow the API's behaviour and whether skills are forbidden
- **Prompt (verbatim):**

```text
check lại yêu cầu của bài tập là có được điều chỉnh spec cho phù hợp với tình trạng của API không hay là phải tuân theo toàn bộ spec hiện có của eshop?
và có dòng nào cấm dùng skill để viết test ki
```

- **AI output (verbatim):**

```text
Bash cd /home/hg/source/software-testing && cat ___2026.Homework.Policies.md; grep -n -i -E "skill|spec|s
Trả lời ngắn: **không có dòng nào cho phép sửa spec theo API hiện tại, và cũng không có dòng nào cấm dùng skill.** Bên dưới là các câu trích từ đề (`2026.HW06.API Testing_En.md`) và quy định chung (`___2026.Homework.Policies.md`).

## 1. Có được chỉnh spec cho khớp với API hiện tại không?

Đề không có câu nào nói thẳng "được sửa" hay "không được sửa" spec. Nhưng mọi chỗ nhắc tới spec đều coi spec là **căn cứ để so (oracle)**, còn API là thứ bị kiểm:

| Chỗ trong đề | Câu gốc | Ý nghĩa |
| --- | --- | --- |
| §6.1 | *"Provide the SUT's API specification to an AI tool… schema validation (**the response shape exactly matches the spec**)"* | Response của API phải khớp spec. Nếu sửa spec theo API thì ca schema luôn pass và không còn ý nghĩa |
| §6.5 | *"Report any **genuine bugs** you find"* | Chỗ API khác spec chính là bug cần báo. Sửa spec cho khớp là giấu bug |
| §3 | *"Use AI to generate API test cases **from the SUT's API specification**"* | Test sinh từ spec có sẵn của EShop |
| §14 (tùy chọn) | *"the API specification **converted** to OpenAPI…; if AI-generated, **audit it** as well"* | Chỉ cho phép **chuyển định dạng** spec sang OpenAPI. Audit là kiểm bản chuyển có đúng với spec gốc không, không phải kiểm có khớp API không |

Kết luận: **phải theo spec hiện có của EShop**, tức `api_specification.md` cùng SRS và SEC-01–07 trong `README.md`. README nhóm cũng ghi *"Đặc tả (oracle): README.md của repo EShop"*.

File OpenAPI của mình đang làm đúng hướng này:
- Chỗ spec có ghi thì chép đúng spec.
- Chỗ spec bỏ trống thì ghi `x-spec-gap`. Đây là phát hiện về spec, không lấy từ code hay response thật.
- Mã trạng thái spec không ghi thì đánh dấu `x-assumption` kèm nguồn (slide tr. 24).

Quy tắc này đã có trong `CLAUDE.md`. Chỉ có một vùng xám: khi `api_specification.md` và SRS **mâu thuẫn nhau**, ví dụ §4.6 ghi "hủy khi chưa giao" còn FR-10 ghi "user không hủy được khi đang `shipping`". Bên nào thắng là quyết định của bạn ở bước audit, và phải ghi rõ lý do. Vẫn không được lấy hành vi thật của API làm lý do.

## 2. Có dòng nào cấm dùng skill để viết test không?

**Không có.** Ngược lại, đề **khuyến khích** dùng skill ở 3 chỗ:

| Chỗ trong đề | Câu gốc |
| --- | --- |
| §2 | *"You are **encouraged to build Agent Skills** that can automatically perform these activities on similar exercises."* |
| §7 | Bộ sinh test bằng AI: *"given the API specification, it **produces test cases automatically**… You are encouraged to **implement it as a reusable Agent Skill** and submit a demonstration video… showing it generate tests for one API."* (10 điểm trong bảng §15) |
| §9 | *"you are encouraged to create a skill or rule that extracts the information above automatically"* (ghi log AI) |

Các ràng buộc cần giữ khi dùng skill:
- **§2 / §6.1:** không được dùng *"a single, generic prompt such as 'generate all the API test cases from the spec and run them'"*. Skill vẫn phải đi **từng bước của kỹ thuật**: mô hình input/output → phân hoạch miền → chuyển trạng thái → bảo mật → schema. Mỗi bước có kết quả riêng để review. Một skill chạy một lần ra hết test thì dễ bị coi là đúng kiểu prompt chung mà đề cấm.
- **§6.2:** người vẫn phải audit từng test case. Skill không thay được bước VALID / INVALID / INCOMPLETE.
- **§9:** mỗi lần dùng skill vẫn phải ghi vào AI Audit Report (prompt, output, thời gian).
- **§11:** sơ đồ thiết kế bộ sinh test phải tự vẽ. Skill thì AI viết được, sơ đồ thì không.
- **§17:** không gửi skill cho thành viên khác, vì chép prompt bị 0 điểm cả hai.

Kế hoạch hiện tại đi đúng các ràng buộc này: làm pool A bằng các prompt từng bước trước, sau đó viết skill `api-testing` theo thiết kế bạn tự vẽ, rồi dùng skill cho pool B và C.

Lượt này mình không sửa file nào, vì các quy tắc trên đã có trong `CLAUDE.md` và `PLAN.md`.
```

- **Used in:** not used (answer in chat)

---

## Prompt012 – Claude Code (claude-opus-5-5)

- **Prompt sent:** 12:05 07/12/2026
- **Output received:** 12:06 07/12/2026
- **Task / step:** Skills – propose the skill list before writing
- **Purpose:** Propose long-term, generic skills; write only after approval
- **Prompt (verbatim):**

```text
đề xuất các skill sẽ viết trước, chưa cần viết, chỉ viết khi tôi đã approve bạn sẽ viết các skill nào
chú ý các skill này được viết cho mục đích lâu dài và có thể tái sử dụng, ko bị bó hẹp trong bài tập này -> ko nhắc đến tên bài tập, tên tôi, tên môn học,..... trong các skill, các skill cần được viết đủ tổng quát để agent ko bị ảnh hưởng context môn học quá nhiều
```

- **AI output (verbatim):**

```text
Dừng viết. Kiểm nhanh các file skill đã lỡ tạo và các skill cũ định dùng lại xem có chỗ nào gắn với môn học không:
Bash cd /home/hg/source/software-testing && git -C week06 status --short; for f in week06/skills/README.m
Cập nhật memory về quy tắc viết skill trước khi đề xuất:
Bash cd /home/hg/.claude/projects/-home-hg-source-software-testing/memory/ && python3 - <<'EOF'
Mình đã dừng viết. Dưới đây là danh sách skill đề xuất; mình chỉ viết những skill bạn duyệt.

Quy tắc mới đã ghi vào memory:
- Trong skill không nhắc tên bài tập, tên môn, tên bạn hay mã số sinh viên, cũng không dùng các từ "student", "homework", "assignment".
- Không dẫn số trang slide. Skill chỉ dẫn các nguồn lâu dài như ISTQB, OWASP, RFC và tài liệu chính thức của công cụ.
- Mọi giá trị riêng của bài nằm ở `CLAUDE.md` của dự án.

## Các file đã lỡ tạo trước khi bạn dừng
- **Đã commit** (`9d88785`): `skills/README.md`, `skills/SOURCES.md`, `skills/review-rubric-shared.md`. Hai file đầu vẫn còn chữ "assignment", "homework", "course lecture" và số trang slide. File thứ ba thì sạch.
- **Chưa commit:** bản nháp `skills/api-testing/SKILL.md`, có 20 chỗ dính môn học (số trang slide, "assignment").

## Đề xuất

| # | Skill | Loại | Nội dung (các bước) | File kèm |
| ---: | --- | --- | --- | --- |
| 1 | **`api-test-design`** | Mới | Chuyển đặc tả sang OpenAPI và audit (tùy chọn) → **Sinh test**, mỗi bước con một prompt: mô hình input/output → phân hoạch miền và giá trị biên → chuyển trạng thái → bảo mật (ma trận xác thực, BOLA/IDOR, quyền theo field và theo chức năng, injection, đối chiếu OWASP API Top 10 với mã yêu cầu bảo mật của dự án) → schema, lỗi và gửi lặp → **Audit** (VALID / INVALID / INCOMPLETE, lý do, bản sửa, các chỗ đặc tả bỏ trống) → **Mở rộng** (case do người viết, "vì sao AI bỏ sót" do người ghi) → xuất workbook Excel | template cho các file sinh, audit, mở rộng, audit OpenAPI; `build_test_cases_xlsx.py`; rubric |
| 2 | **`api-test-automation`** | Mới | Thiết kế collection (folder, biến, cách lấy token, header bắt buộc gắn bằng script cấp collection, dữ liệu test và cách reset trạng thái, folder chạy theo file dữ liệu) → sinh request cho một API, mỗi case kiểm status + body + schema + đọc lại kết quả → review request (bảng kiểm, và thử cho assertion fail khi response sai) → chạy Newman trên hệ thống vừa khởi động lại, xuất report, rút bảng kết quả, phân loại fail (lỗi sản phẩm / lỗi test / môi trường / đặc tả bỏ trống) → pipeline CI (GitHub Actions, cách xử lý các case đang bắt bug thật, lần chạy mẫu) → danh sách tính năng Postman đã dùng | template cho file thiết kế collection và `api-tests.yml`; `newman_results.py` (đọc JSON của Newman, ra bảng kết quả theo từng case); rubric |
| 3 | `automation-bug-reporting` | Dùng lại, sửa | Giữ quy trình tìm issue trùng → bình luận vào issue cũ hoặc tạo issue mới. Thêm bằng chứng kiểu API: request/response, lệnh `curl` để tái hiện, ảnh report Newman. Bỏ chỗ trỏ vào các bước nội bộ của skill UI cũ và chữ "assignment" | template bug report (bản cũ thiếu file này), script đính ảnh |
| 4 | `git-commit-conventions` | Dùng lại nguyên bản | Chép sang, chỉ sửa câu chữ nếu còn dính môn học | – |
| 5 | `logging-ai-prompts` (đổi tên thành `ai-session-logging`) | Dùng lại, **viết lại** | Trích prompt và output kèm thời gian từ transcript của Claude Code ra file log. Định dạng log và việc ghi sang biểu mẫu nào do `CLAUDE.md` quyết định. Bản cũ gắn chặt với môn (16 chữ "student", AI-02), nên cần viết lại | script trích transcript (nếu bản cũ có) |

**Không viết skill riêng cho:**
- OpenAPI: đã gộp thành bước tùy chọn trong skill 1.
- Báo cáo và form AI-02, AI-03: đây là biểu mẫu riêng của môn, để ở mức dự án.
- Video demo: dùng lại `recording-test-demo-videos` và `editing-demo-videos` nếu có quay.

**Liên quan tới bộ sinh test của đề §7:** bộ sinh chính là bước "Sinh test" của skill 1. Đề yêu cầu sơ đồ tự vẽ và quyết định thiết kế là của bạn, nên các quyết định dưới đây cần bạn duyệt rõ ràng. Sau đó bạn vẽ sơ đồ từ chúng.
- **Input:** đặc tả + yêu cầu + yêu cầu bảo mật. Không cho AI đọc code, bug cũ hay file AI chưa audit.
- **5 bước con theo thứ tự trên,** mỗi bước được lưu nguyên bản AI sinh.
- **Kết quả mong đợi chỉ lấy từ đặc tả.** Chỗ đặc tả im lặng thì ghi là bỏ trống và để người quyết.
- **Đầu ra:** bảng case với các cột `ID | Technique | Target | Preconditions | Request | Expected | Source`, cuối file có bảng độ phủ.

## Cần bạn quyết định

**Duyệt skill nào**
- Mình chỉ viết những skill được duyệt, và đây là bộ skill dùng cho cả 3 pool.
- Đề xuất: duyệt 1–4, còn 5 tùy bạn.

**Tên skill 1: `api-test-design` hay `api-testing`**
- Tên này đi theo bạn sang các dự án sau.
- Đề xuất `api-test-design`, để tách rõ với skill tự động hóa (skill 2).

**Skill 2 gắn với Postman/Newman hay viết trung lập công cụ**
- Viết trung lập thì dùng lại được rộng hơn, nhưng các bước sẽ kém cụ thể.
- Đề xuất: Postman/Newman là công cụ chính, kèm một đoạn ngắn ánh xạ sang REST Assured / Karate.

**Xử lý các file đã lỡ tạo**
- Cần quyết vì `README.md` và `SOURCES.md` trong commit `9d88785` đang dính môn học.
- Lựa chọn: viết lại hai file đó ngay trong commit đầu tiên sau khi bạn duyệt, hoặc revert bằng một commit riêng.
- Với bản nháp `api-testing/SKILL.md`: giữ ngoài git để viết lại, hoặc xóa.
- Đề xuất: viết lại `README.md` và `SOURCES.md` sau khi duyệt, xóa bản nháp và viết lại từ đầu theo quy tắc mới.

Lượt này mình không commit gì thêm.
```

- **Used in:** Reply in chat; AI-02 Artifact #S1

---

## Prompt013 – Claude Code (claude-opus-5-5)

- **Prompt sent:** 15:09 07/12/2026
- **Output received:** 15:12 07/12/2026
- **Task / step:** Skills – trace each proposed skill to the brief and the lecture
- **Purpose:** Show which requirement each skill comes from, and cut overreach
- **Prompt (verbatim):**

```text
dựa vào tài liệu, yêu cầu nào để bạn đề xuất các skill trên 
đảm bảo các skill ko đc làm quá vấn đề, bịa, etc
```

- **AI output (verbatim):**

```text
Bash Count lines and list headings of the brief
Bash Read the brief from section 2 onwards
Bash List installed skills and per-week skill folders
Bash Extract slide text, find keyword pages, list reused skill files
Bash Check slide page content and reused skill files
Mình đối chiếu lại từng phần với đề (brief), slide và các skill cũ. Có một chỗ mình nói sai trước đó và một số phần làm quá yêu cầu. Danh sách bên dưới đã sửa lại, và vẫn chưa viết skill nào.

## 1. Chỗ mình nói sai
- Trước đó mình nói skill `automation-bug-reporting` cũ "thiếu template". Điều này **không đúng**: `week04/skills/automation-bug-reporting/templates/bug-report.md` đã có sẵn, và `SKILL.md` (dòng 34) có trỏ tới nó. Skill này chỉ cần sửa, không cần thêm file.

## 2. Nguồn của từng skill

**Skill 1 – thiết kế test API (`api-test-design`)**

| Phần | Nguồn | Kết luận |
| --- | --- | --- |
| Sinh test theo từng bước, mỗi bước một prompt | Đề §2 (không dùng một prompt chung chung), §6.1 ("step by step") | Giữ |
| 4 nhóm case: phân hoạch miền trên mọi tham số, chuyển trạng thái, bảo mật SEC-01–07, kiểm schema | Đề §6.1, §3 | Giữ, và đây là 4 bước sinh **bắt buộc** |
| Mô hình input/output đi trước | Không có nguồn, là ý của mình | **Gộp** vào bước phân hoạch miền như phần chuẩn bị, không tách thành bước riêng |
| Ma trận xác thực (thiếu, hết hạn hoặc sai role token), BOLA | Slide p.17. IDOR, role escalation và SQL injection lấy từ ví dụ ở đề §6.1 | Giữ, làm trong bước bảo mật |
| Đối chiếu đủ OWASP API Top 10 | Slide p.26 chỉ liệt kê danh sách. Đề chỉ yêu cầu SEC-01–07 | **Thu hẹp**: OWASP chỉ dùng để phân loại case bảo mật, không bắt phải phủ đủ 10 mục |
| Thêm case gửi lặp (idempotency) | Slide p.19, nhưng đó là phần NFR. Đề §6.1 không yêu cầu | **Bỏ khỏi phần bắt buộc**. Chỉ làm khi đặc tả có nêu |
| Mỗi kiểu lỗi một case âm, không lộ stack trace | Slide p.22, p.9 (positive và negative) | Giữ, nhưng chỉ kiểm status và việc không có stack trace. Không tự đặt ra schema cho body lỗi |
| Audit VALID / INVALID / INCOMPLETE, có lý do và bản sửa | Đề §6.2 | Giữ |
| Ghi các chỗ đặc tả bỏ trống | Quyết định của bạn ngày 07/12 ("đặc tả là oracle"). Đề không nói tới | Giữ, nhưng ghi trong lý do audit, không tách ra file riêng |
| Mở rộng ≥ 5 case, kèm lý do AI bỏ sót (3 loại) | Đề §6.3 | Giữ. Con số 5 đọc từ `CLAUDE.md`, không ghi cứng trong skill |
| Xuất workbook Excel | Đề §14 | Giữ. Script xuất là cách làm do mình chọn |
| Bước OpenAPI và audit nó | Đề §14 (tùy chọn, file do AI viết thì phải audit) | Giữ, là bước tùy chọn |
| Skill này đóng vai bộ sinh test | Đề §7 và §2 khuyến khích | Giữ. Sơ đồ do bạn tự vẽ (đề §11) |
| Rubric review | Quy ước bạn dùng ở các tuần 3–5, đề không yêu cầu | Giữ ngắn, chỉ các tiêu chí kiểm được |

Lưu ý: slide p.34 nói "Feed the OpenAPI file", nhưng bạn đã quyết định không đưa OpenAPI cho AI khi sinh test, để status code giả định không lọt vào kết quả mong đợi. Skill sẽ ghi đây là lựa chọn của dự án (đọc từ `CLAUDE.md`), không ghi thành quy tắc cố định.

**Skill 2 – tự động hóa test API (`api-test-automation`)**

| Phần | Nguồn | Kết luận |
| --- | --- | --- |
| Chạy bằng Postman + Newman, xuất report HTML | Đề §6.4, §14 | Giữ |
| Header bắt buộc gắn bằng pre-request script và ghi log | Đề §6.4, §11 | Giữ. Ảnh chụp console do bạn tự chụp |
| Kiểm status, schema và giá trị, rồi đọc lại tác dụng phụ | Slide p.6, p.9 | Giữ |
| Chạy theo file dữ liệu, liệt kê tính năng Postman đã dùng | Đề §6 ("as many Postman features…"), §14 | Giữ. Các tính năng cloud (monitor, mock, workspace) do bạn tự làm và chụp bằng chứng |
| Review các request do AI sinh | Đề §2, slide p.31 ("draft to review") | Giữ |
| Cố ý làm assertion fail để thử | Không có nguồn | **Chuyển sang tùy chọn**, ghi rõ là ý của mình |
| Phân loại các case fail | Slide p.34 (failure triage). Đề §6.5 chỉ nói "genuine bugs" | Giữ |
| `newman_results.py` để đếm số case đã chạy / pass / fail | Đề §14 (test summary trong README) | Giữ |
| CI trên GitHub Actions với 2 lần chạy mẫu | Đề §6, §14, slide p.33 | Giữ |
| Đoạn ánh xạ sang REST Assured / Karate | Đề §6.4 cho phép dùng công cụ khác | **Bỏ**. Mình không chạy thử được, viết vào thì thành hướng dẫn chưa kiểm chứng |

**Ba skill còn lại**

| Skill | Nguồn | Kết luận |
| --- | --- | --- |
| 3 `automation-bug-reporting` | Đề §6.5 (Markdown + GitHub Issues + ảnh), §14 | Sửa: thêm bằng chứng kiểu API (request/response, ảnh report). Lệnh `curl` để tái hiện chỉ là tùy chọn. Bỏ chỗ trỏ vào skill UI |
| 4 `git-commit-conventions` | Đề §12 (mỗi bước một commit, nộp log) | Chép sang. Bản week05 có 0 chữ "student" |
| 5 `ai-session-logging` | **Đề §9** ("encouraged to create a skill or rule that extracts the information above automatically after an AI session") | **Nâng từ tùy chọn lên nên làm**: đề nêu đích danh. Bản cũ có 14 chữ "student" nên phải viết lại |

**Không đưa vào skill nào:** rate limit (p.20), latency/performance, Schemathesis/fuzzing, Pact/contract giữa các service, và các NFR khác trên slide. Đề không yêu cầu, và EShop cũng không có đặc tả cho các phần này.

## 3. Các quy tắc chống bịa sẽ ghi trong mỗi skill
- **Kết quả mong đợi chỉ lấy từ đặc tả và tài liệu yêu cầu.** Chỗ đặc tả bỏ trống thì ghi là bỏ trống và để người quyết. Không lấp bằng code hay bằng response quan sát được.
- **Không bịa dữ liệu.** Không tạo endpoint, field hay status ngoài đặc tả. Tài khoản và dữ liệu seed đọc từ file của dự án.
- **Mỗi con số và quy tắc phải ghi nguồn**, nếu không có nguồn thì đánh dấu `assumption`. Các ngưỡng (số case, số case thêm) đọc từ `CLAUDE.md`.
- **Kết quả Pass/Fail chỉ lấy từ output Newman thật.** Agent không tự điền kết quả, không viết report hay ảnh chụp, không nói "đã pass" khi chưa chạy.
- **Các nhãn, mức độ nghiêm trọng và lý do AI bỏ sót đều là đề xuất** (`(proposed)`) cho tới khi người xác nhận.
- **Mô tả công cụ phải kiểm được**: lấy theo tài liệu chính thức hoặc kiểm bằng lệnh `--help` của bản đang cài. Không viết cho công cụ chưa chạy thử.

## 4. Danh sách đề xuất sau khi sửa
1. `api-test-design`: 4 bước sinh bắt buộc theo đề §6.1, sau đó audit, mở rộng và xuất Excel. OpenAPI là bước tùy chọn.
2. `api-test-automation`: chỉ cho Postman/Newman, không có phần ánh xạ sang công cụ khác.
3. `automation-bug-reporting`: sửa, dùng template sẵn có.
4. `git-commit-conventions`: chép nguyên.
5. `ai-session-logging`: viết lại, nên làm vì đề §9 khuyến khích đích danh.

`README.md` và `SOURCES.md` trong commit `9d88785` sẽ được viết lại trong commit đầu tiên sau khi bạn duyệt: bỏ số trang slide và các chữ "assignment", "homework". Bản nháp `api-testing/SKILL.md` chưa commit sẽ bị xóa.

Bạn duyệt danh sách này, hoặc chỉ ra skill hay phần nào cần bỏ, thì mình mới viết.
```

- **Used in:** Reply in chat; AI-02 Artifact #S1

---

## Prompt014 – Claude Code (claude-opus-5-5)

- **Prompt sent:** 15:16 07/12/2026
- **Output received:** 15:31 07/12/2026
- **Task / step:** Skills – write the five approved skills with Vietnamese reading copies
- **Purpose:** Write the five skills and a temporary Vietnamese copy of each
- **Prompt (verbatim):**

```text
duyệt cả 5 skill, viết đi, với mỗi skill thêm một bản tạm bằng tiếng việt để tôi có thể đọc và duyệt
```

- **AI output (verbatim):**

```text
Bắt đầu viết. Trước hết mình đọc lại các skill cũ và bản nháp để giữ đúng định dạng.
Bash Read the existing bug-reporting skill files
Bash Read git-commit-conventions and shared rubric
Bash Read the prompt-logging skill and script
Bash Read the uncommitted draft skill and repo status
Bash Check skill install location, openpyxl and reusable files
Bash Read AI-02 form and pool A skeleton files
Bash Read AI-02 form and pool A skeleton files
Bash Check ignore rules, prompt log header, LibreOffice
Đã đọc xong các skill cũ. Giờ viết `SOURCES.md` và `README.md` mới (commit đầu tiên), sau đó lần lượt từng skill.
Bash Delete the uncommitted draft skill folder
Write /home/hg/source/software-testing/week06/skills/SOURCES.md
Write /home/hg/source/software-testing/week06/skills/README.md
Bash Check for project words, commit and push the index
Commit đầu đã push (`75a3082`). Tiếp theo là skill 1, `api-test-design`.
Write /home/hg/source/software-testing/week06/skills/api-test-design/SKILL.md
Edit /home/hg/source/software-testing/week06/skills/api-test-design/SKILL.md
Write /home/hg/source/software-testing/week06/skills/api-test-design/review-rubric.md
Bash Fix table separators and pipes inside rubric cells
Giờ đến các template của skill 1.
Write /home/hg/source/software-testing/week06/skills/api-test-design/templates/generation.md
Write /home/hg/source/software-testing/week06/skills/api-test-design/templates/audit.md
Write /home/hg/source/software-testing/week06/skills/api-test-design/templates/extension.md
Write /home/hg/source/software-testing/week06/skills/api-test-design/templates/contract-audit.md
Write /home/hg/source/software-testing/week06/skills/api-test-design/scripts/build_test_cases_xlsx.py
Viết xong script, giờ chạy thử trên dữ liệu mẫu trong scratchpad.
Bash Run the workbook script on sample step files
Bash Add duplicate-audit check, retest, scan for project words
Bash Commit and push the api-test-design skill
Skill 1 đã push (`323b8c6`). Với skill 2, mình chạy Newman thật một lần trong scratchpad để lấy đúng cấu trúc JSON report, trước khi viết `newman_results.py`.
Bash Run Newman on a probe collection and inspect the JSON report
Bash Inspect request error fields and confirm backend stopped
Write /home/hg/source/software-testing/week06/skills/api-test-automation/scripts/newman_results.py
Bash Test the results script on the probe report
Bảng kết quả đúng. Mình kiểm thêm hai trường hợp: script ném lỗi ngoài `pm.test`, và một case chạy qua hai iteration của file dữ liệu.
Bash Test script-error and data-file iteration handling
Bash Add assertion-name IDs and test with a data file
`newman_results.py` chạy đúng ở cả ba lần chạy Newman thật. Giờ viết `SKILL.md`, rubric và các template của skill 2.
Write /home/hg/source/software-testing/week06/skills/api-test-automation/SKILL.md
Write /home/hg/source/software-testing/week06/skills/api-test-automation/templates/collection-design.md
Write /home/hg/source/software-testing/week06/skills/api-test-automation/templates/execution.md
Write /home/hg/source/software-testing/week06/skills/api-test-automation/templates/api-tests.yml
Write /home/hg/source/software-testing/week06/skills/api-test-automation/review-rubric.md
Bash Verify Postman assertion methods, YAML, and Newman flags
Bash Check json reporter flag and the assertion methods in a real run
`jsonSchema`, `header` và đoạn script header cấp collection đều chạy đúng trên Newman 6.2.3. Giờ commit skill 2.
Bash Scan for project words, commit and push skill 2
Skill 2 đã push (`6aebd93`). Tiếp theo là skill 3, `automation-bug-reporting`: tổng quát hóa cho cả test UI và test API.
Bash Copy the screenshot upload script into the new skill
Write /home/hg/source/software-testing/week06/skills/automation-bug-reporting/SKILL.md
Write /home/hg/source/software-testing/week06/skills/automation-bug-reporting/templates/bug-report.md
Write /home/hg/source/software-testing/week06/skills/automation-bug-reporting/review-rubric.md
Bash Commit skill 3, copy git-commit-conventions with wording fix
Bash Locate the message format section
Bash Let project message format win, commit skill 4
Skill 4 đã push (`7ce73dd`). Cuối cùng là skill 5, `ai-session-logging`: viết lại SKILL và sửa script cho tổng quát.
Bash Copy and generalise the transcript extraction script
Bash Preview log entries from this session without writing
Script chạy đúng: dùng giờ máy theo mặc định, đổi được bằng `--tz`, và không ghi gì khi chỉ dùng `--list`. Giờ viết `SKILL.md` và rubric.
Write /home/hg/source/software-testing/week06/skills/ai-session-logging/SKILL.md
Write /home/hg/source/software-testing/week06/skills/ai-session-logging/review-rubric.md
Bash Scan, commit and push skill 5
Cả 5 skill đã push. Giờ viết bản đọc tiếng Việt `SKILL.vi.md` cho từng skill. Các file này đã nằm trong `.gitignore`, nên chỉ có trên máy.
Write /home/hg/source/software-testing/week06/skills/api-test-design/SKILL.vi.md
Write /home/hg/source/software-testing/week06/skills/api-test-automation/SKILL.vi.md
Write /home/hg/source/software-testing/week06/skills/automation-bug-reporting/SKILL.vi.md
Bash Re-read the top of the committed git skill
Write /home/hg/source/software-testing/week06/skills/git-commit-conventions/SKILL.vi.md
Write /home/hg/source/software-testing/week06/skills/ai-session-logging/SKILL.vi.md
Đã xong 5 bản tiếng Việt. Giờ kiểm `.gitignore`, rồi cập nhật `CLAUDE.md` và thêm dòng AI-02.
Bash Confirm VI copies are ignored, find skill mentions in CLAUDE.md
Bash Add skills section to CLAUDE.md and commit
Bảng pipeline trong `CLAUDE.md` vẫn ghi 5 bước con Sinh, trong khi skill đã gộp lại còn 4. Mình sửa cho khớp bằng một commit riêng.
Bash Find the Generate row in CLAUDE.md
Bash Align Generate sub-steps in CLAUDE.md and commit
Giờ thêm dòng AI-02 `Artifact #S1` cho đợt viết skill này.
Bash Add AI-02 row for the skills and commit
Bash Get the exact time of the current prompt
Bash Fix the estimated prompt time to the real one
Bash Confirm clean tree, sync, and backend stopped
Mình đã viết xong cả 5 skill. Mỗi skill là một commit riêng và đều đã push. Mỗi skill có kèm một bản đọc tiếng Việt chỉ nằm trên máy, không commit.

## Bản tiếng Việt để bạn đọc và duyệt
- [skills/api-test-design/SKILL.vi.md](skills/api-test-design/SKILL.vi.md)
- [skills/api-test-automation/SKILL.vi.md](skills/api-test-automation/SKILL.vi.md)
- [skills/automation-bug-reporting/SKILL.vi.md](skills/automation-bug-reporting/SKILL.vi.md)
- [skills/git-commit-conventions/SKILL.vi.md](skills/git-commit-conventions/SKILL.vi.md): đầu file ghi 2 chỗ khác với bản week05.
- [skills/ai-session-logging/SKILL.vi.md](skills/ai-session-logging/SKILL.vi.md): đầu file ghi 3 chỗ khác với `logging-ai-prompts`.

Mình chỉ dịch `SKILL.md`. Rubric và template vẫn là tiếng Anh; nếu cần, mình dịch tiếp.

## Các commit
| Commit | Nội dung |
| --- | --- |
| `75a3082` | Viết lại `README.md` và `SOURCES.md`, bỏ hết tên môn, tên bài và số trang slide. Kiến thức lấy từ slide giờ ghi là `[REF]`; `CLAUDE.md` cho biết `[REF]` là slide. Bản nháp `api-testing` đã xóa |
| `323b8c6` | `api-test-design`: 4 bước con Sinh (bước mô hình đã gộp vào bước phân hoạch miền), Audit, Mở rộng, workbook. Có 4 template và `build_test_cases_xlsx.py` |
| `6aebd93` | `api-test-automation`: chỉ dùng Postman/Newman. Có template collection, file thực thi, `api-tests.yml`, và `newman_results.py` |
| `210e305` | `automation-bug-reporting`: thêm bằng chứng kiểu API (request/response, che token) |
| `7ce73dd` | `git-commit-conventions`: chép từ week05, sửa một chữ, và để định dạng message của dự án được ưu tiên |
| `8b7583a` | `ai-session-logging`: viết lại, giờ lấy theo múi giờ của máy, field đổi thành "Task / step" |
| `a9ea7e2`, `8c7c708` | `CLAUDE.md`: thêm mục Skills (bước nào dùng skill nào), và sửa bước Sinh thành 4 bước con cho khớp skill |
| `e06a2a1`, `1d64441` | Dòng AI-02 `Artifact #S1`, và sửa giờ prompt cho đúng với transcript |

## Đã chạy thử những gì
- **`build_test_cases_xlsx.py`** chạy trên dữ liệu mẫu:
  - áp đúng bản sửa của audit;
  - đánh dấu đúng case bị loại;
  - dừng và báo lỗi khi có field lạ, ID không có case, hoặc một case bị audit hai lần.
- **`newman_results.py`** chạy trên 3 lần chạy Newman thật với backend local (backend đã tắt theo PID sau đó). Kết quả đúng với cả 6 trường hợp: pass, assertion fail, lỗi kết nối, lỗi script nằm ngoài `pm.test`, file dữ liệu 2 dòng, và ID nằm trong tên assertion. Trường hợp cuối cần vì Newman không thay biến trong tên request.
- **Các lệnh Postman ghi trong skill** (`jsonSchema`, `header`, `headers.upsert`, `replaceIn`) đều chạy được trên Newman 6.2.3.
- **`extract_prompts.py`** chỉ chạy `--list` trên phiên này, không ghi gì vào `prompt_log.md`.
- **Từ cấm:** grep cả 5 skill, không còn "student", "homework", tên môn, MSSV hay số trang slide.
- **Chưa làm:** chưa chạy thử skill nào trên một API thật. Việc này sẽ diễn ra khi bắt đầu pool A.

## Cần bạn quyết định

**Cài skill vào đâu**
- Thư mục `.claude/skills` ở `/home/hg/source/software-testing` hiện còn trỏ `automation-bug-reporting` và `git-commit-conventions` về bản week04, và đang cài `logging-ai-prompts` của week02.
- Đề xuất:
  - thêm symlink cho 3 skill mới (`api-test-design`, `api-test-automation`, `ai-session-logging`);
  - trỏ 2 skill trùng tên sang bản week06, vì bản mới tổng quát hơn và các tuần cũ đã nộp;
  - gỡ `logging-ai-prompts`, để agent không gọi nhầm skill cũ.
- Thao tác nào cũng hoàn tác được. Mình chưa làm vì nó ảnh hưởng tới các tuần khác.

**Khung file của 3 pool**
- `apis/pool-*/01_generation.md` vẫn đang theo bố cục 5 mục cũ.
- Theo skill, khi pool bắt đầu thì chép template mới đè lên. Mình đã ghi việc này vào `CLAUDE.md`.

Khi bạn duyệt xong skill nào, mình sẽ xóa bản `.vi.md` của skill đó. Mỗi chỗ bạn sửa trong skill sẽ là một commit riêng.
```

- **Used in:** `skills/` (commits 75a3082 – 8b7583a), `skills/*/SKILL.vi.md` (local), `CLAUDE.md` › Skills; AI-02 Artifact #S1

---

## Prompt015 – Claude Code (claude-opus-5-5)

- **Prompt sent:** 00:34 08/12/2026
- **Output received:** 00:46 08/12/2026
- **Task / step:** Skills – markers, run evidence, skill updates, case format, coverage, self-verification
- **Purpose:** Apply the eight review points; propose the source of truth first
- **Prompt (verbatim):**

```text
trước khi tôi tự review lại, tôi cần bạn thực hiện các hành động này
- tôi chưa thấy trong skill nào đề cập đến kế hoạch (bạn sẽ làm gì) khi có kết quả chạy thực tế (chưa cần biết failed, passed,...), cần đảm bảo: lần chạy đó là chạy thật (nếu task đó có automation và bạn ko thể run được test do ko đủ quyền hay do bất kì vấn đề nào thì hãy raise ngay trong lần chạy đó để tôi có thể đưa ra giải pháp hoặc tôi sẽ tự chạy tay để có kết quả chân thực -> ko được bịa kết quả); sau đó dẫn ra log, output,... các bằng chứng thật cho lần chạy (cho dù tôi chạy hay bạn chạy thì nhiệm vụ của bạn cũng là collect các loại thông tin mà tôi nêu trên làm bằng chứng; tương tự nếu bạn ko thể do có vấn đề thì cũng hãy raise cho tôi biết và tôi sẽ đưa ra quyết định); phần bằng chứng thật ko chỉ để show cho giáo viên thấy mà còn để tôi có thể tự check lại kết quả thật một cách nhanh nhất, ko bị lan man -> khi thu thập bằng chứng cần rõ ràng, đủ chi tiết để tôi có thể dễ dàng tìm và đọc 
- tuy đã nói bên trên nhưng tôi cần nhắc lại, bạn cần ghi rõ khi thiếu thông tin hoặc ko thể xác nhận điều gì đó (ngữ cảnh, data,....), ưu tiên fact từ docs, slide bài giảng,.... hơn là suy luận vì tôi có thể dễ dàng kiểm chứng lại các kết quả mà bạn đưa ra
- đề xuất update skill sau mỗi lần sinh ra kết quả (ý tôi ở đây là các lần sửa ko cần phải chỉnh sửa hoặc làm cái gì đó quá lớn nhưng các lần sửa nên có nguyên nhân từ các lỗi cụ thể chứ ko đến từ câu chữ, hoặc suy luận của bạn) -> giới hạn vòng lặp sinh TC -> review để tránh lặp vô ích mà kết quả các lần đều là mù mờ, suy luận ko rõ ràng
- xác định  source of truth cho tất cả các skill được viết cho bài tập này -> đề xuất trước cho tôi xem rồi mới chỉnh sửa skill, điều này tránh các agent bịa endpoint, tên field, status code hay một business rule nào đó ko có trong spec
- quy tắc xử lý khi thiếu thông tin (missing info/blocked rule): nếu thiếu thông tin hoặc luồng nghiệp vụ chưa rõ ràng thì agent phải nêu rõ cái nào là assumption/suy luận hoặc đánh dấu là [NEEDS_CONFIRMATION] / BLOCKED, sau đó raise cho tôi check thay vì ngầm giả định, hoặc suy luận vô căn cứ làm giảm chất lượng TC sinh ra
- các TC cần được phân loại theo coverage checklist, cover đủ cádc nhóm theo từng endpoint: happy path, validiation & bad input (thiếu field bắt buộc, sai kiểu dữ liệu, vượt/dưới boundary, chuỗi rỗng/ký tự đặc biệt), AuthN / AuthZ (không có token, token hết hạn/sai, không đủ quyền truy cập tài nguyên của user khác), trạng thái & lỗi hệ thống/dữ liệu (404 not found, 409 conflict/trùng lặp, idempotency nếu có, lỗi phụ thuộc)
- cần có quy trình tự kiểm tra trước khi xuất kết quả (Self-Verification Checklist): yêu cầu agent tự rà soát bản nháp TC theo checklist (mỗi TC có precondition, input, expected status, expected body/assertion rõ ràng; không trùng lặp vô nghĩa; khớp với schema) trước khi yêu cầu tôi review -> sinh rubic để agent tự đánh giá
- định dạng đầu ra có quy định mẫu cố định chưa, yêu cầu dễ đọc, dễ chuyển thành TC tự động khi cần thiết
```

- **AI output (verbatim):**

```text
Mình xem lại đặc tả và README của hệ thống trước khi sửa. Đề xuất source of truth và script tự kiểm cần dựa trên định dạng thật của hai file này.
Bash List headings and endpoint lines of the API spec
Bash Read spec sections for selected APIs and README headings
Bash Read SRS overview and search for status codes
Bash Check SUT git, evidence folder, skill source lines
Commit 1: quy tắc chung về fact, giả định và thông tin còn thiếu (ý 2 và 5 của bạn).
Write /home/hg/source/software-testing/week06/skills/shared-rules.md
Giờ thêm dòng "Read first" vào từng `SKILL.md`, rồi cập nhật `README.md` và rubric chung.
Bash Link shared rules from every skill, update README and rubric, commit
Commit 2: chạy thật và bằng chứng (ý 1 của bạn). Mình viết script ghi bằng chứng trước, rồi chạy thử nó với Newman.
Write /home/hg/source/software-testing/week06/skills/scripts/run_with_evidence.sh
Bash Add console line column and test the evidence wrapper with Newman
Bash Recreate probe collection and test evidence wrapper again
Bash Add shared rule §2 and update run step, templates and rubric
Bash Fix template table, script text, renumber rubric, commit
Commit 3: đề xuất sửa skill dựa trên lỗi cụ thể, và giới hạn vòng lặp sinh → review (ý 3 của bạn).
Bash Show reply-shape lists of each skill
Bash Add shared rule §3, update reply shapes and rubric, commit
Commit 4: định dạng case cố định, dễ đọc và dễ chuyển thành test tự động (ý 8 của bạn). Mình đọc lại phần Generate hiện tại trước khi sửa.
Bash Show the Generate intro of api-test-design
Bash Replace the case columns with the fixed format
Bash Write the fixed case format into the skill
Bash Find spec-gap wording to align with markers
Bash Align gap wording with markers and rewrite templates
Giờ cập nhật script workbook theo định dạng mới, rồi chạy thử lại.
Bash Update the workbook script to the fixed case format
Bash Test the workbook script with the fixed case format
Bash Allow multi-line assertion corrections and retest
Bash Add case-to-request mapping, rubric criterion, commit
Commit 5: bảng kiểm độ phủ theo từng endpoint (ý 6 của bạn).
Bash Locate the coverage table paragraph
Bash Add the per-endpoint coverage checklist to skill, template, rubric
Bash Commit the coverage checklist
Write /home/hg/source/software-testing/week06/skills/api-test-design/scripts/check_cases.py
Bash Fix f-string escapes, marker sorting and checklist rows
Bash Test the self-verification script on good and bad cases
Bash Add self-verification step and checklist, commit
Commit 7: cập nhật bảng skill trong `skills/README.md` cho có các script mới.
Bash Update skill index with new scripts, commit
Bash Set the project evidence folder in CLAUDE.md, commit
Còn phần đồng bộ các bản tiếng Việt. Mình viết `shared-rules.vi.md` mới, rồi sửa đúng những mục đã đổi trong các `SKILL.vi.md`.
Write /home/hg/source/software-testing/week06/skills/shared-rules.vi.md
Bash Sync the Vietnamese copy of api-test-design
Tiếp theo là bản tiếng Việt của `api-test-automation` và `automation-bug-reporting`.
Bash Sync Vietnamese copies of automation and bug skills
Các bản tiếng Việt đã đồng bộ. Giờ thêm dòng AI-02 `Artifact #S2`.
Bash Get current prompt time and list this turn's commits
Bash Add AI-02 row S2 and commit
Mình đã làm 7 trên 8 ý của bạn: mỗi ý thành một hoặc vài commit riêng, đều đã push. Riêng ý **source of truth** thì theo đúng yêu cầu, mình chỉ đề xuất ở cuối, chưa sửa skill.

## Những gì đã làm

| Ý của bạn | Thay đổi | Commit |
| --- | --- | --- |
| Ghi rõ khi thiếu thông tin; quy tắc `[NEEDS_CONFIRMATION]` / `BLOCKED` | File mới [skills/shared-rules.md](skills/shared-rules.md) §1, mọi skill phải đọc trước:<br>• 3 marker `[ASSUMPTION]` / `[NEEDS_CONFIRMATION]` / `[BLOCKED]`, mỗi loại có mẫu ghi cố định.<br>• Thứ gì không kiểm được thì ghi `Not verified: … – …`.<br>• Hai nguồn mâu thuẫn thì luôn là `[NEEDS_CONFIRMATION]`.<br>• Không tìm thấy hệ thống khác với một giá trị `[ASSUMPTION]` thì không báo bug.<br>• Mọi marker phải được liệt kê lên trong câu trả lời, `[BLOCKED]` đứng đầu. | `fdc0aed` |
| Kế hoạch khi có kết quả chạy; bằng chứng thật | §2:<br>• Ghi kế hoạch chạy trước khi chạy.<br>• Không chạy được thì báo `[BLOCKED] run` ngay trong câu trả lời đó, kèm lệnh để bạn tự chạy.<br>• Ai chạy thì agent vẫn là người thu thập bằng chứng.<br>Script mới [run_with_evidence.sh](skills/scripts/run_with_evidence.sh) tạo mỗi lần chạy một thư mục gồm: lệnh, môi trường (giờ, hostname, phiên bản, commit hệ thống), `console.log`, exit code và `README.md` mục lục. Script không cho ghi đè thư mục cũ.<br>`newman_results.py --console` thêm cột số dòng trong `console.log` cho từng case, để bạn nhảy thẳng tới output gốc. | `b87c825` |
| Đề xuất sửa skill sau mỗi kết quả; giới hạn vòng lặp | §3:<br>• Mỗi câu trả lời có mục "Skill update proposals" (được phép ghi "none").<br>• Mỗi đề xuất phải chỉ ra lỗi cụ thể (file › ID, nhận xét review, hoặc dòng bằng chứng). Cấm sửa câu chữ hay sửa theo suy luận.<br>• Tối đa 2 lần sinh lại cho mỗi bước, mỗi lần phải có thông tin mới; vòng nào không giảm được số vấn đề thì dừng. | `c4a5ae4` |
| Định dạng đầu ra cố định | Bảng case cố định 12 cột: `ID · Endpoint · Category · Technique · Target · Preconditions · Auth · Request data · Expected status · Expected assertions · Source · Flag`.<br>Assertion viết theo 9 dạng cố định (`body.x == …`, `read-back: GET … → …`).<br>Skill automation có bảng ánh xạ từ cột sang Postman.<br>Script workbook đã cập nhật và chạy thử lại. | `61796af` |
| Bảng kiểm độ phủ theo endpoint | Mỗi endpoint × 4 nhóm theo đúng danh sách bạn đưa: Happy path · Validation & bad input · AuthN / AuthZ · State & data errors.<br>Mỗi mục phải có ID case, hoặc `N/A – lý do + nguồn`, hoặc một marker. Cấm viết case chỉ để lấp ô. | `0c88f9d` |
| Tự kiểm trước khi xuất kết quả, kèm rubric | Bước "Self-verification" chạy sau mỗi lần sinh, sau audit và sau bước mở rộng. Có hai lớp:<br>• Script mới `check_cases.py`, đối chiếu thẳng với file đặc tả.<br>• Bảng tự kiểm 10 mục trong rubric cho phần cần đọc hiểu.<br>Chỉ nhờ bạn review khi script báo 0 lỗi. | `6bbb08d` |
| Phụ | Cập nhật README của thư mục skills; `CLAUDE.md` thêm thư mục bằng chứng `evidence/runs/`; dòng AI-02 `#S2` | `8cfd12d`, `5a3a104`, `76f72b4` |

## Kết quả chạy thử
- **`check_cases.py`** chạy trên một bộ case mẫu có cài sẵn lỗi, đối chiếu với `api_specification.md` thật. Script bắt được đủ cả 7 loại lỗi cài sẵn:
  - endpoint bịa (`POST /api/reset`);
  - status 404 mà đặc tả không ghi cho endpoint đó;
  - assertion sai dạng;
  - chữ "assumption" không đi kèm marker;
  - field `otp` không có trong đặc tả;
  - 2 case trùng;
  - ô độ phủ bị thiếu.
- **`run_with_evidence.sh`** chạy 2 lần với Newman thật và backend local:
  - Lần 1 rơi đúng lúc file collection trong scratchpad đã bị xóa. Script vẫn ghi lại đúng lỗi thật và exit code 1, nghĩa là lỗi được ghi, không bị che.
  - Lần 2 thành công. Bảng kết quả trỏ đúng dòng 8 và 12 trong `console.log`.
  - Sau đó backend đã được tắt.
- Các bản tiếng Việt đã đồng bộ. Có thêm file mới [skills/shared-rules.vi.md](skills/shared-rules.vi.md).

## Đề xuất source of truth (chưa sửa skill)

Một fact cần biết trước: cả `eshop-sut/api_specification.md` lẫn `eshop-sut/README.md` **không ghi bất kỳ mã 4xx nào** (đã grep). Đặc tả chỉ ghi `200 OK` cho register (§1.1), login (§1.2) và forgot-password (§1.3).

| Loại fact | Nguồn duy nhất được dùng | Nếu nguồn không có |
| --- | --- | --- |
| Endpoint (method + path) | [API] `api_specification.md`; `check_cases.py --spec` sẽ đối chiếu | Không được viết case. `[BLOCKED]` |
| Tên field, kiểu, ví dụ body | [API], mục của endpoint đó | `[NEEDS_CONFIRMATION]`. Riêng case cố ý gửi field lạ (mass assignment) thì ghi rõ ở Target |
| Status thành công | [API] (chỉ 3 endpoint có ghi) | `2xx` + `[NEEDS_CONFIRMATION]` |
| Status lỗi | Không có trong [API] / [SRS] | Xem quyết định 1 |
| Hình dạng response | [API] | `[NEEDS_CONFIRMATION] response shape not specified` |
| Quy tắc nghiệp vụ, validation, máy trạng thái | [SRS] FR-xx | `[NEEDS_CONFIRMATION]` |
| Quy tắc bảo mật | [SRS] SEC-01–07 | Xem quyết định 2 |
| Tài khoản và dữ liệu seed | [SRS] §1 (tài khoản), bảng coupon FR-09 | Không được bịa. `[BLOCKED]` |
| Kỹ thuật test, cần assert gì | [SLIDE] (= `[REF]`), ISTQB | Đánh giá của agent, ghi `[ASSUMPTION]` |
| Chỉ tiêu và sản phẩm nộp | [ĐỀ] | Hỏi bạn |
| Hành vi công cụ | Tài liệu chính thức + `--help` của bản đang cài | `Not verified` |
| OpenAPI do AI viết, code backend, response quan sát được | **Không phải nguồn của kết quả mong đợi** | – |

Khi có xung đột: đề bài thắng `CLAUDE.md` (vì `CLAUDE.md` được suy ra từ đề bài). Nếu [API] và [SRS] mâu thuẫn nhau thì luôn là `[NEEDS_CONFIRMATION]`.

Sau khi bạn duyệt, bảng này vào hai chỗ:
- `skills/SOURCES.md`: phần chung, không có tên dự án;
- `CLAUDE.md`: tên file cụ thể của bài này.

## Cần bạn quyết định

**1. Nguồn cho mã lỗi 4xx**
- Vấn đề: đặc tả và SRS đều không ghi mã lỗi nào, nhưng gần như mọi case âm đều cần một status mong đợi.
- Vì sao bạn quyết: lựa chọn này quyết định một case fail được tính là bug hay chỉ là phát hiện về chỗ đặc tả bỏ trống.
- Các lựa chọn:
  - (a) Chỉ ghi `4xx` cho mọi case, kèm `[NEEDS_CONFIRMATION]`.
  - (b) Lấy mã cụ thể theo bảng status code ở [SLIDE] tr. 24, gắn `[ASSUMPTION]`. Bạn xác nhận theo nhóm khi audit. Case chỉ sai mã đã giả định thì ghi là phát hiện về đặc tả, không báo bug.
  - (c) Quyết từng case ở bước audit.
- **Đề xuất (b):** case vẫn có mã cụ thể để test, và không có bug nào dựa trên một mã bịa.

**2. Bảng SEC-01–07**
- Vấn đề: bảng này nằm trong mục ghi "Tham khảo" của README.
- Vì sao bạn quyết: nó quyết định case bảo mật dựa vào SEC-xx có được coi là yêu cầu bắt buộc hay chỉ là tham khảo.
- Các lựa chọn: coi là yêu cầu bắt buộc, hoặc chỉ là tham khảo.
- **Đề xuất: coi là yêu cầu bắt buộc**, vì đề §6.1 yêu cầu phủ SEC-01–SEC-07.

**3. Vai trò của file OpenAPI**
- Vấn đề: file `spec/eshop-openapi.yaml` do AI viết và chứa các status giả định.
- Vì sao bạn quyết: nó ảnh hưởng tới việc case schema được đối chiếu với cái gì.
- Các lựa chọn: không bao giờ là nguồn, hoặc chỉ dùng một phần.
- **Đề xuất:** OpenAPI không bao giờ là nguồn. Từ bước audit trở đi chỉ dùng các phần tử bạn đã gắn VALID để làm tham chiếu schema. Phần tử mang `x-assumption` thì không dùng.

Bạn duyệt bảng source of truth và 3 quyết định trên thì mình mới sửa `SOURCES.md` và `CLAUDE.md`, mỗi thay đổi một commit.
```

- **Used in:** `skills/shared-rules.md`, `skills/scripts/run_with_evidence.sh`, `skills/api-test-design/` (case format, coverage, `check_cases.py`), `CLAUDE.md` › Newman (commits fdc0aed – 5a3a104); AI-02 Artifact #S2

---

## Prompt016 – Claude Code (claude-opus-5-5)

- **Prompt sent:** 01:14 08/12/2026
- **Output received:** 01:15 08/12/2026
- **Task / step:** Skills – source of truth decisions
- **Purpose:** Decide error status codes, the SEC list and the role of the OpenAPI file
- **Prompt (verbatim):**

```text
1. lấy status code cụ thể sau đó tôi sẽ audit sau
2. coi là yêu cầu bắt buộc
3. open ai ko là nguồn, treat nó như một file thân thiện, dễ đọc
```

- **AI output (verbatim):**

```text
Mình ghi 3 quyết định vào source of truth: phần chung vào `skills/SOURCES.md`, phần riêng của bài vào `CLAUDE.md`, mỗi phần một commit. Trước hết kiểm xem còn bản `CLAUDE.vi.md` để đồng bộ không.
Bash Find VI copies and OpenAPI role mentions
Bash Add generic source-of-truth table to SOURCES.md, commit
Giờ ghi phần riêng của bài vào `CLAUDE.md`.
Bash Add project source of truth to CLAUDE.md and update OpenAPI role
Kiểm lại cho chắc câu "không có mã 4xx nào", vì lần grep trước chỉ tìm 5 mã cụ thể.
Bash Search spec and SRS for any 4xx/5xx code
Bash Correct the grep date and scope in CLAUDE.md, commit
Bash Update AI-02 row S2 with the decisions, commit
Mình đã ghi cả 3 quyết định vào source of truth. Mỗi thay đổi là một commit riêng và đều đã push.

| Commit | Nội dung |
| --- | --- |
| `c2569d9` | [skills/SOURCES.md](skills/SOURCES.md) có thêm bảng "Source of truth by kind of fact", viết chung, không có tên dự án. Mỗi loại fact chỉ có một nguồn; nguồn không ghi thì dùng marker. Code, response quan sát được và mọi file AI suy ra từ đặc tả **không bao giờ** là nguồn của kết quả mong đợi. Có kèm quy tắc khi các nguồn mâu thuẫn. |
| `a41041b` | [CLAUDE.md](CLAUDE.md) có thêm mục "Source of truth (student 08/12/2026)" với file cụ thể của bài và 3 quyết định:<br>1. Mã lỗi cụ thể lấy theo bảng status code ở [SLIDE] tr. 24, gắn `[ASSUMPTION]`, bạn audit sau. Case chỉ sai mã đã giả định thì ghi là chỗ đặc tả bỏ trống, không báo bug.<br>2. SEC-01–07 là yêu cầu bắt buộc, dù mục trong README ghi "Tham khảo".<br>3. `spec/eshop-openapi.yaml` không là nguồn, chỉ là bản dễ đọc của [API] / [SRS]. Lấy fact nào từ đó thì vẫn phải dẫn về [API] / [SRS]. |
| `67d86bb` | Sửa một chỗ chưa chính xác trong commit trước. Lúc đầu mình chỉ grep 5 mã cụ thể và ghi nhầm ngày là 07/12. Grep lại theo mọi số `4xx` / `5xx` vào ngày 08/12 thì chỉ có một kết quả là giá "500,000 ₫" (README dòng 133). Kết luận "đặc tả không có mã lỗi nào" vẫn đúng. |
| `4b94491` | [spec/openapi_audit.md](spec/openapi_audit.md): sửa dòng "Role of the file" cho khớp quyết định 3. Trước đó dòng này còn ghi "schema reference". |
| `058e3e4` | AI-02 dòng `#S2` có thêm quyết định của bạn ở cột 5. |

Ba điểm cần bạn biết:
- **Quyết định cũ vẫn giữ.** File OpenAPI vẫn không đưa cho AI ở bước sinh test (bạn chốt ngày 07/12). Quyết định 3 chỉ đổi vai trò của nó từ bước audit trở đi.
- **Phần skill không cần sửa thêm.** Skill đã có sẵn quy tắc "dự án nêu nguồn cho mã cụ thể thì dùng nguồn đó và gắn `[ASSUMPTION]`". `check_cases.py` sẽ báo lỗi nếu một mã không có trong mục đặc tả của endpoint mà lại thiếu marker.
- **`SOURCES.md` không có bản tiếng Việt.** Nếu bạn cần đọc bảng mới bằng tiếng Việt, mình thêm `SOURCES.vi.md`.

Các bản `.vi.md` của 5 skill và [skills/shared-rules.vi.md](skills/shared-rules.vi.md) đã sẵn sàng để bạn tự review.
```

- **Used in:** `skills/SOURCES.md`, `CLAUDE.md` › Source of truth, `spec/openapi_audit.md` (c2569d9, a41041b, 67d86bb, 4b94491); AI-02 Artifact #S2, column 5

---

## Prompt017 – Claude Code (claude-opus-5-5)

- **Prompt sent:** 02:13 08/12/2026
- **Output received:** 02:15 08/12/2026
- **Task / step:** Skills – propose fixes from the student's review
- **Purpose:** Propose fixes for context overload, raw self-check output, fix order, Auth column, list assertions, boundaries by type
- **Prompt (verbatim):**

```text
skill đã ổn về mặt logic, chặt chẽ, bám sát thực tế và kiểm soát agent ổn, tuy nhiên có một số khuyết điểm, bạn hãy đề xuất chỉnh sửa
- rủi ro agent bị quá tải input do bị gộp quá nhiều bước và độ dài context mỗi lần sinh TC quá lớn
nhất là ở bước mô hình và phân hoạch miền, skill hiện tại yêu cầu làm cả mô hình input/output + Bảng lớp tương đương + Viết case phân hoạch & biên trong cùng 1 bước con (1 prompt). Với API có nhiều tham số (ví dụ tạo đơn hàng, cập nhật profile 10–15 field), output dễ vượt ngưỡng tập trung của LLM, khiến bảng case về cuối bị rút gọn, thiếu lớp không hợp lệ hoặc sai cột; và cũng khó cho người kiểm đọc các TC vì quá nhiều thông tin trong 1 output và khi kiểm thử dựa trên các TC đó
- có lỗ hổng ở phần tự kiểm tra trước khi review (agent dùng script): skill hiện tại yêu cầu agent chạy check_cases.py và "đưa output vào câu trả lời", nhưng ở mục Mọi câu trả lời có đúng dạng này (6 mục cố định) lại chưa có chỗ chứa rõ ràng cho raw output của script, dễ dẫn đến việc agent tóm tắt qua loa hoặc tự nhận "0 lỗi" mà không dán log thật
- quy tắc sửa lỗi khi script check_case báo error: quy tắc cốt lõi yêu cầu agent "Output của mỗi bước con Sinh được commit nguyên bản", nhưng ở phần Tự kiểm trước khi review lại yêu cầu "Lỗi (error): sửa hết... Chỉ nhờ người review khi script báo 0 lỗi". -> đễ gây hiểu lầm cho agent, nó có thể sửa file sau khi đã commit, hoặc loay hoay sửa mãi không xong vì yêu cầu nó sửa hết trong 1 commit mà lại có yêu cầu mỗi commit chỉ có 1 thay đổi -> làm rõ lại quy trình sửa lỗi để ko bị bất đồng giữa các skill, quy tắc hiện có
một vài điểm tôi cần làm rõ ở bảng case & assertation
- trùng lập giữa auth và request data: Khi test forged token hoặc malformed token, cột Auth đã ghi loại token, nhưng khi chạy automation cần biết giá trị mẫu hoặc cách truyền (header Authorization: Bearer ... hay cookie). Nên quy định rõ cột Auth mô tả vai trò/trạng thái token, còn cấu trúc truyền (nếu đặc tả quy định khác chuẩn Bearer) ghi ở mô hình hoặc Request data
- assertion cho mảng & tìm kiếm/lọc: Danh sách assertion hiện có body.<path> == <giá trị> và body is array, nhưng thiếu dạng kiểm tra danh sách (ví dụ body.items length == N, every item in body.items matches ..., hoặc body.items contains ...) thưởngt thấy ở các API GET lấy danh sách có chức năngphân trang/tìm kiếm.
- boundary value với kiểu ngày giờ / chuỗi: Bảng lớp hiện ghi chung chung. Nên nhắc rõ với chuỗi thì biên là minLength - 1, minLength, maxLength, maxLength + 1 (tính theo ký tự hay byte UTF-8 nếu spec có nêu), tránh agent chỉ test biên số học mà quên biên độ dài chuỗi
```

- **AI output (verbatim):**

```text
Mình đối chiếu từng điểm bạn nêu với nội dung hiện tại của skill, để đề xuất bám đúng chỗ cần sửa.
Bash Locate the skill lines behind each review point
Bạn đúng ở cả 6 điểm. Mình còn tìm thêm 1 lỗi cùng loại. Dưới đây là đề xuất sửa; mình chưa sửa file nào.

## A. Ba lỗi quy trình

### A1. Quá tải ở bước "mô hình và phân hoạch miền"

**Hiện trạng:** [SKILL.md:125](skills/api-test-design/SKILL.md#L125) gộp ba việc vào một prompt: mô hình, bảng lớp và toàn bộ case phân hoạch + biên.

**Đề xuất:** tách thành 3 bước con, và chia nhỏ phần case thành từng lô.

| Bước con (mỗi bước 1 prompt, 1 commit) | Đầu ra | Có case? |
| --- | --- | --- |
| 1. Mô hình input/output | §1.1: input, response, trạng thái, quy tắc chỉ thuộc UI, câu hỏi mở | Không |
| 2. Lớp tương đương và biên | §1.2: bảng lớp cho từng input | Không |
| 3. Case phân hoạch và biên, **theo lô** | §1.3.a, §1.3.b …: mỗi lô là một nhóm input của một endpoint | Có |
| 4–6. Chuyển trạng thái · Bảo mật · Schema và lỗi | Như hiện tại; chia lô theo endpoint nếu dài | Có |

- **Giới hạn mỗi lô** (đánh giá của mình, tạm thời, sẽ chỉnh sau API đầu tiên): tối đa 5 input hoặc 15 case. Quá ngưỡng thì tách lô.
- **Mỗi lô có bảng kiểm riêng ở cuối:** "lớp không hợp lệ trong §1.2 → ID case". Nhờ vậy lớp nào bị bỏ sót thì lộ ra ngay trong lô đó, không đợi tới cuối.
- **Với API nhỏ** như FR-03 (3 field: `email`, `resetToken`, `newPassword`), mỗi bước có thể chỉ có 1 lô. Quy trình không tốn thêm prompt.

**Lỗi thứ 7 mình phát hiện thêm:** [check_cases.py:202](skills/api-test-design/scripts/check_cases.py#L202) báo lỗi khi một endpoint còn thiếu nhóm độ phủ nào đó.
- Sau bước con đầu tiên, nhóm AuthN/AuthZ chắc chắn chưa có case, nên script luôn báo lỗi.
- Trong khi đó, quy tắc ở [SKILL.md:234](skills/api-test-design/SKILL.md#L234) bắt phải có 0 lỗi mới được nhờ review.
- Hai quy tắc này cộng lại thì không bao giờ thỏa được.
- **Sửa:** thêm `--partial` cho các bước con giữa chừng. Ở chế độ này, ma trận độ phủ chỉ in ra để tham khảo, không tính là lỗi. Lỗi độ phủ chỉ tính ở bước con cuối và ở chế độ case cuối cùng. Thêm `--ids <từ>..<đến>` để kiểm riêng một lô.

### A2. Không có chỗ cố định cho output thật của script

**Hiện trạng:** dạng câu trả lời có 6 mục ([SKILL.md:290-297](skills/api-test-design/SKILL.md#L290-L297)), nhưng không mục nào chứa output của `check_cases.py`.

**Đề xuất:**
- Thêm mục cố định **"Self-verification (raw output)"** vào dạng câu trả lời, đặt trước mục AI tự review. Mục này gồm lệnh, exit code, và **dán nguyên văn** phần đầu output (dòng số liệu, bảng Errors, bảng Warnings), không tóm tắt.
- Output đầy đủ lưu vào file `checks/<bước>_<YYYYMMDD-HHMM>.md` trong thư mục API, commit cùng bước đó.
- Rubric thêm tiêu chí: số liệu trong câu trả lời phải khớp với file log. Không có log thì tiêu chí được 0 điểm, kể cả khi câu trả lời ghi "0 lỗi".
- Skill `api-test-automation` cũng sửa theo cùng cách: mục "Run evidence" trong câu trả lời ghi đường dẫn thư mục bằng chứng và dán nguyên văn phần số liệu của `results.md`.

### A3. Mâu thuẫn giữa "commit nguyên bản" và "sửa hết lỗi"

**Hiện trạng:** [SKILL.md:48](skills/api-test-design/SKILL.md#L48) bắt commit nguyên bản AI sinh, còn [SKILL.md:224](skills/api-test-design/SKILL.md#L224) bắt sửa hết lỗi. Không quy định sửa **trước hay sau** commit.

**Đề xuất:** quy định rõ thứ tự. Tự kiểm là một phần của bộ sinh, nên chạy **trước commit**.

| # | Việc | File được sửa | Commit |
| --- | --- | --- | --- |
| 1 | AI sinh nháp | Chưa ghi vào repo | – |
| 2 | Tự kiểm, sửa nháp, tối đa 2 vòng (giới hạn vòng lặp của quy tắc chung §3) | Nháp | – |
| 3 | Lỗi còn lại sau 2 vòng: gắn `[BLOCKED] check: <lỗi>` cho case đó (đổi thành marker, không đoán thêm) | Nháp | – |
| 4 | Ghi bước con và log tự kiểm | Generation file + `checks/…` | **1 commit cho bước con** |
| 5 | Từ đây file sinh bị **khóa**. Mọi sửa đổi (của bạn, hoặc lỗi phát hiện sau đó) chỉ nằm trong file audit, dạng `Field: value` | Audit file | Mỗi lần sửa 1 commit |

- **Bản thô trước khi tự kiểm không bị mất:** nó nằm nguyên văn trong `prompt_log.md` (skill logging trích output thật của AI). Vì vậy câu "lưu nguyên bản AI sinh" vẫn đúng: file sinh là output của *bộ sinh*, còn output thô của *model* nằm trong log.
- Câu "chỉ nhờ review khi 0 lỗi" đổi thành: **"0 lỗi, hoặc mỗi lỗi còn lại đã thành `[BLOCKED]` và được liệt kê lên"**. Như vậy luôn có điểm dừng.
- Quy tắc commit không còn mâu thuẫn: 1 bước con = 1 commit, gồm output của bước đó và log tự kiểm của chính nó (cùng một mục đích).

## B. Bảng case và assertion

### B1. Cột Auth và cách truyền token

**Đề xuất:**
- **Cột Auth** chỉ mô tả vai trò hoặc trạng thái của credential, dùng bộ từ cố định như hiện nay.
- **Cách truyền** (header nào, scheme gì) là fact của endpoint, ghi **một lần** trong mô hình (§1.1), trong một dòng "Auth transport" có nguồn.
- **Giá trị mẫu** cho expired / malformed / forged token cũng ghi một lần trong mô hình:
  - malformed: chuỗi không đúng dạng token;
  - forged: sửa payload, giữ nguyên chữ ký cũ.
- **Expired token** chỉ có khi tạo ra được. Đặc tả không ghi thời hạn token thì gắn `[NEEDS_CONFIRMATION] how to obtain an expired token`.
- **Request data** chỉ ghi `header: Authorization=…` khi case cố ý truyền sai cách, ví dụ sai scheme.

Ví dụ thật cho thấy vì sao cần ghi trong mô hình:
- [API] ghi `Authorization: Bearer <token>` cho §2, §4, §5 và §6 (dòng 59, 112, 167, 173).
- Nhưng §3.3 (CRUD sản phẩm, pool C) chỉ ghi "Dành cho Admin", **không ghi header**.
- Theo quy tắc mới, pool C phải ghi `[ASSUMPTION] Bearer – based on [API] §6` trong mô hình, thay vì để agent ngầm giả định.

### B2. Assertion cho danh sách, tìm kiếm và lọc

Thêm các dạng sau vào danh sách hiện có, và cập nhật regex trong `check_cases.py` cùng bảng ánh xạ sang Postman:

| Dạng mới | Ý nghĩa | Postman |
| --- | --- | --- |
| `body.<path> length == <n>` (hoặc `>=`, `<=`) | Số phần tử; `== 0` là kết quả rỗng | `to.have.lengthOf(n)` / `.length` |
| `every body.<path>[*].<field> <op> <value>` (`op`: `==`, `contains`, `matches`, `>=`, `<=`) | Mọi phần tử thỏa điều kiện, ví dụ kết quả tìm kiếm đều chứa từ khóa | `arr.every(…)` |
| `some body.<path>[*].<field> == <value>` | Có phần tử cần tìm | `arr.some(…)` |
| `none body.<path>[*].<field> == <value>` | Không có phần tử đó, ví dụ sản phẩm đã xóa | `!arr.some(…)` |
| `body.<path> sorted by <field> <asc\|desc>` | Thứ tự | Viết vòng so sánh |

- Dạng `sorted by` và các assertion về phân trang **chỉ dùng khi đặc tả có nêu**.
- [API] §3.1 hiện chỉ có `?search=keyword`, không có phân trang và không nêu thứ tự. Với EShop, các dạng dùng được là `every … contains` cho tìm kiếm, và `none …` cho đọc lại sau khi xóa (pool C).

### B3. Biên theo kiểu dữ liệu

Thêm bảng "Biên theo kiểu" vào bước Lớp tương đương và biên. Nền tảng là [ISTQB-FL] §4.2.2: BVA áp dụng cho các phân hoạch có thứ tự, và với chuỗi thì thứ có thứ tự là **độ dài**.

| Kiểu | Biên khi đặc tả có nêu giới hạn | Lớp nên có thêm |
| --- | --- | --- |
| Chuỗi | Độ dài: 2 giá trị (max, max+1 / min−1, min) hoặc 3 giá trị (min−1, min, min+1 / max−1, max, max+1) | Chuỗi rỗng, chỉ có khoảng trắng, ký tự nhiều byte (tiếng Việt có dấu) ở độ dài max |
| Số | min−1, min, max, max+1 (3 giá trị thì thêm min+1, max−1); số nguyên hay thập phân theo đặc tả | 0, số âm, sai kiểu |
| Ngày giờ | Hai bên mốc được nêu (hạn dùng, thời hạn); một đơn vị theo độ chính xác đặc tả nêu | Sai định dạng, ngày không tồn tại |
| Mảng | 0, 1, max, max+1 | – |

- **Đơn vị đếm của chuỗi:** ký tự hay byte UTF-8. Đặc tả không nói thì gắn `[NEEDS_CONFIRMATION] length unit`.
- Ví dụ thật: [SRS] FR-15 dòng 195 ghi "Tên sản phẩm: bắt buộc, tối đa 255 ký tự".
  - Biên 2 giá trị là 255 / 256.
  - Biên 3 giá trị là 254 / 255 / 256.
  - Thêm một case 255 ký tự tiếng Việt có dấu, vì "ký tự" khác "byte".
- **Không có giới hạn thì không có biên.** Quy tắc ở [SKILL.md:142](skills/api-test-design/SKILL.md#L142) vẫn giữ; bảng trên chỉ áp dụng khi đặc tả có nêu.

## Kế hoạch commit sau khi bạn duyệt

Mỗi điểm một commit, push ngay:
1. Tách bước con và chia lô (A1).
2. Thêm `--partial` và `--ids` cho `check_cases.py` (A1).
3. Mục output thật trong câu trả lời và file log tự kiểm, cho cả 2 skill (A2).
4. Thứ tự tự kiểm → commit → khóa file sinh (A3).
5. Cột Auth và dòng Auth transport (B1).
6. Các dạng assertion cho danh sách (B2).
7. Bảng biên theo kiểu (B3).

Sau đó đồng bộ các bản `.vi.md` và cập nhật dòng AI-02 `#S2`. Mỗi script sửa xong đều chạy thử lại trên dữ liệu mẫu trước khi commit.

## Cần bạn quyết định

**1. Ngưỡng chia lô**
- Vấn đề: con số này không có nguồn nào, là đánh giá của mình.
- Vì sao bạn quyết: ngưỡng quyết định số prompt bạn phải review cho mỗi API.
- Lựa chọn: (a) 5 input hoặc 15 case mỗi lô, xem lại sau API A; (b) mỗi endpoint một lô, không giới hạn; (c) con số khác.
- **Đề xuất (a)**, ghi rõ trong skill là con số tạm thời.

**2. Có dừng để bạn review mô hình trước khi sinh bảng lớp không**
- Vấn đề: mô hình sai (thiếu input, hiểu sai quy tắc) thì mọi bước sau đều sai theo.
- Vì sao bạn quyết: thêm một điểm dừng là thêm một lần bạn phải review.
- Lựa chọn: (a) dừng sau bước mô hình và sau bước bảng lớp; (b) chỉ dừng sau mỗi lô case.
- **Đề xuất (a):** mô hình và bảng lớp đều ngắn, review nhanh, và chặn lỗi từ gốc.

**3. Có commit log tự kiểm vào repo không**
- Vì sao bạn quyết: log làm repo dài thêm, nhưng là bằng chứng cho giáo viên.
- Lựa chọn: (a) commit file `checks/…`; (b) chỉ dán trong câu trả lời.
- **Đề xuất (a):** câu trả lời trong chat không có trong bài nộp, còn file trong repo thì giáo viên xem được bước tự kiểm của bộ sinh, ứng với đề §7.
```

- **Used in:** Reply in chat; AI-02 Artifact #S3

---

## Prompt018 – Claude Code (claude-opus-5-5)

- **Prompt sent:** 21:55 06/12/2026
- **Output received:** 21:56 06/12/2026 (interrupted by the student; the output below is everything shown before the interruption)
- **Task / step:** API selection – selection sheet (interrupted)
- **Purpose:** Make the API selection sheet and pick the APIs
- **Prompt (verbatim):**

```text
làm fiie xlxs chọn API như các lần trước, pick giúp tôi luôn
```

- **AI output (verbatim):**

```text
Skill
Bash cd /home/hg/source/software-testing && ls week05/*.csv week04/*.xlsx week04/*.csv 2>/dev/null; ls ..
Bash cat "week05/HW05_Chon_workflow_Nhom.xlsx - Hướng dẫn.csv"; echo; echo =====; cat "week05/HW05_Chon_w
Bash cd /tmp && timeout 30 gh api repos/angquoc/software-testing-2026-HW02-group/contents/README.md --jq
Bash cd /home/hg/source/software-testing/week03 && python3 - <<'EOF'
Bash cd /home/hg/source/software-testing/week06/eshop-sut && sed -n 20,175p README.md
Bash sed -n 175,240p README.md
Bash cd /home/hg/source/software-testing/week05 && git ls-files | grep -i -E "chon|xlsx|csv$" | head; git
Bash cd /home/hg/source/software-testing/week03 && python3 - <<'EOF'
```

- **Used in:** not used (interrupted; the student then asked for no sheet)

---

## Prompt019 – Claude Code (claude-opus-5-5)

- **Prompt sent:** 12:00 07/12/2026
- **Output received:** 12:03 07/12/2026 (interrupted by the student; the output below is everything shown before the interruption)
- **Task / step:** Skills – start writing the skills (interrupted)
- **Purpose:** Write the skills and use them for every pool
- **Prompt (verbatim):**

```text
viết skill từ bây giờ và dùng skill cho toàn bộ các test trên cả 3 pool
các skill đề xuất cho bài tập này
```

- **AI output (verbatim):**

```text
Bash cd /home/hg/.claude/projects/-home-hg-source-software-testing/memory/ && cat skill-edits-no-long-tes
Bash cat review-rubric-shared.md SOURCES.md; sed -n 1,80p performance-testing/SKILL.md; sed -n 1,30p perf
Đã đủ khuôn mẫu từ HW05. Giờ xem skill báo bug của HW04 để quyết định dùng lại hay viết mới.
Bash cd /home/hg/source/software-testing/week04/skills && ls -R automation-bug-reporting | head; wc -l au
Bash mkdir -p /home/hg/source/software-testing/week06/skills && cp /home/hg/source/software-testing/week0
Write /home/hg/source/software-testing/week06/skills/SOURCES.md
Write /home/hg/source/software-testing/week06/skills/README.md
Bash cd /home/hg/source/software-testing/week06 && git add skills && git commit -q -m "[skill] Add the sh
Giờ viết skill chính `api-testing`, phần SKILL.md trước.
Write /home/hg/source/software-testing/week06/skills/api-testing/SKILL.md
Tiếp theo là rubric và các template của `api-testing`.
```

- **Used in:** not used (interrupted: the student asked to propose first; the draft `skills/api-testing/` was deleted)

---

## Prompt020 – Claude Code (claude-opus-5-5)

- **Prompt sent:** 02:35 08/12/2026
- **Output received:** 02:48 08/12/2026
- **Task / step:** Skills – apply the review fixes; prompt log; start pool A
- **Purpose:** Apply the approved fixes (batch limit, review stops, committed self-check logs), log the prompts
- **Prompt (verbatim):**

```text
chốt các điểm cần đưa quyết định: 1-a, 2-a, 3-a
/logging-ai-prompts
```

- **AI output (verbatim):**

```text
Skill
Bash Read Generate structure lines and sub-step mentions
Bash Split model/classes/cases sub-steps with batches, commit
Thay đổi 1 đã push (`133e758`). Thay đổi 2: thêm `--partial`, `--ids` và `--out` cho `check_cases.py`. `--out` ghi log kèm exit code, để làm file tự kiểm theo quyết định 3-a.
Bash Add partial, batch and log options; test them
Lỗi do mình gán lại `print` bên trong hàm. Mình sửa bằng cách đổi các lệnh in ở phần output sang một hàm riêng.
Bash Fix print shadowing and retest new options
Bash Restrict batch checks to the batch, document modes, commit
Thay đổi 2 đã push (`d0dcb14`). Thay đổi 3: thêm vào dạng câu trả lời một mục cố định chứa output thật, kèm file log.
Bash Add raw-output reply sections and log file, commit
Thay đổi 3 đã push (`b3c180a`). Thay đổi 4: quy định thứ tự tự kiểm → commit → khóa file sinh.
Bash Locate lines to change for the fix order
Bash Show the self-verification intro and core rule line
Bash Define self-check, commit and lock order; commit
Bash Split blocked errors from errors and test
Bash Document blocked errors in skill, commit
Thay đổi 5: định nghĩa lại cột Auth. Cột này chỉ mô tả vai trò hoặc trạng thái của token; cách truyền token nằm trong mô hình.
Bash Clarify Auth column versus transport, commit
Thay đổi 6: thêm các dạng assertion cho danh sách, tìm kiếm và lọc.
Bash Add list assertion forms, test regex, commit
Bộ regex mới nhận đủ 9 dạng hợp lệ và chặn cả 4 dạng sai. Thay đổi 7: bảng biên theo kiểu dữ liệu.
Bash Add boundaries-by-type table and rubric, commit
Chạy lại cả 2 script trên dữ liệu mẫu để chắc các thay đổi không làm hỏng gì.
Bash Regression run of both scripts on sample data
Hai script vẫn cho đúng kết quả như trước. Giờ đồng bộ các bản tiếng Việt. Mình lấy đúng các đoạn cần thay trong bản VI hiện tại trước.
Bash Locate VI sections to sync
Bash Show VI self-verification block to replace
Bash Sync Vietnamese copies with the seven changes
Bạn nhắn thêm giữa chừng. Mình tìm `orchestration-rules.md` trước.
Bash Find orchestration-rules.md and check status
Read /home/hg/source/software-testing/week06/orchestration-rules.md
Bash Check whether orchestration-rules.md is complete
Bash List this turn's commits and recent prompt times
Bash Add AI-02 row S3 and commit
Bash Preview and append prompt log entries from this session
Bash Check existing prompt log entries before this write
Bash Inspect pre-existing Prompt001 and Prompt002
Bash Append interrupted and current turns as unfinished entries
Bash Mark interrupted turns and list TODO entries
Giờ điền các field TODO của 18 mục mới, và thay các chỗ "(logged later)" trong AI-02 bằng số Prompt thật, trong cùng một commit như skill yêu cầu.
Bash List AI-02 time references waiting for prompt numbers
Bash List in-cell prompt time references in AI-02
Bash Fill log fields, link prompts in AI-02, commit
Bash Read FR-03 and FR-01 lines for the generation header
Bash Replace pool A skeleton with skill templates, commit
Write /home/hg/source/software-testing/week06/apis/pool-a/agent-runs/01_model_brief.md
Agent Pool A input/output model
Sub-agent cho bước con 1 của pool A (mô hình input/output) đang chạy. Mình chưa có kết quả, khi nó chạy xong mình sẽ được báo.

## Đã xong trong lượt này

- **7 thay đổi skill bạn đã duyệt** (`133e758` → `3d3b80f`), cùng 2 chỗ sửa thêm:
  - **`--partial`, `--ids`, `--out`** (`d0dcb14`): trước đây quy tắc "0 lỗi mới được review" không bao giờ đạt được ở các bước con giữa chừng. Thay đổi này gỡ chỗ đó.
  - **Lỗi của case đã gắn `[BLOCKED] check:` được tách riêng** (`ac855f3`): nhờ vậy log cuối có thể về 0 lỗi.
  - Mọi script đều đã chạy lại trên dữ liệu mẫu và cho kết quả như trước.
  - Các bản đọc tiếng Việt đã đồng bộ.
- **AI-02:** thêm dòng `#S3` (`b78b565`).
- **Log prompt** (`7e1c9d2`):
  - Thêm Prompt003–Prompt020 và điền đủ các field.
  - Hai lượt bạn từng ngắt giữa chừng cũng được ghi, đánh dấu "interrupted by the student".
  - Mọi chỗ "(logged later)" trong AI-02 đã thay bằng số Prompt. Dòng #2 trước ghi giờ ước lượng 21:45; giờ thật theo transcript là 21:49.
  - Lượt hiện tại đang được ghi tạm là UNFINISHED. Lần chạy log sau sẽ tự cập nhật.
  - Mình dùng script của `ai-session-logging`, vì bản week02 ghi field "Feature / step", không khớp mẫu "Task / step" trong `prompt_log.md`.
- **Pool A** (`73db5be`):
  - Khung file đã thay bằng template mới.
  - Phần đầu `01_generation.md` ghi rõ test basis được đưa cho AI và những gì không đưa.
  - Có thêm 2 thư mục: `checks/` cho log tự kiểm, và `agent-runs/` cho brief và output của sub-agent.

## Cách mình điều phối

- **Mỗi bước con một sub-agent mới, ngữ cảnh hẹp.** Brief ghi rõ:
  - chỉ đọc 4 mục quy tắc và 2 file test basis;
  - cấm đọc code, `spec/`, `bugs/`;
  - chỉ được ghi vào §1.1, không viết case, không commit.
- Brief đã được lưu nguyên văn ở [apis/pool-a/agent-runs/01_model_brief.md](apis/pool-a/agent-runs/01_model_brief.md) trước khi giao.
- **Khi sub-agent xong, mình sẽ:**
  1. Kiểm diff: chỉ §1.1 được sửa.
  2. Mở đúng các dòng nó dẫn trong đặc tả để đối chiếu.
  3. Chấm theo rubric của bước mô hình.
  4. Lưu output của nó vào `agent-runs/`.
  5. Commit và thêm dòng AI-02.
  6. **Dừng lại để bạn review mô hình**, đúng như quyết định 2-a. Chưa sang bước bảng lớp.

## Cần bạn quyết định

**1. File `orchestration-rules.md` bị cắt cụt**
- Vấn đề: file dừng ở dòng 67, giữa câu "All metrics, gate" của mục §4.3.
- Vì sao bạn quyết: phần còn thiếu có thể chứa quy tắc mà mình đang không theo, và mình không thể tự đoán nội dung.
- Lựa chọn: (a) bạn bổ sung phần còn thiếu; (b) file chỉ có tới đó.
- Hiện file chưa commit. Mình đề xuất commit nó bằng `[setup]` sau khi bạn bổ sung xong.
- Trong lúc chờ, mình theo §1–§4.2 cùng các quy tắc của skill, và ghi `Not verified: orchestration-rules.md §4.3 trở đi – file bị cắt`.

**2. Cách ghi log cho sub-agent**
- Vấn đề: script log không lấy hội thoại của sub-agent, nhưng đề §9 cần đủ prompt và output của mọi lần dùng AI.
- Vì sao bạn quyết: đây là cách trình bày bằng chứng AI trong bài nộp.
- Lựa chọn: (a) lưu brief và output nguyên văn vào `apis/pool-<x>/agent-runs/`, rồi dẫn link từ AI-02 và `prompt_log.md`; (b) một cách khác bạn muốn.
- **Đề xuất (a).** Mình đã làm theo (a) cho brief đầu tiên.
Sub-agent đã xong. Mình kiểm theo các bước đã hẹn:
1. Diff chỉ được sửa §1.1.
2. Mở lại các dòng nó dẫn trong đặc tả để đối chiếu.
3. Lưu output nguyên văn.
4. Chấm rubric.

Bắt đầu với diff và các dòng của FR-02.
Bash Check the diff scope and FR-02 lines cited
Bash Extract the sub-agent's final report verbatim to a file
Không thấy đoạn text nào. Có thể báo cáo được gửi qua một tool call. Mình liệt kê tên các tool call trong transcript, không in nội dung.
Bash List tool call names in the sub-agent transcript
Báo cáo nằm trong tool call `SubagentHandback`. Nhân tiện, mình in các lệnh Bash sub-agent đã chạy, để kiểm câu nó tự khai "chỉ mở đúng các file được phép".
Bash Save the handback verbatim and list sub-agent commands
Bash Update marker counts, commit the model sub-step
Số đếm khớp: 12 `[NEEDS_CONFIRMATION]` và 2 `[ASSUMPTION]`. Giờ thêm dòng AI-02 cho bước con này.
Bash Add AI-02 row for pool A model, commit
Bước con 1/6 của pool A (mô hình input/output) đã xong. Theo quyết định 2-a, mình **dừng ở đây để bạn review mô hình**, chưa sang bước bảng lớp.

## Đã làm
- **Sub-agent** viết §1.1 của [apis/pool-a/01_generation.md](apis/pool-a/01_generation.md):
  - 14 dòng input, gồm cả các trạng thái đóng vai input: OTP đã cấp, đã dùng, tuổi của OTP, trạng thái khóa đăng nhập;
  - 6 dòng response, trong đó đặc tả chỉ ghi `200 OK` cho forgot-password và login;
  - 7 dòng trạng thái kèm request đọc lại (đều bằng login);
  - auth transport: cả hai endpoint không có header auth trong [API] §1;
  - 7 quy tắc chỉ thuộc UI;
  - không viết case nào.
- **Phần kiểm của mình trước khi commit:**
  - Diff chỉ nằm trong §1.1.
  - Mình in các lệnh sub-agent đã chạy: nó chỉ dùng `grep`/`sed`/`cat` trên đúng các file được phép, không mở code, `spec/` hay `bugs/`.
  - Mở lại các dòng nó dẫn: [API] §1.2–1.4; [SRS] FR-01 l. 34, FR-02 l. 41–43, FR-03 l. 50–60, SEC-01/02/07 l. 278/279/284. Tất cả khớp.
  - Sửa lại số marker ở phần đầu file (sub-agent không được phép sửa ngoài §1.1).
- **Log:** brief và output nguyên văn nằm trong [agent-runs/](apis/pool-a/agent-runs/). Output được trích bằng script từ transcript, không chép tay.
- **Commit:** `0bab6b3` (bước con này) và `f650562` (dòng AI-02 Artifact #6).

**Self-verification (raw output):** no cases – not run.

## Mô hình cần bạn quyết (12 `[NEEDS_CONFIRMATION]` + 2 `[ASSUMPTION]`)

Bạn trả lời theo số, ví dụ "1a, 2a, …". Cột "Đề xuất" là đề xuất của sub-agent. Ở mục 4 và 12, mình thêm ghi chú về các quyết định trước đó của bạn.

| # | Câu hỏi | Lựa chọn | Đề xuất |
| ---: | --- | --- | --- |
| 1 | Reset thành công trả về status và body gì? ([API] §1.4 không ghi) | (a) chỉ kiểm nhóm `2xx` + đọc lại bằng login; (b) bạn cho giá trị | a |
| 2 | Field "Xác nhận mật khẩu mới" (FR-03 l. 57, 59) không có trong body của [API] | (a) quy tắc chỉ của UI; (b) API phải nhận field này, nhưng tên field không có nên case thành `[BLOCKED]` | a |
| 3 | OTP sống bao lâu? (SEC-07 chỉ ghi "có thời hạn") | (a) bạn cho giá trị; (b) case hết hạn ghi `[BLOCKED]` | b |
| 4 | Forgot-password với email chưa đăng ký | (a) trả `4xx`, không có `resetToken`; (b) trả lời giống hệt email có đăng ký, để chống dò tài khoản | a. Ghi chú: trong audit OpenAPI (dòng #4) bạn đã để kết quả mong đợi của trường hợp này cho bước audit test case |
| 5 | Yêu cầu OTP lần 2 thì OTP cũ còn dùng được không? | (a) chỉ OTP mới nhất; (b) cả hai đều dùng được; (c) không viết case | c |
| 6 | Một lần reset bị từ chối có làm mất OTP hợp lệ không? | (a) không mất; (b) mất | a (gần nhất với chữ "sau khi dùng") |
| 7 | Có giới hạn số lần nhập OTP sai không? | (a) không đặt kỳ vọng; nếu đoán được OTP thì ghi là chỗ đặc tả bỏ trống; (b) bạn cho giới hạn | a |
| 8 | Khóa đăng nhập (FR-02) và reset ảnh hưởng nhau thế nào? | (a) không đặt kỳ vọng, case chỉ tránh làm khóa tài khoản; (b) bạn cho quy tắc | a |
| 9 | Danh sách ký tự đặc biệt của FR-01 là đầy đủ hay chỉ là ví dụ? | (a) đầy đủ, nên `#` không được tính; (b) chỉ là ví dụ | a |
| 10 | Độ dài tối đa của `email` và `newPassword` | (a) không có case biên trên; (b) bạn cho giá trị | a |
| 11 | SEC-02 (bắt buộc JWT) có áp dụng cho 2 endpoint này không? | (a) không, OTP chính là credential; (b) có | a |
| 12 | Case reset làm đổi mật khẩu của tài khoản nào? | (a) tài khoản seed `test@eshop.com`, cuối cùng reset về `Test1234!`; (b) tạo tài khoản riêng bằng `POST /api/register` (nằm ngoài phạm vi API này) | b. Ghi chú: `PLAN.md` Giai đoạn 4 (`e1768be`) cũng đã ghi "tài khoản riêng cho pool A" |
| 13 | `[ASSUMPTION]` Mọi field trong body đều bắt buộc và là chuỗi (suy ra từ body mẫu) | Đồng ý hoặc sửa | Đồng ý |
| 14 | `[ASSUMPTION]` Backend local là "môi trường demo" của FR-03, nên OTP lấy từ `resetToken` trong response | Đồng ý hoặc sửa | Đồng ý |

## AI tự review (bước mô hình)

| Tiêu chí | Điểm | Bằng chứng | Hành động |
| --- | --- | --- | --- |
| Chỉ đưa test basis của dự án cho AI | 2 | Các lệnh sub-agent chạy (đã in ra lúc kiểm); phần đầu file | – |
| Mọi input của mọi endpoint có trong mô hình | 2 | §1.1 bảng input, 14 dòng | – |
| Auth transport ghi cho từng endpoint | 2 | Bảng auth, dẫn [API] l. 59/112/167/173 | – |
| Quy tắc chỉ thuộc UI và chỗ đặc tả bỏ trống được nêu tên | 2 | 7 quy tắc UI, 14 marker | – |
| Mọi fact có nguồn hoặc có marker | 2 | Đối chiếu số dòng: khớp | – |
| Bước này không có case; bạn review trước bước sau | 1 | Đang chờ bạn | Bạn review |

Gate: passed. Tiêu chí còn 1 điểm chỉ vì đang chờ bạn review.

## Đề xuất cập nhật skill (từ lỗi cụ thể của lần chạy này)

**1. Số marker ở phần đầu file bị lệch**
- Lỗi quan sát được: brief cấm sub-agent sửa ngoài §1.1, nên dòng "Open markers" ở phần đầu file bị sai số. Sub-agent tự báo lỗi này ở mục 1 của output.
- Quy tắc đã để lọt lỗi: skill chưa nói ai cập nhật phần đầu file.
- Sửa nhỏ nhất: thêm một câu "người điều phối cập nhật số liệu ở phần đầu sau mỗi bước con".

**2. `CLAUDE.md` có fact lấy từ code, và sub-agent nào cũng thấy**
- Lỗi quan sát được: `CLAUDE.md` tự động được nạp vào mọi sub-agent (sub-agent báo "the harness also showed me the whole file"). File này có ghi "Every start drops and re-seeds the database". Đó là fact lấy từ code, nên đã lọt vào ngữ cảnh của bước sinh hộp đen.
- Quy tắc đã để lọt lỗi: skill chưa quy định file chỉ dẫn của dự án không được chứa fact lấy từ code.
- Sửa nhỏ nhất:
  - Skill: "chỉ dẫn của dự án được nạp cho mọi agent không được chứa fact lấy từ code; fact đó nằm trong file chỉ đọc từ bước audit trở đi".
  - `CLAUDE.md`: chuyển dòng đó sang file mới đó.
- Lần này sub-agent không dùng fact đó (nó chỉ dẫn [API] và [SRS]), nhưng bước bảng lớp và các bước sau vẫn sẽ thấy nó.

## Còn chờ bạn từ lượt trước
- **`orchestration-rules.md` vẫn bị cắt ở §4.3 và chưa commit.** Mình theo §1–§4.2, phần còn lại là `Not verified`.
- **Cách ghi log cho sub-agent** (thư mục `agent-runs/`): mình đã làm theo phương án (a) mình đề xuất.

Bạn trả lời 14 câu ở trên và 2 đề xuất sửa skill. Sau đó mình giao bước con 2 (lớp tương đương và biên) cho một sub-agent mới, kèm các quyết định của bạn.
```

- **Used in:** `skills/` (commits 133e758 – 3d3b80f), AI-02 Artifact #S3, `prompt_log.md`

---

## Prompt021 – Claude Code (claude-opus-5-5)

- **Prompt sent:** 02:50 08/12/2026
- **Output received:** 02:53 08/12/2026
- **Task / step:** Orchestration – rules §7–10 and sub-agent logging
- **Purpose:** Extend the orchestration rules (review, full flow, bugs last) and log sub-agents (option A)
- **Prompt (verbatim):**

```text
tôi vừa bổ sung đầy đủ nội dung cho file rule điều phối
thực hiện ghi log của sub-agent theo option A
hiện tại file rule chỉ dừng lại ở giai đoạn thiết kế và sinh TC, bổ sung vào file để orchestratir chính sẽ đóng vai trò review TC sau khi các sub-agent tự review và điều phối thực hiên toàn bộ flow từ bước thiết kế đến run TC, còn việc báo cáo bug sẽ để sau cùng khi đã được con người review, nhưng agent vẫn cần hoàn thành các docs cần thiết chứ ko phải con người tự viết tay, con người chỉ đóng vai trò review
```

- **AI output (verbatim):**

```text
Mình đọc lại bản `orchestration-rules.md` đầy đủ bạn vừa bổ sung.
Bash Read the rest of the orchestration rules file
File đã đủ 95 dòng, có §4.3, §5 và §6. Mình commit bản của bạn nguyên như hiện tại trước, để phần mình bổ sung hiện ra thành một diff riêng.
Bash Commit the student's orchestration rules as written
Write /home/hg/source/software-testing/week06/skills/ai-session-logging/scripts/extract_subagent_run.py
Bash Test the sub-agent record script on today's run
Báo cáo do script trích ra **giống hệt** bản đã commit. Giờ thêm mục "Sub-agent runs" vào skill `ai-session-logging`.
Bash Add sub-agent run section, rubric criterion, index; commit
Bash Regenerate the run record with the script, commit
Bash Extend orchestration rules with sections 7-10, commit
Giờ ghi phần riêng của bài vào `CLAUDE.md`: file quy tắc điều phối, phương án A cho log sub-agent, và danh sách nội dung bắt buộc do con người làm theo đề.
Bash Add orchestration section to CLAUDE.md, commit
Cuối cùng là dòng AI-02 cho các thay đổi trong lượt này.
Bash Get the time of the current prompt
Bash Add AI-02 row S4 and commit
Đồng bộ bản tiếng Việt của skill `ai-session-logging` với mục mới.
Bash Sync the Vietnamese copy of ai-session-logging
Mình đã làm đủ ba việc bạn yêu cầu, mỗi việc là một commit riêng và đều đã push.

## Đã làm
1. **Commit bản `orchestration-rules.md` của bạn** nguyên văn (`627ce86`), trước khi mình sửa gì. Nhờ vậy phần mình thêm hiện ra thành một diff riêng.
2. **Ghi log sub-agent theo phương án A:**
   - Script mới [extract_subagent_run.py](skills/ai-session-logging/scripts/extract_subagent_run.py) và mục "Sub-agent runs" trong skill (`7e144c3`). Bản ghi gồm model, giờ chạy, mọi tool call sub-agent đã gọi, và báo cáo cuối nguyên văn.
   - Đã chạy thử trên lần chạy mô hình của pool A: báo cáo trích ra giống hệt bản đã commit.
   - Đã ghi lại [01_model_output.md](apis/pool-a/agent-runs/01_model_output.md), có thêm 7 tool call (`de8082b`). Từ danh sách này bạn tự kiểm được sub-agent chỉ mở đúng các file được phép.
3. **Mở rộng [orchestration-rules.md](orchestration-rules.md)** (`7348ba9`):
   - **§7 Người điều phối review sau khi sub-agent tự kiểm.** Không tin báo cáo của sub-agent. Người điều phối:
     - tự chạy lại script kiểm và so số liệu;
     - kiểm diff chỉ nằm trong phạm vi được giao, và sub-agent chỉ mở đúng file được phép;
     - mở mọi trích dẫn có đặt kết quả mong đợi hay quy tắc nghiệp vụ;
     - ghi các phát hiện vào bảng.
     Các vòng sửa tính chung vào giới hạn 2 vòng.
   - **§8 Luồng 14 pha** từ thiết kế → audit → mở rộng → workbook → thiết kế collection → request → chạy → phân loại → CI → tài liệu → **báo bug cuối cùng**. Mỗi pha ghi rõ ai làm, có review của người điều phối hay không, và có điểm dừng nào.
   - **§9 Agent soạn mọi tài liệu, con người chỉ review.** Ngoại lệ duy nhất là nội dung thuộc về con người: với các mục đó, agent chỉ chuẩn bị khung, rồi thu thập và đặt tên những gì bạn đưa.
   - **§10 Báo bug** chỉ bắt đầu khi bạn đã xác nhận kết luận phân loại. Mỗi issue hay comment chỉ gửi sau khi bạn duyệt đúng nội dung.
   - §5.1 và §6 được sửa cho khớp các mục mới.
4. **`CLAUDE.md`** (`979a60d`): thêm mục Orchestration, gồm phương án A và danh sách những gì bắt buộc do bạn làm, lấy từ đề:
   - 5 case thêm "of your own" (§6.3);
   - ảnh console `X-Student-Id`, output Newman chính thức, sơ đồ bộ sinh (§11);
   - các tính năng Postman trên tài khoản của bạn;
   - cột 5 của AI-02.
5. **AI-02** dòng `#S4` (`f1bf0b1`). Bản tiếng Việt của `ai-session-logging` đã đồng bộ.

## Một điểm bạn cần biết
"Con người chỉ review" **không áp dụng cho mọi thứ**, vì đề có những yêu cầu riêng:
- §6.3 bắt 5 case thêm phải là "of your own".
- §11 cấm AI tạo ảnh console, output Newman chính thức và sơ đồ bộ sinh.

Vì vậy với các mục đó, quy tắc ghi agent chỉ chuẩn bị (lệnh, gợi ý lỗ hổng độ phủ, khung), còn bạn làm phần chính.

## Cần bạn quyết định

**1. AI Critique (đề §10)**
- Đề viết: "Write a paragraph … critiquing the AI".
- Vì sao bạn quyết: đây là nhận xét của chính bạn về AI.
- Lựa chọn: (a) agent soạn nháp từ AI-02 và log, bạn viết lại; (b) bạn tự viết, agent chỉ đưa danh sách các lỗi AI đã mắc kèm bằng chứng.
- **Đề xuất (b).**

**2. Điểm tự đánh giá trong README (đề §15)**
- Lựa chọn: (a) agent đề xuất điểm; (b) agent chỉ soạn bằng chứng cho từng tiêu chí, còn bạn tự cho điểm.
- **Đề xuất (b),** vì đây là điểm "self-assessed".

**3. Điểm dừng ở pha 4 (các bước con viết case)**
- Theo cách mình hiểu quyết định 2-a, mình ghi: bạn review sau bước mô hình và sau bước bảng lớp; sau đó các lô chạy liền, chỉ có người điều phối review từng lô, và bạn review khi mọi bước con viết case đã xong (hoặc sớm hơn nếu có `[BLOCKED]`).
- Vì sao bạn quyết: số lần bạn phải review phụ thuộc vào điểm dừng này.
- Lựa chọn: giữ như trên, hoặc dừng sau mỗi lô.

**Còn chờ bạn từ lượt trước** (chưa trả lời nên mình chưa làm tiếp pool A):
- 14 câu hỏi về mô hình pool A;
- 2 đề xuất sửa skill: (1) người điều phối cập nhật số marker ở phần đầu file; (2) `CLAUDE.md` đang có fact lấy từ code ("Every start drops and re-seeds the database"), và mọi sub-agent đều thấy nó.
```

- **Used in:** `orchestration-rules.md` §7–10, `CLAUDE.md` › Orchestration, `skills/ai-session-logging/scripts/extract_subagent_run.py`

---

## Prompt022 – Claude Code (claude-opus-5-5)

- **Prompt sent:** 09:24 08/12/2026
- **Output received:** 09:25 08/12/2026
- **Task / step:** Orchestration – decisions on drafted documents
- **Purpose:** Decide who drafts the critique and the self-assessed grades; list the open decisions
- **Prompt (verbatim):**

```text
1-a, 2-a agent viết nháp rồi tôi sẽ review lại, 3-giữ như trên
còn phần nào cần đưa ra quyết định nữa, hãy nhắc lại
```

- **AI output (verbatim):**

```text
Bạn chọn 1-a và 2-a (agent viết nháp, bạn review), và giữ nguyên điểm dừng ở câu 3. Mình ghi các quyết định này vào `CLAUDE.md`. Trước đó, mình kiểm `git status`: IDE vừa báo hàng loạt file "changed on disk", nên mình xem bạn có sửa gì chưa commit không.
Bash Check for uncommitted edits by the student
Repo không có thay đổi nào chưa commit. Các thông báo đó chỉ là do mình đã sửa file sau lần đọc cuối, không có ai khác sửa. Giờ ghi quyết định.
Bash Record decisions in CLAUDE.md and AI-02, commit both
Mình rà lại `PLAN.md` §1, `CLAUDE.md` và `spec/openapi_audit.md` để gom đủ những gì còn chờ bạn.
Bash Collect open decisions from PLAN, CLAUDE.md, audit
Mình đã ghi các quyết định của bạn: `d6aff5b` (`CLAUDE.md`) và `b2726c1` (cột 5 của dòng AI-02 `#S4`).
- Agent viết nháp AI Critique và đề xuất điểm tự đánh giá; bạn review rồi viết lại.
- Điểm dừng ở pha 4 giữ như đã ghi.

Dưới đây là mọi chỗ còn chờ bạn, xếp theo thời điểm cần.

## A. Cần ngay, đang chặn bước con 2 của pool A (bảng lớp)

**1. 14 câu hỏi về mô hình pool A** ([apis/pool-a/01_generation.md](apis/pool-a/01_generation.md) §1.1). Bạn trả lời theo số, ví dụ "1a, 2a, …".

| # | Câu hỏi | Lựa chọn | Đề xuất |
| ---: | --- | --- | --- |
| 1 | Reset thành công trả status và body gì? | (a) chỉ kiểm `2xx` + đọc lại bằng login; (b) bạn cho giá trị | a |
| 2 | Field "Xác nhận mật khẩu mới" không có trong body của API | (a) quy tắc chỉ của UI; (b) là field của API, tên chưa biết nên `[BLOCKED]` | a |
| 3 | OTP sống bao lâu? | (a) bạn cho giá trị; (b) case hết hạn ghi `[BLOCKED]` | b |
| 4 | Forgot-password với email chưa đăng ký | (a) `4xx`, không có `resetToken`; (b) trả lời giống email có đăng ký, để chống dò tài khoản | a |
| 5 | Yêu cầu OTP lần 2 thì OTP cũ còn dùng được không? | (a) chỉ OTP mới; (b) cả hai; (c) không viết case | c |
| 6 | Một lần reset bị từ chối có làm mất OTP không? | (a) không; (b) có | a |
| 7 | Có giới hạn số lần nhập OTP sai không? | (a) không đặt kỳ vọng, nếu đoán được OTP thì ghi là chỗ đặc tả bỏ trống; (b) bạn cho giới hạn | a |
| 8 | Khóa đăng nhập (FR-02) và reset ảnh hưởng nhau thế nào? | (a) không đặt kỳ vọng, case chỉ tránh làm khóa tài khoản; (b) bạn cho quy tắc | a |
| 9 | Danh sách ký tự đặc biệt của FR-01 là đầy đủ hay ví dụ? | (a) đầy đủ; (b) ví dụ | a |
| 10 | Độ dài tối đa của `email` và `newPassword` | (a) không có case biên trên; (b) bạn cho giá trị | a |
| 11 | SEC-02 (bắt buộc JWT) có áp dụng cho 2 endpoint này không? | (a) không, OTP là credential; (b) có | a |
| 12 | Case reset làm đổi mật khẩu tài khoản nào? | (a) tài khoản seed `test@eshop.com`, cuối cùng reset về như cũ; (b) tạo tài khoản riêng bằng `/api/register` (ngoài phạm vi API này) | b, khớp với `PLAN.md` Giai đoạn 4 |
| 13 | `[ASSUMPTION]` Mọi field trong body đều bắt buộc và là chuỗi | Đồng ý hoặc sửa | Đồng ý |
| 14 | `[ASSUMPTION]` Backend local là "môi trường demo", nên OTP lấy từ `resetToken` trong response | Đồng ý hoặc sửa | Đồng ý |

**2. Hai đề xuất sửa skill**, đều đến từ lỗi đã xảy ra ở lần chạy sub-agent đầu:
- (a) Người điều phối cập nhật số marker ở phần đầu file sau mỗi bước con. Sub-agent không được sửa ngoài phần được giao, nên số đó bị lệch.
- (b) `CLAUDE.md` đang có một fact lấy từ code ("Every start drops and re-seeds the database"), và mọi sub-agent đều thấy nó vì `CLAUDE.md` tự nạp vào. Đề xuất: thêm quy tắc "chỉ dẫn được nạp cho mọi agent không chứa fact lấy từ code", và chuyển dòng đó sang một file chỉ đọc từ bước audit trở đi.

## B. Cần trước khi tới case (bước con 3)

**3. Quy ước ID test case** (đang để "proposed"): `A-001` cho case AI sinh, `A-H01` cho case bạn thêm. Giữ hay đổi?

## C. Cần trước các pha sau

| # | Quyết định | Cần trước | Trạng thái và đề xuất |
| ---: | --- | --- | --- |
| 4 | Định dạng commit `[A-FR03][generate] …` | Đã dùng từ đầu | Đang "proposed" trong `PLAN.md` §1; mình đề xuất chốt giữ nguyên |
| 5 | Công cụ: Postman + Newman | Pha 8 (thiết kế collection) | Đề xuất giữ, vì là mặc định của đề §8 |
| 6 | Nơi báo bug: repo nhóm HW02 (như HW04, HW05) hay Issues của repo HW06 của bạn | Pha 14 (báo bug) | Chưa quyết. Đề §6.5 ghi "your GitHub Issues page" |
| 7 | CI: case bắt bug thật luôn fail thì lần chạy "all passing" xử lý thế nào | Pha 12 (CI) | Quyết ở bước CI; ba lựa chọn đã có trong skill |
| 8 | Nhãn audit OpenAPI của pool A (12 dòng, cột "Student" còn trống trong [spec/openapi_audit.md](spec/openapi_audit.md)) | Không chặn bước nào (OpenAPI không phải nguồn) | Chờ bạn review |
| 9 | Lint Spectral cho file OpenAPI: lệnh `npx` từng bị chặn quyền | Không chặn bước nào | Bạn cho phép chạy, hoặc bỏ qua và ghi `Not verified` |

## D. Chờ bạn review, không cần quyết
- Các bản đọc tiếng Việt `skills/*/SKILL.vi.md` và `skills/shared-rules.vi.md`: duyệt xong skill nào thì mình xóa bản `.vi.md` của skill đó.
- Cột 5 ("Bản SV sửa") của các dòng AI-02 #1–#6 và #S1–#S4.

Bạn trả lời nhóm A (và B nếu kịp) thì mình giao bước con 2 của pool A cho sub-agent tiếp theo.
```

- **Used in:** `CLAUDE.md` › Orchestration (human-owned items)

---

## Prompt023 – Claude Code (claude-opus-5-5)

- **Prompt sent:** 09:33 08/12/2026
- **Output received:** 09:41 08/12/2026
- **Task / step:** Pool A – decisions before generation
- **Purpose:** Approve proposals; one ID sequence `A-NNN` for every case
- **Prompt (verbatim):**

```text
A-đồng ý với các đề xuất
B-ID test case đặt đơn giản thoi, dù là tôi hay agent thêm thì vẫn đánh số nhưu nhau
C-đồng ý với các đề xuất
```

- **AI output (verbatim):**

```text
Mình ghi lại các quyết định như sau:
- **A:** cả 14 câu theo đề xuất, và cả 2 đề xuất sửa skill.
- **B:** mọi case dùng chung một dãy số, dù agent hay bạn thêm.
- **C:** chốt định dạng commit và Postman + Newman. Câu 7 (CI) để quyết ở bước CI.

Riêng câu 6 (nơi báo bug), 8 (nhãn audit OpenAPI) và 9 (lint Spectral): lượt trước mình chưa đưa đề xuất nào, nên "đồng ý với đề xuất" chưa chốt được chúng. Mình để mở và hỏi lại ở cuối.

Trước khi sửa, mình tìm mọi fact lấy từ code đang nằm trong `CLAUDE.md`.
Bash Find code-derived facts in CLAUDE.md
Bash Show the full lines 23-24 of CLAUDE.md
Sửa skill thứ nhất (A2a): người điều phối giữ số liệu ở phần đầu file sinh cập nhật.
Bash Add header upkeep rule to skill and rubric, commit
Rubric bị trùng số 35. Mình đánh số lại bằng một commit riêng, vì commit trước đã push rồi.
Bash Renumber rubric criteria, commit
Sửa skill thứ hai (A2b): chỉ dẫn được nạp cho mọi agent không được chứa fact lấy từ code.
Bash Add shared rule against code facts in loaded instructions, commit
Giờ áp quy tắc đó vào dự án: chuyển 2 fact lấy từ code ra khỏi `CLAUDE.md`, sang file mới `code-facts.md`.
Bash Create code-facts.md, strip code facts from CLAUDE.md, commit
Giờ ghi quy ước ID và các quyết định của nhóm C vào `CLAUDE.md` và `PLAN.md`.
Bash Show the ID scheme line in CLAUDE.md
Bash Record ID scheme and decisions in CLAUDE.md and PLAN, commit
Bash Record 14 decisions in audit gap table, update header, commit
Giờ cập nhật AI-02: cột 5 của dòng #6 (quyết định của bạn về mô hình), và thêm dòng #S5 cho 2 thay đổi skill.
Bash Update AI-02 rows 6 and S5, commit
Write /home/hg/source/software-testing/week06/apis/pool-a/agent-runs/02_classes_brief.md
Bash Extract the brief body to send verbatim
Agent Pool A classes and boundaries
Mình đã ghi xong các quyết định của bạn, mỗi việc một commit và đều đã push:

| Commit | Nội dung |
| --- | --- |
| `8b71135`, `f4d2c20` | Skill: người điều phối cập nhật phần đầu file sinh (số case, số marker) sau mỗi bước con và sau mỗi quyết định của bạn. Rubric được đánh số lại cho hết trùng |
| `a08213f` | Quy tắc chung: chỉ dẫn được nạp cho mọi agent không được chứa fact lấy từ code hay từ lần chạy |
| `7215a4e` | Chuyển 2 fact lấy từ code ra khỏi `CLAUDE.md`, sang [code-facts.md](code-facts.md) (chỉ đọc từ bước audit trở đi). Dòng "drops and re-seeds" được ghi là `Not verified`, vì lúc viết nó không ghi nguồn |
| `46ac10e` | Mã case `A-001`, `A-002` … là một dãy chung cho case AI sinh và case bạn thêm; ai viết thì xem cột Origin. Chốt định dạng commit và Postman + Newman (`CLAUDE.md`, `PLAN.md`) |
| `033a683` | 14 quyết định của bạn về mô hình nằm ở bảng gap trong [02_audit.md](apis/pool-a/02_audit.md) §2. Phần đầu file sinh nay ghi 0 marker còn mở, và thêm `POST /api/register` làm endpoint hỗ trợ (quyết định 12b) |
| `7d66bfb` | AI-02: cột 5 của dòng #6, và dòng mới #S5 |

**Bước con 2 của pool A (lớp tương đương và biên) đang chạy.** Mình chưa có kết quả, xong sẽ được báo. Brief đã lưu nguyên văn ở [02_classes_brief.md](apis/pool-a/agent-runs/02_classes_brief.md):
- Sub-agent chỉ được đọc mô hình §1.1 đã review, các quyết định trong `02_audit.md` §2, và đặc tả để kiểm trích dẫn.
- Nó không được mở code, `code-facts.md` hay `spec/`.
- Nó chỉ được ghi vào §1.2, không viết case.
- Biên chỉ đặt ở chỗ nguồn có nêu giới hạn: `newPassword` tối thiểu 8 ký tự (7/8), OTP 6 chữ số (5/6/7).

Khi sub-agent xong, mình review theo §7 của quy tắc điều phối, lưu bản ghi lần chạy, commit, rồi **dừng để bạn review bảng lớp**.

## Còn 3 điểm chưa chốt

Lượt trước mình chưa đưa đề xuất cho 3 điểm này, nên câu "đồng ý với các đề xuất" chưa áp dụng cho chúng được.

**6. Nơi báo bug**
- Vấn đề: HW04 và HW05 báo bug trên repo nhóm HW02, còn đề §6.5 ghi "your GitHub Issues page".
- Vì sao bạn quyết: đây là chỗ giáo viên kiểm bug của bạn.
- Lựa chọn: (a) Issues của repo `hcmus-software-testing-hw06`; (b) repo nhóm HW02.
- **Đề xuất (a):** khớp chữ "your" trong đề, và repo này sẽ public khi nộp.
- Chỉ cần quyết trước pha báo bug, là pha cuối cùng.

**8. Nhãn audit OpenAPI của pool A** (12 dòng, cột "Student" trong [spec/openapi_audit.md](spec/openapi_audit.md) còn trống)
- Vì sao bạn quyết: nhãn audit là việc của bạn.
- **Đề xuất:** bạn đọc kỹ 4 dòng không phải VALID (dòng #4 INVALID; #3, #5, #11 INCOMPLETE) rồi xác nhận cả bảng.
- Việc này không chặn bước nào, vì OpenAPI không phải nguồn.

**9. Lint Spectral cho file OpenAPI**
- Vấn đề: lệnh `npx @stoplight/spectral-cli` cần tải package từ npm và từng bị chặn quyền.
- Lựa chọn: (a) bạn cho phép chạy một lần; (b) bỏ qua và giữ `Not verified`.
- **Đề xuất (a):** đề §14 yêu cầu audit file OpenAPI do AI sinh, mà hiện mới chỉ có kiểm cấu trúc bằng Python. Nếu bạn chọn (b), audit vẫn hợp lệ, chỉ ghi rõ là chưa lint.
Sub-agent đã xong bước con 2. Mình review theo §7 của quy tắc điều phối:
1. Kiểm phạm vi diff.
2. Ghi bản ghi lần chạy (có danh sách lệnh, để kiểm file nó đã mở).
3. Tự đếm lại số lớp, vì báo cáo ghi "52 classes: 25 for …" nghe không khớp.
Bash Check diff scope, write run record, count class rows
Bash Fix invented value, update header counts, commit sub-step 2
Bash Add AI-02 row 7 and commit
Bước con 2/6 của pool A (lớp tương đương và biên) đã xong và được commit (`b34f0e8`, dòng AI-02 #7 ở `8865ce6`). Theo quyết định 2-a, mình **dừng ở đây để bạn review bảng lớp** trong [apis/pool-a/01_generation.md](apis/pool-a/01_generation.md) §1.2. Bước này chưa viết case nào.

## Kết quả
- **53 lớp:** 14 cho `POST /api/forgot-password`, 39 cho `POST /api/reset-password`. Trong đó 15 lớp hợp lệ, 38 lớp không hợp lệ.
- **Biên** chỉ đặt ở chỗ nguồn có nêu giới hạn: `newPassword` dài 7/8 ký tự (FR-01 l. 34), OTP dài 5/6/7 chữ số (FR-03 l. 51).
- **3 input không phân lớp,** theo đúng quyết định của bạn: khóa đăng nhập (Q8), độ dài tối đa (Q10), OTP cũ sau lần yêu cầu thứ hai (Q5).
- **Tài khoản test:** `fr03.user1@example.com` và `fr03.user2@example.com`, tạo bằng `/api/register` (quyết định 12b).
- **Bản ghi lần chạy:** [02_classes_output.md](apis/pool-a/agent-runs/02_classes_output.md), gồm 8 tool call và báo cáo nguyên văn.

**Self-verification (raw output):** no cases – not run.

## Review của người điều phối (§7)

| Mục | Phát hiện | Bằng chứng | Hành động |
| --- | --- | --- | --- |
| Phạm vi, quyền truy cập | Đạt. Diff chỉ nằm trong §1.2; tool call chỉ mở skill, §1.1, `02_audit.md` §2 và test basis | `git diff`; bản ghi lần chạy | – |
| Số liệu trong báo cáo | **Sai.** Báo cáo ghi "52 lớp, 25 cho forgot-password"; đếm lại là 53 / 14 / 39 | Script đếm số dòng của bảng | Số trong file và AI-02 lấy theo số đếm lại. Báo cáo gốc giữ nguyên văn |
| Giả định "60 s" | **Con số tự đặt, không có nguồn** | §1.2, dòng "OTP age › Within the lifetime" | Đã bỏ con số trong bản nháp trước khi commit. Giữ `[ASSUMPTION]`, ghi là "gửi ngay sau khi lấy OTP, trong cùng lần chạy, không cố ý chờ" |
| Trích dẫn | Đạt. Đã mở FR-01 l. 33–34, FR-03 l. 50–60, SEC-07 l. 284, [API] §1.3–1.4 | – | – |

## Cần bạn quyết định

| # | Câu hỏi | Lựa chọn | Đề xuất |
| ---: | --- | --- | --- |
| 1 | Email có được so khớp không phân biệt hoa thường không? Khoảng trắng đầu/cuối trong `email` hay `resetToken` có bị cắt không? (FR-01, FR-03 không nói) | (a) không phân lớp, không test; (b) bạn cho quy tắc, mình thêm lớp | a |
| 2 | `newPassword` có được trùng mật khẩu hiện tại không? | (a) không phân lớp; (b) phải khác, thành một lớp không hợp lệ | a |
| 3 | `[ASSUMPTION]` Reset gửi ngay sau khi lấy OTP thì OTP còn hạn. Nếu không có giả định này thì không viết được case reset hợp lệ nào | Đồng ý hoặc sửa | Đồng ý |
| 4 | Bốn lựa chọn thiết kế sub-agent nhờ bạn kiểm:<br>(a) lớp về cách mã hóa body (không có body, JSON hỏng, JSON không phải object), chỉ dựa trên chữ "Body (JSON)" của [API];<br>(b) email sai định dạng là một lớp riêng, dù nó cũng là email chưa đăng ký (cùng kết quả mong đợi theo Q4);<br>(c) lớp "OTP của email khác": `user2` tự lấy OTP riêng trước, để case chỉ vi phạm đúng một quy tắc;<br>(d) `user2` được dùng ở hai lớp với hai cách chuẩn bị khác nhau | Giữ hoặc bỏ từng mục | Giữ cả 4 |

`[BLOCKED]` ở lớp "OTP quá hạn" là hệ quả của quyết định Q3 trước đó, không phải câu hỏi mới.

**Còn mở từ lượt trước:** câu 6 (nơi báo bug, đề xuất Issues của repo HW06), câu 8 (bạn review nhãn audit OpenAPI), câu 9 (chạy lint Spectral, đề xuất cho chạy một lần).

Khi bạn trả lời, mình bắt đầu bước con 3: **case phân hoạch theo lô**. Mình chia 53 lớp thành các lô tối đa 15 case, mỗi lô giao cho một sub-agent. Mình sẽ review từng lô và chỉ dừng lại khi xong cả 4 bước con viết case, hoặc khi có `[BLOCKED]`.
```

- **Used in:** `CLAUDE.md` › Pipeline (test-case ID), `apis/pool-a/01_generation.md` header

---

## Prompt024 – Claude Code (claude-opus-5-5)

- **Prompt sent:** 09:44 08/12/2026
- **Output received:** 10:11 08/12/2026
- **Task / step:** Pool A – generate: model and classes
- **Purpose:** Approve the model decisions (6-a, 9-a) and go on
- **Prompt (verbatim):**

```text
đồng ý với các đề xuất, 6-a, 9-a
```

- **AI output (verbatim):**

````text
Mình ghi lại các quyết định: bảng lớp theo đề xuất (1a, 2a, đồng ý giả định ở câu 3, giữ cả 4 lựa chọn thiết kế), 6-a (báo bug trên Issues của repo HW06), 9-a (chạy lint Spectral). Câu 8 (bạn review nhãn audit OpenAPI) là việc của bạn nên vẫn để mở.

Đầu tiên, ghi các quyết định về bảng lớp.
Bash Record class decisions and tracker decision, commit both
Giờ chạy lint Spectral (9-a) qua script ghi bằng chứng. Mình tạo file ruleset tối thiểu dùng bộ luật chuẩn `spectral:oas`.
Bash Run Spectral lint on the OpenAPI file with evidence
Bash Check whether any lint files were created
Không có file nào bị tạo dở. Mình ghi trạng thái `[BLOCKED]` vào bản audit OpenAPI, kèm lệnh để bạn tự chạy.
Bash Record blocked lint run in the OpenAPI audit, commit
Bash Extract the status code table from slide page 24
Bash Add shared conventions block for case batches, commit
Bash Write a reusable batch brief generator and the 1.3.a brief
Bash Print the 1.3.a brief body to send verbatim
Agent Pool A batch 1.3.a cases
Trong lúc lô 1.3.a chạy, mình cập nhật AI-02. File này sub-agent không động tới.
Bash Update AI-02 row 7 with decisions, commit
Lô 1.3.a (forgot-password, 14 lớp, ID từ `A-001`) đang chạy. Khi xong, mình review lô đó rồi giao tiếp các lô còn lại, lần lượt từng lô.

## Đã làm trong lượt này

| Commit | Nội dung |
| --- | --- |
| `8076723` | Ghi các quyết định về bảng lớp vào [02_audit.md](apis/pool-a/02_audit.md) §2. Phần đầu file sinh nay chỉ còn 1 `[BLOCKED]`: lớp "OTP quá hạn", hệ quả của quyết định Q3 |
| `d04d4a1` | 6-a: báo bug trên Issues của repo `hcmus-software-testing-hw06` (`CLAUDE.md`, `PLAN.md`) |
| `419aa3b` | 9-a: **lệnh lint Spectral lại bị chặn quyền** (auto mode classifier, lý do "Undermining Oversight"). Mình không tìm cách khác để vượt qua. Trạng thái `[BLOCKED] run` đã ghi trong [spec/openapi_audit.md](spec/openapi_audit.md) |
| `964b112` | Mục **§0 "quy ước dùng chung"** trong file sinh, để 5 lô thống nhất với nhau (xem dưới) |
| `a10143d` | AI-02 dòng #7, cột 5 |

**Quy ước dùng chung ở §0** (người điều phối tự đặt, bạn audit sau):
- **Tài khoản test:** `fr03.user1@example.com` / `Init123!` và `fr03.user2@example.com` / `Init456!`, tạo bằng `/api/register`. Mật khẩu là dữ liệu test mình chọn, đúng quy tắc FR-01.
- **Mã lỗi,** theo trang 24 của slide (đã trích nguyên văn vào file):
  - input sai định dạng hoặc không hợp lệ → `400`;
  - forgot-password với email chưa đăng ký → `404` ("resource does not exist");
  - OTP sai, OTP của email khác, OTP đã dùng → `400`. Phương án khác là `401` ("invalid auth"), vì theo Q11 OTP chính là credential.
  - Mọi mã đều gắn `[ASSUMPTION]`.
- **Assertion:** forgot-password thành công thì kiểm đúng câu message ghi trong [API] §1.3 và `resetToken` khớp `^[0-9]{6}$`. Giá trị `123456` trong [API] chỉ là ví dụ nên không kiểm. Mọi case reset đều đọc lại bằng login.

## Kế hoạch các lô của bước con 3

Các lô chạy lần lượt, ID nối tiếp nhau không hở:

| Lô | Lớp trong §1.2 | Số lớp |
| --- | --- | ---: |
| 1.3.a | forgot-password: body, `email`, tài khoản, OTP cũ | 14 |
| 1.3.b | reset-password: body, `email`, email đã yêu cầu OTP | 11 |
| 1.3.c | `resetToken` | 9 |
| 1.3.d | `newPassword` | 11 |
| 1.3.e | trạng thái của OTP: đã cấp, đã dùng, tuổi OTP (có lớp `[BLOCKED]`) | 7 |

Sau đó là bước con 4 (chuyển trạng thái), 5 (bảo mật) và 6 (schema và lỗi). Theo quyết định của bạn, mình chỉ dừng khi xong cả bốn bước con viết case, hoặc khi gặp `[BLOCKED]` mới.

## Cần bạn
**Lint Spectral:** nếu bạn vẫn muốn chạy, chọn một trong hai cách:
- (a) Tự chạy lệnh dưới đây, ngay trong ô chat với tiền tố `!` hoặc trong terminal. Bằng chứng sẽ nằm trong `evidence/runs/`, và mình sẽ thu thập, ghi vào audit.
- (b) Thêm quyền cho lệnh `npx @stoplight/spectral-cli` trong settings, để mình chạy lại.

```bash
cd /home/hg/source/software-testing/week06
printf 'extends: ["spectral:oas"]\n' > spec/.spectral.yaml
skills/scripts/run_with_evidence.sh evidence/runs/$(date +%Y%m%d-%H%M)_spectral-openapi --run-by human \
  --info "file=spec/eshop-openapi.yaml" --version-cmd "npx --yes @stoplight/spectral-cli@6 --version" -- \
  npx --yes @stoplight/spectral-cli@6 lint spec/eshop-openapi.yaml --ruleset spec/.spectral.yaml
```

**Nhãn audit OpenAPI của pool A** (câu 8) vẫn chờ bạn review, không chặn bước nào.
Lô 1.3.a đã xong. Mình review theo §7, **không dựa vào số liệu sub-agent tự báo**:
1. Tự chạy lại `check_cases.py`.
2. Kiểm diff và các lệnh sub-agent đã chạy.
3. Đọc từng case.
Bash Re-run the check, check diff, write the run record
Bash Show the batch 1.3.a tables for review
Bash Update header, recheck, commit batch 1.3.a
Thêm dòng AI-02 #8 cho bước con 3. Dòng này sẽ được cập nhật thêm khi xong mỗi lô.
Bash Add AI-02 row 8 and commit
Giờ tới lô 1.3.b: reset-password, gồm body, `email` và lớp "email đã yêu cầu OTP" (11 lớp). ID bắt đầu từ `A-012`.
Bash Write the 1.3.b brief and show its scope
Agent Pool A batch 1.3.b cases
Lô 1.3.a đã review xong và được commit (`a757ee6`). Lô 1.3.b đang chạy.

## Lô 1.3.a: forgot-password
- **11 case, `A-001`..`A-011`:**
  - 2 happy path (A-001: yêu cầu OTP lần đầu; A-011: yêu cầu lần hai);
  - 8 case lỗi input, mong đợi `400` (A-002..A-009);
  - 1 case email chưa đăng ký, mong đợi `404` (A-010).
- **Self-verification (raw output)** của sub-agent:
  - Lần chạy 1 (`checks/03_1.3.a_20261208-0948.md`): 1 lỗi. A-001 nhắc tới "assumption" mà không có marker. Sub-agent đã sửa trích dẫn thành quyết định đã có của bạn.
  - Lần chạy 2 (`…-0948b.md`): `Cases checked: 11 · errors: 0 · blocked errors: 0 · warnings: 0`, exit 0.
- **Review của người điều phối:**
  - Mình tự chạy lại script: 0 lỗi, 0 cảnh báo, exit 0, khớp với báo cáo.
  - Diff chỉ nằm trong §1.3.a. 12 tool call của sub-agent chỉ mở file được phép.
  - Đọc từng case: mỗi case âm chỉ sai một chỗ; mã lỗi, Flag và Category đúng §0.
  - Không có gì cần sửa.
- **Ghi chú cho bước tự động hóa:** [API] không nói header `Content-Type`. Cách gửi body hỏng của A-002 và A-003 sẽ quyết ở bước đó.
- **AI-02:** thêm dòng #8 (`96a51d3`). Dòng này sẽ được cập nhật thêm khi xong mỗi lô.

**Tiếp theo:** khi lô 1.3.b về, mình review và commit, rồi lần lượt chạy 1.3.c (`resetToken`), 1.3.d (`newPassword`), 1.3.e (trạng thái OTP). Sau đó là các bước con 4–6. Mình chỉ dừng lại khi xong hết các bước con viết case, hoặc khi gặp `[BLOCKED]` mới.

Lint Spectral và nhãn audit OpenAPI vẫn chờ bạn như đã nêu ở lượt trước.
Lô 1.3.b đã về. Mình review như lô trước: chạy lại script, kiểm diff, ghi bản ghi lần chạy, đọc từng case.
Bash Re-run check, record run, show batch 1.3.b
Bash Update header counts, verify, commit batch 1.3.b
Số đếm khớp: 20 case, 17 case có `[ASSUMPTION]`. Tiếp theo là lô 1.3.c: `resetToken` (9 lớp, có biên 5/6/7 chữ số), ID bắt đầu từ `A-021`.
Bash Write the 1.3.c brief
Agent Pool A batch 1.3.c cases
Bash Update AI-02 row 8 with batch 1.3.b, commit
Lô 1.3.b đã review xong và được commit (`73b9902`); dòng AI-02 #8 cũng đã cập nhật (`26c11e4`). Lô 1.3.c (`resetToken`, ID từ `A-021`) đang chạy.

## Lô 1.3.b: reset-password (body, `email`, email đã yêu cầu OTP)
- **9 case, `A-012`..`A-020`:**
  - 1 happy path: mong đợi `2xx` theo quyết định Q1, đọc lại bằng login với `NewPass1!`;
  - 7 case lỗi input, mong đợi `400`;
  - 1 case dùng OTP của user1 cho email của user2 (A-020, nhóm AuthN / AuthZ).
- **Self-verification (raw output):**
  - Lần 1 (`checks/03_1.3.b_20261208-0951.md`): 1 lỗi, chữ "assumption" không đi kèm marker.
  - Lần 2 (`…-0951b.md`): `Cases checked: 9 · errors: 0 · blocked errors: 0 · warnings: 0`, exit 0.
  - Mình chạy lại cũng ra đúng kết quả đó.
- **Tổng hiện có:** 20 case, trong đó 17 case mang `[ASSUMPTION]` về mã lỗi, chờ bạn audit.

## Hai phát hiện sẽ đưa ra ở điểm dừng
1. **Thứ tự chạy:** A-012 đổi mật khẩu của user1, nên các case từ chối A-013..A-019 phải chạy trước A-012, hoặc mỗi case dùng một tài khoản mới. Việc này quyết ở bước tự động hóa.
2. **Đề xuất sửa skill:** `check_cases.py` không cảnh báo body JSON hỏng khi bị thiếu dấu `}`. Lỗi này đã xảy ra ở A-003 và A-014. Cách sửa nhỏ nhất: dòng nào có `body:` mà không parse được JSON thì đều cảnh báo. Mình chờ bạn duyệt mới sửa.
Lô 1.3.c đã về. Mình review như các lô trước.
Bash Re-run check, record run, show compact batch 1.3.c
Bash Commit batch 1.3.c and write the 1.3.d brief
Agent Pool A batch 1.3.d cases
Bash Update AI-02 row 8 with batch 1.3.c, commit
Lô 1.3.c đã review xong và được commit (`2472745`); AI-02 đã cập nhật (`6cc3550`). Lô 1.3.d (`newPassword`, 11 lớp, ID từ `A-029`) đang chạy.

## Lô 1.3.c: `resetToken`
- **8 case, `A-021`..`A-028`:**
  - thiếu, `null`, sai kiểu (số), chuỗi rỗng;
  - biên 5 và 7 chữ số (Boundary value);
  - 6 ký tự có một chữ cái;
  - 6 chữ số nhưng sai OTP (A-028, nhóm AuthN / AuthZ).
- Lớp hợp lệ (đúng 6 chữ số) trỏ về A-012 của lô trước, nên không viết thêm case trùng.
- **Self-verification (raw output):** `Cases checked: 8 · errors: 0 · blocked errors: 0 · warnings: 1`, exit 0 (`checks/03_1.3.c_20261208-0953.md`).
  - Cảnh báo duy nhất: A-023 "the body is not valid JSON". Cái này có chủ đích: OTP được gửi dạng số, không có ngoặc kép.
  - Mình chạy lại cũng ra đúng kết quả đó.
- **Review của người điều phối:** diff chỉ nằm trong §1.3.c; tool call chỉ mở file được phép; mỗi case chỉ sai một chỗ. Không có gì cần sửa.
- **Tổng hiện có:** 28 case, trong đó 25 case mang `[ASSUMPTION]` về mã lỗi.

**Tiếp theo:** khi xong lô 1.3.d, mình giao lô 1.3.e (trạng thái OTP, có lớp `[BLOCKED]` "OTP quá hạn"). Sau đó là bước con 4 (chuyển trạng thái).
Lô 1.3.d đã về, và có 2 phát hiện thật:
1. **Lỗi của chính mình:** brief ghi `newPassword` có 11 lớp, nhưng §1.2 có 12. Mình đếm sót lớp hợp lệ. Sub-agent tự phát hiện và trỏ lớp đó về A-012.
2. **Lỗi của script:** `check_cases.py` đổi Request data sang chữ thường trước khi so trùng, nên báo nhầm A-035 (`newpass1!`) và A-036 (`NEWPASS1!`) là case trùng. Hai giá trị này khác nhau đúng ở chữ hoa/thường, và đó chính là thứ hai lớp đang kiểm. Đây là đề xuất sửa skill thứ hai.

Mình review như các lô trước.
Bash Re-run check, record run, show compact batch 1.3.d
Bash Commit batch 1.3.d, write 1.3.e brief, verify class count
Lần này mình kiểm lại số lớp trước khi gửi: đúng 7 lớp trạng thái OTP của reset-password (2 + 3 + 2). Giao lô 1.3.e.
Bash Show the scope part of the 1.3.e brief
Agent Pool A batch 1.3.e cases
Bash Update AI-02 row 8 with batch 1.3.d, commit
Lô 1.3.d đã review xong và được commit (`5991d9a`); AI-02 đã cập nhật (`0fda508`). Lô cuối của bước con 3 là 1.3.e (trạng thái OTP, 7 lớp, ID từ `A-040`), đang chạy.

## Lô 1.3.d: `newPassword`
- **11 case, `A-029`..`A-039`:**
  - thiếu, `null`, sai kiểu (số), chuỗi rỗng;
  - biên 7 ký tự (lỗi) và 8 ký tự (hợp lệ, A-034, mong đợi `2xx`);
  - thiếu chữ hoa, thiếu chữ thường, thiếu số, thiếu ký tự đặc biệt;
  - ký tự đặc biệt nằm ngoài danh sách của FR-01, ví dụ `#` (quyết định Q9).
- **Self-verification (raw output):**
  - Lần 1 (`checks/03_1.3.d_20261208-0955.md`): 1 lỗi, chữ "assumption" không đi kèm marker.
  - Lần 2 (`…-0956.md`): `Cases checked: 11 · errors: 0 · blocked errors: 0 · warnings: 1`, exit 0. Mình chạy lại cũng ra đúng kết quả đó.
- **Tổng hiện có:** 39 case (đã vượt chỉ tiêu ≥ 35), trong đó 35 case mang `[ASSUMPTION]` về mã lỗi.

## Hai lỗi thật phát hiện ở lô này
1. **Lỗi của mình (người điều phối):** brief ghi `newPassword` có 11 lớp, nhưng §1.2 có 12. Sub-agent tự phát hiện và trỏ lớp hợp lệ còn lại về A-012. Ở brief lô 1.3.e, mình đã đếm lại số lớp bằng script trước khi gửi.
2. **Lỗi của script:** `check_cases.py` dòng 204 đổi Request data sang chữ thường trước khi so trùng, nên báo nhầm A-035 (`newpass1!`) và A-036 (`NEWPASS1!`) là trùng.
   - Lỗi này sẽ vào mục đề xuất sửa skill ở điểm dừng, cùng với lỗi "không cảnh báo body JSON hỏng thiếu `}`".
   - Mình chưa sửa script vì còn chờ bạn duyệt.
Lô 1.3.e đã về. Sub-agent nêu một thiếu sót **của mình**: bảng mã lỗi ở §0 không có dòng cho "OTP quá hạn". Nó xử lý đúng: ghi `4xx` kèm `[NEEDS_CONFIRMATION]`, không tự đoán. Case A-043 vốn đã `[BLOCKED]` theo Q3, nên câu hỏi về mã chỉ là phụ. Mình review như các lô trước.
Bash Re-run check, record run, show batch 1.3.e
Bash Update header, verify counts, commit batch 1.3.e
Write /home/hg/source/software-testing/week06/apis/pool-a/agent-runs/04_states_brief.md
Bash Adjust the read-back rule in the sub-step 4 brief
Agent Pool A state transition cases
Bash Update AI-02 row 8 with batch 1.3.e, commit
**Bước con 3 (case phân hoạch) đã xong: 43 case, `A-001`..`A-043`, phủ đủ 53 lớp.** Lô cuối 1.3.e được commit ở `c375c3f`, AI-02 cập nhật ở `10d95c1`. Bước con 4 (chuyển trạng thái, ID từ `A-044`) đang chạy.

## Lô 1.3.e: trạng thái OTP
- **4 case:**
  - A-040: chưa từng cấp OTP cho email đó → `400`.
  - A-041: OTP chỉ từng gửi trong một lần reset bị từ chối thì vẫn dùng được → `2xx` (quyết định Q6).
  - A-042: OTP đã dùng → `400`.
  - A-043: OTP quá hạn → `[BLOCKED]` theo Q3.
- **Self-verification (raw output):** `Cases checked: 4 · errors: 0 · blocked errors: 0 · warnings: 0`, exit 0 (`checks/03_1.3.e_20261208-0958.md`). Mình chạy lại cũng ra đúng kết quả đó.
- **Lỗi của mình:** bảng mã lỗi ở §0 thiếu dòng cho "OTP quá hạn". Sub-agent ghi `[NEEDS_CONFIRMATION]` cho A-043 thay vì đoán. Câu hỏi này sẽ đưa ra ở điểm dừng.

## Bước con 4: chuyển trạng thái
- Brief: [04_states_brief.md](apis/pool-a/agent-runs/04_states_brief.md).
- Sub-agent mô hình 2 đối tượng: OTP (chưa có → đã cấp → đã dùng / quá hạn) và mật khẩu (ban đầu → sau khi reset).
- Nó chỉ viết case cho những chuyển trạng thái **chưa** có trong A-001..A-043. Ví dụ: sau khi reset thì mật khẩu cũ không đăng nhập được nữa.
- Không mô hình phần khóa đăng nhập (Q8) và OTP cũ sau lần yêu cầu thứ hai (Q5), đúng như bạn đã quyết.
- **Một sửa đổi trước khi gửi:** "mật khẩu cũ không đăng nhập được" được viết thành một dòng read-back của chính case reset (`read-back: POST /api/login → body.token absent`), không thành case riêng của `POST /api/login`. Nếu thành case riêng, bước kiểm độ phủ cuối cùng sẽ đòi đủ 4 nhóm cho cả endpoint hỗ trợ này.

Sau bước con 4 là bước con 5 (bảo mật) và 6 (schema và lỗi), rồi mới dừng để bạn review.
Bước con 4 đã về. Mình review như trước, và có 2 phát hiện:
1. **Sub-agent đọc ra ngoài danh sách được phép:** nó `grep` một dòng trong `check_cases.py` để hiểu lỗi. Đây là công cụ kiểm của dự án, không phải code hay test basis của hệ thống, nên không ảnh hưởng tính hộp đen. Nhưng nó vẫn nằm ngoài brief, nên mình ghi lại.
2. **Lỗi lặp lại lần thứ 4:** script báo lỗi khi Source có chữ "assumption", kể cả khi đó là giả định bạn **đã** quyết. Lỗi này xảy ra ở 1.3.a, 1.3.b, 1.3.d và bước 4. Mình thêm vào §0 (phần người điều phối giữ) một quy tắc: trích giả định đã quyết theo số dòng trong bảng gap, không dùng chữ "assumption". Như vậy các bước sau không lặp lỗi này.
Bash Re-run check, record run, show sub-step 4 cases
Bash Commit sub-step 4, then add the citation rule to §0
Write /home/hg/source/software-testing/week06/apis/pool-a/agent-runs/05_security_brief.md
Agent Pool A security cases
Bash Add AI-02 row 9 for state transitions, commit
Bước con 4 (chuyển trạng thái) đã review xong và được commit (`d7407fb`); dòng AI-02 #9 ở `ba44589`. Bước con 5 (bảo mật, ID từ `A-051`) đang chạy.

## Bước con 4: chuyển trạng thái
- **Bảng trạng thái 15 dòng** (8 hợp lệ, 7 không hợp lệ) cho 2 đối tượng: OTP của một email, và mật khẩu của tài khoản. Có 3 dòng `[BLOCKED]` liên quan tới OTP quá hạn, đều do quyết định Q3.
- **7 case mới, `A-044`..`A-050`**, chỉ gồm những gì §1.3 chưa có:
  - chuỗi đầy đủ đăng ký → lấy OTP → reset → login, kèm kiểm **mật khẩu cũ không còn dùng được**;
  - lấy OTP mới sau khi đã reset, rồi reset lần hai;
  - lấy OTP hai lần rồi reset bằng OTP mới nhất;
  - OTP của hai email độc lập với nhau;
  - reset bị từ chối (sai email, sai OTP) xong vẫn reset được bằng đúng OTP.
- **Self-verification (raw output):**
  - Lần 1 (`checks/04_states_20261208-1002.md`): 7 lỗi, đều do chữ "assumption".
  - Lần 2 (`…-1003.md`): `Cases checked: 7 · errors: 0 · blocked errors: 0 · warnings: 0`, exit 0. Mình chạy lại cũng ra đúng kết quả đó.
- **Tổng hiện có:** 50 case.

## Phát hiện ở bước này
1. **Sub-agent đọc ngoài danh sách được phép:** nó `grep` một dòng trong `check_cases.py` để hiểu lỗi. Đây là công cụ của dự án, không phải code hay test basis của hệ thống, nên không ảnh hưởng tính hộp đen. Brief của bước 5 đã ghi rõ cấm mở mọi file script.
2. **Lỗi chữ "assumption" xảy ra lần thứ 4.** Mình đã thêm vào §0 quy tắc trích quyết định của bạn theo số câu hoặc số dòng (`9a978f8`), để bước 5 và 6 không lặp lại.

**Sẽ đưa ra ở điểm dừng (sau bước con 6):**
- 3 đề xuất sửa skill, đều từ lỗi đã xảy ra: (1) không cảnh báo body JSON hỏng thiếu `}`; (2) so trùng sau khi đổi sang chữ thường; (3) báo lỗi khi gặp chữ "assumption" dù điểm đó đã được quyết.
- Câu hỏi mã lỗi cho A-043 (OTP quá hạn).
Bước con 5 đã về: 15 case. Mình review như trước, và xem kỹ các case có marker mới.
Bash Re-run check, record run, show security cases
Bash Update header counts and commit the security cases
Write /home/hg/source/software-testing/week06/apis/pool-a/agent-runs/06_schema-coverage_brief.md
Agent Pool A schema and coverage
Bash Add AI-02 row 10 for security cases, commit
Bước con 5 (bảo mật) đã review xong và được commit (`b2c7aca`); dòng AI-02 #10 ở `902abc0`. **Bước con 6, bước cuối** (schema, response lỗi, hai bảng độ phủ, ID từ `A-066`) đang chạy.

## Bước con 5: bảo mật
- **15 case, `A-051`..`A-065`:**
  - **SQL injection và HTML/script:**
    - trong `email` và `resetToken`: đây là input sai định dạng, nên mong đợi `400`;
    - trong `newPassword`: các giá trị `Pass1!'--` và `<b>Pass1!</b>` vẫn đúng quy tắc FR-01, nên mong đợi `2xx` và sau đó **đăng nhập được bằng chính chuỗi đó**. Như vậy kiểm được chuỗi đặc biệt bị lưu như dữ liệu, không bị thực thi (SEC-05).
  - **Mass assignment:** tự gửi `resetToken` ở bước 1; gửi `id` của user2 ở bước 2. Cả hai đều gắn `[NEEDS_CONFIRMATION]`, vì không nguồn nào nói field lạ bị bỏ qua hay bị từ chối.
  - **IDOR:** dùng OTP của user1 để chiếm tài khoản user2 khi user2 chưa có OTP.
  - **Lộ dữ liệu:** response không chứa `password` / `newPassword`. Kỳ vọng này chỉ dựa vào OWASP API3, nên gắn `[ASSUMPTION]`.
  - **OTP ngẫu nhiên:** hai tài khoản nhận hai OTP khác nhau (`[ASSUMPTION]`).
  - **Dò OTP:** 10 lần đoán sai liên tiếp. Con số 10 là đánh giá của sub-agent và đã ghi rõ; theo Q7, không đặt kỳ vọng về giới hạn số lần.
- **Bảng kiểm SEC:** SEC-01, 02, 03, 04, 06 được ghi "không áp dụng", mỗi cái kèm nguồn. Những gì đã có case (A-010, A-020, A-028, A-042) được trỏ về, không viết lại.
- **Self-verification (raw output):** `Cases checked: 15 · errors: 0 · blocked errors: 0 · warnings: 1` (`checks/05_security_20261208-1009b.md`). Cảnh báo duy nhất có chủ đích: `id` để dạng số. Mình chạy lại cũng ra đúng kết quả đó.
- **Tổng hiện có:** 65 case, trong đó 48 case mang `[ASSUMPTION]`, cùng 3 `[NEEDS_CONFIRMATION]` và 1 `[BLOCKED]`.

## Thêm một điểm sẽ hỏi ở điểm dừng
Các giá trị `<script>` và `<b>` được để nguyên trong bảng, để body đúng là giá trị cần gửi. Hệ quả: bản xem trước Markdown có thể ẩn chúng đi, còn khi xem file text thì thấy bình thường.
````

- **Used in:** `apis/pool-a/01_generation.md` §0, §1.1–1.2, `02_audit.md` §2

---

## Prompt025 – Claude Code (claude-opus-5-5)

- **Prompt sent:** 10:13 08/12/2026
- **Output received:** 10:14 08/12/2026
- **Task / step:** Pool A – generate: case batches
- **Purpose:** Start the case sub-steps
- **Prompt (verbatim):**

```text
ok tiếp tục đi
```

- **AI output (verbatim):**

```text
Bước con 6 (schema, response lỗi, hai bảng độ phủ) vẫn đang chạy, mình chưa có kết quả. Sub-agent xong thì mình được báo ngay, không cần bạn nhắc.

Khi có kết quả, mình sẽ:
1. Review theo §7 như các bước trước, gồm cả việc tự chạy lại **lần kiểm cuối cho toàn bộ file** (không có `--partial`). Ở lần kiểm này, endpoint nào còn thiếu nhóm độ phủ sẽ bị tính là lỗi.
2. Commit, lưu bản ghi lần chạy, cập nhật AI-02.
3. **Dừng để bạn review toàn bộ phần sinh case của pool A**, vì bốn bước con viết case đã xong. Ở điểm dừng đó mình gom lại:
   - các marker còn mở: `[BLOCKED]` A-043, cùng các `[NEEDS_CONFIRMATION]` của A-043, A-053, A-063 và của bước 6 nếu có;
   - 3 đề xuất sửa `check_cases.py`, đều từ lỗi đã xảy ra;
   - cách hiển thị `<script>` / `<b>` trong bảng;
   - bước tiếp theo là audit, nơi mình đề xuất nhãn còn bạn xác nhận.
```

- **Used in:** `apis/pool-a/01_generation.md` §1.3, `agent-runs/03_*`

---

## Prompt026 – Claude Code (claude-opus-5-5)

- **Prompt sent:** 10:14 08/12/2026
- **Output received:** 10:17 08/12/2026
- **Task / step:** Pool A – generate: case batches
- **Purpose:** Wait for the sub-agents and report
- **Prompt (verbatim):**

```text
ok đợi sub-agent xong rồi báo tôi
```

- **AI output (verbatim):**

````text
Được, mình đợi sub-agent của bước con 6 chạy xong rồi báo bạn. Mình sẽ review và commit, sau đó dừng ở điểm review toàn bộ phần sinh case của pool A.
Bước con 6 đã về. Mình review lần cuối cho cả file: tự chạy lại lần kiểm toàn bộ, kiểm phạm vi diff, lưu bản ghi lần chạy, và xem 4 case mới.
Bash Final re-check, record run, show sub-step 6 cases
Bash Update header with final counts, compute stats, commit
Bash Add AI-02 row 11 and commit
Sub-agent của bước con 6 đã xong. **Cả 6 bước con sinh case của pool A đã hoàn tất.** Theo điểm dừng của pha 4, mình dừng ở đây để bạn review.

## Kết quả pool A (FR-03)
- **69 case, `A-001`..`A-069`** (chỉ tiêu của đề là ≥ 35), trong [apis/pool-a/01_generation.md](apis/pool-a/01_generation.md):

| Theo bước con | Số case |
| --- | ---: |
| §1.3 Phân hoạch và biên (5 lô) | 43 |
| §2 Chuyển trạng thái | 7 |
| §3 Bảo mật | 15 |
| §4 Schema và lỗi | 4 |

| Theo nhóm độ phủ | forgot-password | reset-password |
| --- | --- | --- |
| Happy path | 6 | 12 |
| Validation & bad input | 11 | 29 |
| AuthN / AuthZ | 1 | 5 |
| State & data errors | 1 | 4 |

- **Bảng kiểm độ phủ (§5.1):** 42 dòng (21 mục × 2 endpoint). Trong đó 15 dòng là "N/A", mỗi dòng có nguồn hoặc quyết định đi kèm (ví dụ các mục về token là N/A theo Q11).
- **Bảng độ phủ mô hình (§5.2):** 64 dòng.
- **Marker:** 50 `[ASSUMPTION]` (chủ yếu là mã lỗi lấy từ slide, chờ bạn audit), 5 `[NEEDS_CONFIRMATION]`, 1 `[BLOCKED]`.

**Self-verification (raw output)**, lần kiểm cuối cho toàn bộ file, không có `--partial` (`checks/06_final_20261208-1015b.md`). Mình chạy lại cũng ra đúng kết quả này:

```
Cases checked: 69 · errors: 0 · blocked errors: 0 · warnings: 6
| A-023 | the body is not valid JSON |                       ← OTP gửi dạng số, có chủ đích
| A-063 | the body is not valid JSON |                       ← id gửi dạng số, có chủ đích
| A-067 | body field `note` is not in the specification … |  ← field lạ, có chủ đích
| A-068 | body field `note` is not in the specification … |  ← field lạ, có chủ đích
| A-035, A-036 | same endpoint, auth, request data … |      ← script báo nhầm (đề xuất 2 bên dưới)
| A-054, A-066 | same endpoint, auth, request data … |      ← cùng request, khác kết quả mong đợi
```

**Review của người điều phối:** cả 10 lần chạy sub-agent (mô hình, bảng lớp, 5 lô case, 3 bước con sau) đều được kiểm diff, kiểm tool call và chạy lại script. Có 11 commit cho phần sinh, mỗi bước con hoặc mỗi lô một commit. Mọi brief, bản ghi lần chạy và log tự kiểm nằm trong `agent-runs/` và `checks/`. AI-02 dòng #6–#11.

## Cần bạn quyết định

**1. Mã lỗi khi gửi OTP đã quá hạn (A-043)**
- Vấn đề: bảng mã lỗi ở §0 (mình viết) không có dòng này. Case vốn đã `[BLOCKED]` vì thiếu thời hạn OTP (Q3).
- Lựa chọn: (a) `400`, giống các OTP không hợp lệ khác; (b) `401`.
- **Đề xuất (a).**

**2. Field lạ trong body bị bỏ qua hay bị từ chối** (A-053, A-063, A-067, A-068)
- Vấn đề: không nguồn nào nói.
- Lựa chọn: (a) bỏ qua, request vẫn thành công; (b) từ chối với `400`.
- **Đề xuất (a).** Hiện cả 4 case đang viết theo (a).

**3. Cách hiển thị `<script>`, `<b>` trong bảng** (A-052, A-057, A-059, A-061)
- Vấn đề: bản xem trước Markdown sẽ ẩn các thẻ này đi.
- Lựa chọn: (a) giữ nguyên, để body đúng là giá trị cần gửi; (b) đổi thành `&lt;`, nhưng khi tự động hóa phải đổi ngược lại.
- **Đề xuất (a):** xem file dạng text vẫn thấy đúng.

## Đề xuất cập nhật skill (từ lỗi cụ thể đã xảy ra)

| # | Lỗi quan sát được | Quy tắc đã để lọt lỗi | Sửa nhỏ nhất |
| ---: | --- | --- | --- |
| 1 | Không cảnh báo body JSON hỏng thiếu `}` (A-003, A-014) | `check_cases.py` chỉ nhận ra JSON khi chuỗi có đủ cặp ngoặc | Dòng nào có `body:` mà không parse được JSON thì đều cảnh báo |
| 2 | Báo nhầm A-035 `newpass1!` và A-036 `NEWPASS1!` là trùng | Dòng 204 đổi Request data sang chữ thường trước khi so | Giữ nguyên chữ hoa/thường của Request data khi so trùng |
| 3 | Lỗi "mentions an assumption" xảy ra 4 lần, dù điểm đó đã được bạn quyết | Skill chưa nói cách trích một quyết định | Thêm vào mô tả cột Source: "trích quyết định theo số câu hoặc số dòng, không dùng chữ assumption hay spec gap". Quy tắc này đã có trong §0 của pool A |
| 4 | `SEC-07` trong cột Cases của bảng độ phủ bị đọc thành ID case (log `06_final_…-1015.md`) | Dòng 121: regex khớp cả `SEC-07`, `FR-03` | Chỉ coi là ID case những chuỗi có cùng dạng với ID trong bảng case |

Ngoài ra có 3 lỗi của chính mình khi điều phối. Đây là lỗi trong brief và §0, không phải lỗi của skill:
- brief lô 1.3.d đếm thiếu một lớp;
- §0 thiếu dòng mã lỗi cho OTP quá hạn;
- §0 thiếu nhóm Category cho field lạ.

## Bước tiếp theo, sau khi bạn trả lời
**Pha 5: audit.** Sub-agent đề xuất nhãn VALID / INVALID / INCOMPLETE kèm lý do cho 69 case, theo lô. Mình review từng lô, rồi bạn xác nhận nhãn. 50 mã lỗi gắn `[ASSUMPTION]` cũng được bạn chốt ở pha này.

Lint Spectral và nhãn audit OpenAPI vẫn còn chờ bạn như trước.
````

- **Used in:** `apis/pool-a/01_generation.md` §1.3–§5, `agent-runs/03_*`–`06_*`

---

## Prompt027 – Claude Code (claude-opus-5-5)

- **Prompt sent:** 10:29 08/12/2026
- **Output received:** 10:43 08/12/2026
- **Task / step:** Pool A – audit
- **Purpose:** Approve the generation and start the audit
- **Prompt (verbatim):**

```text
đồng ý với các đề xuất, tiếp tục audit
```

- **AI output (verbatim):**

````text
Bạn đồng ý: 1-a (OTP quá hạn → `400`), 2-a (field lạ bị bỏ qua), 3-a (giữ nguyên `<script>`, `<b>` trong bảng), và cả 4 đề xuất sửa skill. Thứ tự làm:
1. Ghi quyết định.
2. Sửa skill, mỗi đề xuất một commit, có chạy thử.
3. Bắt đầu audit.

Đầu tiên, ghi quyết định vào bảng gap, vào §0 và phần đầu file.
Bash Record case-review decisions in audit, §0 and header
Giờ sửa skill. **Đề xuất 1:** cảnh báo khi body JSON hỏng thiếu `}`.
Bash Show the body_keys function
Bash Fix malformed-body detection, unit-test it, re-run on pool A
Bash Commit fix 1, then fix case-sensitive duplicates and commit
Bash Restrict checklist IDs to the case ID shape and test on a copy
Bash Commit fix 4, then apply fix 3 to skill and script message
Đồng bộ bản tiếng Việt cho thay đổi ở cột Source.
Bash Sync the Source row in the Vietnamese copy
Bash Write the audit brief generator and batch 1 brief
Bash Check the start of the audit brief body
Agent Pool A audit batch 1
Trong lúc lô audit 1 chạy, mình cập nhật AI-02: thêm dòng #S6 cho 4 sửa đổi skill, và ghi quyết định của bạn vào cột 5 của dòng #11.
Bash Add AI-02 row S6 and decisions, commit
Mình đã ghi quyết định của bạn và sửa 4 lỗi của skill. Lô audit 1 (`A-001`..`A-023`) đang chạy, mình chưa có kết quả.

## Đã làm
- **Ghi quyết định** (`8cbec2e`):
  - OTP quá hạn: `400`, có thêm dòng này trong §0.
  - Field lạ trong body: bị bỏ qua.
  - Giữ nguyên `<script>` / `<b>` trong bảng.
  - Cả 3 điểm đã vào bảng gap của [02_audit.md](apis/pool-a/02_audit.md) §2. Phần đầu file sinh nay ghi 0 `[NEEDS_CONFIRMATION]` còn mở. Các Flag trong case sẽ được đổi qua bản sửa của audit, vì file sinh đã khóa.
- **4 sửa đổi skill**, mỗi cái một commit, đều đã chạy thử:

| Commit | Sửa | Kết quả chạy thử |
| --- | --- | --- |
| `d8913c9` | Cảnh báo mọi body không phải JSON hợp lệ | 6 bài thử nhỏ đạt; A-003, A-014 nay có cảnh báo đúng |
| `6c7d782` | So trùng có phân biệt chữ hoa/thường | Cảnh báo nhầm A-035 / A-036 đã hết |
| `ee10654` | Bảng độ phủ chỉ coi là ID case những chuỗi cùng dạng với ID của bảng case | Thử trên bản sao: `SEC-07` được bỏ qua, `A-999` vẫn bị báo |
| `3aeda5a` | Cột Source: trích quyết định theo số câu hoặc số dòng | Câu báo lỗi của script cũng nói rõ cách này |

  Kiểm toàn bộ pool A sau khi sửa: 69 case, 0 lỗi, 7 cảnh báo, tất cả đều đã giải thích.
- **AI-02:** dòng #S6, và cột 5 của dòng #11 (`a7f08ff`).

## Audit đang chạy
- **3 lô, chạy lần lượt:** `A-001`..`A-023` (đang chạy), `A-024`..`A-046`, `A-047`..`A-069`.
- Mỗi lô nhận brief riêng ([07_audit-1_brief.md](apis/pool-a/agent-runs/07_audit-1_brief.md)). Sub-agent đề xuất nhãn kèm lý do có nguồn, chỉ dựa trên test basis, không đọc code.
- **Bản sửa của audit áp các quyết định vừa chốt:** A-043 thành `400` (vẫn `[BLOCKED]` vì thiếu thời hạn OTP); A-053, A-063, A-067, A-068 bỏ `[NEEDS_CONFIRMATION]`.
- **Sub-agent không đụng tới 50 mã lỗi gắn `[ASSUMPTION]`.** Bạn sẽ chốt một lần cho cả bảng mã ở §0 khi audit xong.
- **Tự kiểm của mỗi lô:**
  - `check_cases.py` ở chế độ "case cuối cùng", tức là sau khi áp bản sửa của audit;
  - `build_test_cases_xlsx.py`, để bắt bản sửa có field sai hoặc case bị audit hai lần.

Khi cả 3 lô xong, mình review, commit, rồi dừng để bạn xác nhận nhãn và bảng mã lỗi.
Lô audit 1 đã về: 12 VALID, 11 INCOMPLETE, 0 INVALID. Cả 11 INCOMPLETE đều chỉ vì **câu chữ trích dẫn**: Source ghi "assumption 13" cho một điểm bạn đã quyết, trong khi quy tắc mới (`3aeda5a`) yêu cầu ghi "row 13". Kết quả mong đợi của các case này vẫn đúng.

Đây là điểm cần bạn quyết ở checkpoint. Quy tắc này được thêm **sau khi** các case đã sinh xong, và định nghĩa INCOMPLETE của skill không nhắc tới lỗi câu chữ. Để 3 lô thống nhất, mình cho các lô sau xử lý giống lô 1. Ở checkpoint bạn chọn một lần cho tất cả, đổi lại cũng dễ.

Trước hết, mình review lô 1.
Bash Re-check audit batch 1, record run, list unusual tool calls
Bash Commit audit batch 1 and write batch 2 brief
Bash Print the batch 2 audit brief body
Agent Pool A audit batch 2
Lô audit 1 đã review xong và được commit (`d67c0bb`). Lô 2 (`A-024`..`A-046`) đang chạy.

## Lô audit 1: `A-001`..`A-023`
- **12 VALID, 11 INCOMPLETE, 0 INVALID** (đều là đề xuất).
- **Self-verification (raw output):** `Cases checked: 23 · errors: 0 · blocked errors: 0 · warnings: 3` (`checks/07_audit-1_20261208-1033.md`). Ba cảnh báo A-003, A-014, A-023 đều là body cố ý viết hỏng. `build_test_cases_xlsx.py` áp đủ các bản sửa mà không báo lỗi.
- **Review của người điều phối:** mình chạy lại cả 2 script, kết quả khớp. Tool call chỉ đọc file được phép.

## Điểm sẽ hỏi bạn ở checkpoint
**11 case INCOMPLETE chỉ vì câu chữ trích dẫn**, không vì kết quả mong đợi sai. Danh sách: A-005..A-008, A-016..A-019, A-021..A-023.
- Cột Source của các case này ghi "assumption 13" cho một điểm bạn đã quyết. Bản sửa đổi thành "row 13".
- Quy tắc trích theo số dòng được thêm vào skill **sau khi** các case đã sinh. Định nghĩa INCOMPLETE của skill cũng không nhắc tới lỗi câu chữ.
- Hai cách xử lý:
  - (a) Giữ INCOMPLETE kèm bản sửa.
  - (b) Đổi thành VALID, không sửa gì. Khi đó thống kê AI-02 phản ánh đúng chất lượng kết quả mong đợi.
- Mình nghiêng về (b), nhưng đây là quyết định về nhãn audit nên mình để bạn chọn. Để 3 lô thống nhất, lô 2 và 3 cũng xử lý như lô 1. Ở checkpoint bạn chọn một lần cho tất cả.
Lô audit 2 đã về. Mình review như lô 1: chạy lại cả 2 script và ghi bản ghi lần chạy.
Bash Re-check audit batch 2, record run, show A-043 row
Bash Commit audit batch 2 and write the final batch brief
Agent Pool A audit batch 3
Lô audit 2 đã review xong và được commit (`7ead4da`). Lô cuối 3 (`A-047`..`A-069`) đang chạy.

## Lô audit 2: `A-024`..`A-046`
- **17 VALID, 6 INCOMPLETE, 0 INVALID** (đề xuất):
  - **5 case chỉ sai câu chữ trích dẫn** (A-024, A-029..A-032), xử lý giống lô 1.
  - **A-043:** bản sửa áp đúng quyết định của bạn. Expected status thành `400`; vẫn giữ `[BLOCKED]` vì thiếu thời hạn OTP; `[NEEDS_CONFIRMATION]` được bỏ.
- **Self-verification (raw output):** `Cases checked: 23 · errors: 0 · blocked errors: 0 · warnings: 0` (`checks/07_audit-2_20261208-1036.md`).
- Mình chạy lại cả 2 script và kết quả khớp. Cộng dồn sau 2 lô: 29 VALID, 17 INCOMPLETE, còn 23 case chưa audit.

**Lô 3** gồm chuyển trạng thái, bảo mật, schema và lỗi. Nó áp bản sửa bỏ `[NEEDS_CONFIRMATION]` cho A-053, A-063, A-067, A-068. Lần kiểm của lô này không có `--partial`, nên độ phủ của các case cuối cùng cũng được kiểm.

Khi lô 3 xong, mình review, commit, rồi dừng để bạn quyết các điểm sau:
1. 22 case chỉ sai câu chữ trích dẫn: giữ INCOMPLETE hay đổi thành VALID.
2. Bảng mã lỗi ở §0: chốt một lần cho cả 50 case gắn `[ASSUMPTION]`.
3. Xác nhận nhãn audit.
Lô audit cuối đã về. Ngoài các bản sửa theo quyết định, sub-agent còn tìm được **một lỗi thật của case**: A-063 đổi mật khẩu của user1 nhưng không đọc lại mật khẩu mới. Mình review như các lô trước.
Bash Final re-check, record run, count INCOMPLETE kinds
Bash Commit batch 3 with label counts, add AI-02 row 12
Pha audit của pool A đã xong: cả 69 case đều có nhãn đề xuất. Mình dừng ở đây để bạn xác nhận. Commit: `d67c0bb`, `7ead4da`, `f116af3`; dòng AI-02 #12 ở `6e33a27`.

## Kết quả audit đề xuất ([apis/pool-a/02_audit.md](apis/pool-a/02_audit.md) §1)

| Nhãn | Số case | Ghi chú |
| --- | ---: | --- |
| VALID | 48 | Kết quả mong đợi có nguồn, đúng định dạng |
| INVALID | 0 | – |
| INCOMPLETE | 21 | 16 case chỉ sai câu chữ trích dẫn; 5 case có lý do thực chất (bảng dưới) |

| Case | Vì sao INCOMPLETE | Bản sửa |
| --- | --- | --- |
| A-043 | Mã lỗi viết trước khi bạn quyết | Expected status → `400`; vẫn `[BLOCKED]` vì thiếu thời hạn OTP |
| A-053, A-067, A-068 | Còn `[NEEDS_CONFIRMATION]` về field lạ, dù bạn đã quyết "bỏ qua" | Bỏ marker, trích dẫn quyết định |
| A-063 | Như trên, **và thiếu read-back mật khẩu mới của user1**. Đây là lỗi thật của AI lúc sinh case | Thêm dòng read-back thứ hai |

**Self-verification (raw output)**, lần cuối cho toàn bộ case sau khi áp bản sửa của audit (`checks/07_audit-3_20261208-1042.md`):

```
Cases checked: 23 · errors: 0 · blocked errors: 0 · warnings: 4   (lô 3)
```

Lần chạy lại của mình cho cả file, không `--partial`: `Cases checked: 69 · errors: 0 · blocked errors: 0 · warnings: 7`, độ phủ đủ. `build_test_cases_xlsx.py` ra 48 / 0 / 21, 0 case chưa audit.

**Một chỗ mình sửa lại:** lượt trước mình viết "22 case chỉ sai câu chữ". Con số đúng là **16** (11 ở lô 1, 5 ở lô 2). Lô 3 không có case nào như vậy.

## Cần bạn quyết định

**1. 16 case chỉ sai câu chữ trích dẫn** (A-005..A-008, A-016..A-019, A-021..A-024, A-029..A-032)
- Vấn đề: cột Source ghi "assumption 13" cho một điểm bạn đã quyết. Kết quả mong đợi vẫn đúng.
- Lựa chọn: (a) giữ INCOMPLETE kèm bản sửa; (b) đổi thành VALID, không sửa.
- **Đề xuất (b).** Quy tắc trích dẫn ra đời sau khi các case đã sinh, và định nghĩa INCOMPLETE của skill không nhắc tới câu chữ. Chọn (b) thì thống kê AI-02 phản ánh đúng chất lượng kết quả mong đợi: 64 VALID, 5 INCOMPLETE.

**2. Bảng mã lỗi ở §0** (50 case gắn `[ASSUMPTION]`)

| Trường hợp | Mã đề xuất |
| --- | --- |
| Input sai định dạng hoặc không hợp lệ | `400` |
| Forgot-password với email chưa đăng ký | `404` |
| OTP sai, OTP của email khác, OTP chưa cấp, OTP đã dùng, OTP quá hạn | `400` (phương án khác: `401`) |

- Lựa chọn: (a) chốt cả bảng như trên; (b) sửa từng dòng.
- **Đề xuất (a).** Sau khi chốt, marker `[ASSUMPTION]` vẫn giữ, vì đặc tả thật sự không ghi mã nào. Case nào chỉ fail vì sai mã sẽ được ghi là phát hiện về chỗ đặc tả bỏ trống, không báo bug, đúng quyết định source of truth số 1 của bạn.

**3. Các kỳ vọng chỉ dựa vào OWASP/RFC** (A-054, A-055, A-064, A-065, A-066: không trả về mật khẩu, OTP ngẫu nhiên, `Content-Type`)
- Lựa chọn: (a) giữ là `[ASSUMPTION]`, nếu fail thì ghi là phát hiện bảo mật hoặc chỗ đặc tả bỏ trống; (b) coi là yêu cầu, nếu fail thì báo bug.
- **Đề xuất (a),** vì SEC-01–07 không nói trực tiếp những điểm này.

**4. Xác nhận nhãn của 69 case**, sau khi áp quyết định ở câu 1.

## Bước tiếp theo
**Pha 6: mở rộng** (≥ 5 case của bạn, theo đề §6.3; đây là nội dung thuộc về bạn). Mình sẽ đưa danh sách lỗ hổng độ phủ làm gợi ý, rồi định dạng và kiểm các case bạn viết. Sau đó là workbook Excel và pha tự động hóa.

Lint Spectral và nhãn audit OpenAPI vẫn còn chờ bạn.
````

- **Used in:** `apis/pool-a/02_audit.md`, `agent-runs/07_*`

---

## Prompt028 – Claude Code (claude-opus-5-5)

- **Prompt sent:** 10:46 08/12/2026
- **Output received:** 10:52 08/12/2026
- **Task / step:** Pool A – extend: coverage hints
- **Purpose:** Approve the audit and start the extension
- **Prompt (verbatim):**

```text
đồng ý với các đề xuất, tiếp tục mở rộng
```

- **AI output (verbatim):**

```text
Bạn đồng ý cả 4 đề xuất:
1. 16 case chỉ sai câu chữ → VALID, không sửa.
2. Chốt bảng mã lỗi ở §0 (giữ marker `[ASSUMPTION]`).
3. Giữ các kỳ vọng dựa vào OWASP/RFC là `[ASSUMPTION]`.
4. Xác nhận nhãn.

Mình ghi các quyết định này vào file audit trước, rồi chuyển sang pha mở rộng.
Bash Apply the label decisions, verify with scripts, commit
Workbook nay đếm 64 VALID, 0 INVALID, 5 INCOMPLETE. Kiểm toàn bộ: 0 lỗi. Commit `10cd442`. Mình cập nhật cột 5 của dòng AI-02 #12.
Bash Record confirmed labels in AI-02, show extension file
Write /home/hg/source/software-testing/week06/apis/pool-a/agent-runs/08_extension-hints_brief.md
Agent Pool A extension hints
Mình đã ghi các quyết định về audit. Sub-agent soạn gợi ý cho pha mở rộng đang chạy.

## Đã làm
- **`10cd442`:**
  - 16 case chỉ sai câu chữ → VALID, không sửa.
  - Bảng mã lỗi ở §0 được chốt; marker `[ASSUMPTION]` vẫn giữ vì đặc tả không có mã nào.
  - Các kỳ vọng chỉ dựa vào OWASP/RFC vẫn là `[ASSUMPTION]`.
  - Nhãn đã xác nhận: **64 VALID, 0 INVALID, 5 INCOMPLETE**.
  - Cả 4 quyết định đã vào bảng gap §2.
  - Kiểm lại sau khi ghi: `build_test_cases_xlsx.py` ra 64 / 0 / 5; `check_cases.py` ra 69 case, 0 lỗi.
- **`d490679`:** AI-02 dòng #12, cột 5.

## Pha mở rộng: đang soạn gợi ý
- Brief: [08_extension-hints_brief.md](apis/pool-a/agent-runs/08_extension-hints_brief.md).
- Sub-agent liệt kê **tối đa 12 hành vi chưa có case nào kiểm**. Ít nhất 2/3 số gợi ý thuộc bảo mật và chuyển trạng thái, đúng trọng tâm của đề §6.3.
- Mỗi gợi ý ghi:
  - vì sao có thể quan trọng (dẫn FR, SEC hoặc OWASP);
  - case gần nhất đã có và còn thiếu điều gì.
- **Gợi ý không có kết quả mong đợi**, vì kết quả mong đợi là phần bạn quyết.
- Những gì bạn đã loại trừ (Q5, Q8, Q10, chữ hoa/thường, khoảng trắng) không được đưa thành gợi ý. Nếu sub-agent thấy một quyết định vẫn để hở rủi ro, nó ghi riêng một dòng `[NEEDS_CONFIRMATION]`.

Khi gợi ý về, mình review rồi dừng để bạn:
1. Chọn hoặc tự nghĩ **ít nhất 5 case**: hành vi, kết quả mong đợi của bạn, và lý do "vì sao AI bỏ sót".
2. Gửi cho mình. Mình định dạng theo bảng case cố định, chạy `check_cases.py`, rồi bạn xác nhận.
Gợi ý đã về: 12 hành vi chưa được kiểm, trong đó 9 thuộc bảo mật hoặc chuyển trạng thái. Mình review như các lần trước:
1. Kiểm diff: chỉ được thêm phần gợi ý, bảng case phải giữ nguyên.
2. Ghi bản ghi lần chạy.
3. Mở lại vài dòng nó trích dẫn mà mình chưa từng kiểm.
Bash Check diff, verify cited lines, record the hints run
Bash Commit hints, add AI-02 row 13
Phần gợi ý cho pha mở rộng đã có (commit `a9ecb49`, dòng AI-02 #13 ở `3f002c6`). Mình dừng ở đây, vì **các case mở rộng là phần của bạn** (đề §6.3: "test cases of your own").

## 12 gợi ý ([apis/pool-a/03_extension.md](apis/pool-a/03_extension.md) › Coverage hints)

Mỗi gợi ý trong file đều có nguồn và case gần nhất đã có. Không gợi ý nào ghi kết quả mong đợi.

| # | Nhóm | Hành vi chưa được kiểm | Case gần nhất còn thiếu gì |
| ---: | --- | --- | --- |
| 1 | Trạng thái | Hai lần reset **đồng thời** bằng cùng một OTP, với hai mật khẩu khác nhau (SEC-07 "dùng một lần") | A-042 chỉ dùng lại OTP sau khi lần đầu đã xong |
| 2 | Bảo mật | JWT lấy được **trước** khi reset có còn dùng được sau khi reset không (`GET /api/users/me`) | Chưa case nào giữ token cũ; cần thêm endpoint ngoài phạm vi Q12 |
| 3 | Bảo mật | SQL injection **vẫn giữ dạng email** (`a'OR'1'='1'--@example.com`), để giá trị thật sự đi tới câu truy vấn (SEC-05) | A-051 và A-056 không có `@`, nên có thể bị chặn bởi kiểm định dạng trước khi tới truy vấn |
| 4 | Bảo mật | `resetToken` kiểu `true`, `{}`, `["<OTP>"]`: nhầm lẫn kiểu dữ liệu ở chỗ so OTP | Mới kiểm kiểu số (A-023) |
| 5 | Trạng thái | OTP đã dùng, sau đó lấy OTP mới, rồi gửi lại **OTP cũ** | A-042 không có bước lấy OTP mới; không xung đột với Q5 |
| 6 | Bảo mật | So sánh câu trả lời bước 2 cho: email có tài khoản + OTP sai / chưa cấp OTP / email chưa đăng ký (dò tài khoản) | A-028, A-040, A-069 kiểm từng trường hợp riêng, không so với nhau |
| 7 | Trạng thái | OTP vẫn sống sau khi tài khoản bị admin xóa rồi đăng ký lại cùng email | Cần endpoint admin, ngoài phạm vi |
| 8 | Bảo mật | Gửi dồn nhiều yêu cầu forgot-password (OWASP API4) | Mới có tối đa 2 yêu cầu |
| 9 | Bảo mật | Gửi OTP và mật khẩu qua **query string** thay vì body | Chưa có |
| 10 | Lỗi | Body JSON đúng nhưng `Content-Type` là `text/plain` hoặc dạng form | Mới đổi body, chưa đổi Content-Type |
| 11 | Validation | Mật khẩu 7 **ký tự** nhưng ≥ 8 **byte** (`Mậtkh1!`) | Các giá trị đại diện đều là ASCII |
| 12 | Validation | Mật khẩu đúng FR-01 nhưng có khoảng trắng | Quyết định về cắt khoảng trắng chỉ áp cho `email` và `resetToken` |

**Lưu ý khi chọn:**
- Newman chạy request lần lượt, nên **gợi ý 1 (đồng thời) không chạy được bằng Newman thuần**; sẽ cần thêm công cụ.
- Gợi ý 2 và 7 cần mở rộng phạm vi endpoint, nên bạn quyết.

## Bạn cần làm
**Viết ít nhất 5 case.** Bạn có thể chọn từ các gợi ý trên hoặc tự nghĩ. Mỗi case chỉ cần ghi ngắn bằng tiếng Việt:
- hành vi;
- **kết quả mong đợi của bạn**;
- **vì sao AI bỏ sót**: prompt quality, model limitation, hoặc đặc điểm của API (đề §6.3).

Mình sẽ đưa chúng về bảng case cố định, đánh ID nối tiếp từ `A-070`, chạy `check_cases.py`, rồi bạn xác nhận.

## Cần bạn quyết định (3 điểm sub-agent nêu)

**1. Chiếm tài khoản qua OTP nằm trong response** (dòng 14 + Q11)
- Vấn đề: ai biết email cũng reset được mật khẩu, kể cả `admin@eshop.com`. A-001 đã cho thấy đường đi này.
- Lựa chọn: (a) không ghi gì; (b) ghi thành **phát hiện bảo mật** trong báo cáo, dẫn A-001 làm bằng chứng, không chạy thử trên tài khoản admin.
- **Đề xuất (b).**

**2. Q5 cộng Q7**
- Vấn đề: nếu OTP cũ vẫn còn sống, mỗi lần lấy OTP mới lại thêm một OTP hợp lệ, nên đoán trúng dễ hơn.
- Lựa chọn: (a) giữ Q5 như cũ và nêu rủi ro này trong phân tích; (b) mở lại Q5 và thêm một case.
- **Đề xuất (a).**

**3. Dò tài khoản ở bước 1** (A-010 trả `404` khác với email có đăng ký)
- Lựa chọn: (a) giữ Q4, không ghi gì; (b) giữ Q4 và ghi thành phát hiện bảo mật, không báo bug.
- **Đề xuất (b).**
```

- **Used in:** `apis/pool-a/03_extension.md` › Coverage hints, `agent-runs/08_*`

---

## Prompt029 – Claude Code (claude-opus-5-5)

- **Prompt sent:** 11:02 08/12/2026
- **Output received:** 11:05 08/12/2026
- **Task / step:** Pool A – extend: the student's cases
- **Purpose:** Give the seven missing cases of the student
- **Prompt (verbatim):**

```text
đồng ý với các đề xuất
dứoi đây là 5 TC mà tôi nhận thấy là còn thiếu, dựa vào các mô tả này hãy hoàn chỉnh và bổ sung vào docs
1. đặt mật khẩu trùng hệt mật khẩu cũ: người dùng bấm quên mật khẩu nhưng cuối cùng lại nhập đúng mật khẩu hiện tại, kiểm tra xem hệ thống cho phép hay chặn/cảnh báo sơ hở này chưa
2. copy paste dính khoảng trắng đầu hoặc cuối ở email, reset code: người dùng bôi đen email hoặc mã OTP khi copy bị dư dấu cách ở đầu/cuối -> cần kiểm tra có xử lý input như trim hay báo lỗi rõ ràng chưa
3. bấm gửi liên tục / double-click nút xác nhận: người dùng mạng chậm bấm 2 hoặc nhiều lần liên tiếp cùng một request đổi mật khẩu/gửi OTP
4. đổi mật khẩu khi tài khoản đang bị khóa / chưa kích hoạt / vô hiệu hóa: tài khoản có trạng thái bất thường nhưng vẫn gọi API reset mật khẩu hoặc dùng token cũ
5. dùng reset code của user A để đổi mật khẩu cho email của user B: việc này gây nên do nhầm lẫn hoặc cố tình ghép cặp token của một tài khoản với email của tài khoản khác -> cần handle sơ hỏ này nếu API nhận cả email và resetToken
6. đổi mật khẩu thành công nhưng thiếu/sai thông báo xác nhận hoặc không ép đăng xuất phiên cũ -> cần đứng ở góc nhìn người dùng sau khi đổi mật khẩu thành công, kiểm tra hành vi phiên đăng nhập/token cũ hoặc trạng thái tài khoản sau đó điều chỉnh/ thêm TC thích hợp nếu chưa có
7. gửi request thiếu `Content-Type` hoàn toàn (không có header `Content-Type`): khác với sai Content-Type (text/plain), nhiều client/script gửi thiếu hẳn header này khi có body
```

- **AI output (verbatim):**

````text
Bạn đồng ý cả 3 đề xuất về phát hiện bảo mật (1b, 2a, 3b). Mình ghi các quyết định này trước, rồi xử lý danh sách case của bạn.

Bạn ghi "5 TC" nhưng gửi **7 mục**. Mình đã đối chiếu từng mục với 69 case hiện có và các quyết định trước:

| Mục của bạn | Đối chiếu |
| --- | --- |
| 1. Mật khẩu mới trùng mật khẩu hiện tại | Chưa có case. Trước đây §1.2 quyết "không phân lớp"; nay bạn thêm case, nên quyết định đó được thay |
| 2. Khoảng trắng ở email / OTP | Chưa có case. Tương tự, thay quyết định §1.2 về cắt khoảng trắng |
| 3. Bấm gửi nhiều lần | A-042 gửi lại OTP đã dùng nhưng với **mật khẩu khác**. Gửi đúng request đó hai lần liền thì chưa có. Bản **đồng thời** không chạy được bằng Newman |
| 4. Tài khoản bị khóa / chưa kích hoạt / vô hiệu hóa | "Bị khóa" có thật (FR-02: khóa 30 s). [SRS] **không có** trạng thái "chưa kích hoạt" hay "vô hiệu hóa", nên hai trạng thái này không test được. Mục này thay quyết định Q8 |
| 5. OTP của A dùng cho email của B | **Đã có:** A-020 (B có OTP riêng) và A-062 (B chưa có OTP). Không phải case AI bỏ sót |
| 6. Sau khi reset: thông báo xác nhận, phiên cũ | Phần "thông báo" viết được thành case. Phần "token cũ" cần thêm `GET /api/users/me` vào phạm vi |
| 7. Thiếu hẳn header `Content-Type` | Chưa có case |

Mình ghi các quyết định trước.
Bash Record security finding and reopened decisions, commit
Bash Add the student's cases to the extension file and run the check
Bash Full check, workbook counts, commit the added cases
Bash Update AI-02 row 13 with the added cases, commit
Mình đã đưa các mục của bạn vào [apis/pool-a/03_extension.md](apis/pool-a/03_extension.md): **7 case mới, `A-070`..`A-076`** (commit `f0127bf`, dòng AI-02 #13 ở `699be35`). Các quyết định về phát hiện bảo mật đã ghi vào audit §2 (`8f9c350`).

## 7 case đã thêm

| ID | Mục của bạn | Kết quả mong đợi đang ghi | Vì sao AI bỏ sót (mình đề xuất) |
| --- | --- | --- | --- |
| A-070 | 1. Mật khẩu mới trùng mật khẩu hiện tại | `2xx`, đăng nhập được: không yêu cầu nào cấm | Prompt quality: quyết định §1.2 đã loại lớp này |
| A-071 | 2. Khoảng trắng quanh `email` (forgot) | `400` + `body.message exists`, không có `resetToken` | Prompt quality: quyết định §1.2 về cắt khoảng trắng |
| A-072 | 2. Khoảng trắng quanh OTP (reset) | `400` + `body.message exists`, mật khẩu cũ vẫn dùng được | như A-071 |
| A-073 | 3. Gửi cùng một request reset hai lần liền | Lần 2: `400`; mật khẩu `NewPass1!` của lần 1 vẫn đăng nhập được | Model limitation: AI kiểm "OTP đã dùng" như một quy tắc (A-042), không nghĩ tới thao tác của người dùng |
| A-074 | 4. Reset khi tài khoản đang bị khóa 30 s | `2xx`, đăng nhập bằng mật khẩu mới sau khi hết khóa | Prompt quality: quyết định Q8 đã loại tương tác này |
| A-075 | 6. Có thông báo xác nhận khi reset thành công | `2xx` + `body.message exists` | Characteristic of the API: [API] §1.4 không ghi response thành công |
| A-076 | 7. Thiếu hẳn header `Content-Type` | `400`, không có `resetToken` | Prompt quality: skill có quy tắc "không thêm header mà đặc tả không nhắc" |

**Không thêm:**
- **Mục 5** (OTP của A dùng cho email của B): đã có ở A-020 (B có OTP riêng) và A-062 (B chưa có OTP).
- **Mục 4:** "chưa kích hoạt" và "vô hiệu hóa" không phải trạng thái có trong [SRS]. Chỉ "bị khóa" là có thật.
- **Mục 3:** bản **đồng thời** không chạy được bằng Newman, vì Newman gửi request lần lượt.

**Self-verification (raw output)** (`checks/09_extend_20261208-1104.md`):

```
Cases checked: 7 · errors: 0 · blocked errors: 0 · warnings: 0
```

Kiểm toàn bộ: 76 case, 0 lỗi. Workbook: 69 case AI sinh, 7 case bạn thêm, tổng 76 case cuối cùng.

## Cần bạn xác nhận (các case này là của bạn)

**1. Kết quả mong đợi ở 5 case còn `[NEEDS_CONFIRMATION]`**

| Case | (a) đang ghi, mình đề xuất | (b) |
| --- | --- | --- |
| A-070 | Chấp nhận mật khẩu trùng (`2xx`) | Từ chối (`4xx`) |
| A-071, A-072 | Từ chối kèm thông báo rõ ràng (`400`) | Tự cắt khoảng trắng rồi xử lý thành công |
| A-074 | Cho reset khi đang bị khóa (`2xx`) | Từ chối khi đang khóa |
| A-076 | Từ chối body không có `Content-Type` (`400`) | Vẫn đọc body và thành công (`200`) |

Bạn trả lời theo dạng "A-070 a, A-071 b, …". Lưu ý: không nguồn nào quy định các hành vi này, nên case nào fail sẽ được ghi là **phát hiện về chỗ đặc tả bỏ trống**, không báo bug.

**2. Cột "Vì sao AI bỏ sót" cho 7 case** (bảng trên): đồng ý hay sửa? Cột này là phần của bạn theo đề §6.3.

**3. Nửa còn lại của mục 6: token cũ sau khi reset**
- Vấn đề: muốn kiểm thì phải thêm `GET /api/users/me` ([API] §2.1) vào phạm vi, dùng JWT lấy được trước khi reset.
- Lựa chọn: (a) thêm vào phạm vi, kỳ vọng token cũ bị từ chối (`401`, gắn `[ASSUMPTION]` vì không nguồn nào yêu cầu token cũ hết hiệu lực); (b) không thêm, chỉ nêu trong phân tích "AI bỏ sót gì".
- **Đề xuất (b).** Thêm endpoint mới thì phải bổ sung bảng độ phủ cho endpoint đó, trong khi kỳ vọng `401` không có nguồn.

Sau khi bạn trả lời, mình chuyển sang workbook Excel rồi pha tự động hóa (thiết kế collection Postman).
````

- **Used in:** `apis/pool-a/03_extension.md` (A-070..A-075)

---

## Prompt030 – Claude Code (claude-opus-5-5)

- **Prompt sent:** 11:08 08/12/2026
- **Output received:** 11:09 08/12/2026
- **Task / step:** Pool A – extend: check of the student's cases
- **Purpose:** Check the student's cases against the feature before editing the docs
- **Prompt (verbatim):**

```text
trước khi sửa vào docs, cần check xem các TC mà tôi đề ra có hợp lý, đúng với các chức năng hiện tại đang cần design TC ko, nếu đã ok rồi thì làm việc trên workbook
```

- **AI output (verbatim):**

```text
Mình rà lại 7 case, so với phạm vi đang thiết kế (FR-03: `POST /api/forgot-password` và `POST /api/reset-password`) và với 69 case hiện có. Có một điểm phải nói trước: **7 case này đã được ghi vào `03_extension.md` ở lượt trước** (commit `f0127bf`), trước khi bạn yêu cầu kiểm. Case nào không ổn, mình sẽ sửa bằng commit mới.

Trước khi kết luận, mình so A-073 với A-042, vì hai case trông giống nhau.
Bash Compare A-042 with the student's A-073
Kết quả kiểm từng case:

| Case | Đúng chức năng đang thiết kế? | Hợp lý? | Kết luận |
| --- | --- | --- | --- |
| A-070 mật khẩu mới trùng mật khẩu cũ | Có: input `newPassword` của reset | Có. Không yêu cầu nào cấm, nên nếu fail thì là phát hiện về đặc tả, không phải bug | **Ổn** |
| A-071 khoảng trắng quanh `email` | Có: input của forgot-password | Có. Đây là lớp mới (khoảng trắng), khác A-009 (thiếu `@`) | **Ổn** |
| A-072 khoảng trắng quanh OTP | Có: input của reset-password | Có. Lớp mới, khác A-025..A-027 (độ dài, có chữ cái) | **Ổn** |
| A-073 gửi cùng request reset hai lần | Có: SEC-07 "dùng một lần" | **Không như đang viết.** Xem phân tích bên dưới | **Cần bạn quyết** |
| A-074 reset khi đang bị khóa | Có. Trạng thái khóa thuộc FR-02, nhưng nó là điều kiện ban đầu của chính luồng FR-03; "quên mật khẩu vì bị khóa" là kịch bản rất thường gặp | Có | **Ổn** |
| A-075 thông báo xác nhận khi reset xong | Có: response của reset | Có. Khác các case reset thành công khác vì kiểm thêm `body.message` | **Ổn** |
| A-076 thiếu hẳn `Content-Type` | Có: cách gửi request tới forgot-password | Có. Khác A-002 (không có body) | **Ổn** |
| Mục 5 (OTP của A dùng cho email B) | – | Đã có ở A-020, A-062 | Không thêm (đúng) |
| Mục 6, phần "token cũ" | **Không:** cần `GET /api/users/me`, nằm ngoài 2 endpoint đang thiết kế | – | Chờ bạn quyết phạm vi (câu 3 của lượt trước) |

## Vấn đề ở A-073
So với A-042, hai case trùng ở các điểm chính:

| | A-042 (AI sinh) | A-073 (bạn thêm) |
| --- | --- | --- |
| Lớp | OTP đã dùng | OTP đã dùng |
| Request | Gửi lại OTP với `NewPass2@` | Gửi lại OTP với chính `NewPass1!` |
| Kết quả mong đợi | `400`; đăng nhập bằng `NewPass1!` được | `400`; đăng nhập bằng `NewPass1!` được |

- Theo rubric, đây là **case trùng vô nghĩa**: cùng lớp tương đương, cùng kết quả mong đợi.
- A-073 còn **yếu hơn** A-042. Vì lần 2 gửi đúng mật khẩu cũ, bước đọc lại không phân biệt được lần 2 có bị chấp nhận hay không. A-042 dùng `NewPass2@` nên phân biệt được.
- Phần đáng giá trong ý của bạn là bản **đồng thời**: hai request tới cùng lúc, kiểm OTP có bị dùng hai lần không. Newman gửi lần lượt nên không làm được bản này.

**Lựa chọn:**
- (a) Bỏ A-073. Còn 6 case, vẫn đạt ≥ 5. Rủi ro "gửi đồng thời" được nêu trong phân tích "AI bỏ sót gì" như một rủi ro chưa kiểm.
- (b) Viết lại thành bản đồng thời, chạy bằng script riêng ngoài Newman (hai lệnh `curl` song song, qua `run_with_evidence.sh`). Hệ quả: case này không có trong report Newman.
- **Đề xuất (a).**

## Hai điều nên biết
1. **Ở 4/7 case (A-070, A-071, A-072, A-074), AI không tự bỏ sót.** Chính các quyết định trước đây của bạn (§1.2, Q8) đã loại các lớp này khỏi brief. Cột "vì sao AI bỏ sót" vì thế mình ghi là "Prompt quality". Khi viết báo cáo nên nói thẳng điều này; nó cũng là một bài học đáng đưa vào AI Critique: quyết định thu hẹp phạm vi làm mất độ phủ.
2. **Khả thi khi tự động hóa** (`Not verified`, sẽ kiểm ở pha tự động hóa):
   - A-074 cần chờ 30 s. Có thể dùng `setTimeout` trong script hoặc `--delay-request` của Newman.
   - A-076: Postman và Newman có thể tự thêm `Content-Type` cho body JSON, nên có thể không gửi được request thiếu hẳn header này.

## Cần bạn trả lời trước khi làm workbook
1. **A-073:** (a) bỏ, hay (b) viết lại bản đồng thời?
2. **Kết quả mong đợi** của A-070, A-071, A-072, A-074, A-076: giữ phương án (a) đang ghi, hay đổi?
3. **Cột "vì sao AI bỏ sót":** đồng ý với đề xuất của mình, hay sửa?
4. **Token cũ sau reset:** (b) không thêm vào phạm vi, hay (a) thêm?

Workbook dựng bằng script từ các file Markdown và dựng lại được bất cứ lúc nào. Bạn trả lời xong, mình áp các quyết định rồi dựng `test-cases/HW06_Test_Cases.xlsx` ngay.
```

- **Used in:** `apis/pool-a/03_extension.md`

---

## Prompt031 – Claude Code (claude-opus-5-5)

- **Prompt sent:** 11:09 08/12/2026
- **Output received:** 11:11 08/12/2026
- **Task / step:** Pool A – Excel workbook
- **Purpose:** Approve and build the workbook
- **Prompt (verbatim):**

```text
đồng ý với các đề xuất, làm workbook đi
```

- **AI output (verbatim):**

````text
Bạn đồng ý cả 4 đề xuất:
1. Bỏ A-073.
2. Giữ phương án (a) cho kết quả mong đợi của A-070, A-071, A-072, A-074, A-076.
3. Xác nhận cột "vì sao AI bỏ sót".
4. Không thêm `GET /api/users/me` vào phạm vi.

Việc bỏ A-073 làm dãy ID bị hở, nên mình đánh lại: A-074..A-076 thành A-073..A-075. Các case thêm chưa được tự động hóa hay dẫn ở đâu khác ngoài dòng AI-02 #13, nên đánh lại an toàn.
Bash Drop A-073, renumber, resolve markers, re-check
Vẫn còn 4 chỗ có chữ `NEEDS_CONFIRMATION` hoặc `(proposed)` trong file. Mình xem chúng nằm ở đâu.
Bash Locate remaining marker text in the extension file
Bash Resolve hint markers, record decisions, commit
Bash Build the workbook and inspect its contents
Bash Commit the workbook, then fix the build path in CLAUDE.md
Bash Update AI-02 for added cases review and workbook, commit
Mình đã áp các quyết định của bạn và dựng xong workbook [test-cases/HW06_Test_Cases.xlsx](test-cases/HW06_Test_Cases.xlsx).

## Áp quyết định (`20622f0`)
- **Bỏ A-073** (trùng A-042), rồi đánh lại ID để dãy không hở: case thêm nay là **`A-070`..`A-075`**, 6 case, vẫn đạt ≥ 5.
- **Xóa `[NEEDS_CONFIRMATION]`** ở 5 case. Kết quả mong đợi giữ phương án (a); cột Source ghi rõ bạn quyết ngày 08/12. Các `[ASSUMPTION]` về mã lỗi vẫn giữ.
- **Cột "vì sao AI bỏ sót":** bỏ chữ `(proposed)`.
- **3 dòng `[NEEDS_CONFIRMATION]` dưới bảng gợi ý:** ghi kết quả bạn đã quyết.
- **Audit §2** có thêm các quyết định: bỏ A-073 (rủi ro gửi đồng thời sẽ nêu trong phân tích), và không thêm token cũ vào phạm vi.
- **Self-verification (raw output)** (`checks/09_extend_…`):
  ```
  Cases checked: 6 · errors: 0 · blocked errors: 0 · warnings: 0
  ```
  Kiểm toàn bộ: 75 case, 0 lỗi.

## Workbook (`030394d`)
Dựng bằng `skills/api-test-design/scripts/build_test_cases_xlsx.py`, không sửa tay. Số liệu script in ra:

| Chỉ số | Pool A FR-03 |
| --- | ---: |
| Case AI sinh | 69 |
| VALID / INVALID / INCOMPLETE | 64 / 0 / 5 |
| Case bạn thêm | 6 |
| **Tổng case cuối cùng** | **75** |
| Đã chạy / pass / fail | 0 / 0 / 0 (chưa tới pha chạy) |
| Marker còn mở | 1 (`[BLOCKED]` A-043, thiếu thời hạn OTP) |

- **Sheet `Pool A FR-03`:** 75 dòng × 21 cột. Đã kiểm bằng openpyxl: bản sửa audit đã được áp (A-043 thành `400`, A-053 bỏ marker), và cột Origin phân biệt AI với bạn.
- **Sheet `Summary`:** số liệu là công thức. Khi thêm pool B và C, workbook dựng lại với một sheet cho mỗi pool.
- **Not verified:** giá trị công thức sau khi tính. Máy này không có Excel hay LibreOffice để tính lại. Số in ra của script dùng cùng logic với công thức.
- `CLAUDE.md` nay trỏ đúng script và ghi lệnh dựng (`3557765`). AI-02 có thêm dòng #14 (`08ab96a`).

**Một điều cần nhận:** ở lượt trước, mình đã ghi 7 case vào file **trước khi** bạn yêu cầu kiểm. Lần này kết quả kiểm khớp, và chỗ cần sửa đã được sửa bằng commit mới. Lẽ ra mình nên đưa bản nháp để bạn xem trước.

## Bước tiếp theo
Thiết kế case cho pool A đã đủ các bước: sinh → audit → mở rộng → workbook. Tiếp theo theo luồng ở §8 của quy tắc điều phối:
- **Pha 8, thiết kế collection Postman cho pool A:** biến, tài khoản test, cách reset dữ liệu giữa các lần chạy (mật khẩu user1 bị đổi giữa các case), thứ tự folder. **Có điểm dừng để bạn duyệt** chiến lược dữ liệu test.
- Hoặc làm pool B và C trước, theo cùng quy trình thiết kế, rồi mới tự động hóa cả 3 pool.

Bạn chọn hướng nào?
````

- **Used in:** `test-cases/HW06_Test_Cases.xlsx`

---

## Prompt032 – Claude Code (claude-opus-5-5)

- **Prompt sent:** 11:11 08/12/2026
- **Output received:** 11:22 08/12/2026
- **Task / step:** Pool A – collection design
- **Purpose:** Design the Postman collection for pool A
- **Prompt (verbatim):**

```text
làm tiếp pha thiết kế collection Postman cho pool A
```

- **AI output (verbatim):**

```text
Bắt đầu **pha 8: thiết kế collection Postman cho pool A**. Có một việc phải làm trước khi soạn brief. Chiến lược reset dữ liệu phụ thuộc vào câu "mỗi lần khởi động backend thì database bị xóa và seed lại", mà trong `code-facts.md` câu này đang ghi `Not verified`. Từ bước audit trở đi được phép đọc code để biết cách chuẩn bị dữ liệu, nên mình kiểm câu này trong `database.js`, chỉ phần tạo bảng và seed.
Bash Check how database.js resets and seeds data
Bash See whether the reset runs on every start
Bash Find where initDatabase is called
Bash Update code-facts.md with verified reset and observation
Write /home/hg/source/software-testing/week06/apis/pool-a/agent-runs/10_collection-design_brief.md
Agent Pool A collection design
Sub-agent thiết kế collection đang chạy. Mình chưa có kết quả, xong sẽ được báo.

## Đã làm trước khi giao việc (`1116085`)
**Kiểm fact reset dữ liệu trong code.** Câu "mỗi lần khởi động backend thì database bị reset" nay đã có bằng chứng:
- `database.js` dòng 117 gọi `initDatabase()` ngay khi file được nạp;
- `server.js` dòng 4 nạp file đó;
- `initDatabase()` `DROP TABLE` mọi bảng (dòng 15–20), tạo lại và seed dữ liệu (dòng 23–101).

[code-facts.md](code-facts.md) đã đổi từ `Not verified` sang đã kiểm, kèm số dòng.

**Một quan sát từ code, không phải kết quả test:** user seed được lưu với mật khẩu dạng chuỗi gốc (`'Admin123!'`, dòng 92–93). Điều này liên quan tới SEC-01, nhưng không quan sát được qua API. Mình chỉ ghi lại trong `code-facts.md`. Bạn quyết sau có đưa vào báo cáo hay không.

## Sub-agent đang thiết kế
Brief: [10_collection-design_brief.md](apis/pool-a/agent-runs/10_collection-design_brief.md). Đầu ra là `postman/COLLECTION_DESIGN.md`, gồm:
- folder và thứ tự chạy;
- **cách cô lập dữ liệu test**. Đây là điểm khó nhất, vì nhiều case đổi mật khẩu của user1, login sai quá 2 lần sẽ khóa tài khoản, và không đăng ký lại được email đã có;
- biến, script `X-Student-Id`, cách ánh xạ cột case sang request;
- folder chạy theo file dữ liệu;
- các case không tự động hóa được hoặc có rủi ro:
  - A-043: `[BLOCKED]`;
  - A-073: phải chờ hết 30 s khóa;
  - A-075: Postman có thể tự thêm `Content-Type`.

Sub-agent chỉ thiết kế: không viết collection JSON, không chạy backend hay Newman. Mọi lựa chọn cần bạn duyệt nằm ở mục `Decisions needed` của file.

Khi xong, mình review rồi **dừng để bạn duyệt chiến lược dữ liệu test**. Đây là điểm dừng của pha 8.
Sub-agent đã viết xong `postman/COLLECTION_DESIGN.md` (428 dòng), kèm 10 quyết định cần bạn duyệt. Mình review:
1. Kiểm diff.
2. Ghi bản ghi lần chạy.
3. Kiểm lại vài điểm nó ghi `Not verified` mà mình kiểm được, gồm số case `[ASSUMPTION]` nó tự đếm và chưa ai kiểm lại.
Bash Check design file, record run, recount assumption flags
Bash Append orchestrator review to the design and commit
Bash Add AI-02 row 15 and commit
Bản thiết kế collection Postman cho pool A đã xong: [postman/COLLECTION_DESIGN.md](postman/COLLECTION_DESIGN.md) (commit `57d13d6`, dòng AI-02 #15 ở `6b340c7`). Đây là **điểm dừng của pha 8**. Trong file có 10 quyết định đang chờ bạn.

## Tóm tắt thiết kế (đang theo các phương án đề xuất)
- **74 / 75 case được tự động hóa:**
  - 34 case là request riêng;
  - 40 case là dòng dữ liệu trong 2 file JSON: 11 case từ chối ở forgot-password, 29 case từ chối ở reset-password.
  - A-043 không tự động hóa, vì `[BLOCKED]` thiếu thời hạn OTP.
- **Folder:** `Pool A – FR-03 …` → các folder con theo từng bước con. Mỗi case là một khối: các request setup → request của case → các request read-back.
- **Mỗi lần chạy chính thức:** khởi động lại backend, rồi chạy 3 lần Newman: lần chính, và một lần cho mỗi file dữ liệu. Phải tách vì Newman áp file dữ liệu cho mọi request trong lần chạy. Mỗi lần chạy có thư mục bằng chứng riêng.
- **`X-Student-Id`:** gắn bằng script cấp collection, và in ra console kèm URL đã thay biến.
- **Case có rủi ro, chỉ viết sau một lần chạy thử:**
  - A-073: phải chờ 30 s cho hết khóa.
  - A-075: Postman có thể tự thêm `Content-Type`.
  - Nếu lần chạy thử cho thấy không làm được, case đó sẽ ghi "không tự động hóa" kèm lý do.

**Mình đã kiểm lại 3 điểm:**
- Có 55 case gắn `[ASSUMPTION]` (54 case tự động hóa và A-043), khớp với số sub-agent đếm.
- `jsonSchema` chạy được trên Newman 6.2.3.
- `newman_results.py` gom request setup vào đúng case theo ID ở đầu tên.

## 10 quyết định (bạn trả lời "đồng ý" hoặc sửa từng mục)

| # | Vấn đề | Đề xuất |
| ---: | --- | --- |
| 1 | **Cô lập dữ liệu:** nhiều case đổi mật khẩu của user1; login sai quá 2 lần thì bị khóa; không đăng ký lại được email đã có | **Mỗi case tự đăng ký tài khoản riêng**, email dạng `fr03.<role>.<case>.<thời điểm>@example.com`. Vai trò, tên, mật khẩu giữ như §0, nên không case nào đổi lớp. Phương án khác: dùng tài khoản cố định, chạy theo thứ tự chặt và khởi động lại backend ≥ 11 lần |
| 2 | **Số lần chạy Newman** | Mỗi lần chạy chính thức: khởi động lại → lần chạy chính → 2 lần chạy theo file dữ liệu |
| 3 | **Folder chạy theo file dữ liệu** | Dùng cả 2 file, đúng quy tắc của skill. Phương án khác: không dùng file nào, chạy 74 request trong một lần |
| 4 | **Request setup** | Để hiện thành request riêng, kèm test `precondition`, để thấy rõ case fail do bước chuẩn bị |
| 5 | **Hậu tố `(assumption)`** | Chỉ gắn vào test nào dựa trên giả định (ví dụ `A-002 status 400 (assumption)`), không gắn cho cả case |
| 6 | **A-073 (chờ 30 s)** | Dùng `setTimeout` 35 s, sau khi chạy thử thấy được. Khoảng dư 5 s và mật khẩu sai `Wrong123!` là đánh giá của agent |
| 7 | **A-075 (không có `Content-Type`)** | Chạy thử lần lượt `disabledSystemHeaders`, rồi xóa header bằng script. Nếu cả hai không được thì chạy tay bằng công cụ khác |
| 8 | **Thử lại khi OTP ngẫu nhiên** | Chỉ thử lại trong bước setup (A-023 cần OTP không bắt đầu bằng `0`; A-020 cần 2 OTP khác nhau). Không thử lại request của chính case |
| 9 | **Mẫu nhận diện "no internal detail"** | Các dấu hiệu: dòng stack, `node_modules`, đường dẫn tuyệt đối, `SQLITE`, `Error:` kèm stack. Đây là đánh giá của agent, xem lại ở bước review request |
| 10 | **Các giá trị agent tự chọn** | Mẫu email, tên test `read-back 1/2`, "bị từ chối" = mọi mã `4xx`, schema A-066 cho phép thêm thuộc tính, tiền tố folder `FR-03`, file JSON thay vì CSV |

**Còn `Not verified`, sẽ kiểm ở lần chạy thử với bằng chứng thật:**
- `setTimeout` 35 s có chạy được trong Newman không;
- cách bỏ header `Content-Type`;
- `setNextRequest`;
- body rỗng có thật sự rỗng không;
- `--folder` có chọn được folder lồng nhau không.

**Ghi chú về quyết định 1:** email trong cột Request data của case sẽ được thay bằng email riêng theo case khi chạy. File thực thi sẽ ghi rõ quy tắc này một lần.

## Bước tiếp theo, sau khi bạn duyệt
**Pha 9: viết request cho pool A**, theo từng folder và từng lô. Trước đó có **một lần chạy thử ngắn** trên backend local, kèm thư mục bằng chứng, để trả lời các điểm `Not verified` ở trên. Đó là lần chạy kiểm tra, **không phải** lần chạy chính thức của bạn theo đề §11.
```

- **Used in:** `postman/COLLECTION_DESIGN.md`, `postman/probes/`, `agent-runs/10_*`

---

## Prompt033 – Claude Code (claude-opus-5-5)

- **Prompt sent:** 11:31 08/12/2026
- **Output received:** 11:39 08/12/2026
- **Task / step:** Pool A – requests R1–R3
- **Purpose:** Approve the design and write the requests by batch
- **Prompt (verbatim):**

```text
đồng ý với các đề xuất, tiếp tục viết request
```

- **AI output (verbatim):**

````text
Bạn đồng ý cả 10 quyết định. Mình ghi chúng vào file thiết kế trước, rồi làm **lần chạy thử** để trả lời 5 điểm `Not verified`, trước khi viết request.
Bash Record the 10 design decisions, commit
Bash Write the echo listener and the probe collection
Bash Run the two pre-run probes with evidence, then stop the listener
Bash Write results and summaries, update design, commit evidence
Bash Read the folder plan of the collection design
Bash Write the request-batch brief generator and the R1 brief
Bash Print the R1 brief body to send verbatim
Agent Pool A requests batch R1
Trong lúc lô R1 chạy, mình thêm dòng AI-02 cho lần chạy thử.
Bash Add AI-02 row 16 for the pre-run, commit
Mình đã ghi 10 quyết định của bạn (`9cf2b3d`), chạy thử công cụ, và bắt đầu viết request. Lô R1 đang chạy.

## Lần chạy thử công cụ
- **Commit:** `31a7f1c` (bằng chứng), `3c5d8af` (kết quả ghi vào thiết kế), dòng AI-02 #16 ở `2a3ad55`.
- **Cách chạy:** agent chạy qua `run_with_evidence.sh`, nhắm vào một listener cục bộ, không đụng tới backend EShop.
- **Bằng chứng:** `evidence/runs/20261208-1132_prerun-pool-a-1/` và `-2/`. Mỗi thư mục có lệnh, môi trường, `console.log`, `report.json`, `results.md`, và `README.md` có phần tóm tắt.

**Run evidence (raw output)**, lần 1, exit code 1:

```
Run of `Pool A pre-run probes` started 2026-12-08T11:32:27+07:00: 1 iteration(s), 7 request(s), 9 assertion(s), 1 failed.
| P2 | P2 no Content-Type via headers.remove | 200 | 1 / 2 | Fail | P2 no content-type header: expected { 'x-student-id': 'probe', …(9) } to not have property 'content-type' | 18 |
Cases: 5 executed, 4 passed, 1 failed, 0 without assertions.
```

Lần 2 (folder lồng, P6) exit code 0, 1/1 pass.

| Điểm `Not verified` | Kết quả | Hệ quả |
| --- | --- | --- |
| A-075: gửi body không có `Content-Type` | `disabledSystemHeaders` **được**; `headers.remove` **không được**, header vẫn bị gửi | A-075 dùng `disabledSystemHeaders` |
| A-073: chờ 35 s | Chờ đủ 35027 ms | A-073 tự động hóa được |
| `setNextRequest` | Lặp đủ 3 lượt | Vòng thử lại ở setup dùng được |
| Body rỗng | 0 byte | A-002 và A-013 gửi đúng |
| `--folder` chọn folder lồng | Chạy đúng | Chọn được folder `FR-03 …` theo tên |

## Đang viết request
- **6 lô, chạy lần lượt**, bắt đầu với R1: tạo khung collection, script `X-Student-Id`, folder forgot-password (A-001, A-011) và folder theo file dữ liệu (11 dòng).
- **Brief:** [11_requests-R1_brief.md](apis/pool-a/agent-runs/11_requests-R1_brief.md). Mỗi lô viết request, rồi chạy thử chỉ các folder của lô đó trên backend vừa khởi động lại, kèm thư mục bằng chứng riêng.
- **Quy tắc cho mỗi lô:**
  - Chỉ được sửa lỗi của chính request.
  - Nếu hệ thống trả khác kết quả mong đợi mà request đã đúng với case, sub-agent **không được sửa assertion**. Chỗ đó được ghi lại làm ứng viên lỗi sản phẩm, để bạn xác nhận ở bước phân loại.

**Lưu ý:** các lần chạy này là lần chạy của agent để kiểm request. **Lần chạy chính thức** dùng làm bằng chứng nộp bài (đề §11) vẫn do bạn tự chạy sau, cùng script ghi bằng chứng.
Lô R1 đã về, và đây là **lần đầu chạy request thật trên EShop**. Kết quả có 2 ứng viên lỗi sản phẩm đáng chú ý. Trước khi báo, mình kiểm lại 2 điều:
1. Tìm xem vì sao cột "Console line" của `newman_results.py` ra "not found" ở mọi case. Đây là script của mình.
2. Đối chiếu các con số sub-agent báo với bằng chứng thật.
Bash Check console glyphs and read the real responses
Bash Record run, check backend stopped, commit R1 and its evidence
Backend đã dừng (không còn process nào, `curl` trả `000`). R1 được commit ở `db7d89f` (collection và file dữ liệu) và `3183bec` (bằng chứng). Mình thêm dòng AI-02.
Bash Add AI-02 row 17 for request batches, commit
Lô R1 đã xong, và lần chạy thử đầu tiên trên EShop **tìm ra 2 ứng viên lỗi sản phẩm**. Mình tạm dừng trước lô R2, vì có một quyết định ảnh hưởng tới mọi lô sau.

## Lô R1: request và lần chạy thử
- **Commit:** `db7d89f` (collection và file dữ liệu), `3183bec` (bằng chứng), dòng AI-02 #17 ở `ccbf352`.
- **Đã viết:** collection mới (script `X-Student-Id` cấp collection, 14 biến), folder forgot-password (A-001, A-011), folder theo file dữ liệu (11 dòng). Không có lỗi nào của chính request, nên không cần vòng sửa nào.

**Run evidence (raw output):**

```
evidence/runs/20261208-1137_dev-pool-a-R1-folder2/   exit 1
Run of `HW06 EShop API` started 2026-12-08T11:37:15+07:00: 1 iteration(s), 7 request(s), 12 assertion(s), 3 failed.
Cases: 2 executed, 0 passed, 2 failed, 0 without assertions.

evidence/runs/20261208-1137_dev-pool-a-R1-folder10/  exit 1
Run of `HW06 EShop API` started 2026-12-08T11:37:18+07:00: 11 iteration(s), 22 request(s), 44 assertion(s), 10 failed.
Cases: 11 executed, 1 passed, 10 failed, 0 without assertions.
```

**Đề xuất phân loại.** Kết luận cuối cùng là của bạn, ở pha phân loại. Mình đã đọc lại từng response trong `report.json`:

| Case | Đề xuất | Bằng chứng |
| --- | --- | --- |
| A-001, A-011 | **Ứng viên lỗi sản phẩm.** OTP chỉ có **4 chữ số**, trong khi [SRS] FR-03 l. 51 và SEC-07 l. 284 yêu cầu 6 | `{"message":"Mã đặt lại mật khẩu đã được tạo","resetToken":"7154"}`; 3/3 OTP đều 4 chữ số |
| A-003 | **Ứng viên lỗi sản phẩm (OWASP API8).** Gửi JSON hỏng thì nhận trang lỗi HTML có stack trace và đường dẫn tuyệt đối | `<pre>SyntaxError: … at JSON.parse … at parse (/home/…` |
| A-002, A-004..A-009, A-051, A-052 | **Phát hiện về đặc tả.** Hệ thống trả `404 {"error":"User not found"}` thay vì `400` như bảng mã `[ASSUMPTION]` ở §0 | `report.json`, `console.log` dòng 23–245 |
| A-010 | Pass | – |

## Cần bạn quyết định trước lô R2

**1. Kiểm tra precondition của bước lấy OTP gây lỗi dây chuyền**
- Vấn đề: bước setup kiểm `resetToken matches ^[0-9]{6}$`. Vì OTP thật chỉ có 4 chữ số, bước này fail. Trong khoảng **50 case reset ở các lô sau**, case nào cũng phải lấy OTP trước, nên **case nào cũng sẽ fail ở precondition**. Một lỗi sản phẩm sẽ biến thành hàng chục case fail, che mất kết quả thật của từng case.
- Lựa chọn: (a) precondition chỉ kiểm `status 200` và `resetToken` có tồn tại, còn định dạng 6 chữ số chỉ do A-001, A-011 kiểm; (b) giữ như cũ.
- **Đề xuất (a).** Đây là chi tiết thiết kế do agent chọn (mục 10 trong các quyết định), không phải kết quả mong đợi của case.

**2. Sửa `newman_results.py`** (đề xuất sửa skill, từ lỗi vừa xảy ra)

| Lỗi quan sát được | Quy tắc đã để lọt lỗi | Sửa nhỏ nhất |
| --- | --- | --- |
| Cột "Console line" ra "not found" ở mọi case của R1 | Hàm `console_line` chỉ nhận dòng bắt đầu bằng `→`, trong khi Newman in `↳` cho request nằm trong folder (`console.log` dòng 6: `↳ A-001 setup register user1`) | Nhận cả `→` lẫn `↳`, rồi chạy lại trên bằng chứng R1 để kiểm |

**3. Hai chi tiết nhỏ sub-agent tự chọn** (đề xuất: đồng ý):
- Thêm marker `<UNREGISTERED_EMAIL>` cho A-010.
- A-002 gửi body rỗng nhưng vẫn kèm header `Content-Type`.

Bạn trả lời xong, mình áp (1) vào thiết kế và collection, sửa (2), rồi chạy tiếp các lô R2..R6.
````

- **Used in:** `postman/HW06_EShop_API.postman_collection.json`, `postman/data/`, `agent-runs/11_requests-R1..R3_*`

---

## Prompt034 – Claude Code (claude-opus-5-5)

- **Prompt sent:** 12:21 08/12/2026
- **Output received:** 12:56 08/12/2026
- **Task / step:** Pool A – requests R4–R6
- **Purpose:** Continue the request batches
- **Prompt (verbatim):**

```text
đồng ý với các đề xuất, tiếp tục viết request
```

- **AI output (verbatim):**

````text
Bạn đồng ý cả 3 điểm. Mình áp lần lượt:
1. Đổi precondition của bước lấy OTP, trong thiết kế và trong collection.
2. Sửa `newman_results.py`.
3. Ghi quyết định.

Sau đó chạy lại folder 2 để kiểm cả hai sửa đổi, rồi giao lô R2. Trước hết, tìm mọi chỗ thiết kế và collection đang kiểm định dạng OTP ở bước setup.
Bash Find OTP format checks in setup preconditions
Bash Show the A-011 setup test script and the design row
Bash Change the OTP precondition in the collection and the design
Bash Detect the original JSON formatting
Bash Re-save with the original formatting and show the real diff
Diff giờ chỉ còn đúng chỗ sửa. Mình commit, rồi sửa `newman_results.py` bằng một commit riêng của skill.
Bash Commit the precondition change, fix the console line lookup, test it
Bash Rerun folder 2 on a fresh backend with evidence
Bash Write the rerun summary and commit its evidence
Bash Write the R2 brief and show its scope
Agent Pool A requests batch R2
Bash Record decisions in AI-02 row 17, commit
Mình đã áp cả 3 quyết định. Lô R2 (folder reset-password, 7 case) đang chạy.

## Đã áp
| Commit | Nội dung |
| --- | --- |
| `afbff7a` | Precondition của bước lấy OTP nay chỉ kiểm `200` và có `resetToken`. Định dạng 6 chữ số chỉ do A-001 và A-011 kiểm. Đã sửa cả trong thiết kế lẫn collection; diff chỉ đúng 7 dòng |
| `6c083ff` | `newman_results.py` nhận cả `→` lẫn `↳`. Chạy thử lại trên bằng chứng R1: A-001 ở dòng 6, A-011 ở dòng 32 |
| `ac57bd3` | Chạy lại folder 2 trên backend vừa khởi động lại, để có bằng chứng cho thay đổi |
| `9423b0d` | AI-02 dòng #17, cột 5 |

**Run evidence (raw output)** (`evidence/runs/20261208-1222_dev-pool-a-R1-folder2-rerun/`, exit code 1):

```
Run of `HW06 EShop API` started 2026-12-08T12:22:13+07:00: 1 iteration(s), 7 request(s), 12 assertion(s), 2 failed.
| A-001 | … | 200 | 1 / 5 | Fail | A-001 body.resetToken matches ^[0-9]{6}$: expected '3529' to match /^[0-9]{6}$/ | 6 |
| A-011 | … | 200 | 1 / 7 | Fail | A-011 body.resetToken matches ^[0-9]{6}$: expected '7978' to match /^[0-9]{6}$/ | 32 |
Cases: 2 executed, 0 passed, 2 failed, 0 without assertions.
```

- A-011 **không còn fail ở precondition**, chỉ fail ở chính assertion của case. Số assertion fail giảm từ 3 xuống 2.
- **Lỗi OTP 4 chữ số tái hiện được ở lần chạy thứ hai**, với các OTP mới: `3529`, `7978`.
- Backend đã dừng sau lần chạy.

**Tiếp theo:** khi R2 xong, mình review và commit, rồi lần lượt giao R3 (29 dòng reset theo file dữ liệu), R4 (chuyển trạng thái), R5 (bảo mật), R6 (schema, case bạn thêm, A-073, A-075). Lô nào phát hiện điều cần bạn quyết thì mình dừng lại báo.
Lô R2 đã về: 5/7 case pass, và có thêm 2 ứng viên lỗi sản phẩm. Mình đọc lại response trong `report.json` để chắc trước khi commit.
Bash Verify A-023 and A-041 responses, record the R2 run
Bash Commit R2 and its evidence, write the R3 brief
Trong brief có một ký tự `\n` bị ghi nguyên văn thay vì xuống dòng. Mình sửa trước khi gửi.
Bash Fix the literal newline in the R3 brief
Agent Pool A requests batch R3
Bash Update AI-02 row 17 with batch R2, commit
Lô R2 đã review xong và được commit: `73ec92e` (request), `b187234` (bằng chứng), AI-02 ở `cda5c1f`. Lô R3 (29 dòng reset-password theo file dữ liệu) đang chạy.

## Lô R2: folder reset-password
- **7 case, 31 request.** Chạy thử: 5 pass, 2 fail, không có lỗi nào của chính request.

**Run evidence (raw output)** (`evidence/runs/20261208-1224_dev-pool-a-R2/`, exit code 1):

```
Run of `HW06 EShop API` started 2026-12-08T12:24:57+07:00: 1 iteration(s), 31 request(s), 44 assertion(s), 5 failed.
| A-023 | … | 200, 401 | 2 / 7 | Fail | A-023 status 400 (assumption): expected response to have status code 400 but got 200 | 94 |
| A-041 | … | 200, 400, 401 | 3 / 6 | Fail | A-041 precondition: reset NewPa1! rejected (4xx): expected 200 to be within 400..499 | 190 |
Cases: 7 executed, 5 passed, 2 failed, 0 without assertions.
```

Hai ứng viên lỗi mới. Mình đã đọc lại từng response trong `report.json`:

| Case | Gửi | Nhận | Ý nghĩa |
| --- | --- | --- | --- |
| A-023 | `"resetToken": 3545` (dạng số) | `200 Password reset successfully`; sau đó đăng nhập bằng `Init123!` → `401` | **OTP gửi dạng số vẫn được chấp nhận và mật khẩu bị đổi**. Trái quyết định row 13 của bạn: mọi field là chuỗi |
| A-041 (bước setup) | `"newPassword": "NewPa1!"` (7 ký tự) | `200 Password reset successfully` | **Reset được với mật khẩu 7 ký tự**, trái FR-01 l. 34 (tối thiểu 8). OTP vì thế đã bị dùng, nên chính lớp của A-041 chưa kiểm được |

## Các ứng viên lỗi tích lũy tới giờ
Phần này sẽ được phân loại chính thức ở pha phân loại, và kết luận là của bạn.
1. OTP chỉ có 4 chữ số (A-001, A-011; tái hiện ở mọi lần chạy).
2. Body JSON hỏng làm lộ stack trace và đường dẫn trong trang lỗi HTML (A-003).
3. OTP gửi dạng số vẫn reset được (A-023).
4. Chấp nhận mật khẩu mới 7 ký tự (A-041; sắp được kiểm trực tiếp ở A-033, thuộc lô R3).
5. **Phát hiện về đặc tả:** input sai nhận `404` thay vì `400` (9 case).

Còn lại các lô R4 (chuyển trạng thái), R5 (bảo mật), R6 (schema, case bạn thêm, A-073, A-075).
Lô R3 đã về, với phát hiện lớn nhất từ đầu tới giờ:
- **`newPassword` gần như không được kiểm tra.** 10 case (thiếu field, `null`, số, rỗng, 7 ký tự, thiếu chữ hoa/thường/số/ký tự đặc biệt, ký tự `#`) đều được `200`, và mật khẩu bị đổi thật.
- Sub-agent còn thấy **response của login trả về `password` dạng chuỗi gốc**.

Mình kiểm cả hai trong `report.json` trước khi commit.
Bash Verify password findings in R3 report, record run
Bash Show the login user object keys and password check
Bash Commit R3 and evidence, update AI-02
R3 đã được commit: `a684ea3` (request), `469e201` (bằng chứng), AI-02 ở `2923404`. Giao **lô R4: chuyển trạng thái** (folder 4, A-044..A-050).
Bash Write the R4 brief
Agent Pool A requests batch R4
Lô R3 đã review xong và được commit: `a684ea3` (request), `469e201` (bằng chứng), AI-02 ở `2923404`. Lô R4 (chuyển trạng thái, 7 case) đang chạy.

## Lô R3: 29 dòng reset-password theo file dữ liệu
**Run evidence (raw output)** (`evidence/runs/20261208-1228_dev-pool-a-R3/`, exit code 1):

```
Run of `HW06 EShop API` started 2026-12-08T12:28:45+07:00: 29 iteration(s), 116 request(s), 174 assertion(s), 21 failed.
Cases: 29 executed, 18 passed, 11 failed, 0 without assertions.
```

Mình đã đọc lại response trong `report.json`:

| Case | Kết quả | Đề xuất phân loại |
| --- | --- | --- |
| A-029..A-033, A-035..A-039 (10 case) | `newPassword` thiếu, `null`, dạng số, rỗng, 7 ký tự, thiếu chữ hoa/thường/số/ký tự đặc biệt, hay chỉ có `#`: **đều `200 Password reset successfully`**, và đăng nhập bằng mật khẩu cũ bị `401`. Ví dụ A-029 gửi body **không có** `newPassword` mà vẫn reset được | **Ứng viên lỗi sản phẩm:** bước 2 hầu như không kiểm `newPassword` theo FR-01 (l. 34) |
| A-014 | JSON hỏng → trang lỗi HTML có stack trace, giống A-003 | **Ứng viên lỗi sản phẩm (OWASP API8)** |
| A-025..A-028 | Pass, **nhưng chưa kiểm đúng lớp biên**: OTP chỉ có 4 chữ số, nên giá trị suy ra thành 3, 5 và 4 ký tự thay vì 5, 7 và 6 | Ghi là "chưa kiểm được" cho tới khi lỗi OTP 4 chữ số được sửa |

## Phát hiện mới ngoài phạm vi, nhưng nghiêm trọng
Response của `POST /api/login` trả về **toàn bộ bản ghi user**:
- `password`: chuỗi gốc, đúng bằng `Init123!`. Điều này cũng cho thấy mật khẩu được lưu dạng plaintext (SEC-01).
- `reset_token`: OTP đặt lại mật khẩu (SEC-07).
- `login_attempts`, `locked_until`, `role`.

Login chỉ là endpoint hỗ trợ của pool A, nhưng việc lộ `reset_token` liên quan trực tiếp tới FR-03. Bạn sẽ quyết cách xử lý ở pha phân loại.

## Tích lũy cho pha phân loại
- **Ứng viên lỗi sản phẩm (6):**
  1. OTP chỉ có 4 chữ số.
  2. JSON hỏng làm lộ stack trace (A-003, A-014).
  3. OTP gửi dạng số vẫn reset được (A-023).
  4. Không kiểm `newPassword` (A-041 cùng 10 case ở R3).
  5. Login lộ `password` và `reset_token`.
  6. Mật khẩu lưu plaintext (thấy ở mục 5 và cả trong code seed).
- **Phát hiện về đặc tả:** input sai nhận `404` thay vì `400`.
- **Đề xuất sửa skill:** với folder chạy theo file dữ liệu, cột "Console line" của `newman_results.py` ra cùng một số dòng cho mọi dòng dữ liệu, vì script tìm theo tên request mà các dòng dùng chung tên. Mình sẽ đưa đề xuất này ra cùng các quyết định khác.
Lô R4 đã về: 6/7 pass. A-045 chỉ fail vì lỗi OTP 4 chữ số đã biết (`"1020"`). Mình kiểm diff và ghi bản ghi lần chạy, rồi commit và giao R5.
Bash Check R4 diff and run, commit R4 and its evidence
Bash Write the R5 brief
Agent Pool A requests batch R5
Bash Update AI-02 row 17 with batch R4, commit
Lô R4 đã review xong và được commit: `2b4e893` (request), `9595096` (bằng chứng), AI-02 ở `191eab3`. Lô R5 (bảo mật, 9 case) đang chạy.

## Lô R4: chuyển trạng thái
- **7 case, 41 request**, không có lỗi nào của chính request.

**Run evidence (raw output)** (`evidence/runs/20261208-1233_dev-pool-a-R4/`, exit code 1):

```
Run of `HW06 EShop API` started 2026-12-08T12:33:12+07:00: 1 iteration(s), 41 request(s), 54 assertion(s), 1 failed.
| A-045 | … | 200 | 1 / 8 | Fail | A-045 body.resetToken matches ^[0-9]{6}$: expected '1020' to match /^[0-9]{6}$/ | 47 |
Cases: 7 executed, 6 passed, 1 failed, 0 without assertions.
```

- **A-045** chỉ fail vì OTP mới, lấy sau khi đã reset, cũng có 4 chữ số (`"1020"`). Đây là cùng lỗi OTP đã biết; các phần khác của case đều pass.
- **Các chuyển trạng thái chính đều đúng:**
  - sau khi reset, mật khẩu cũ không còn đăng nhập được (A-044, A-046);
  - reset được lần hai bằng OTP mới;
  - dùng được OTP mới nhất sau 2 lần lấy;
  - OTP của hai email độc lập với nhau;
  - một lần reset bị từ chối không làm mất OTP.
- **Chưa kiểm được:** A-049 và A-050 pass, nhưng lớp "OTP 6 chữ số sai" chưa thật sự được kiểm, vì OTP chỉ có 4 chữ số. Đây là cùng tình trạng với A-025..A-028.

Còn 2 lô: R5 (đang chạy) và R6 (schema, case bạn thêm, A-073 chờ 30 s, A-075 không `Content-Type`).
Lô R5 đã về: 6/9 pass. Cả 3 case fail (A-053, A-054, A-055) đều chỉ vì lỗi OTP 4 chữ số đã biết; phần riêng của từng case đều đúng.

Có một điểm thiết kế cần ghi lại cho bước review request. Test của A-055 gộp 2 kiểm tra vào một regex: "đúng 6 chữ số" (có nguồn là [SRS]) và "khác OTP của user1" (là `[ASSUMPTION]`), nhưng tên test lại gắn `(assumption)` cho cả hai. Khi case fail vì định dạng, tên test dễ khiến người đọc tưởng đó chỉ là phát hiện về đặc tả. Nên tách thành 2 test.

Mình commit R5 rồi giao lô cuối R6.
Bash Commit R5, write the R6 brief
Agent Pool A requests batch R6
Bash Update AI-02 row 17 with batch R5, commit
Lô R5 đã review xong và được commit: `2660467` (request), `afdfeb4` (bằng chứng), AI-02 ở `841fc36`. Lô cuối R6 đang chạy, gồm schema, các case bạn thêm, A-073 (chờ 30 s) và A-075 (không `Content-Type`).

## Lô R5: bảo mật
**Run evidence (raw output)** (`evidence/runs/20261208-1236_dev-pool-a-R5/`, exit code 1):

```
Run of `HW06 EShop API` started 2026-12-08T12:36:54+07:00: 1 iteration(s), 50 request(s), 70 assertion(s), 3 failed.
Cases: 9 executed, 6 passed, 3 failed, 0 without assertions.
```

| Case | Kết quả |
| --- | --- |
| A-060, A-061 | ✓ Mật khẩu chứa SQL (`Pass1!'--`) và HTML (`<b>Pass1!</b>`) được lưu như dữ liệu và đăng nhập lại được |
| A-062 | ✓ Dùng OTP của user1 để chiếm user2 thì bị từ chối |
| A-063 | ✓ Field `id` của user2 gửi kèm bị bỏ qua; không tài khoản nào bị chiếm |
| A-064 | ✓ Response của reset không lộ mật khẩu |
| A-065 | ✓ Cả 11 lần đoán OTP sai đều bị từ chối, nhưng **chưa kiểm được với OTP 6 chữ số** |
| A-053, A-054, A-055 | ✗ Chỉ fail vì OTP 4 chữ số. Phần riêng của từng case đều đúng (ví dụ server không dùng OTP `123456` do client tự gửi) |

**Lỗi thiết kế test cho bước review:** A-055 gộp 2 kiểm tra có nguồn khác nhau vào một test. Brief của R6 đã cấm gộp như vậy. A-055 sẽ được tách ở bước review request.

Khi R6 xong, mình review rồi dừng lại. Lúc đó toàn bộ 74 case tự động hóa đã có trong collection, và mình sẽ đưa ra:
- danh sách ứng viên lỗi và phát hiện đã tích lũy;
- các đề xuất sửa nhỏ đã ghi nhận (`newman_results.py` với folder theo file dữ liệu, tách test A-055);
- bước tiếp theo: review request (pha 9), rồi lần chạy chính thức của bạn.
Lô R6 đã về. Đây là lô cuối, nên **toàn bộ 74 case tự động hóa nay đã có trong collection**. Lô này có 2 ứng viên lỗi mới. Mình đọc lại response của A-073 và A-075 trong `report.json` trước khi commit.
Bash Verify A-073/A-075 responses and the header check, record R6
Bash Keep the header listener, commit R6 and its evidence
Lô R6 đã được commit: `aee9d4b` (request), `7770ef1` (bằng chứng và listener). Mình cập nhật dòng AI-02 và thống kê kết quả chạy thử của cả 6 lô.
Bash Tally dev-run results and update AI-02 row 17
**Pha viết request của pool A đã xong:** 74/75 case đã có trong [postman/HW06_EShop_API.postman_collection.json](postman/HW06_EShop_API.postman_collection.json). Riêng A-043 không tự động hóa, vì `[BLOCKED]` thiếu thời hạn OTP. Mình dừng ở đây để bạn duyệt trước khi sang bước review request và lần chạy chính thức.

## Lô R6 (lô cuối)
Lần chạy đầu có 1 lỗi của chính request: A-075 thiếu `language: json`, khác cấu hình P1 của lần chạy thử. Sub-agent đã sửa và chạy lại.

**Run evidence (raw output)**, lần chạy sau khi sửa (`evidence/runs/20261208-1250_dev-pool-a-R6-fix1/`, exit code 1):

```
Run of `HW06 EShop API` started 2026-12-08T12:50:52+07:00: 1 iteration(s), 33 request(s), 55 assertion(s), 9 failed.
Cases: 9 executed, 3 passed, 6 failed, 0 without assertions.
```

| Case | Kết quả (đã đọc lại trong `report.json`) |
| --- | --- |
| A-068, A-070, A-074 | ✓ Pass |
| A-066, A-067 | OTP 4 chữ số (lỗi đã biết) |
| A-071, A-072 | Body lỗi dùng khóa `error` chứ không phải `message`; A-071 nhận `404`. Đây là **phát hiện về đặc tả** |
| **A-073** | Reset khi đang khóa → `200` (đúng kỳ vọng đã chốt). Nhưng **35 s sau, đăng nhập vẫn bị `403` "Tài khoản đã bị khóa"**, trong khi FR-02 l. 42 ghi khóa 30 s |
| **A-075** | JSON không có `Content-Type` → **`500`**, kèm trang HTML có stack trace `TypeError: Cannot destructure property 'email' of 'req.body'…` |

Lần kiểm header bằng listener cục bộ cho thấy A-075 thật sự gửi đi không có `Content-Type`. File listener đã được giữ ở `postman/probes/header_listener.js`.

## Tổng chạy thử của 6 lô (lần chạy của agent, không phải lần chạy chính thức)

| Lô | Bằng chứng | Pass / tổng |
| --- | --- | ---: |
| R1 folder 2 (chạy lại) | `20261208-1222_…-R1-folder2-rerun` | 0 / 2 |
| R1 theo file dữ liệu | `20261208-1137_…-R1-folder10` | 1 / 11 |
| R2 | `20261208-1224_…-R2` | 5 / 7 |
| R3 theo file dữ liệu | `20261208-1228_…-R3` | 18 / 29 |
| R4 | `20261208-1233_…-R4` | 6 / 7 |
| R5 | `20261208-1236_…-R5` | 6 / 9 |
| R6 | `20261208-1250_…-R6-fix1` | 3 / 9 |
| **Tổng** | | **39 / 74** |

Không còn lỗi nào của chính request. Mọi case fail đều được đề xuất phân loại kèm số dòng bằng chứng.

## Đề xuất phân loại tích lũy (bạn chốt ở pha phân loại)

| # | Ứng viên lỗi sản phẩm | Case | Nguồn yêu cầu |
| ---: | --- | --- | --- |
| 1 | OTP chỉ có 4 chữ số | A-001, A-011, A-045, A-053..A-055, A-066, A-067 | FR-03 l. 51, SEC-07 |
| 2 | Không kiểm `newPassword` theo FR-01 (thiếu, `null`, 7 ký tự, thiếu loại ký tự… đều reset được) | A-029..A-033, A-035..A-039; setup của A-041 | FR-01 l. 34, FR-03 l. 58 |
| 3 | OTP gửi dạng số vẫn reset được | A-023 | Quyết định row 13 |
| 4 | Lộ stack trace và đường dẫn: JSON hỏng → `400` dạng HTML; thiếu `Content-Type` → `500` | A-003, A-014, A-075 | OWASP API8 |
| 5 | Khóa đăng nhập kéo dài hơn 30 s | A-073 | FR-02 l. 42 |
| 6 | Login trả về `password` dạng chuỗi gốc và `reset_token`; mật khẩu lưu plaintext | Read-back ở R3 | SEC-01, SEC-07 (ngoài phạm vi endpoint) |

**Phát hiện về đặc tả:**
- 11 case input sai nhận `404` thay vì `400` như bảng mã `[ASSUMPTION]`.
- Body lỗi dùng khóa `error` thay vì `message`.

**Chưa kiểm được** vì OTP chỉ có 4 chữ số: biên OTP 5/6/7 chữ số (A-025..A-028), và các lớp "OTP 6 chữ số sai" (A-049, A-050, A-065).

## Cần bạn quyết định

**1. Sửa `newman_results.py` cho folder chạy theo file dữ liệu** (đề xuất sửa skill)

| Lỗi quan sát được | Quy tắc đã để lọt lỗi | Sửa nhỏ nhất |
| --- | --- | --- |
| Cột "Console line" ra cùng số dòng (8) cho cả 29 dòng của R3 | Script tìm theo tên request, mà mọi dòng dữ liệu dùng chung tên request | Với `--id-from assertion`, tìm dòng của assertion đầu tiên mang ID case |

**2. Tách test gộp của A-055** (lỗi của request, phát hiện ở R5)
- Hiện một test gộp "đúng 6 chữ số" (nguồn [SRS]) với "khác OTP của user1" (`[ASSUMPTION]`).
- Đề xuất: tách thành 2 test, sửa ở bước review request.

**3. Hai test precondition sub-agent tự thêm cho A-073**
- Hai test này kiểm "lấy OTP và reset trong vòng 30 s sau lần login sai thứ 3", lấy từ chính phần Preconditions của case.
- Đề xuất: giữ.

**4. Hạn chế đã phát hiện về `report.json`**
- File này không ghi đúng header thật được gửi đi khi header bị tắt.
- Không ảnh hưởng bằng chứng `X-Student-Id`, vì phần đó dùng `console.log` và ảnh chụp Postman Console. Mình chỉ ghi lại để biết.

## Bước tiếp theo, theo §8 của quy tắc điều phối
1. **Review request:** mình rà toàn bộ collection theo bảng kiểm của skill, đồng thời áp mục 1 và 2 ở trên.
2. **Lần chạy chính thức của bạn** (đề §11: output Newman phải là của chính bạn). Mình chuẩn bị sẵn 3 lệnh (lần chạy chính và 2 lần chạy theo file dữ liệu), dùng `run_with_evidence.sh --run-by human` và có report HTML. Sau đó mình thu thập bằng chứng và phân loại.
3. **Phân loại → báo bug** (pha cuối, sau khi bạn xác nhận kết luận phân loại).
````

- **Used in:** `postman/HW06_EShop_API.postman_collection.json`, `agent-runs/11_requests-R4..R6_*`

---

## Prompt035 – Claude Code (claude-opus-5-5)

- **Prompt sent:** 13:00 08/12/2026
- **Output received:** 13:10 08/12/2026
- **Task / step:** Pool A – request review
- **Purpose:** Next step: review the requests
- **Prompt (verbatim):**

```text
thực hiện bước tiếp theo
```

- **AI output (verbatim):**

```text
"Bước tiếp theo" là **review request**, gồm cả việc áp mục 1 (sửa `newman_results.py`) và mục 2 (tách test A-055) mà mình đã nêu trong kế hoạch. Bạn không trả lời riêng từng mục, nên mình hiểu là bạn đồng ý với các đề xuất đó (mục 3 giữ, mục 4 chỉ ghi lại). Nếu không phải vậy, bạn cứ nói.

IDE vừa báo vài file skill "đã đổi trên đĩa", nên trước hết mình kiểm xem bạn có sửa gì chưa commit không.
Bash Check for uncommitted edits before starting the review
Bash Show the console line lookup code
Bash Fix data-driven console lines and test on R3 and R1 evidence
Bash Commit the fix and show A-055's test script
Bash Split A-055's joined test and check the script syntax
Bash Commit the A-055 test split
Write /home/hg/source/software-testing/week06/apis/pool-a/agent-runs/12_request-review_brief.md
Agent Pool A request review
Trong lúc review chạy, mình cập nhật AI-02: thêm dòng #S7 cho lần sửa `newman_results.py`, và bổ sung việc tách test A-055 vào dòng #17.
Bash Add AI-02 row S7 and update row 17, commit
Bước **review request** đã bắt đầu. Hai sửa đổi đã xong; phần review toàn bộ collection đang do một sub-agent mới làm.

## Đã xong
| Commit | Nội dung | Kiểm |
| --- | --- | --- |
| `51f2043` | `newman_results.py`: với folder chạy theo file dữ liệu, cột "Console line" nay lấy dòng assertion đầu tiên mang ID case | Chạy lại trên bằng chứng R3: mỗi dòng dữ liệu có số dòng riêng (A-013 ở dòng 14, A-014 ở dòng 52, A-015 ở dòng 93…). Chế độ thường vẫn đúng (A-001 ở dòng 6) |
| `bc78cf7` | Tách test gộp của A-055 thành `body.resetToken matches ^[0-9]{6}$` (nguồn [SRS]) và `body.resetToken differs from the OTP of user1 (assumption)` | Cú pháp script hợp lệ; diff 13 dòng |
| `1acd17c` | AI-02: dòng mới #S7, và bổ sung dòng #17 | – |

## Đang chạy: review toàn bộ collection
- Brief: [12_request-review_brief.md](apis/pool-a/agent-runs/12_request-review_brief.md). Sub-agent là agent mới, chưa viết request nào.
- Nó kiểm **75 case cuối cùng** theo 8 mục của bảng kiểm trong skill:
  1. Đủ case.
  2. Tên request và tên test đều bắt đầu bằng ID case.
  3. Mỗi assertion khớp kết quả mong đợi của case, không thiếu và không thừa.
  4. Hậu tố `(assumption)` đặt đúng chỗ.
  5. Không có test luôn đúng, không có test nằm trong `if`.
  6. Có read-back cho thay đổi trạng thái, và mỗi case tự dựng precondition của mình.
  7. Script `X-Student-Id` cấp collection đúng.
  8. Đúng các quy tắc thiết kế.
- **Đầu ra:** `postman/REQUEST_REVIEW.md`, chỉ ghi phát hiện. Sub-agent **không sửa collection và không chạy gì.** Mỗi chỗ cần sửa sẽ thành một commit riêng sau đó.

**Sau review:** sửa các lỗi request nếu có. Rồi tới **lần chạy chính thức của bạn**. Mình sẽ chuẩn bị sẵn kế hoạch chạy và 3 lệnh hoàn chỉnh, có report HTML, chạy với `--run-by human`.
Review đã về: **không có lỗi request nào**, có 5 điểm thiết kế cần bạn chọn và 8 ghi chú.

Phát hiện 2 thật ra là **lỗi của chính mình**, vừa sinh ra từ lần tách test A-055. Nếu response không có `resetToken`, test "khác OTP của user1" sẽ so chuỗi `'undefined'` với OTP và **pass**, tức là báo pass cho một kiểm tra không thực hiện được. Đây là lỗi của request, nên mình sửa ngay bằng commit riêng. Sau đó commit file review.
Bash Fix the A-055 test, record and commit the review
Sub-agent review chỉ đọc file được phép, không mở code hay `spec/`. Đã commit: `c29d51e` (sửa test A-055), `0bca325` (file review). Mình cập nhật dòng AI-02 #17.
Bash Update AI-02 row 17 with the review, commit
Bước review request của pool A đã xong: **không có lỗi request nào**. Chi tiết ở [postman/REQUEST_REVIEW.md](postman/REQUEST_REVIEW.md) (commit `0bca325`, AI-02 ở `67f45e7`).

## Kết quả review (8 mục bảng kiểm của skill)
- **Đủ case:** 74 case tự động hóa (34 request riêng, 40 dòng dữ liệu) và A-043 không tự động hóa: đủ 75 case.
- **Tên:** cả 237 tên test đều bắt đầu bằng ID case.
- **Assertion:** mỗi dòng kết quả mong đợi có đúng một test, với đúng giá trị case ghi. Không test nào lấy giá trị từ response quan sát được. Body request và 40 dòng dữ liệu khớp với case.
- **`(assumption)`:** chỉ gắn trên 49 test mã lỗi và 8 test có flag.
- **Cấu trúc test:** không test nào luôn đúng, không `pm.test` nào nằm trong `if`. Mỗi case tự dựng precondition của mình.
- **Header:** script `X-Student-Id` cấp collection đúng, và không request nào ghi đè.

**Một lỗi do chính mình gây ra, đã sửa (`c29d51e`):** khi tách test A-055, test "khác OTP của user1" sẽ **pass nếu response không có `resetToken`**. Nay test đó fail trong trường hợp này.

**6 ghi chú "chưa kiểm được đúng lớp"**, vì OTP chỉ có 4 chữ số: A-025..A-028, A-050, A-065, các case reset với OTP hợp lệ, A-041 và A-073. Những case này sẽ ghi như vậy trong file thực thi.

## Cần bạn quyết định (5 điểm thiết kế, mình đều đề xuất (a))

| # | Điểm | (a) đề xuất | (b) |
| ---: | --- | --- | --- |
| 1 | A-055: case ghi 1 dòng assertion, collection nay có 2 test | Thêm bản sửa audit, tách dòng đó thành 2 dòng; flag chỉ gắn cho dòng thứ hai. Case khớp với test | Gộp lại thành 1 test, chấp nhận trộn 2 nguồn |
| 2 | A-060, A-063: hai request read-back có cùng tên test, nên khi fail không biết user nào | Thêm số vào tên test: `A-063 read-back 1: …`, `read-back 2: …` | Giữ nguyên |
| 3 | Mẫu nhận diện "no internal detail" (quyết định 9 để lại cho bước review) | Bổ sung: `sqlite` không phân biệt hoa/thường; câu SQL bị lộ trong lỗi; dòng stack không có ngoặc. Đây là đánh giá của agent, sẽ kiểm ở lần chạy thử lại | Giữ danh sách cũ |
| 4 | A-002, A-013: "không có body" vẫn gửi kèm `Content-Type: application/json` | Giữ, và ghi rõ trong file thực thi: "không body" là 0 byte với `Content-Type` JSON, đúng hợp đồng bình thường của API | Bỏ header, nhưng khi đó trùng lớp với A-075 |
| 5 | A-073: 3 lần login sai chỉ kiểm "không có token", chưa kiểm là tài khoản đã bị khóa | Giữ, và ghi trong file thực thi rằng việc khóa dựa vào FR-02, không được kiểm | Thêm một lần login đúng mật khẩu để xác nhận đã khóa; có thể làm thời gian khóa kéo dài |

## Bước tiếp theo, sau khi bạn trả lời
1. Áp các quyết định. Mục 1 vào file audit; mục 2 và 3 vào collection. Sau đó **chạy thử lại** các folder bị ảnh hưởng, có bằng chứng.
2. **Lần chạy chính thức của bạn** (đề §11). Mình đưa kế hoạch chạy và 3 lệnh hoàn chỉnh: một lần chạy chính cho 8 folder, và 2 lần chạy theo file dữ liệu. Các lệnh dùng `run_with_evidence.sh --run-by human` và xuất report HTML (`htmlextra`). Bạn chạy trên máy mình; mình thu thập bằng chứng, rồi viết `04_execution.md` và đề xuất phân loại.
3. **Ảnh chụp Postman Console có `X-Student-Id`** (đề §11) cũng do bạn tự chụp trong app Postman. Mình sẽ ghi hướng dẫn import collection.
```

- **Used in:** `postman/REQUEST_REVIEW.md`, `agent-runs/12_*`, collection fixes

---

## Prompt036 – Claude Code (claude-opus-5-5)

- **Prompt sent:** 13:25 08/12/2026
- **Output received:** 13:31 08/12/2026
- **Task / step:** Pool A – full dev run and official run
- **Purpose:** Approve the review fixes; ask whether an agent-run official run breaks the integrity rules
- **Prompt (verbatim):**

```text
đồng ý với các đề xuất của bạn
bạn chạy giúp tôi và tôi sẽ là người cap màn hình thì có vi phạm yêu cầu của bài tập ko
```

- **AI output (verbatim):**

````text
Mình trả lời câu hỏi của bạn trước, rồi áp các quyết định.

## Agent chạy, bạn chụp màn hình: có vi phạm đề không?
Đề §11 viết: những mục sau *"must not be AI-generated or fabricated, and the TAs verify them"*:
- *"The `X-Student-Id: {StudentID}` header, evidenced by a console screenshot from your pre-request script"*;
- *"The Newman run output, whose hostname matches your deployment (`localhost` / `127.0.0.1` is accepted)"*.

Đối chiếu với trường hợp agent chạy:
- **Theo đúng chữ của đề, không vi phạm.** Output là do Newman tạo ra từ một lần chạy thật trên máy của bạn, tới `localhost`, mang `X-Student-Id: 23120046`. Đó không phải output "AI-generated or fabricated".
- **Nhưng có rủi ro diễn giải.** Mục đích của §11 là bằng chứng chạy thật và *gắn được với bạn*. Hiện `CLAUDE.md` ghi chặt hơn đề: *"the Newman run output … are real and the student's own"*. Nếu agent chạy:
  - thư mục bằng chứng phải ghi trung thực `Run by: agent`;
  - AI-02 và AI-03 phải khai rằng agent đã chạy lần chạy chính thức;
  - khi vấn đáp (§13), bạn phải giải thích được lần chạy đó.
- **Đề xuất: bạn tự chạy.** Chỉ là dán 3 lệnh mình chuẩn bị sẵn, mất khoảng 2 phút. Bằng chứng khi đó ghi `Run by: human`, không còn gì phải giải thích. Ảnh chụp console có thể chụp ngay terminal đang chạy Newman, vì dòng `console.log` của script `X-Student-Id` được in ra ở đó; hoặc chụp Postman Console trong app.

Bạn cho mình biết chọn cách nào. Trong lúc đó mình áp 5 quyết định và chạy thử lại để kiểm.

Trước hết, xem đoạn mã mẫu "no internal detail" hiện đang nằm trong những request nào.
Bash Find the no-internal-detail pattern lines in the collection
Bash Show one full pattern block for editing
Bash Update the 11 pattern blocks and compare old vs new on real responses
Bash Commit patterns, number the A-060/A-063 read-back tests
Tên test read-back đã được đánh số (`7236427`). Giờ áp **quyết định 1** cho A-055. Mình đọc case gốc và dòng audit hiện tại trước.
Bash Show A-055 assertions, flag and audit row
Bash Apply the A-055 audit correction, rename the test, rebuild workbook
Lần kiểm ra 0 lỗi; workbook nay đếm 63 VALID / 6 INCOMPLETE. Mình commit thành 3 commit riêng: file audit, tên test trong collection, và workbook dựng lại.
Bash Commit audit, collection rename and workbook separately
Bash Dev run of all pool A folders with evidence and HTML reports
Bash Check for script errors and list failed cases of the full run
Bash Show the matched console lines
Bash Show Newman summary tables and current README
Bash List failures with first message per run
Bash List evidence folders and show an earlier Results section
Bash Get earlier verdicts and per-case console lines
Bash Check A-073 lockout console lines
Bash Show A-073 requests and assertions
Viết phần Results cho 3 README (số liệu lấy từ `results.md` và `console.log`; verdict đều ghi là đề xuất).
Bash Write the Results sections of the three READMEs
Bash Verify A-025..A-028 results and the request-review note
Bash Fix the note, commit and push the full dev run evidence
Bằng chứng đã commit. Giờ cập nhật dòng #17 của AI-02.
Bash Show AI-02 row 17
Bash Find AI-02 rows 16 and 17
Bash Search AI-02 for row 17
Bash Show full AI-02 rows 17 and 18
Bash Update AI-02 row 17, commit and push
Bash Show the commands used in the dev run
Đã commit bằng chứng và AI-02. Mình đang soạn 3 lệnh cho lần chạy chính thức, nên cần xem lại cú pháp của wrapper.
Bash Show wrapper usage and environment record
Mình đã chạy thử toàn bộ pool A một lần, đúng 3 lệnh sẽ dùng cho lần chạy chính thức. Collection chạy hết, không có lỗi script, và kết quả giống hệt các lần chạy theo lô: 39/74 case pass. Lần này là agent chạy nên không tính là lần chạy chính thức.

## Kết quả chạy thử

| Thư mục bằng chứng | Case chạy | Pass | Fail | Exit code |
| --- | ---: | ---: | ---: | ---: |
| [20261208-1327_dev-pool-a-full-main/](evidence/runs/20261208-1327_dev-pool-a-full-main/README.md) | 34 | 20 | 14 | 1 |
| [20261208-1327_dev-pool-a-full-forgot-data/](evidence/runs/20261208-1327_dev-pool-a-full-forgot-data/README.md) | 11 | 1 | 10 | 1 |
| [20261208-1327_dev-pool-a-full-reset-data/](evidence/runs/20261208-1327_dev-pool-a-full-reset-data/README.md) | 29 | 18 | 11 | 1 |

- **Không có lỗi script:** bảng tổng của Newman ghi 0 test-script và 0 pre-request script lỗi ở cả 3 lần chạy. Lúc trước mình tìm thấy chữ `test-script` trong log, nhưng đó chỉ là dòng ghi vị trí assertion (`at assertion:N in test-script`), không phải lỗi script.
- **Mọi case fail đều thuộc các nhóm đã biết.** Đây là đề xuất của mình; bạn quyết định ở bước phân loại lỗi:
  - **OTP chỉ có 4 chữ số:** A-001, A-011, A-045, A-053, A-054, A-055, A-066, A-067.
  - **`newPassword` không được kiểm tra:** A-029..A-033 và A-035..A-039. A-041 chưa kiểm được lớp của nó, vì bước chuẩn bị đã dùng mất OTP.
  - **OTP gửi dạng số vẫn được chấp nhận:** A-023.
  - **Lộ stack trace:** A-003, A-014 và A-075 (A-075 còn trả `500`).
  - **Tài khoản vẫn bị khóa sau 35014 ms:** A-073.
  - **Phát hiện về đặc tả** (mã lỗi tạm giả định hoặc body lỗi chưa tài liệu nào ghi): A-002, A-004..A-009, A-051, A-052 và A-071 nhận `404` thay vì `400`; A-072 trả body lỗi với khóa `error`, không có `message`.
- **Đã commit:** bằng chứng chạy thử (`c24b670`) và cập nhật dòng #17 của AI-02 (`200171f`). Cả hai đã push.

### Run evidence (raw output)
```
forgot-data │ iterations 11/0 │ requests 22/0  │ test-scripts 22/0  │ prerequest-scripts 44/0  │ assertions 44/10
main        │ iterations 1/0  │ requests 162/0 │ test-scripts 162/0 │ prerequest-scripts 211/0 │ assertions 236/20
reset-data  │ iterations 29/0 │ requests 116/0 │ test-scripts 116/0 │ prerequest-scripts 174/0 │ assertions 174/21
```
(Số bên trái mỗi cột là tổng, bên phải là số lỗi; trích từ bảng tổng ở cuối `console.log` của mỗi thư mục.)

## Lần chạy chính thức: bạn chạy (khuyến nghị)

Mình đề nghị bạn tự chạy, vì `CLAUDE.md` ghi output Newman chính thức phải là "the student's own". Nếu bạn muốn mình chạy thì vẫn được, nhưng phải khai rõ là agent chạy trong AI-02, AI-03 và khi vấn đáp.

**Terminal 1** (backend; mỗi lần khởi động, dữ liệu được tạo lại từ đầu):
```bash
cd ~/source/software-testing/week06/eshop-sut/backend
node server.js
```

**Terminal 2** (ở thư mục `week06`; mất khoảng 1 phút vì case khóa tài khoản phải chờ 35 s):
```bash
cd ~/source/software-testing/week06
TS=$(date +%Y%m%d-%H%M)
W="skills/scripts/run_with_evidence.sh"
C="postman/HW06_EShop_API.postman_collection.json"
E="postman/environments/local.postman_environment.json"
INFO=(--run-by human --info "base URL=http://localhost:3000" --info "system commit=85af3ba" --info "purpose=official run of pool A" --version-cmd "npx newman --version")

D=evidence/runs/${TS}_official-pool-a-main
$W $D "${INFO[@]}" -- npx newman run $C -e $E \
  --folder "FR-03 Domain – forgot-password" --folder "FR-03 Domain – reset-password" \
  --folder "FR-03 State transitions" --folder "FR-03 Security" --folder "FR-03 Schema and errors" \
  --folder "FR-03 Added cases" --folder "FR-03 Lockout (slow)" --folder "FR-03 No Content-Type" \
  -r cli,json,htmlextra --reporter-json-export $D/report.json --reporter-htmlextra-export $D/report.html

D=evidence/runs/${TS}_official-pool-a-forgot-data
$W $D "${INFO[@]}" -- npx newman run $C -e $E \
  --folder "FR-03 Forgot-password rejections (data-driven)" -d postman/data/fr03_forgot_rejections.json \
  -r cli,json,htmlextra --reporter-json-export $D/report.json --reporter-htmlextra-export $D/report.html

D=evidence/runs/${TS}_official-pool-a-reset-data
$W $D "${INFO[@]}" -- npx newman run $C -e $E \
  --folder "FR-03 Reset-password rejections (data-driven)" -d postman/data/fr03_reset_rejections.json \
  -r cli,json,htmlextra --reporter-json-export $D/report.json --reporter-htmlextra-export $D/report.html
```

Chạy xong, bạn dừng backend bằng Ctrl+C ở terminal 1. Cả 3 lệnh sẽ kết thúc với exit code 1, vì có 35 case fail.

**Ảnh chụp bạn cần làm** (theo brief §11):
1. **Postman Console có `X-Student-Id`:**
   - Mở Postman desktop, import collection và environment `local`, rồi gửi một request (ví dụ `A-001 forgot-password user1`). Backend phải đang chạy.
   - Mở View → Show Postman Console. Chụp sao cho thấy dòng log `X-Student-Id: 23120046 -> POST http://localhost:3000/...` và header của request.
   - Lưu vào `evidence/x-student-id/`.
2. **(Nên có) Terminal của lần chạy chính thức:** chụp sao cho thấy prompt có hostname `hg`, các dòng `'X-Student-Id:', '23120046'` và bảng tổng của Newman.

Bạn chạy xong báo mình. Mình sẽ tạo `results.md`, viết phần Results trong README của từng thư mục, commit, rồi chuyển sang viết `apis/pool-a/04_execution.md`.
````

- **Used in:** `evidence/runs/20261208-1327_dev-pool-a-full-*`

---

## Prompt037 – Claude Code (claude-opus-5-5)

- **Prompt sent:** 13:53 08/12/2026
- **Output received:** 13:55 08/12/2026
- **Task / step:** Pool A – official run (1st, invalid)
- **Purpose:** Official run done by the student; no Postman Desktop
- **Prompt (verbatim):**

```text
tôi chạy xong rồi, tiếp tục đi
chưa cài postman desktop
```

- **AI output (verbatim):**

```text
Bash Find the official run folders and their metadata
Có 3 thư mục chạy chính thức, đều do bạn chạy. Mình tạo `results.md` cho từng thư mục rồi so với lần chạy thử.
Bash Show newman_results.py usage
Bash Build results.md and compare with the dev run
Bash Locate where the backend stopped responding
Bash Check whether the backend is still listening
Bash Look for timers or exits in backend code
Bash Find brief rules on X-Student-Id screenshot
Bash Count refused connections and main-run pass/fail
Bash Write invalid-run READMEs, commit and push
Bash Update AI-02 row 17 for the official run
Lần chạy chính thức vừa rồi không dùng được: backend ngừng giữa chừng, nên bạn cần chạy lại cả 3 lệnh.

**Chuyện đã xảy ra:**
- Lần chạy main đi bình thường đến A-073. Đúng trong 35 s chờ của case này (từ +26 ms đến +35013 ms sau lần đăng nhập sai thứ 3), backend ngừng nghe ở `localhost:3000`. Lúc đó không có request nào đang chạy.
- Hệ quả:
  - Phần read-back của A-073 và cả A-075 nhận `ECONNREFUSED`.
  - Cả 2 lần chạy bằng data file nhận `ECONNREFUSED` ở mọi request (44 dòng và 232 dòng trong `console.log`).
  - Lúc mình kiểm tra, port 3000 cũng không còn tiến trình nào nghe.
- 32 case main chạy trước lúc backend ngừng cho kết quả giống hệt lần chạy thử (20 pass, 12 fail như cũ).
- Mình không biết nguyên nhân, vì output của terminal 1 không được lưu. Code backend không có timer hay `process.exit`, và lần chạy thử của mình qua đúng đoạn này mà backend vẫn sống. Mình đoán backend bị dừng tay (ví dụ bấm Ctrl+C khi thấy terminal đứng yên), nhưng chưa kiểm chứng được. **Terminal 1 của bạn có báo lỗi gì không, hay bạn đã bấm Ctrl+C?** Nếu có lỗi, bạn dán cho mình để mình ghi vào README.

**Mình đã làm:**
- Tạo `results.md` cho 3 thư mục.
- Ghi phần Results: lần chạy này không hợp lệ, giữ nguyên, sẽ được thay bằng lần chạy lại.
- Commit `29a6dc8` (bằng chứng) và `ff6a1c6` (cập nhật dòng #17 của AI-02). Cả hai đã push.

## Chạy lại

Dùng đúng các lệnh ở terminal 2 như lần trước. Biến `TS` lấy thời gian mới nên thư mục mới không ghi đè lần cũ. Lưu ý:
- Để terminal 1 (`node server.js`) chạy suốt, cho đến khi cả 3 lệnh xong.
- Ở `A-073 read-back`, terminal 2 sẽ đứng yên khoảng 35 s. Đó là bình thường: case đang chờ hết thời gian khóa tài khoản.
- Trước khi chạy, gõ `hostname` ở terminal 2 để hostname `hg` hiện trên màn hình. Ảnh chụp ở dưới sẽ cần dòng này.

## Ảnh chụp `X-Student-Id` khi chưa có Postman Desktop

- **Vấn đề:** `CLAUDE.md` ghi là ảnh chụp Postman Console, mà máy bạn chưa có Postman Desktop.
- **Vì sao bạn quyết:** đây là bằng chứng liêm chính của brief §11, do bạn tự chụp.
- **Đề bài thực ra cho phép cả hai cách:** brief dòng 134 chỉ yêu cầu "a console screenshot from your pre-request script". Newman CLI in luôn `console.log` của pre-request script cấp collection, ví dụ `'X-Student-Id:', '23120046', '->', 'POST', 'http://localhost:3000/api/...'`.
- **Các lựa chọn:**
  - **(a) Khuyến nghị:** chụp terminal 2 ngay trong lần chạy lại, sao cho thấy dòng `hostname` → `hg`, vài khối log `X-Student-Id` và lệnh `newman run`. Lưu vào `evidence/x-student-id/newman-console.png`. Mình sẽ sửa dòng tương ứng trong `CLAUDE.md` cho khớp.
  - **(b)** Cài Postman Desktop rồi chụp Postman Console. Bước tính năng Postman sau này có thể vẫn cần app này, nên sớm muộn bạn cũng phải cài.

Chạy lại xong, bạn báo mình và cho biết chọn (a) hay (b). Mình sẽ tạo `results.md`, viết Results, commit, rồi viết `apis/pool-a/04_execution.md`.
```

- **Used in:** `evidence/runs/20261208-1352_official-pool-a-*`

---

## Prompt038 – Claude Code (claude-opus-5-5)

- **Prompt sent:** 14:03 08/12/2026
- **Output received:** 14:08 08/12/2026
- **Task / step:** Pool A – official rerun, screenshots, execution file
- **Purpose:** Rerun done, choose the terminal screenshot, check the screenshots
- **Prompt (verbatim):**

```text
chạy lại xong rồi, chọn (a), tiếp tục đi
tôi cũng đã cỏ ảnh chụp 2 màn hình gần nhất, hãy check các ảnh chụp màn hình
```

- **AI output (verbatim):**

```text
Bash Find rerun folders and recent screenshots
Read /home/hg/Pictures/Screenshots/Screenshot From 2026-12-08 13-57-20.png
Read /home/hg/Pictures/Screenshots/Screenshot From 2026-12-08 14-01-26.png
Bash Build results.md for the rerun and compare with the dev run
Bash Copy screenshots into the repo and gather line refs
Bash Get console lines of failures in the rerun
Bash Write rerun READMEs and mark the first run superseded
Bash Commit screenshots and official rerun separately, push
Giờ sửa `CLAUDE.md` và `PLAN.md` theo lựa chọn (a) của bạn.
Bash Locate screenshot rules in CLAUDE.md
Bash Update screenshot rule in CLAUDE.md and PLAN.md, check brief section
Bash Fix brief section citation, commit and push
Cập nhật dòng #17 của AI-02 cho lần chạy lại.
Bash Update AI-02 row 17, commit and push
Bằng chứng đã xong. Bước tiếp theo là `apis/pool-a/04_execution.md`. Mình đọc template của skill và quy tắc điều phối trước khi giao việc.
Bash Read the execution template and related orchestration rules
Bash Read orchestration phases, existing execution file and skill run section
Bash See how the workbook script reads the execution file
Bash Read execution parser and list collection requests
Bash Find A-043 reason and request-review notes
Bash Check login and forgot-password response bodies in official run
Mình đã có đủ dữ liệu. Giờ dựng bảng kết quả của `04_execution.md` bằng script từ 3 file `results.md` chính thức, không gõ tay kết quả nào.
Bash Generate the per-case results rows from official results.md
Bash Generate triage rows with proposed verdicts
Bash Verify cited SRS and API lines
Bash Compare first registered user id in dev and official runs
Bash Write 04_execution.md and verify its citations
Bash Find the stated reason A-043 is not automated
Bash Fix A-043 and OWASP wording, rebuild workbook, check counts
Workbook dựng lại khớp: 74 case đã chạy, 39 pass, 35 fail, 1 case không chạy (A-043). Commit file kết quả và workbook thành hai commit riêng.
Bash Commit execution file and workbook separately, push
Bash Add AI-02 row 18, commit and push
Lần chạy lại hợp lệ, hai ảnh chụp dùng được. Mình đã viết xong file kết quả chạy `apis/pool-a/04_execution.md` kèm phân loại lỗi đề xuất. Giờ cần bạn xác nhận các verdict trước khi sang bước báo cáo bug.

## Lần chạy chính thức (bạn chạy lúc 13:57)

- **Hợp lệ:** không có `ECONNREFUSED`, 0 lỗi script. Kết quả từng case và lỗi đầu tiên của từng case giống hệt lần chạy thử của mình (đã so bằng `diff`).
- **Backend được khởi động mới:** user đầu tiên đăng ký nhận `id` 3, giống lần chạy thử.
- **Tổng:** 74 case đã chạy, 39 pass, 35 fail. A-043 không tự động hóa được: thời hạn OTP là `[BLOCKED]`, vì không tài liệu nào ghi.
- **Lần chạy lúc 13:52:** ghi là không hợp lệ, đã được thay bằng lần chạy lại. Vẫn chưa biết vì sao backend dừng.

## Ảnh chụp màn hình

| Ảnh | Nội dung | Đánh giá |
| --- | --- | --- |
| [newman-console-x-student-id.png](evidence/x-student-id/newman-console-x-student-id.png) (13:57) | Có các dòng log `'X-Student-Id:', '23120046', '->', 'POST', 'http://localhost:3000/...'` của pre-request script; tiêu đề cửa sổ `hg@hg`; giờ trên ảnh khớp giờ chạy; đúng lúc A-073 đang chờ 35 s | Đủ cho brief §11 ("console screenshot from your pre-request script") |
| [terminal-summary.png](evidence/runs/20261208-1357_official-pool-a-reset-data/terminal-summary.png) (14:01) | Bảng tổng của lần chạy reset-data: 29 iteration, 116 request, 174 assertion, 21 fail; các lỗi đầu A-014, A-029..A-032 | Khớp đúng `console.log` của lần chạy đó |

Hai ảnh không có dòng output của lệnh `hostname`, nhưng tiêu đề cửa sổ đã cho thấy `hg@hg`. Cũng chưa có ảnh bảng tổng của lần chạy main. Ảnh đó không bắt buộc; nếu muốn đủ bộ, bạn có thể chụp lại bằng cách cuộn lên trong terminal.

Mình cũng đã sửa `CLAUDE.md` và `PLAN.md` theo lựa chọn (a): chụp terminal thay cho Postman Console.

## Phân loại lỗi đề xuất (mục 3 của `04_execution.md`)

| Nhóm | Case | Số case |
| --- | --- | ---: |
| Lỗi sản phẩm (1): OTP chỉ 4 chữ số | A-001, A-011, A-045, A-053, A-054, A-055, A-066, A-067 | 8 |
| Lỗi sản phẩm (2): `newPassword` không được kiểm tra | A-029..A-033, A-035..A-039; A-041 bị chặn ở bước chuẩn bị | 10 + 1 |
| Lỗi sản phẩm (3): OTP gửi dạng số vẫn được chấp nhận | A-023 | 1 |
| Lỗi sản phẩm (4): lộ stack trace | A-003, A-014, A-075 | 3 |
| Lỗi sản phẩm (5): vẫn khóa sau 35 s | A-073 | 1 |
| Phát hiện về đặc tả | 10 case nhận `404` thay vì `400` giả định; A-072 trả body lỗi với khóa `error` | 11 |

Mục 4 của file liệt kê các case pass hoặc fail nhưng chưa kiểm được đúng lớp của nó, do OTP chỉ có 4 chữ số. Mục 5 ghi quan sát ngoài các case: response của login trả cả `password` dạng gốc và `reset_token`.

**Đã commit và push:**
- `422f22b`: ảnh chụp của bạn;
- `1209211`: lần chạy lại;
- `8f477c7`: sửa `CLAUDE.md` và `PLAN.md`;
- `c957ecd`: `04_execution.md`;
- `45e1f31`: workbook;
- `f49dc63` và `e5330e0`: AI-02, dòng #17 và dòng mới #18.

## Cần bạn quyết định

**1. Xác nhận 5 nhóm lỗi sản phẩm**
- Mỗi nhóm sẽ thành một bug report và một issue trên repo HW06.
- Đây là verdict, nên bạn quyết. Agent chỉ đề xuất.
- (a) Xác nhận cả 5 nhóm (mình khuyến nghị). (b) Bỏ hoặc gộp nhóm nào thì bạn ghi rõ.

**2. A-075 trả `500`**
- Stack trace là lỗi (4). Riêng mã `500` cho một request sai từ phía client thì chưa tài liệu nào quy định.
- Có tính là lỗi hay không là bạn quyết.
- (a) Gộp vào bug (4), nêu `500` như một chi tiết (khuyến nghị). (b) Tách thành bug riêng. (c) Chỉ ghi là phát hiện về đặc tả.

**3. 11 phát hiện về đặc tả** (`404` thay vì `400`, khóa `error` thay vì `message`)
- Mã lỗi mong đợi chỉ là giả định lấy từ slide, nên đây không phải lỗi sản phẩm.
- Bạn là người audit mã lỗi (quyết định 1 trước đây).
- (a) Giữ expected như cũ, các case vẫn fail và được ghi là phát hiện về đặc tả trong báo cáo (khuyến nghị: không sửa expected theo hành vi của hệ thống). (b) Đổi expected thành `404` hoặc `error` qua một bản sửa audit. Cách này lấy hành vi quan sát được làm nguồn, trái với quy tắc nguồn sự thật.

**4. Quan sát ngoài case** (login trả `password` dạng gốc)
- Không có case nào của pool A kiểm điều này, và login thuộc FR-02.
- Có báo cáo hay không là bạn quyết.
- (a) Báo thành một bug riêng, kèm bằng chứng `report.json` (khuyến nghị: lỗi bảo mật thật, có bằng chứng thật). (b) Để dành cho case của pool khác. (c) Không báo.

Bạn trả lời theo dạng "1-a, 2-a…". Sau đó mình chuyển sang bước CI theo thứ tự của `orchestration-rules.md` §8; bug report để cuối cùng.
```

- **Used in:** `evidence/runs/20261208-1357_official-pool-a-*`, `evidence/x-student-id/`, `CLAUDE.md`, `apis/pool-a/04_execution.md`

---

## Prompt039 – Claude Code (claude-opus-5-5)

- **Prompt sent:** 14:08 08/12/2026
- **Output received:** 14:09 08/12/2026
- **Task / step:** Pool A – triage decisions
- **Purpose:** Confirm the triage verdicts (1-a..4-a)
- **Prompt (verbatim):**

```text
1-a, 2-a, 3-a, 4-a, tiếp tục đi
```

- **AI output (verbatim):**

```text
Mình ghi 4 quyết định của bạn vào `04_execution.md` trước, rồi chuyển sang bước CI.
Bash Record triage decisions in execution file, commit and push
Bash Update AI-02 row 18 with the student's decisions
Các quyết định đã được ghi lại. Giờ sang bước CI: mình đọc phần CI của skill, template workflow, `PLAN.md` và đề bài.
Bash Read CI guidance, workflow template, plan and brief
Bash Read PLAN.md phases
Bash Check SUT install files, repo visibility and Newman folder lookup
Bash Check whether Newman --folder can select single requests
Bạn đã xác nhận phân loại lỗi (commit `ae1a439` và `7ed0530`). Bước CI có hai điểm bạn cần quyết trước khi mình giao sub-agent viết workflow. Có thêm một việc về repo cần bạn biết.

## Quyết định cho bước CI

**1. Các case phát hiện lỗi thật trong pipeline**
- **Vấn đề:** đề bài cần hai lần chạy mẫu, một lần "all API test cases passing" và một lần "one test case failing". Nhưng 35 case của pool A sẽ fail ở mọi lần chạy, gồm 24 case do 5 lỗi sản phẩm và 11 phát hiện về đặc tả, vì hệ thống vẫn còn lỗi đó.
- **Vì sao bạn quyết:** skill ghi rõ cách xử lý các case này là quyết định của người. Dù chọn cách nào cũng không được làm yếu assertion cho pipeline xanh.
- **Các lựa chọn:**
  - **(a) Khuyến nghị:** hai bước Newman.
    - Bước chính chạy các case pass được trên hệ thống hiện tại. Bước này quyết định pipeline xanh hay đỏ.
    - Bước "known defects" chạy 35 case còn lại với `continue-on-error: true`. Report HTML vẫn hiện các case này fail, nên không giấu gì.
    - Danh sách ID của các case lỗi đã biết đặt trong một environment chỉ dùng cho CI. Collection bỏ qua chúng bằng `pm.execution.skipRequest()`, không sửa assertion nào.
    - Commit mẫu "1 case fail": chuyển đúng một case lỗi thật (ví dụ A-001) sang bước chính, nên pipeline đỏ với đúng 1 case fail.
  - **(b)** Chạy tất cả trong một bước. Pipeline luôn đỏ, nên không có được lần chạy mẫu "all passing".
  - **(c)** Loại hẳn 35 case khỏi CI, chỉ liệt kê trong báo cáo CI. Đơn giản hơn, nhưng CI không còn cho thấy các lỗi.

**2. Lúc nào làm hai commit mẫu**
- **Vấn đề:** "all API test cases" nên hiểu là bộ test của cả 3 pool, mà pool B và C chưa làm.
- **Vì sao bạn quyết:** đây là chuyện thứ tự kế hoạch và cách hiểu đề bài.
- **Các lựa chọn:**
  - **(a) Khuyến nghị:** viết workflow ngay bây giờ và chạy thật trên GitHub với pool A, để phát hiện sớm lỗi môi trường CI (cài `sqlite3`, khởi động backend, lần chờ 35 s). Làm hai commit mẫu và `ci/CI_REPORT.md` sau khi xong pool B và C.
  - **(b)** Làm luôn hai commit mẫu với pool A rồi làm lại ở cuối.
  - **(c)** Để toàn bộ bước CI đến sau pool C. Kế hoạch `PLAN.md` §4 xếp CI sau cả 3 pool.

## Cần bạn biết: repo đang ở chế độ public

`gh repo view` cho thấy `thhuon/hcmus-software-testing-hw06` có `"visibility":"PUBLIC"`. Trong khi đó `CLAUDE.md` và `PLAN.md` ghi là để private khi đang làm, và chỉ chuyển public lúc nộp. Theo chính sách môn học, nếu người khác chép bài (kể cả prompt) thì cả hai cùng bị 0 điểm.

Nếu muốn chuyển về private, bạn vào Settings của repo hoặc chạy `gh repo edit thhuon/hcmus-software-testing-hw06 --visibility private --accept-visibility-change-consequences`. Mình không tự đổi. Lưu ý: repo private chỉ có 2000 phút GitHub Actions miễn phí mỗi tháng, đủ cho bài này, vì mỗi lần chạy khoảng 2–3 phút.

Bạn trả lời dạng "1-a, 2-a". Sau đó mình lưu brief và giao sub-agent viết workflow.
```

- **Used in:** `apis/pool-a/04_execution.md` §3

---

## Prompt040 – Claude Code (claude-opus-5-5)

- **Prompt sent:** 14:11 08/12/2026
- **Output received:** 14:22 08/12/2026
- **Task / step:** CI – workflow for pool A
- **Purpose:** CI decisions (1-a, 2-a) and the workflow
- **Prompt (verbatim):**

```text
1-a, 2-a, tiếp tục đi
```

- **AI output (verbatim):**

```text
Mình ghi hai quyết định vào `CLAUDE.md` và `PLAN.md` trước.
Bash Record CI decisions in CLAUDE.md and PLAN.md, commit and push
Giờ mình soạn brief cho sub-agent. Trước hết xem script pre-request cấp collection, environment hiện tại và mẫu brief trước.
Bash Show collection-level scripts, local env and a prior brief
Bash Check CI skeleton, package files and skipRequest support
`pm.execution.skipRequest()` có trong postman-sandbox 4.7.1 mà Newman đang dùng. Giờ mình lưu brief.
Write /home/hg/source/software-testing/week06/apis/pool-a/agent-runs/13_ci-workflow_brief.md
Agent Draft CI workflow for pool A
Mình đã ghi hai quyết định CI của bạn (commit `7cc6915`). Một sub-agent đang viết workflow GitHub Actions và chạy thử trên máy; brief của nó ở `apis/pool-a/agent-runs/13_ci-workflow_brief.md`. Việc của sub-agent gồm:

- thêm vào script pre-request cấp collection đoạn bỏ qua request theo `ciGroup`; khi không đặt biến này thì không bỏ qua gì, nên lệnh chạy chính thức của bạn vẫn chạy y như cũ;
- tạo `postman/environments/ci.postman_environment.json` với danh sách 35 ID lỗi đã biết, lấy từ `04_execution.md` §3;
- viết `.github/workflows/api-tests.yml`: nhóm gate 3 bước, nhóm known-defects 3 bước có `continue-on-error`, upload report;
- chạy thử trên máy. Kết quả mong đợi: gate 39/39 pass, known-defects 35 fail, và khi không đặt `ciGroup` thì kết quả giống lần chạy chính thức.

Sub-agent xong thì mình review, commit, push rồi theo dõi lần chạy thật trên GitHub. Lúc đó mình sẽ báo bạn.
Sub-agent đã xong. Mình review: chạy lại các bước kiểm tra, xem diff, rồi kiểm tra con số trong các thư mục bằng chứng.
Bash Verify collection diff, CI env list and local run results
Bash Show CI report diff, evidence sizes, and the running backend
Bash Commit collection, workflow, CI report and evidence separately, push each
Bash List the latest GitHub Actions runs
Lần chạy GitHub Actions đầu tiên đang chạy. Trong lúc chờ, mình cập nhật `COLLECTION_DESIGN.md` §3 và trích run record của sub-agent.
Bash Find section 3 of the design and the extractor usage
Bash Read section 3 of the collection design
Bash Update design note, extract subagent run record, check CI status
Bash Commit the sub-agent brief and run record
Bash Wait for the first GitHub Actions run to finish
Mình đang đợi lần chạy GitHub Actions xong để ghi kết quả vào AI-02.
Bash Show the watch result and run list
Bash Cancel the second run, resolve the full SUT commit SHA, show checkout error
Bash Show the git command that failed in checkout
Đã rõ nguyên nhân: checkout hiểu `85af3ba` là tên nhánh (`refs/heads/85af3ba*`). Mình sửa thành SHA đầy đủ.
Bash Use the full SUT SHA in the workflow, commit and push
Bash Wait for the GitHub Actions run of the fix
Mình đang đợi lần chạy GitHub Actions sau khi sửa SHA, mất khoảng 2–3 phút vì case khóa tài khoản phải chờ 35 s.
```

- **Used in:** `.github/workflows/api-tests.yml`, `postman/environments/ci.postman_environment.json`, `ci/CI_REPORT.md`, `agent-runs/13_*`

---

## Prompt041 – Claude Code (claude-opus-5-5)

- **Prompt sent:** 14:22 08/12/2026
- **Output received:** 14:30 08/12/2026
- **Task / step:** CI – scope question; bug and test report of pool A
- **Purpose:** Ask where CI sits in the brief; then write the bug report and the test report of pool A (message sent during the turn)
- **Prompt (verbatim):**

```text
setup CI và chạy CI nằm ở phần task nào của yêu cầu bài tập?
phần việc này theo tôi hiểu chỉ đang hoàn thành các endpoint của pool A thôi đúng ko
```

- **AI output (verbatim):**

```text
Bash Locate the CI/CD requirement in the brief
Đúng vậy. Hiện tại CI chỉ chạy các endpoint của pool A. Bước này nằm ở hai chỗ của đề bài:

**1. Brief §6 Requirements (dòng 90–94).** Sau các bước của từng API, đề ghi: "In addition, the following technical requirements apply **across your whole test suite**":
- "**Integrate into CI/CD.** Add your API test cases to a CI/CD pipeline for the SUT (for example, run Newman in GitHub Actions in your repository), and write a short CI/CD report … Provide two sample commits: one whose pipeline run shows all API test cases passing, and another whose pipeline run shows one test case failing."

**2. Brief §14, danh mục nộp (dòng 156):** "A short CI/CD report: the pipeline configuration and the two sample pipeline runs … with screenshots and links."

Như vậy CI là yêu cầu chung cho **cả bộ test của 3 pool**, không thuộc riêng pool nào. `PLAN.md` cũng xếp nó vào giai đoạn 4 (Postman, CI/CD), sau khi xong cả 3 pool.

**Những gì đang làm lúc này:**
- Collection mới có các folder của pool A, gồm `POST /api/forgot-password` và `POST /api/reset-password`. Vì vậy workflow chỉ chạy 74 case của pool A.
- Theo quyết định 2-a của bạn, mình làm workflow sớm với pool A để phát hiện lỗi môi trường CI ngay từ bây giờ. Lần chạy đầu đã lộ ra một lỗi thật: checkout không nhận SHA rút gọn của eshop-sut. Mình đã sửa, và lần chạy mới đang chạy.
- **Chưa làm:** hai commit mẫu (pass hết và fail 1 case) cùng `ci/CI_REPORT.md` §2–3. Hai commit mẫu phải chạy trên bộ test đầy đủ, nên để sau pool B và C.

**Khi làm pool B và C, workflow cần thêm:**
- các bước Newman cho folder của pool B và C, trong cả nhóm gate lẫn nhóm known-defects;
- ID các case lỗi đã xác nhận của B và C trong danh sách `knownDefectCases`;
- dữ liệu dùng chung giữa các pool, như ghi chú trong `PLAN.md` §4. Ví dụ: các case khóa tài khoản không được dùng tài khoản mà pool B và C cần để lấy token.

Lần chạy CI xong mình sẽ báo kết quả. Sau đó, theo thứ tự của `orchestration-rules.md` §8, pool A còn phần báo cáo bug, để cuối cùng. Bạn muốn mình viết bug report cho pool A luôn, hay chuyển sang pool B trước?
Bash Show the result of the fixed CI run
Job xanh. Ba dòng báo `exit code 1` thuộc ba bước known-defects, được phép fail nhờ `continue-on-error`. Mình tải artifact về và đếm số case bằng script.
Bash Download the CI artifact and count cases per group
Kết quả trên GitHub giống hệt lần chạy thử trên máy: gate 39/39 pass, known-defects 35/35 fail. Mình ghi các lần chạy kiểm tra vào báo cáo CI và AI-02.
Bash Add the check runs to the CI report and verify run commit
Bash Fix the commit of the second run, commit and push
Trước khi chuyển sang báo cáo, mình thêm dòng AI-02 cho bước CI.
Bash Add AI-02 row 19 for the CI step, commit and push
Giờ mình nạp hai skill bạn yêu cầu.
Skill
Skill
Bash List project files, bug report skeleton and bug skill
Bash Read the project's bug-reporting skill and template
Bash Read SEC rules, gh account, labels and issues of the HW06 repo
Bash Read the main report and README skeletons
Bash Read the severity scale and FR-03 issues from the earlier group tracker
Bash Search the earlier group tracker for matching defects
Bash Extract request and response facts for each bug from the official run
Bash Read API spec and FR-03 text, the type decision, and A-003 response
Bash Find API spec lines and slide 22 error-handling text
Bash Check for a headless browser to capture report screenshots
Bash Get the 4-digit OTP values and console lines of bug 1 cases
Mình viết `bugs/BUG_REPORT.md` với 6 bug. Mọi giá trị đều lấy từ `report.json` và `results.md` của lần chạy chính thức.
Write /home/hg/source/software-testing/week06/bugs/BUG_REPORT.md
Mình kiểm tra lại các số dòng đã trích trong file vì vài số lấy từ lần chạy thử.
Bash Verify cited line numbers in the official run
Các số dòng đều đúng. Giờ ghi mã bug vào cột Bug của `04_execution.md` §1 và vào cột Action của §3.
Bash Write bug IDs into the execution results and triage tables
Bash Read section 5 of the execution file
Bash Link BUG-06 and rebuild the workbook
Workbook đã khớp: 24 case có gắn bug (8 + 11 + 1 + 3 + 1). Mình commit phần bug và phần ghi mã bug ngược vào file kết quả thành các commit riêng.
Bash Commit bug report, triage links and workbook separately
Giờ đến báo cáo kiểm thử. Mình gom dữ kiện từ các file `01`–`03` của pool A để viết phần tóm tắt API A trong `HW06_Report.md`.
Bash Gather generation facts for the report
Bash Gather audit and extension facts for the report
Bash Write the pool A sections of the report and the README summary row
Bash Read the two review rubrics
Bash Commit report, add AI-02 rows 20 and 21, commit and push
Mình đã viết bản nháp bug report và báo cáo kiểm thử cho pool A. Chưa gửi issue nào lên GitHub: cần bạn chốt vài điểm và cần ảnh chụp cho từng bug trước.

**Lưu ý về skill:** hai skill bạn gọi được viết cho HW02 (thư mục `features/`, repo nhóm, `count_tests.py`). Mình theo hai skill đó ở các quy tắc chung: trích nguyên văn câu yêu cầu, tìm issue trùng, severity để ở dạng đề xuất, có dòng AI-02. Những chỗ khác thì theo `CLAUDE.md` và skill `automation-bug-reporting` của dự án: tracker HW06, định dạng commit `[A-FR03][bugs]`, bằng chứng request/response, số liệu lấy từ workbook.

## Bug report: [bugs/BUG_REPORT.md](bugs/BUG_REPORT.md)

| Bug | Lỗi | Tìm bởi | Trùng issue trên repo nhóm HW02 | Severity đề xuất |
| --- | --- | --- | --- | --- |
| BUG-01 | OTP 4 chữ số (`"9310"`) | 8 case AI | #3 (bạn báo) | High / P1 |
| BUG-02 | Reset nhận `newPassword` sai FR-01, cả khi thiếu, `null` hoặc rỗng | 10 case AI + A-041 | #2, #8 (bạn báo) | High / P1 |
| BUG-03 | Reset nhận `resetToken` dạng số | A-023 | Mới | Medium / P3 |
| BUG-04 | JSON hỏng hoặc thiếu `Content-Type` → trang HTML lộ stack trace và đường dẫn trên server (`500`) | A-003, A-014 (AI), A-075 (bạn) | Liên quan #124, #126, #132 (endpoint khác) | Medium / P2 |
| BUG-05 | Vẫn bị khóa sau 35 s | A-073 (bạn; AI bỏ sót) | #91 (thành viên khác) | Medium / P2 |
| BUG-06 | Login trả mật khẩu dạng rõ | Quan sát, không có case | #121 (thành viên khác) | Critical / P1 |

- Mỗi bug có câu yêu cầu nguyên văn kèm `file:dòng`, request và response lấy từ `report.json` của lần chạy chính thức (JWT đã che), và dòng `console.log`.
- BUG-03 và BUG-04 không có câu nào trong [SRS]. BUG-03 dựa vào body mẫu của [API] §1.4 l. 50; BUG-04 dựa vào [SLIDE] p. 22 ("never return a stack trace") và OWASP API8. Cả hai đã được bạn xác nhận là lỗi.
- 24 case fail đã được ghi mã bug vào `04_execution.md` và workbook.

## Test report

- `HW06_Report.md`:
  - §4 API A gồm 4.1 sinh, 4.2 audit, 4.3 case bạn thêm kèm kết quả, 4.4 thực thi và bảng bug;
  - §9 Bugs: AI tìm 4 bug, case của bạn tìm 1 bug, 1 bug ngoài case;
  - §11 Test summary.
- `README.md` §2, dòng A: 69 · 63/0/6 · 6 · 74 · 39 · 35 · 6.

**Đã commit và push:**
- `18a4a87`: bug report;
- `b8ef602` và `58ccda2`: ghi mã bug vào `04_execution.md` và workbook;
- `0a80444`: báo cáo;
- `b164b00`: AI-02 #20 và #21.

## Cần bạn quyết định

**1. Các bug trùng với issue cũ trên repo nhóm HW02** (BUG-01, 02, 05, 06)
- Bạn đã chọn tracker cho HW06 là repo HW06. Trong khi đó, skill yêu cầu lỗi đã có issue thì chỉ comment, không tạo issue mới.
- (a) **Khuyến nghị:** tạo 6 issue mới trên repo HW06 (đề bài ghi "your GitHub Issues page"), mỗi issue có dòng `Related: angquoc/...#n`.
- (b) Như (a), và thêm một comment "HW06 – automated re-test" vào #3, #2, #8, #91, #121 trên repo nhóm.
- (c) Chỉ comment trên repo nhóm cho 4 bug trùng, chỉ tạo issue cho BUG-03 và BUG-04 trên repo HW06.

**2. Severity và priority**
- Severity theo thang của README repo nhóm. Thang priority do mình đề xuất, vì repo nhóm không có thang này.
- BUG-06 mình đề xuất Critical, vì câu hỏi 1 của thang là "lộ dữ liệu". Issue #121 của thành viên khác để High.
- (a) Giữ như bảng trên (khuyến nghị). (b) Bạn sửa mức của bug nào thì ghi rõ.

**3. Ảnh chụp cho mỗi issue** (đề bài: "with a screenshot attached to each issue")
- Đã có sẵn ảnh cho BUG-02, BUG-04 (A-014) và BUG-05, là hai ảnh terminal của bạn. Còn thiếu ảnh cho BUG-01, BUG-03, BUG-04 (A-075) và BUG-06.
- (a) **Khuyến nghị:** mình mở `report.html` thật của lần chạy chính thức bằng Chrome headless và chụp đúng request bị fail, lưu vào `bugs/screenshots/`. Ảnh lấy từ report thật nên không phải bịa, và mình sẽ ghi rõ trong AI-02 là agent chụp.
- (b) Bạn tự mở `report.html` và chụp 4 ảnh.

**4. Label và tiêu đề trên repo HW06**
- Repo HW06 hiện chỉ có các label mặc định của GitHub. Tạo label là hành động công khai.
- (a) **Khuyến nghị:**
  - tạo `severity: critical|high|medium|low` (cùng màu như repo nhóm) và `pool: A|B|C`;
  - tiêu đề theo kiểu cũ của bạn: `[23120046][FR-03][API] <lỗi> (<giá trị>)`;
  - body là bảng chi tiết của từng BUG, chuyển thành các heading `### <field>`.
- (b) Chỉ dùng label `bug`.

Sau khi có ảnh, mình sẽ cho bạn xem đầy đủ nội dung từng issue và chỉ chạy `gh issue create` khi bạn đồng ý.

**Việc nhỏ:** backend bạn khởi động cho lần chạy chính thức vẫn đang chạy (PID 616353, từ 13:56). Bạn dừng nó bằng Ctrl+C ở terminal 1 nhé; mình không tự dừng tiến trình do người khác khởi động.

## Tự review

| Tiêu chí | Điểm | Bằng chứng | Việc còn lại |
| --- | --- | --- | --- |
| Lỗi đã được xác nhận, tái hiện lại | 2 | Phân loại 1-a; lần chạy thử 13:27, lần chạy chính thức 13:57 và lần chạy CI cho cùng kết quả | – |
| Đã tìm issue trùng trên tracker | 2 | `gh issue list` trên repo HW06 (trống) và repo nhóm; các issue đã chọn hoặc loại có trong Outcome | – |
| Câu yêu cầu nguyên văn + `file:dòng` | 2 | README l. 34, 42, 51, 58, 278, 284; api_spec l. 32, 42, 50 (đã mở lại) | – |
| Actual = giá trị nhận được, không lấy từ code | 2 | Lấy từ `report.json` và `results.md` | – |
| Bằng chứng: ảnh chụp | 1 | Mới có 2 ảnh terminal | Quyết định 3 |
| Không lộ bí mật | 2 | JWT đã che; mật khẩu chỉ là dữ liệu test | – |
| Mã bug ghi ngược lại | 1 | Đã ghi vào phân loại và workbook; link issue chưa có | Sau khi gửi issue |
| Số liệu báo cáo khớp script | 2 | Summary của workbook và `results.md` | – |

**Gate: chặn** ở tiêu chí ảnh chụp (đang chờ quyết định 3). Đề xuất sửa skill: không có.

Bạn trả lời dạng "1-a, 2-a, 3-a, 4-a".
```

- **Used in:** reply only; `bugs/BUG_REPORT.md`, `HW06_Report.md` §4, §9, §11, `README.md` §2

---

## Prompt042 – Claude Code (claude-opus-5-5)

- **Prompt sent:** 14:52 08/12/2026
- **Output received:** 14:57 08/12/2026
- **Task / step:** Pool A – bug report decisions, screenshots
- **Purpose:** Decide the tracker, severity, screenshots and labels (1-a..4-a)
- **Prompt (verbatim):**

```text
1-a, 2-a, 3-a, 4-a, tiếp tục đi
```

- **AI output (verbatim):**

````text
Mình ghi các quyết định trước, sau đó chụp ảnh từ report HTML thật. Bước đầu: kiểm tra công cụ chụp.
Bash Find playwright and inspect report.html structure
Dùng được `playwright-core` của week04 cùng Chrome có sẵn trên máy. Trước hết ghi các quyết định vào bug report.
Bash Record decisions in the bug report, commit and push
Giờ mình xem cấu trúc report HTML quanh một request để viết script chụp.
Bash Inspect report.html markup around a request
Bash Inspect the request card structure
Bash Write the capture script and check the card titles exist
Bash Capture the six request cards from the official reports
Thẻ request nằm trong một nhóm đang thu gọn. Mình xem cấu trúc các lớp bọc bên ngoài.
Bash Inspect the wrappers around the request card
Bash Debug why the request card is not visible
Thẻ nằm trong nhóm folder đang thu gọn. Mình sửa script để mở các nhóm chứa thẻ trước khi bấm vào thẻ.
Bash Open folder groups, then capture the six cards
A-001 đã chụp xong. Report của lần chạy data-driven hiển thị từng iteration một, nên mình tìm nút chọn iteration.
Bash Find the iteration selector in the data-run report
Bash Read the iteration-selection script of the report
Mỗi iteration có một tab `li#iteration-N`. Mình thêm bước bấm tab đó, rồi chụp lại 5 ảnh còn thiếu.
Bash Capture the remaining five cards
Ảnh chỉ cao 50 px, nghĩa là mới chụp được phần tiêu đề thẻ: XPath đã khớp nhầm `card-header` thay vì `card`. Mình sửa lại cho khớp đúng class `card`.
Bash Fix the card selector and recapture all six
Read /home/hg/source/software-testing/week06/bugs/screenshots/A-012-read-back.png
Read /home/hg/source/software-testing/week06/bugs/screenshots/A-033.png
Ảnh A-033 cũng đúng dòng dữ liệu: `NewPa1!` nhận về `200`, assertion `status 400 (assumption)` fail. Giờ gắn 6 ảnh vào bug report.
Bash Link screenshots in the bug report, commit and push
Bug report đã gắn đủ 6 ảnh. Tiếp theo mình tạo các label trên repo HW06 theo quyết định 4-a, rồi soạn nội dung 6 issue để bạn duyệt trước khi gửi.
Bash Create severity and pool labels on the HW06 repo
Bash Generate the six issue bodies from the bug report
Bash Update AI-02 row 20, commit and push
Đã có đủ ảnh cho cả 6 bug, đã tạo label và soạn xong 6 issue. **Chưa gửi issue nào.** Cần bạn duyệt nội dung trước.

## Đã làm

- **Ghi quyết định 1-a..4-a vào bug report** (`4c57b30`): cả 6 bug là issue mới trên repo HW06, có link tới issue cũ của repo nhóm; giữ severity và priority như đề xuất.
- **6 ảnh chụp** (`2e47fa6`): `bugs/screenshots/A-001.png`, `A-033.png`, `A-023.png`, `A-075.png`, `A-073.png`, `A-012-read-back.png`.
  - Mỗi ảnh là thẻ của request bị fail trong tab Requests của `report.html` thật (lần chạy chính thức của bạn), gồm request headers có `X-Student-Id: 23120046` và `localhost:3000`, body, response và kết quả test.
  - JWT được thay bằng `<JWT masked>` trước khi chụp.
  - Mình đã mở xem trực tiếp hai ảnh: A-012 có `"password": "NewPass1!"` trong response; A-033 có `NewPa1!` nhận về `200`.
- **Label trên repo HW06:** `severity: critical|high|medium|low` (cùng màu với repo nhóm) và `pool: A|B|C`.
- **AI-02:** cập nhật dòng #20 (`1fe97b0`).

## 6 issue chờ bạn duyệt

| Bug | Tiêu đề | Label |
| --- | --- | --- |
| BUG-01 | `[23120046][FR-03][API] POST /api/forgot-password returns a 4-digit OTP instead of 6 digits (`9310`)` | bug, severity: high, pool: A |
| BUG-02 | `[23120046][FR-03][API] POST /api/reset-password accepts a newPassword that breaks FR-01, also a missing, null or empty one (`NewPa1!`, `""`)` | bug, severity: high, pool: A |
| BUG-03 | `[23120046][FR-03][API] POST /api/reset-password accepts resetToken as a JSON number and changes the password (`1732`)` | bug, severity: medium, pool: A |
| BUG-04 | `[23120046][FR-03][API] Malformed JSON or no Content-Type on forgot / reset-password returns a stack trace with server paths (`500` without Content-Type)` | bug, severity: medium, pool: A |
| BUG-05 | `[23120046][FR-03][API] Account is still locked 35 s after the 3rd failed login, not 30 s (FR-02)` | bug, severity: medium, pool: A |
| BUG-06 | `[23120046][FR-03][API] POST /api/login returns the password in clear text (`"password":"NewPass1!"`) (SEC-01)` | bug, severity: critical, pool: A |

Mỗi issue được assign cho bạn (`@me`). Body là bảng chi tiết của từng bug trong `BUG_REPORT.md`, chuyển sang các heading `### <field>`, với link tuyệt đối tới bằng chứng trên GitHub. Ví dụ body của BUG-01, rút gọn:

```markdown
### Requirement
[SRS] FR-03 – "Hệ thống sinh mã OTP **6 chữ số ngẫu nhiên** …" (`eshop-sut/README.md:51`); SEC-07 – "… (tối thiểu 6 chữ số) …" (`eshop-sut/README.md:284`); [API] §1.3 `"resetToken": "123456"` (`api_specification.md:42`)
### Found by
A-001 `A-001 forgot-password user1`; also A-011, A-045, A-053, A-054, A-055, A-066 (schema), A-067
### Where it fails
`http://localhost:3000`, system commit `85af3ba`, Newman 6.2.3
### Preconditions / Steps to reproduce / Request (API) / Test data
… POST /api/forgot-password · X-Student-Id: 23120046 · body {"email": "fr03.user1.a001…@example.com"}
### Expected
`200` with `resetToken` = a string of exactly 6 digits
### Actual
`200 {"message":"Mã đặt lại mật khẩu đã được tạo","resetToken":"9310"}`: 4 digits …
### Evidence
evidence/runs/20261208-1357_official-pool-a-main … ![A-001](raw link to bugs/screenshots/A-001.png @ 2e47fa6)
### Severity / Priority
High / P1 …
### Notes
… Same requirement sentence and same wrong behaviour as group issue #3 (angquoc/software-testing-2026-HW02-group) …
### Bug report entry
BUG-01 in bugs/BUG_REPORT.md · Reporter: HỒ THÙY HƯƠNG – 23120046
```

Bạn có thể đọc đầy đủ cả 6 body ở `/tmp/claude-1000/s/511220597062/scratchpad/issues/BUG-01.md` đến `/tmp/claude-1000/s/511220597062/scratchpad/issues/BUG-06.md`.

**Bạn cần biết trước khi đồng ý:**
- **Ảnh hiển thị được ngay** vì body nhúng ảnh bằng URL raw ghim vào commit `2e47fa6`, và repo đang public, nên không cần kéo thả ảnh vào issue. Nếu sau này bạn chuyển repo về private, ảnh chỉ còn hiện với người có quyền xem repo.
- **Link sang issue cũ để lại dấu vết trên repo nhóm.** Vì body có link tới #3, #2, #8, #91, #121, #124, #126 và #132, GitHub sẽ tự thêm dòng "mentioned this issue" vào các issue đó. Đây không phải comment, nhưng thành viên nhóm sẽ thấy. Nếu không muốn vậy, mình đổi các link thành chữ thường, không bấm được.

**Gửi cả 6 issue lên `thhuon/hcmus-software-testing-hw06` không?** Khi bạn đồng ý, mình sẽ:
1. chạy `gh issue create` cho từng bug;
2. ghi số issue vào `BUG_REPORT.md` và `04_execution.md`;
3. xóa các file body tạm;
4. hướng dẫn bạn chụp trang Issues làm bằng chứng nộp bài.
````

- **Used in:** `bugs/BUG_REPORT.md`, `bugs/screenshots/`, labels on the HW06 repo

---

## Prompt043 – Claude Code (claude-opus-5-5)

- **Prompt sent:** 14:57 08/12/2026
- **Output received:** 14:59 08/12/2026
- **Task / step:** Pool A – file the issues
- **Purpose:** Approve and send the six issues
- **Prompt (verbatim):**

```text
ok tiếp tục
```

- **AI output (verbatim):**

```text
Bạn đã đồng ý. Mình kiểm tra lần cuối là tracker HW06 chưa có issue trùng, rồi gửi lần lượt 6 issue.
Bash Check the tracker and create the six issues
Đã tạo đủ 6 issue (#1–#6). Mình kiểm tra label, người được assign, và xem ảnh nhúng có tải được không.
Bash Verify issue labels, assignees and screenshot URLs
Các URL ảnh raw trả về 404. Mình xem nguyên nhân là do SHA rút gọn hay do quyền xem repo.
Bash Test raw URLs with full SHA and branch, check visibility
Bash Switch image links to blob raw URLs and update the six issues
Bash Check how GitHub renders the image in issue 1
Bash Write issue links back into the bug report, execution file and report
Bash Review non-table changes in the execution file
Bash Fix nested link, commit write-backs separately, delete temp bodies
Ghi kết quả gửi issue và lỗi URL ảnh vào dòng #20 của AI-02.
Bash Update AI-02 row 20 with the filed issues, commit and push
Đã gửi đủ 6 issue lên repo HW06. Còn một việc cần bạn làm: kiểm tra ảnh trong issue có hiện không, và chụp trang Issues làm bằng chứng nộp bài.

| Issue | Bug | Label |
| --- | --- | --- |
| [#1](https://github.com/thhuon/hcmus-software-testing-hw06/issues/1) | BUG-01 OTP 4 chữ số | bug, severity: high, pool: A |
| [#2](https://github.com/thhuon/hcmus-software-testing-hw06/issues/2) | BUG-02 `newPassword` không được kiểm tra | bug, severity: high, pool: A |
| [#3](https://github.com/thhuon/hcmus-software-testing-hw06/issues/3) | BUG-03 OTP dạng số được chấp nhận | bug, severity: medium, pool: A |
| [#4](https://github.com/thhuon/hcmus-software-testing-hw06/issues/4) | BUG-04 Lộ stack trace, `500` khi thiếu Content-Type | bug, severity: medium, pool: A |
| [#5](https://github.com/thhuon/hcmus-software-testing-hw06/issues/5) | BUG-05 Vẫn khóa sau 35 s | bug, severity: medium, pool: A |
| [#6](https://github.com/thhuon/hcmus-software-testing-hw06/issues/6) | BUG-06 Login trả mật khẩu dạng rõ | bug, severity: critical, pool: A |

Cả 6 issue đều được assign cho `thhuon`.

**Lỗi của mình và đã sửa:** lúc gửi, ảnh nhúng bằng URL `raw.githubusercontent.com` trả về 404, vì repo đã chuyển sang **private**. Mình đổi sang dạng `github.com/…/blob/<sha>/…?raw=true` và cập nhật body của cả 6 issue. API của GitHub cho thấy thẻ `<img>` dùng đúng URL đó, nhưng mình không đăng nhập trình duyệt được nên **chưa tự thấy ảnh hiện ra**.

**Đã ghi link issue vào:**
- `bugs/BUG_REPORT.md`: bảng tổng quan, phần chi tiết từng bug, dòng `Filed: 6` (commit `c0391de`);
- `04_execution.md` (`a0c351c`);
- workbook (`297b701`);
- `HW06_Report.md` §9 (`0811273`);
- AI-02 dòng #20 (`67facb1`).

File body tạm trong scratchpad đã xóa.

## Việc của bạn

1. **Kiểm tra ảnh:** mở #1 trong trình duyệt và xem ảnh A-001 có hiện ở mục Evidence không. Nếu không hiện, báo mình để chuyển sang cách upload ảnh khác (kéo thả ảnh, hoặc script `upload_attachments.js` của skill).
2. **Chụp bằng chứng nộp bài:**
   - Trang [Issues](https://github.com/thhuon/hcmus-software-testing-hw06/issues), lọc `label:"pool: A"` để thấy đủ 6 issue, lưu thành `bugs/screenshots/issues-hw06.png`.
   - Nếu muốn đủ bộ theo `CLAUDE.md` ("plus each issue"), chụp thêm mỗi issue một ảnh, lưu thành `issue-1.png` … `issue-6.png`.

   Chụp xong bạn báo, mình sẽ gắn link vào `BUG_REPORT.md` và báo cáo.

**Bước tiếp theo:** pool A đã đi hết quy trình (thiết kế → audit → mở rộng → tự động hóa → chạy → phân loại → CI → báo cáo và bug). Bạn muốn bắt đầu pool B (FR-08 Checkout) luôn không?
```

- **Used in:** Issues #1–#6 of `thhuon/hcmus-software-testing-hw06`, `bugs/BUG_REPORT.md`, `04_execution.md`

---

## Prompt044 – Claude Code (claude-opus-5-5)

- **Prompt sent:** 15:38 08/12/2026
- **Output received:** 15:49 08/12/2026
- **Task / step:** Orchestrator of pools B and C – OpenAPI audit of the pool B and pool C elements
- **Purpose:** Start one orchestrator for pools B and C; run the optional contract audit of both pools side by side and stop for the labels
- **Prompt (verbatim):**

```text
<pasted_content id="6285">
Phiên này là orchestrator cho pool B và pool C, chạy song song. Bạn không tự làm các bước: mỗi bước con giao cho một sub-agent, bạn soạn brief, review output và dừng ở điểm dừng.
- Pool B: FR-08 Checkout, POST /api/checkout (setup: POST /api/login, POST /api/cart).
- Pool C: FR-15 Product management, POST /api/products, PUT /api/products/:id, DELETE /api/products/:id (read-back: GET /api/products/:id).

Đọc CLAUDE.md (nhất là mục "Parallel sessions") và orchestration-rules.md, dùng skill api-test-design. Chạy hai pool theo đúng quy trình đã làm với pool A, mỗi pool một luồng:
1. Audit các phần tử của pool đó trong spec/openapi_audit.md (bước tùy chọn; dừng để tôi duyệt nhãn).
2. Bước sinh: mô hình input/output → lớp tương đương và biên (dừng để tôi review) → các lô case → trạng thái → bảo mật (pool C: vai trò admin, token thiếu hoặc giả, SEC-02/SEC-03) → schema + độ phủ.

Cách điều phối:
- Mỗi bước con hoặc mỗi lô là một sub-agent riêng. Chạy sub-agent của B và C cùng lúc, mỗi pool tối đa một sub-agent đang chạy.
- Trước khi chạy, lưu brief nguyên văn vào apis/pool-<x>/agent-runs/<NN>_<step>_brief.md (mỗi pool đánh số từ 01). Sau khi xong, tạo run record bằng extract_subagent_run.py.
- Review mọi output theo orchestration-rules.md §7: chạy lại phần tự kiểm, xem diff, mở lại các trích dẫn. Sau đó commit và push theo quy tắc của CLAUDE.md. Thêm hoặc cập nhật dòng AI-02 trong cùng lượt.
- Đến điểm dừng của bất kỳ pool nào thì dừng và báo cho tôi các điểm cần quyết định của cả hai pool cùng lúc, ghi rõ [B] / [C]. Pool không ở điểm dừng có thể đi tiếp đến điểm dừng kế tiếp của nó trước khi báo.

Mọi lần cần backend đều chạy qua scripts/with_backend.sh. Sub-agent không được sửa folder, biến hay file của pool A hoặc của pool còn lại.
</pasted_content id="6285">
```

- **AI output (verbatim):**

```text
Mình bắt đầu bằng việc đọc CLAUDE.md, orchestration-rules.md và tìm skill api-test-design.
Bash List workspace, find CLAUDE.md and the api-test-design skill
Bash Read week06 CLAUDE.md and orchestration rules
Bash List skills, apis folders, scripts, git status and log
Read /home/hg/.claude/projects/-home-hg-source-software-testing/87a5de8a-ca6c-478c-b71d-78bfc51e9117/tool-results/b5sd0ccc5.txt
Đã nắm CLAUDE.md và orchestration-rules. Giờ đọc skill api-test-design và các brief của pool A để làm theo đúng quy trình.
Bash Read the api-test-design skill
Bash Read shared rules, contract-audit template, OpenAPI audit file
Read /home/hg/.claude/projects/-home-hg-source-software-testing/87a5de8a-ca6c-478c-b71d-78bfc51e9117/tool-results/b7zxoqjlt.txt
Giờ xem các brief của pool A (bước model và class) và file skeleton của pool B/C để soạn brief tương đương.
Bash Read pool A model and class briefs, pool B/C skeletons
Bash Read extract_subagent_run.py usage, sample run record, backend script
Pool A làm audit OpenAPI trước khi có orchestrator. Mình xem lại lịch sử commit của `spec/` để biết audit gồm những gì (chỉ dán nhãn, hay sửa cả yaml).
Bash Show spec commit history and paths in the OpenAPI file
Bash See how pool A committed briefs and run records
Bash Show pool A model commit contents and AI-02 row diff
Quy trình pool A mỗi bước: 1 commit gồm file kết quả + brief + run record, rồi 1 commit `[forms]` cho dòng AI-02. Mình xem phần yaml của pool B/C để soạn brief audit.
Bash Check git state and read pool B/C parts of the OpenAPI file
Bash Read support endpoints and components of the OpenAPI file
Bash Create scratch and agent-runs folders, list SOURCES sections
Write /home/hg/source/software-testing/week06/apis/pool-b/agent-runs/01_openapi-audit_brief.md
Write /home/hg/source/software-testing/week06/apis/pool-c/agent-runs/01_openapi-audit_brief.md
Brief đã lưu. Chạy hai sub-agent song song (mỗi pool một):
Bash Extract the verbatim brief body for each pool
Agent Pool B OpenAPI audit
Agent Pool C OpenAPI audit
Hai sub-agent đang chạy. Trong lúc chờ, mình mở sẵn [API] và [SRS] có số dòng để lát nữa kiểm lại trích dẫn.
Bash Read the API specification with line numbers
Bash Read SRS sections for accounts, FR-07–FR-15 and SEC
Bash Read remaining SRS sections FR-01–FR-07, FR-17–FR-19
Đã có sẵn nguồn để đối chiếu. Đang chờ hai sub-agent audit xong.
Bash List AI-02 artifact numbers and sections
Dòng AI-02 cuối hiện là Artifact #22. Đang chờ thông báo từ sub-agent.
Pool B xong. Mình review ngay trong lúc pool C còn chạy: trước tiên tạo run record, sau đó kiểm quyền truy cập file của sub-agent.
Bash Write pool B run record and list its tool calls
Bash Check slide p.24 status table and cited YAML line numbers
Bash Find how pool A recorded orchestrator review findings
Bash Search pool A run records for the findings table
Bash Fix row 2 wording in pool B draft and recount labels
Số dòng khớp với phần tóm tắt (22 dòng: 11 VALID, 1 INVALID, 10 INCOMPLETE). Ghép §4 vào `spec/openapi_audit.md` và thêm bảng review vào run record:
Bash Append pool B section to the audit file and the review table to the run record
Commit pool B: file audit + brief + run record, push ngay trong cùng một lệnh. Theo CLAUDE.md, message không có trailer Co-Authored-By.
Bash Commit and push the pool B OpenAPI audit
Pool B đã commit (af05fd2). Pool C cũng vừa xong; mình tạo run record và kiểm quyền truy cập:
Bash Write pool C run record, list tool calls, recount labels
Bash Check slide p.17, SOURCES success status, cited YAML lines
Bash Locate pool C rows 15–18, 23 and summary line
Bash Align labels of pool C rows 16, 18, 23 and add error-body fix
Bash Fix missing full stop and check the three joins
Bash Add full stops before the appended sentences
Ghép §5 vào file audit, thêm bảng review vào run record của pool C, rồi commit:
Bash Append pool C section and review, commit and push
Hai audit đã commit (af05fd2, 41fc3d7). Tiếp theo là dòng AI-02. Mình đọc lại cấu trúc bảng và số prompt gần nhất ngay trước khi sửa:
Bash Read AI-02 table header, last rows, last prompt number
Bash Read the full #22 row, the table header and rows after it
Bash Get current time and sub-agent run times
Bash Add AI-02 rows #23 and #24, commit and push
Bash Read the rubric sections for the contract step
Hai pool đều đã tới điểm dừng đầu tiên: **audit các phần tử OpenAPI, chờ bạn duyệt nhãn**. Nhãn chỉ là đề xuất, cột "Student" còn để trống. File `spec/eshop-openapi.yaml` chưa sửa: mọi cách sửa chỉ ghi "Proposed".

## Kết quả

| Pool | Phần | Phần tử | Nhãn đề xuất | Chỗ trống của đặc tả | Commit |
| --- | --- | ---: | --- | ---: | --- |
| [B] FR-08 | `spec/openapi_audit.md` §4 | 22 | 11 VALID · 1 INVALID · 10 INCOMPLETE | 12 | af05fd2 |
| [C] FR-15 | `spec/openapi_audit.md` §5 | 26 | 12 VALID · 2 INVALID · 12 INCOMPLETE | 15 | 41fc3d7 |

- Mỗi pool có brief và run record trong `apis/pool-<x>/agent-runs/01_openapi-audit_*`. Hai sub-agent chạy song song.
- Dòng AI-02 là Artifact #23 (B) và #24 (C), commit bcc7349. Tất cả đã push.
- Để hai sub-agent không ghi đè nhau, mỗi con ghi vào một file nháp riêng. Mình review từng bản rồi lần lượt ghép vào file audit chung.

**Kết quả review (bảng đầy đủ ở cuối mỗi run record):**
- Cả hai sub-agent chỉ mở file được phép, không đọc code, không ghi gì ngoài file nháp.
- Số nhãn đếm lại khớp với dòng tóm tắt. Mọi trích dẫn dùng để đặt nhãn mình đã mở lại ([API], [SRS], slide tr. 17 và 24, số dòng yaml) và đều đúng.
- Mình sửa hai chỗ trong bản nháp trước khi commit:
  - **[B] dòng 2:** sub-agent viết item 4 của `x-spec-gap` là "sai", nhưng chính item đó đã trỏ tới [API] §4.4–4.5. Mình đổi thành "mơ hồ".
  - **[C] dòng 16, 18, 23:** đổi VALID → INCOMPLETE. Cùng mẫu "mã lỗi giả định, không ghi rằng error body chưa được đặc tả" đã gán INCOMPLETE ở A dòng 5 và B dòng 7. Mục Contract của skill cũng ghi rõ error body thiếu phải là `x-spec-gap`. Vì vậy số nhãn của C đổi từ 15/2/9 thành 12/2/12.

## Cần bạn quyết định

**Chung cho [B] + [C]**

1. **`200` giả định của các GET hỗ trợ** ([B] dòng 9 `GET /api/cart`; [C] dòng 25 `GET /api/products`, `/{id}`, `/api/categories`)
   - Hai sub-agent sửa khác nhau cho cùng một mẫu: B bỏ schema body tự nghĩ ra, còn C giữ nó dưới `x-assumption`.
   - Bạn cần quyết vì đây là lựa chọn thiết kế và phải áp dụng giống nhau cho mọi pool.
   - Có ba cách: (a) đổi thành `2XX` + `x-spec-gap` và bỏ body; (b) đổi thành `2XX` và giữ body dưới `x-assumption`; (c) giữ `200`.
   - **Đề xuất (a).** Quy tắc của dự án là không lấp chỗ trống về khung response, và slide tr. 24 chỉ là nguồn cho mã lỗi. Nhãn cho cả hai dòng: INCOMPLETE.
2. **Xác nhận việc mình đổi nhãn [C] dòng 16, 18, 23 sang INCOMPLETE**
   - Mục đích là để ba pool cùng một quy tắc.
   - Nếu bạn muốn các mã lỗi giả định đã đánh dấu đều là VALID, thì A dòng 5 và B dòng 7 cũng phải đổi theo.
3. **Khi nào sửa yaml**
   - Yaml là file dùng chung. [C] dòng 12 còn sửa `info.description`, phần mà cả ba pool cùng dùng.
   - Có hai cách: (a) sau khi bạn duyệt nhãn, cho sub-agent áp dụng từng pool một, mỗi pool một commit `[spec]`, và sửa `info.description` một lần; (b) không sửa, vì bước này tùy chọn và file chỉ để đọc cho dễ.
   - **Đề xuất (a).**

**[B] FR-08**

4. **Trường dùng để đọc lại đơn hàng** (dòng 20, `GET /api/orders/my-orders`)
   - [API] §4.4–4.5 không mô tả response.
   - Có hai cách: (a) kiểm `total_amount` và `status` của đơn mới, gắn `[ASSUMPTION]`, dựa vào [SRS] FR-13 l. 183 (đơn có `total_amount`, `status`) và FR-11 l. 167; (b) coi cả response là chỗ trống của đặc tả.
   - **Đề xuất (a).** Đây là cách duy nhất để kiểm được quy tắc chính của FR-08: backend phải tự tính lại tổng tiền và đơn mới ở trạng thái `pending`.
5. **Duyệt 22 nhãn.** Chú ý dòng INVALID duy nhất: dòng 15 (`quantity minimum: 1` dẫn FR-06, mà FR-06 là quy tắc của ô nhập trên UI).

**[C] FR-15**

6. **Body của PUT** (dòng 9 INVALID, dòng 10)
   - Có hai cách: (a) cho PUT một body riêng, không có danh sách trường bắt buộc; (b) giữ `ProductInput` và gắn `x-assumption` "sửa toàn phần".
   - **Đề xuất (a).** Cách này giữ đúng chỗ trống "sửa toàn phần hay một phần" và cho phép viết case gửi cả body đầy đủ lẫn body thiếu trường.
7. **`category_id` không có trong danh sách: 400 hay 404?** (dòng 15)
   - **Đề xuất 400.** Sản phẩm trên path vẫn tồn tại, chỉ giá trị trong body sai (slide tr. 24).
8. **Hai `[ASSUMPTION]`:**
   - Dòng 4: "bắt buộc" hiểu là `name` không rỗng, suy theo FR-14 l. 189 và FR-16 l. 208 (nhận định của agent).
   - Dòng 7: `description` và `imageUrl` là tùy chọn (FR-15 l. 195–197 chỉ liệt kê ba trường bắt buộc).
9. **Duyệt 26 nhãn.** Hai dòng INVALID: dòng 9 (PUT bắt buộc ba trường) và dòng 20 (`Product` thừa hưởng ràng buộc đầu vào).

## Tự kiểm và tự đánh giá
- Bước này không sinh case nên không chạy `check_cases.py`.
- Theo rubric của bước Contract:
  - Mọi phần tử đều có dòng audit.
  - Không chỗ trống nào bị lấp bằng code.
  - Còn chờ bạn: cột commit của bản sửa (chờ quyết định 3) và lint Spectral (vẫn bị chặn như ở pool A).
- **Gate: passed.** Các mục còn mở chỉ đang chờ quyết định của bạn.
- **Đề xuất sửa skill:** không có. Lệch nhãn ở [C] là do định nghĩa VALID trong brief của mình viết lỏng, skill không sai. Mình sẽ thêm quy tắc về error body vào các brief audit sau.

## Bước tiếp theo
Sau khi bạn trả lời: sửa yaml nếu bạn chọn 3(a). Sau đó chạy song song bước sinh mô hình input/output cho B và C (brief `02_model`). Bước này lại dừng để bạn review mô hình.

Prompt log của phiên này mình sẽ ghi vào cuối phiên, theo CLAUDE.md.
```

- **Used in:** `spec/openapi_audit.md` §4, §5; `apis/pool-b/agent-runs/01_*`, `apis/pool-c/agent-runs/01_*`; AI-02 Artifact #23, #24

---

## Prompt045 – Claude Code (claude-opus-5-5)

- **Prompt sent:** 16:40 08/12/2026
- **Output received:** 16:51 08/12/2026
- **Task / step:** Pools B, C – OpenAPI fixes and the input and output model
- **Purpose:** Apply the recommended audit decisions, fix the OpenAPI file per pool, write the model of both APIs
- **Prompt (verbatim):**

```text
thực hiện tiếp tục theo các đề xuất của bạn
```

- **AI output (verbatim):**

```text
Mình hiểu là bạn chấp nhận tất cả đề xuất: 1(a), xác nhận việc đổi nhãn, 3(a), 4(a), 6(a), 7 = 400, giữ hai `[ASSUMPTION]`, và nhãn giữ như đề xuất. Mình sẽ ghi quyết định vào file audit, sau đó chạy hai việc song song.

Yaml là file chung, nên hai sub-agent sửa yaml không được chạy cùng lúc. Mình xếp như sau:
- Vòng 1: [B] sửa yaml, đồng thời [C] làm mô hình input/output.
- Vòng 2: [B] làm mô hình, đồng thời [C] sửa yaml.

Bước mô hình không đọc yaml nên thứ tự này không ảnh hưởng gì. Trước tiên mình xem template và cách pool A khởi tạo file sinh case:
Bash Pool A generation file history and the generation template
Bash Show how pool A set up its files from templates
Bash Compare pool A set-up files with templates and pool B skeletons
Template khớp với cách pool A đã dựng. Dựng file cho B và C từ template, chỉ điền phần đầu (tên API, endpoint, nguồn được dùng, mục tiêu):
Bash Show template placeholders
Bash Set up pool B and C generation, audit, extension files from templates
Bash Commit and push the template set-up of pools B and C
Bash List markers in the audit file with line numbers
Bash Print the exact backticked marker spans
Bash Show remaining marker text and fix cells to update
Bây giờ ghi quyết định cho pool B:
Bash Record the student's decisions on the pool B audit
Bash Fix nested backticks, commit pool B decisions
Giờ đến quyết định của pool C:
Bash Record the student's decisions on the pool C audit, commit
Quyết định đã ghi xong (B: 3934619, C: bb68dd8). Vòng 1 bắt đầu: [B] áp dụng bản sửa yaml, [C] làm mô hình input/output. Soạn brief cho [B]:
Write /home/hg/source/software-testing/week06/apis/pool-b/agent-runs/02_openapi-fix_brief.md
Brief cho mô hình của [C], soạn theo brief mô hình của pool A và thêm các quyết định bạn vừa chốt:
Write /home/hg/source/software-testing/week06/apis/pool-c/agent-runs/02_model_brief.md
Bash Check the verbatim brief bodies start correctly
Agent Pool B apply OpenAPI fixes
Agent Pool C input/output model
Hai sub-agent của vòng 1 đang chạy. Trong lúc chờ, mình soạn trước hai brief của vòng 2: [B] mô hình và [C] sửa yaml.
Write /home/hg/source/software-testing/week06/apis/pool-b/agent-runs/03_model_brief.md
Write /home/hg/source/software-testing/week06/apis/pool-c/agent-runs/03_openapi-fix_brief.md
Hai brief của vòng 2 đã lưu. Đang chờ vòng 1 xong.
[B] sửa yaml xong. Mình tự chạy lại phần kiểm cấu trúc và xem diff, không dựa vào báo cáo của sub-agent:
Bash Re-run structural check and show the YAML diff
Bash Write the run record of the pool B fix and list its tool calls
Bash Append review, commit and push the pool B YAML fixes
Đã commit (9a9754c). Pool B không còn sub-agent nào đang chạy, nên mình khởi chạy luôn [B] mô hình input/output:
Bash Extract the pool B model brief body
Agent Pool B input/output model
Trong lúc chờ, mình ghi hash `9a9754c` vào các ô Fix của §4.1:
Bash Replace Proposed with the fix commit in pool B rows, commit
Đã cập nhật 11 ô Fix (d3c425b), khớp với 11 dòng sub-agent đã áp dụng. Đang chờ [C] mô hình và [B] mô hình.
[C] mô hình đã xong. Sub-agent không chép toàn văn §1.1 vào báo cáo như brief yêu cầu, chỉ trỏ tới file; mình ghi nhận đây là một phát hiện. Kiểm phạm vi diff, quyền truy cập và nội dung:
Bash Write pool C model run record, check tool calls and diff scope
Agent Pool C apply OpenAPI fixes
Bash Read pool C §1.1 model text
Bash Check how pool A updated the header marker counts
Bash Fix the id citation and update the header marker counts
Bash Append review, commit and push the pool C model
Mô hình C đã commit (2e50b3e). File yaml đang thay đổi là do [C] sửa yaml đang chạy, mình không stage nó. Đang chờ [B] mô hình và [C] sửa yaml.
[C] sửa yaml xong. Mình tự chạy lại phần kiểm và đọc diff:
Bash Re-run structural check and read the pool C YAML diff
Bash Write the run record of the pool C fix and list its tool calls
Bash Commit the pool C YAML fixes and link them in the audit
Đã ghi hash 14 bản sửa của pool C, khớp với 14 dòng sub-agent đã áp dụng (51a1a73, b3c2d1d). Sửa yaml của hai pool đã xong. Còn chờ [B] mô hình.
[B] mô hình đã xong, lần này báo cáo chép toàn văn §1.1. Kiểm phạm vi, quyền truy cập và mở lại trích dẫn:
Bash Write pool B model run record, check tool calls and diff scope
Bash Update pool B header counts, append review, commit and push
Bash Update AI-02 rows #23, #24 and add #25, #26, commit
Hai pool đều đã tới điểm dừng tiếp theo: **bạn review mô hình input/output**.

## Đã làm

| Pool | Việc | Commit |
| --- | --- | --- |
| B, C | Ghi quyết định của bạn vào `spec/openapi_audit.md` (§4.4, §5.4, cột Student). Mình hiểu câu "theo đề xuất" là xác nhận luôn nhãn như đề xuất; nếu không phải vậy, bạn sửa ở cột Student | 3934619, bb68dd8 |
| B, C | Dựng file sinh / audit / extension từ template của skill | 08fca9c, 4d1155d |
| [B] | Sub-agent áp dụng 11 bản sửa vào yaml (thêm 2 endpoint đọc đơn hàng, `401` cho giỏ, `x-risk` cho địa chỉ…). Ô Fix đã ghi hash commit | 9a9754c, d3c425b |
| [C] | Sub-agent áp dụng 14 bản sửa vào yaml (`ProductUpdateInput`, `2XX` cho các GET hỗ trợ, `x-risk` SEC-03…). Ô Fix đã ghi hash commit | 51a1a73, b3c2d1d |
| [C] | Mô hình input/output §1.1: 18 input, 10 `[NEEDS_CONFIRMATION]`, 13 `[ASSUMPTION]` | 2e50b3e |
| [B] | Mô hình input/output §1.1: 12 input, 12 `[NEEDS_CONFIRMATION]`, 6 `[ASSUMPTION]` | f229f64 |
| | AI-02: cập nhật #23, #24; thêm #25 (C), #26 (B) | 298ea5f |

Hai sub-agent sửa yaml được xếp chạy so le, mỗi lúc chỉ một con, để không đụng nhau trên file chung. Mỗi lượt luôn có một sub-agent của B và một của C chạy cùng lúc.

**Review của mình** (bảng đầy đủ ở cuối mỗi run record):
- Mọi sub-agent chỉ mở file được phép và chỉ sửa đúng phần được giao.
- Phần kiểm cấu trúc yaml mình chạy lại và ra cùng kết quả với báo cáo. Các trích dẫn đặt quy tắc mình đã mở lại.
- Các chỗ mình đã sửa trước khi commit:
  - **[C] mô hình:** giả định "id là số nguyên" dẫn `id` của món trong giỏ ([API] l. 122), đúng chỗ trống pool B đã ghi nhận. Mình đổi sang `"id": 1` l. 21 và `"category_id": 1` l. 98.
  - **[C] báo cáo:** không chép nguyên văn §1.1 và đếm marker lệch so với file. Số ở đầu file lấy theo file.
  - **Cả hai:** điền số marker vào phần đầu file, giống cách làm ở pool A.

## Cần bạn quyết định

Mỗi dòng dưới đây có một đề xuất. Bạn chỉ cần trả lời "đồng ý hết", hoặc nêu số của những dòng muốn đổi.

**[B] FR-08: 12 câu hỏi** (`apis/pool-b/01_generation.md` §1.1, Open questions)

| # | Câu hỏi | Đề xuất |
| ---: | --- | --- |
| B1 | Client gửi `total_amount` khác tổng của giỏ | Vẫn nhận request, bỏ qua giá trị client gửi, lưu tổng do backend tính lại. FR-08 l. 107 nói "tự tính lại"; đọc lại `total_amount` sẽ thấy kết quả |
| B2 | `total_amount` thiếu, 0, âm, hoặc không phải số | Không bắt buộc, giá trị nào cũng bị bỏ qua như B1 |
| B3 | Thanh toán khi giỏ rỗng | Từ chối với `4xx`, không tạo đơn (nhận định của agent) |
| B4 | Tính lại tổng theo giá nào | Giá trong catalogue của sản phẩm. Nếu dùng giá client gửi vào giỏ thì quy tắc FR-08 l. 107 vô tác dụng. Câu này mở ra case bảo mật "sửa giá trong giỏ" |
| B5 | Kiểm tra dữ liệu món hàng của `POST /api/cart` | Thuộc FR-07; pool B chỉ dựng giỏ hợp lệ |
| B6 | Mã giảm giá lúc checkout ([API] §4.3 không có trường cho nó) | Case checkout không dùng coupon; tổng lưu = tổng của giỏ |
| B7 | `shipping_address`: bắt buộc? độ dài? có lấy địa chỉ mặc định khi thiếu? | Bắt buộc, không rỗng, không lấy địa chỉ mặc định (nhận định của agent) |
| B8 | Mã thành công của checkout | Chỉ kiểm lớp `2xx`, kiểm kết quả bằng cách đọc lại |
| B9 | Lấy id của đơn mới bằng cách nào; đọc lại những trường nào | Mỗi case dùng một user mới, nên `my-orders` chỉ có đúng đơn đó; chỉ kiểm `total_amount` và `status` |
| B10 | Giỏ đã được xóa trông thế nào trong `GET /api/cart` | Kiểm "không còn món nào"; tên trường cụ thể chốt ở bước audit |
| B11 | Lấy token hết hạn bằng cách nào | Vẫn viết case, gắn marker, chốt cách lấy ở bước audit (lúc đó được đọc code) |
| B12 | Token admin có được đặt hàng không | Được, miễn là token hợp lệ |
| B13–B18 | 6 `[ASSUMPTION]`: đơn mới ở trạng thái `pending`; tổng = Σ đơn giá × số lượng; giỏ và đơn thuộc user của token; checkout bị từ chối thì không tạo đơn và giỏ giữ nguyên; user thứ hai tạo bằng `POST /api/register`; mẫu token sai dạng / giả | Xác nhận |

**[C] FR-15: 10 câu hỏi** (`apis/pool-c/01_generation.md` §1.1, Open questions)

| # | Câu hỏi | Đề xuất |
| ---: | --- | --- |
| C1 | Mã thành công của POST / PUT / DELETE | Chỉ kiểm lớp `2xx` |
| C2 | Response không được đặc tả; đọc lại kiểm gì | Kiểm các tên trường của body request ([API] l. 94–98), gắn `[ASSUMPTION]`. Cách này giống quyết định đọc lại đơn hàng của B |
| C3 | Lấy id của sản phẩm vừa tạo | Tìm bằng `?search=<tên duy nhất>`, không phụ thuộc response của POST |
| C4 | PUT / DELETE với id không tồn tại, đã xóa, hoặc không phải số | Từ chối với `4xx` |
| C5 | PUT sửa toàn phần hay một phần (vẫn để mở theo quyết định trước) | Case PUT gửi đủ body; case cố ý thiếu trường thì gắn marker này |
| C6 | Tên chỉ toàn khoảng trắng | Coi là rỗng, bị từ chối (suy theo FR-14) |
| C7 | Giá có phần thập phân (0.5) | Chấp nhận, vì FR-15 không yêu cầu số nguyên |
| C8 | Gửi `price` / `category_id` dạng chuỗi JSON | Từ chối, vì kiểu trong tài liệu là số |
| C9 | Trường ngoài body (vd. `id`) | Bị bỏ qua, không được lưu (case mass assignment) |
| C10 | Token hết hạn | Giống B11 |
| C11–C23 | 13 `[ASSUMPTION]`: id là số nguyên dương; 255 tính theo ký tự; không có giới hạn trên của giá; `imageUrl` / `description` không có quy tắc; tên không cần duy nhất; header `Bearer`; GET không cần token; `test@eshop.com` không phải admin; DELETE không ảnh hưởng sản phẩm khác; request bị từ chối không đổi dữ liệu; mỗi case tự tạo sản phẩm cho mình; mẫu token sai dạng / giả (token giả = đổi `role` thành `admin`) | Xác nhận |

**[C] Hai điểm nhỏ trong yaml**, phát sinh khi áp dụng quyết định 1:
- **Schema `Product` và `Category` không còn được endpoint nào tham chiếu**, vì body giả định của các GET đã bị bỏ.
  - Có hai cách: (a) giữ lại để làm bản dễ đọc của các trường trong [API]; (b) xóa đi.
  - **Đề xuất (a).** Lint Spectral sẽ cảnh báo "unused component", mình ghi lý do vào audit.
- **`ProductUpdateInput` chép nguyên `x-source` "required, …"** từ `ProductInput`, nằm ngay cạnh ghi chú "không có danh sách bắt buộc", dễ đọc nhầm.
  - **Đề xuất:** sửa câu chữ thành "rule of the value; whether it must be sent is open" trong một commit `[spec]` riêng.

## Tự kiểm
- Bước mô hình không sinh case nên không chạy `check_cases.py`.
- **Gate: passed.** Các marker còn mở chỉ đang chờ quyết định của bạn.
- **Đề xuất sửa skill:** không có. Hai lỗi lần này (trích dẫn sai dòng, báo cáo đếm lệch) đều đã sửa được bằng bước review hiện có.

## Bước tiếp theo
Sau khi bạn trả lời:
1. Ghi quyết định vào `apis/pool-<x>/02_audit.md` §2 của từng pool, giống pool A.
2. Chạy song song bước sinh **bảng lớp tương đương và biên** cho B và C (brief `04_classes` của B, `04_classes` của C). Bước này lại dừng để bạn review bảng lớp.

Prompt log sẽ ghi vào cuối phiên.
```

- **Used in:** `spec/openapi_audit.md` §4.4, §5.4; `spec/eshop-openapi.yaml`; `apis/pool-b/01_generation.md` §1.1, `apis/pool-c/01_generation.md` §1.1; AI-02 Artifact #23–#26

---

## Prompt046 – Claude Code (claude-opus-5-5)

- **Prompt sent:** 23:49 08/12/2026
- **Output received:** 23:57 08/12/2026
- **Task / step:** Pools B, C – equivalence classes; list of the human-owned tasks
- **Purpose:** Accept the model decisions, write the class tables, and ask which parts the brief requires the student to do by hand
- **Prompt (verbatim):**

```text
thực hiện theo các đề xuất của bạn
có phần nào bắt buộc tôi chạy tay theo yêu cầu đề bài ko?
```

- **AI output (verbatim):**

```text
Mình làm theo đề xuất. Để trả lời câu hỏi chạy tay, trước tiên mình tra lại đề bài xem phần nào đề yêu cầu chính sinh viên làm:
Bash List the brief's section headings
Bash Read brief sections 2 and 6 to 13
Đề bài đã tra xong, câu trả lời ở cuối lượt này. Giờ ghi quyết định về mô hình vào `02_audit.md` §2 của từng pool. Xem lại cách pool A ghi:
Bash Show how pool A recorded the model decisions
Pool A ghi mỗi câu hỏi mở thành một dòng (kể cả `[ASSUMPTION]` được chấp nhận) và cập nhật phần đầu file trong cùng commit. Ghi cho [B]:
Bash Record the student's decisions on the pool B model
Bash Commit pool B decisions, record and commit pool C decisions
Quyết định về mô hình đã ghi xong (B: 3608656, C: d29bde6). Ghi tiếp vào §5.4 hai quyết định về yaml (giữ schema không còn dùng, sửa câu chữ `ProductUpdateInput`):
Bash Record the two YAML follow-up decisions in the pool C audit
Giờ soạn hai brief bảng lớp theo brief bảng lớp của pool A, chạy song song:
Write /home/hg/source/software-testing/week06/apis/pool-b/agent-runs/04_classes_brief.md
Write /home/hg/source/software-testing/week06/apis/pool-c/agent-runs/04_classes_brief.md
Agent Pool B class table
Agent Pool C class table
Hai sub-agent bảng lớp đang chạy. Trong lúc chờ, mình soạn brief sửa câu chữ yaml của [C], sẽ chạy ngay khi bảng lớp C xong:
Write /home/hg/source/software-testing/week06/apis/pool-c/agent-runs/05_openapi-wording_brief.md
Đọc nốt mục 14 của đề (quy định nộp bài) để trả lời câu hỏi chạy tay cho đủ:
Bash Read brief sections 14 and 15
Đã đủ dữ liệu để trả lời câu hỏi. Đang chờ hai sub-agent bảng lớp.
[C] bảng lớp đã xong. Báo cáo ghi "không có git repo trong week06", điều này sai: week06 là repo. Mình tự kiểm diff:
Bash Write pool C class run record, check tool calls, diff, columns
Bash Update pool C header, append review, commit the class table
Agent Pool C reword PUT body x-source
[B] bảng lớp cũng đã xong. Kiểm phạm vi, quyền truy cập và số cột:
Bash Write pool B class run record, check tool calls, diff, cells
Bash Confirm the inserted rows sit inside section 1.2
Bash Update pool B header, append review, commit the class table
Bash Check the wording diff, parse, write the run record
Bash Commit the wording fix and link it in the audit decisions
Giờ cập nhật AI-02: thêm quyết định về mô hình vào #25/#26, thêm bản sửa câu chữ vào #24, và tạo #27 (lớp C), #28 (lớp B).
Bash Update AI-02 rows #24–#26 and add #27, #28
Cả hai pool đã tới điểm dừng tiếp theo: **bạn review bảng lớp tương đương và biên**.

## Đã làm

| Pool | Việc | Commit |
| --- | --- | --- |
| B, C | Ghi quyết định về mô hình vào `02_audit.md` §2 (B: Q1–Q18, C: Q1–Q23). Đầu file sinh giờ không còn marker mở nào của §1.1 | 3608656, d29bde6 |
| [C] | Quyết định về yaml: giữ `Product` / `Category`; sub-agent sửa 3 câu `x-source` của `ProductUpdateInput` | a711e2f, 5c8a2d6, fb23771 |
| [C] | Bảng lớp §1.2: 55 lớp, biên `name` 0/1 và 255/256 (thêm một lớp 255 ký tự có dấu), biên `price` 0/1 | 03ed2a8 |
| [B] | Bảng lớp §1.2: 34 lớp. Không có biên vì không nguồn nào nêu giới hạn; `total_amount` ở mọi giá trị đều là lớp hợp lệ vì bị bỏ qua (Q1–Q2) | bc9b5e6 |
| | AI-02: cập nhật #24–#26, thêm #27 (C), #28 (B) | ea2f2d7 |

**Review của mình:**
- Diff chỉ nằm trong §1.2. Mọi dòng của bảng đủ 5 cột. Sub-agent chỉ mở file được phép, và các trích dẫn mình mở lại đều khớp.
- Báo cáo của [C] ghi sai "week06 không có git repo". Mình đã tự kiểm phạm vi bằng `git diff`.

## Cần bạn quyết định

**[B]** (§1.2, Open questions)

| # | Câu hỏi | Đề xuất |
| ---: | --- | --- |
| B-1 | Thêm 2 lớp token vào bước bảo mật: `Bearer ` rỗng, và token thiếu chữ `Bearer` | Thêm, vì rẻ và có nguồn ([API] §4 l. 112) |
| B-2 | Body có trường thừa (`"status": "delivered"`) | Bị bỏ qua; đơn mới vẫn ở trạng thái `pending` |
| B-3 | `shipping_address` chỉ toàn khoảng trắng | Coi là rỗng và bị từ chối, giống C Q7 |
| B-4, B-5 | 2 `[ASSUMPTION]`: lấy sản phẩm P1, P2 từ `GET /api/products` (nếu catalogue có dưới 2 sản phẩm thì admin tạo thêm); lớp có ký tự SQL viết ở bước bảo mật | Xác nhận |
| B-6 | Lớp "địa chỉ mặc định đã đặt" cố ý đi kèm body thiếu địa chỉ, để kiểm quy tắc "không lấy địa chỉ mặc định" (Q7). Đây là ngoại lệ có chủ đích của nguyên tắc mỗi case chỉ có một lỗi | Giữ, và ghi rõ mục đích trong cột Target của case |

**[C]** (§1.2, Open questions)

| # | Câu hỏi | Đề xuất |
| ---: | --- | --- |
| C-1 | Giá trị hợp lệ sát biên 0: `1` hay `0.01` | `1` (đơn vị đồng). Lớp `0.5` đã phủ khoảng giữa 0 và 1 |
| C-2 | `name` gửi dạng số | Từ chối, giống Q11 |
| C-3 | `description` / `imageUrl` gửi `null` hoặc dạng số | `null` chấp nhận như "không có giá trị"; dạng số bị từ chối |
| C-4 | Tên 1 ký tự không chứa được tiền tố duy nhất, nên tìm lại bằng `?search=` không ra | Đọc lại qua PUT lên một sản phẩm có tên duy nhất rồi `GET /api/products/:id`. Case POST với tên 1 ký tự chỉ kiểm status |
| C-5 | `[ASSUMPTION]` không có sản phẩm nào mang id `999999999` | Xác nhận |

Tự kiểm: bước này không sinh case nên không chạy `check_cases.py`. **Gate: passed.** Đề xuất sửa skill: không có.

**Bước tiếp theo** sau khi bạn trả lời: ghi quyết định vào §2. Sau đó các lô domain case chạy liên tục, review từng lô, không dừng giữa chừng, tiếp đến trạng thái, bảo mật, schema và bảng độ phủ. Lần dừng kế tiếp là khi xong toàn bộ bước sinh case, hoặc sớm hơn nếu gặp `[BLOCKED]`.

---

## Phần bắt buộc bạn tự làm theo đề bài

Ở giai đoạn thiết kế hiện tại, **chưa có gì cần bạn chạy tay**. Những phần đề bài yêu cầu phải là của chính bạn:

**1. Ba thứ trợ giảng kiểm tra trực tiếp** ([ĐỀ] §11: "must not be AI-generated or fabricated"):

| Việc | Khi nào |
| --- | --- |
| Ảnh chụp console có header `X-Student-Id` do pre-request script in ra. Theo quyết định 08/12 là ảnh terminal của lần chạy Newman chính thức, lưu vào `evidence/x-student-id/` | Bước thực thi |
| Output Newman của **lần chạy chính thức**, hostname `localhost`. Đề chỉ yêu cầu output phải thật, nhưng dự án đã chốt bạn tự chạy lệnh `scripts/with_backend.sh -- skills/scripts/run_with_evidence.sh … --run-by human …`. Mình sẽ đưa đúng lệnh và gom bằng chứng | Bước thực thi, sau khi mình chạy thử |
| Sơ đồ bộ sinh test: bạn tự thiết kế và vẽ, công cụ nào cũng được nhưng không để AI sinh ([ĐỀ] §7) | Cuối bài |

**2. Nội dung bạn phải tự quyết hoặc tự viết** (không phải chạy tay):
- Xác nhận nhãn audit (§6.2).
- **Tối thiểu 5 case mỗi API kèm lý do "vì sao AI bỏ sót"** (§6.3). Mình chỉ gợi ý các lỗ hổng độ phủ.
- Cột 5 của AI-02, bản viết lại AI Critique, điểm tự đánh giá.

**3. Những việc cần tài khoản hoặc màn hình của bạn:**
- Tính năng cloud của Postman (workspace, monitor, mock server) dùng tài khoản Postman của bạn (§6, "as many as you reasonably can").
- Ảnh chụp 2 lần chạy CI trên GitHub (§6, §14).
- Ảnh chụp trang Issues để nộp (§14). Mình soạn nội dung issue; bạn duyệt từng issue trước khi mình đăng.
- Vấn đáp (§13), và video demo nếu làm (§7, tùy chọn).

Đến bước nào cần bạn chạy tay, mình sẽ dừng và đưa lệnh cụ thể.
```

- **Used in:** `apis/pool-b/02_audit.md` §2, `apis/pool-c/02_audit.md` §2; `01_generation.md` §1.2 of both pools; `spec/eshop-openapi.yaml` (PUT body wording); AI-02 Artifact #24, #27, #28

---

## Prompt047 – Claude Code (claude-opus-5-5)

- **Prompt sent:** 00:04 09/12/2026
- **Output received:** 00:52 09/12/2026
- **Task / step:** Pools B, C – case sub-steps (domain batches, states, security, schema, coverage)
- **Purpose:** Report which human-owned items exist already; accept the class decisions and run all the case sub-steps of both pools
- **Prompt (verbatim):**

```text
các việc nào đã có rồi?
thực hiện các bước tiếp theo theo đề xuất của bạn
```

- **AI output (verbatim):**

```text
Mình kiểm tra trên repo những phần bạn tự làm đã có gì, rồi tiếp tục các bước.
Bash List evidence, generator, CI, Postman and bug folders
Bash Check generator, Postman features, CI report and issues status
Bash Check Postman feature evidence and CI report sections 2–3
Bash Check pool A audit status, extension count, AI-02 and critique status
Bash Read pool A first batch brief and generation file outline
Pool A có mục `## 0` do orchestrator viết: quy ước dùng chung cho mọi lô (mã status, Flag, Category, tài khoản). Mình đọc để soạn §0 tương ứng cho B và C:
Bash Read pool A conventions section 0 and its commit
Bash Inspect check_cases.py assertion and marker rules
Bash Read the assertion grammar and per-case checks
Đã nắm cách `check_cases.py` kiểm. Ghi quyết định về bảng lớp vào §2 của hai pool:
Bash Record class-table decisions for pools B and C, commit
Bash Write and commit section 0 conventions for pools B and C
Thư mục scratchpad đã bị xóa (có thể do dọn dẹp qua đêm), nên lệnh trên không ghi được gì. Mình tạo lại thư mục rồi chạy lại:
Bash Recreate the scratchpad pool folders
Write /tmp/claude-1000/s/535116457231/scratchpad/pool-b/s0.md
Write /tmp/claude-1000/s/535116457231/scratchpad/pool-c/s0.md
Bash Insert and commit section 0 for pools B and C
Write /home/hg/source/software-testing/week06/apis/pool-b/agent-runs/05_batch-1.3.a_brief.md
Write /home/hg/source/software-testing/week06/apis/pool-c/agent-runs/06_batch-1.3.a_brief.md
Agent Pool B batch 1.3.a
Agent Pool C batch 1.3.a
Hai lô đầu đang chạy. Trong lúc chờ, mình đọc brief các bước trạng thái, bảo mật và schema của pool A để soạn sẵn cho B và C:
Bash Read the scope parts of pool A state and security briefs
Bash Read the scope of pool A schema and coverage brief
Đã có đủ mẫu cho các bước sau. Đang chờ lô 1.3.a của hai pool.
[B] lô 1.3.a xong (B-001..B-013). Mình chạy lại phần tự kiểm và đọc các case:
Bash Re-run check on B-001..B-013 and view the cases
Bash Check the heading hunk and two sample cases' later columns
Đúng với §0. Commit lô [B] 1.3.a:
Bash Write run record, append review, commit pool B batch 1.3.a
Đã commit (fc9b9d1). Soạn brief lô [B] 1.3.b và chạy:
Bash Write the pool B batch 1.3.b brief from the 1.3.a brief
Agent Pool B batch 1.3.b
[C] lô 1.3.a xong (C-001..C-011, 1 vòng sửa). Mình chạy lại phần kiểm và xem assertion `body length == 2` của C-011:
Bash Re-run check on C-001..C-011 and view three cases
Bash Write run record, append review, commit pool C batch 1.3.a
Bash Generate the pool C batch 1.3.b brief from the 1.3.a brief
Bash Print the pool C batch 1.3.b brief body
Agent Pool C batch 1.3.b
Đang chạy: [B] lô 1.3.b và [C] lô 1.3.b.
[B] lô 1.3.b xong (B-014..B-020). Chạy lại phần kiểm và kiểm phạm vi diff:
Bash Re-run check on B-014..B-020 and view B-018, B-019
Commit lô [B] 1.3.b:
Bash Write run record, append review, commit pool B batch 1.3.b
[C] lô 1.3.b xong (C-012..C-025). Mình chạy lại phần kiểm, commit, rồi khởi chạy cùng lúc [B] chuyển trạng thái và [C] lô 1.3.c:
Bash Re-run check on C-012..C-025, view two cases, write run record
Bash Commit pool C batch 1.3.b and generate the 1.3.c brief
Brief chuyển trạng thái của [B], soạn theo brief bước trạng thái của pool A:
Write /home/hg/source/software-testing/week06/apis/pool-b/agent-runs/07_states_brief.md
Bash Show the What-to-write part of the C 1.3.c brief
Agent Pool B state transitions
Agent Pool C batch 1.3.c
Đang chạy: [B] chuyển trạng thái (B-021…) và [C] lô 1.3.c (C-026…).
[C] lô 1.3.c xong (C-026..C-035), phát sinh 1 `[NEEDS_CONFIRMATION]` ở C-035 để bạn quyết ở điểm dừng. PUT có nhiều lớp hơn mình tính, nên tách lại thành 1.3.d `name`, 1.3.e `price` + `category_id`, 1.3.f các trường còn lại + thiếu trường, 1.3.g path `id` / trạng thái. Kiểm lại, commit, rồi chạy 1.3.d:
Bash Re-run check on C-026..C-035, view C-035, write run record
Bash Commit pool C batch 1.3.c and generate the 1.3.d brief
Agent Pool C batch 1.3.d
[B] chuyển trạng thái xong (B-021..B-024, kèm bảng trạng thái). Kiểm lại rồi commit:
Bash Re-run check on B-021..B-024, check scope, write run record
Bash Append review and commit pool B state transitions
Đã commit (62633f1). Tiếp theo là bước bảo mật của [B], bắt đầu từ B-025. Soạn brief theo mẫu bảo mật của pool A:
Write /home/hg/source/software-testing/week06/apis/pool-b/agent-runs/08_security_brief.md
Agent Pool B security cases
Đang chạy: [B] bảo mật (B-025…) và [C] lô 1.3.d PUT `name` (C-036…).
[C] lô 1.3.d xong (C-036..C-045). Kiểm lại, commit, rồi chạy 1.3.e (PUT `price` + `category_id`):
Bash Re-run check on C-036..C-045, view two cases, write run record
Bash Commit pool C batch 1.3.d and generate the 1.3.e brief
Agent Pool C batch 1.3.e
Đang chạy: [B] bảo mật và [C] lô 1.3.e (C-046…).
[C] lô 1.3.e xong (C-046..C-057). Sub-agent chỉ ra một lỗ hổng độ phủ thật: PUT luôn gửi đúng `<category id>` mà sản phẩm setup đang có, nên không case nào kiểm việc **đổi danh mục**. Mình ghi lại để bạn xử lý ở bước audit hoặc thêm case. Commit, rồi chạy 1.3.f:
Bash Review and commit pool C batch 1.3.e, generate the 1.3.f brief
Agent Pool C batch 1.3.f
Bash Re-run check on B-025..B-037, view B-032/B-033, write run record
Bash Append review and commit pool B security cases
Brief bước cuối của [B]: schema, lỗi và độ phủ, với lần kiểm cuối không dùng `--partial`:
Write /home/hg/source/software-testing/week06/apis/pool-b/agent-runs/09_schema-coverage_brief.md
Agent Pool B schema and coverage
Đang chạy: [B] schema + độ phủ (B-038…) và [C] lô 1.3.f (C-058…).
[C] lô 1.3.f xong (C-058..C-070). C-066 có thêm 1 marker mới, hợp lý: khi bỏ trường `name`, mọi giá trị còn lại đều trùng với sản phẩm setup, nên read-back không phân biệt được PUT có được áp dụng hay không. Kiểm lại, commit, rồi chạy lô cuối 1.3.g (path `id` và trạng thái sản phẩm của PUT/DELETE):
Bash Review and commit pool C batch 1.3.f, generate the 1.3.g brief
Agent Pool C batch 1.3.g
Trong lúc chờ, mình soạn sẵn brief chuyển trạng thái cho [C] (vòng đời sản phẩm: tạo → sửa → xóa → thao tác trên id đã xóa):
Bash Draft the pool C state-transition brief template from pool B's
Bash Redraft the pool C state-transition brief template
Bản mẫu brief trạng thái của C đã sẵn. Đang chờ [B] schema + độ phủ và [C] lô 1.3.g.
[B] đã xong toàn bộ bước sinh case: **41 case (B-001..B-041)**, lần kiểm cuối không dùng `--partial` cho 0 lỗi. Mình chạy lại lần kiểm cuối, đếm marker để điền phần đầu file, rồi commit:
Bash Re-run the final check of pool B and count case markers
Bash Update pool B header, review and commit the final sub-step
**[B] đã tới điểm dừng** (xong toàn bộ bước sinh case: 41 case, commit 0a967ae). Theo yêu cầu của bạn, [C] tiếp tục chạy tới điểm dừng của nó rồi mình mới báo chung. Đang chờ [C] lô 1.3.g.
[C] lô 1.3.g xong (C-071..C-081). Lỗi ở vòng sửa 1 là **lỗi của mình**: brief và chính §0 đều viết `?search=<setup name>`, mà placeholder này có khoảng trắng làm hỏng dạng assertion. Pool A đã có tiền lệ cho trường hợp này: thêm ghi chú vào §0 kèm ngày. Mình làm tương tự, đồng thời sửa mẫu brief. Trước tiên kiểm lại và commit lô này:
Bash Review and commit pool C batch 1.3.g
Thêm ghi chú vào §0 của C, rồi chạy bước chuyển trạng thái của C (bắt đầu từ C-082):
Bash Add the section 0 note, commit, and write the pool C states brief
Bash Print the pool C states brief body
Agent Pool C state transitions
Trong lúc [C] chạy, mình chuẩn bị dòng AI-02 cho phần sinh case của [B]. Xem pool A ghi các lô case vào AI-02 theo cách nào:
Bash List AI-02 artifact titles for pool A batches
Pool A ghi mỗi bước sinh một dòng. Mình thêm 4 dòng cho [B] (bước 3/6 đến 6/6) và ghi quyết định về bảng lớp vào #27/#28:
Bash Add AI-02 rows #29–#32 for pool B and record class decisions
Bash Draft pool C security brief templates for parts 3.a and 3.b
Mẫu brief bảo mật 3.a và 3.b của [C] đã sẵn. Đang chờ [C] chuyển trạng thái.
[C] chuyển trạng thái xong (C-082..C-087), kèm 1 `[NEEDS_CONFIRMATION]` mới: id của sản phẩm đã xóa có được dùng lại không. Có một lệch quyền truy cập cần ghi lại: sub-agent đã grep log kiểm và mã nguồn `check_cases.py`, cả hai nằm ngoài danh sách brief. Đây không phải tài liệu kiểm thử hay code hệ thống nên không ảnh hưởng tính hộp đen, nhưng vẫn là lệch so với brief. Kiểm lại, commit, rồi chạy bảo mật 3.a:
Bash Review and commit pool C states, write the security 3.a brief
Để tránh lặp lại lệch vừa rồi, mình bổ sung vào brief câu "không mở các log kiểm cũ, không đọc mã nguồn script", rồi chạy:
Bash Add the no-logs, no-script-source rule to the 3.a brief
Agent Pool C security 3.a auth matrix
Đang chạy: [C] bảo mật 3.a (ma trận xác thực, C-088…).
[C] bảo mật 3.a xong (C-088..C-102, ma trận 3 endpoint × 5 lớp token). Sub-agent tự báo một lệnh của nó đã định tìm trong log cũ nhưng bị chặn quyền, không đọc được gì. Kiểm lại, commit, rồi chạy 3.b:
Bash Review and commit pool C security 3.a, write the 3.b brief
Bash Print the pool C security 3.b brief body
Agent Pool C security 3.b other kinds
Trong lúc chờ, mình soạn sẵn brief schema + độ phủ cho [C], dựa trên brief của B:
Bash Draft the pool C schema and coverage brief template
Mẫu đã sẵn. Đang chờ [C] bảo mật 3.b.
[C] bảo mật 3.b xong (C-103..C-114). Sub-agent tự báo một lần thử đếm chuỗi trong log cũ và bị chặn. Có một điểm cần lưu ý: C-104 và C-106 có ký tự `;` nằm trong chuỗi JSON, trong khi định dạng Request data dùng `;` để ngăn các phần. Mình kiểm xem script dựng workbook có tách sai không:
Bash Re-run check on C-103..C-114 and look for Request-data splitting on semicolons
Bash Review and commit pool C security 3.b, write the schema brief
Agent Pool C schema and coverage
Đang chạy bước cuối của [C]: schema, lỗi và độ phủ (C-115…). Đây là sub-agent cuối cùng trước điểm dừng chung của hai pool.
[C] đã xong toàn bộ bước sinh case: **124 case (C-001..C-124)**, lần kiểm cuối 0 lỗi. Chạy lại lần kiểm cuối, đếm marker, điền phần đầu file:
Bash Re-run the final check of pool C and list open markers
Bash Update pool C header, review and commit the final sub-step
Cả hai pool đã ở điểm dừng. Theo CLAUDE.md, workbook phải dựng lại sau mỗi lần case thay đổi, từ các file đã commit, gồm cả ba pool:
Bash Rebuild the test case workbook with pools A, B and C
Bash Commit and push the rebuilt workbook
Workbook đã dựng lại (62aedfb): A 75 / B 41 / C 124 case. Thêm các dòng AI-02 cho [C]:
Bash Add AI-02 rows #33–#36 for pool C, commit and push
Mọi thứ đã commit và push. Mình kiểm thêm hai mục cho câu hỏi "việc nào đã có rồi":
Bash Count empty AI-02 student cells, check self-assessment and critique
Cả hai pool đã tới điểm dừng: **xong toàn bộ bước sinh case, chờ bạn review**. [B] xong trước, [C] chạy tiếp tới điểm dừng của nó đúng như bạn dặn.

## Những việc bạn phải tự làm: đã có gì

| Việc | Trạng thái |
| --- | --- |
| Ảnh console `X-Student-Id` ([ĐỀ] §11) | **Có**: `evidence/x-student-id/newman-console-x-student-id.png` |
| Output Newman lần chạy chính thức | **Pool A có** (`evidence/runs/20261208-1357_official-pool-a-*`, run by human). B, C chưa tới bước này |
| Sơ đồ bộ sinh test ([ĐỀ] §7) | **Chưa**: `generator/DESIGN.md` còn toàn TBD, chưa có `diagram.png` |
| Xác nhận nhãn audit | **Pool A đã xác nhận** (63 VALID / 6 INCOMPLETE). B, C chưa tới bước audit |
| ≥ 5 case tự thêm + lý do AI bỏ sót | **Pool A có 6 case**. B, C chưa |
| Cột 5 của AI-02 | Còn **26 ô** "[SV điền]" |
| AI Critique, điểm tự đánh giá README | **Chưa**: critique mới có khung, bảng tự đánh giá còn trống |
| Postman cloud (workspace, monitor, mock) | **Chưa** có bằng chứng (`postman/POSTMAN_FEATURES.md` và `evidence/postman/` đều trống) |
| Ảnh 2 lần chạy CI | **Chưa**: `ci/screenshots/` trống, để sau khi xong B và C |
| Ảnh trang Issues để nộp | **Chưa**. Đã có 6 ảnh bug gắn vào issue #1–#6 |

## Kết quả lượt này

| | [B] FR-08 | [C] FR-15 |
| --- | --- | --- |
| Quyết định về bảng lớp đã ghi | 17224d6 | 56e74fd |
| §0 quy ước chung do điều phối viết | 09a3008 | 225a929, 6470185 |
| Case domain | B-001..B-020 (2 lô) | C-001..C-081 (7 lô) |
| Chuyển trạng thái | B-021..B-024 | C-082..C-087 |
| Bảo mật | B-025..B-037 | C-088..C-114 (3.a ma trận xác thực, 3.b các loại còn lại) |
| Lỗi + độ phủ | B-038..B-041 | C-115..C-124 |
| **Tổng** | **41 case**, kiểm cuối 0 lỗi | **124 case**, kiểm cuối 0 lỗi |

- Workbook đã dựng lại với 3 pool (62aedfb).
- AI-02 thêm #29–#36.
- Mỗi lô có brief, run record và bảng review. Mình chạy lại phần tự kiểm của từng lô, và kết quả luôn khớp với log.

**Các điểm review cần biết:**
- **Lỗi của mình:** §0 của C và brief viết `?search=<setup name>`, placeholder có khoảng trắng nên gây vòng sửa ở lô 1.3.a và 1.3.g. Mình đã thêm ghi chú có ngày vào §0 (như pool A từng làm) và sửa các brief sau.
- **Truy cập ngoài brief:** 1 sub-agent đã grep log kiểm và mã `check_cases.py`. 3 sub-agent khác thử đọc log cũ nhưng bị hệ thống quyền chặn. Không ai mở code hệ thống, `spec/` hay pool khác, nên tính hộp đen vẫn giữ. Từ đó mình thêm quy tắc cấm vào brief.

## Cần bạn quyết định

Phần sinh case đã khóa, nên câu trả lời sẽ ghi vào `02_audit.md` §2 và áp dụng ở bước audit. Trả lời "đồng ý hết" hoặc nêu số dòng muốn đổi.

| # | Pool | Câu hỏi (case) | Đề xuất |
| ---: | --- | --- | --- |
| 1 | B, C | Lấy token hết hạn thế nào (B-028; C-091, C-096, C-101) | Để tới bước audit, khi được đọc code, như đã quyết ở Q11/Q16 |
| 2 | B, C | API có được từ chối HTML/script trong `shipping_address` (B-037) hoặc trong `name`/`description` (C-107, C-108) | Chấp nhận và lưu nguyên văn, `2xx`; việc escape là quy tắc của UI (SEC-04) |
| 3 | B, C | Body JSON gửi kèm `Content-Type: text/plain` hoặc không có header này (B-041; C-119, C-124) | Từ chối với `4xx` |
| 4 | C | Đọc lại để kiểm trường `id` thừa không được lưu (C-035, C-065), dù trường `id` không có trong Q2 | Giữ dòng kiểm này |
| 5 | C | C-066 bỏ trường `name`, nên mọi giá trị gửi đi trùng với sản phẩm setup | Sửa ở bước audit: gửi `description` khác (`… desc2 …`) |
| 6 | C | Id của sản phẩm đã xóa có được cấp lại cho sản phẩm mới không (C-086, C-087) | Không bao giờ dùng lại, trả `404` |
| 7 | C | PUT với body không phải object JSON: mảng, chuỗi, rỗng (C-121..C-123) | Từ chối với `400` |

Ngoài ra còn §1.1 Q6 (PUT sửa toàn phần hay một phần) mà bạn đã chủ động để mở, trên C-066..C-070.

**Gợi ý độ phủ cho phần ≥ 5 case bạn tự thêm** (chỉ là gợi ý, case là của bạn):
- [C] Chưa có case PUT nào **đổi danh mục**, vì §0 chỉ định nghĩa 1 id danh mục.
- [B] Các trạng thái FR-10 sau `pending` không do API checkout thực hiện, nên không có case.

**Chuyển sang bước tự động hóa:**
- B-019 và B-033 có dòng read-back dùng token của user khác, mà dạng assertion không ghi được token.
- C-104 và C-106 có dấu `;` nằm trong body JSON. Script không tách sai, nhưng request phải dựng body từ nguyên ô.

## Đề xuất sửa skill (áp dụng khi bạn duyệt)

| Lỗi đã xảy ra | Quy tắc đã để lọt | Sửa nhỏ nhất |
| --- | --- | --- |
| Placeholder có khoảng trắng trong path của read-back gây lỗi ở C 1.3.a và 1.3.g | `api-test-design` › Case format: không có quy tắc nào về placeholder | Thêm 1 câu: "A placeholder inside a read-back path has no space (`<name>`); say in Target what it stands for" |
| B-019, B-033: read-back cần token của user khác nhưng không ghi được | Các dạng assertion của Case format không có chỗ cho token | Thêm dạng `read-back (<who> token): METHOD /path → …` vào skill và vào regex của `check_cases.py` |

## Bước tiếp theo
Audit pool B và C, chạy song song. Từ bước này sub-agent được đọc `code-facts.md` và code để hiểu precondition. Sub-agent sẽ đề xuất nhãn VALID / INVALID / INCOMPLETE kèm bản sửa, áp dụng các quyết định ở trên. Sau đó dừng để bạn xác nhận nhãn.

Prompt log của phiên này mình sẽ ghi khi kết thúc phiên.
```

- **Used in:** `01_generation.md` §0–§5 of both pools (B-001..B-041, C-001..C-124); `test-cases/HW06_Test_Cases.xlsx`; AI-02 Artifact #27–#36

---

## Prompt048 – Claude Code (claude-opus-5-5)

- **Prompt sent:** 00:58 09/12/2026
- **Output received:** 01:22 09/12/2026
- **Task / step:** Pools B, C – audit of the generated cases; two skill fixes
- **Purpose:** Accept the decisions on the open case markers and the skill proposals, then propose audit labels for both pools
- **Prompt (verbatim):**

```text
tiếp tục theo các đề xuất của bạn
```

- **AI output (verbatim):**

```text
Bash Look up JWT lifetime and secret in code facts and server code
Bash Show code-facts.md structure and the token check code
Bash Record JWT code facts and the case-marker decisions of pools B and C
Giờ sửa skill. Trước tiên mình tìm những chỗ đang dùng dạng `read-back:` để sửa cho đồng bộ:
Bash Find read-back form usages in skills and scripts
Bash Read the read-back rows of both skills and the VI copy
Sửa 1: quy tắc placeholder trong path của read-back (cập nhật cả bản đọc tiếng Việt, bản này chỉ nằm trên máy và không commit):
Bash Add the placeholder rule to the skill and its VI copy, commit
Sửa 2: dạng `read-back (<who> token): …`, cập nhật ở SKILL của hai skill và ở regex của `check_cases.py`, có chạy thử:
Bash Add the read-back token form to skills and checker, test it
Regex nhận đúng dạng mới, từ chối dạng sai, và cả ba pool vẫn 0 lỗi như trước. Cập nhật bản đọc tiếng Việt của skill automation rồi commit:
Bash Find the read-back sentence in the automation VI copy
Bash Update the automation VI copy and commit the read-back token form
Hai lần sửa skill đã commit (a09f19c, 4e12183). Thêm dòng AI-02 cho lần sửa skill này:
Bash Add the AI-02 skill-change row and commit
Bash Write the audit brief generator and the first audit briefs of B and C
Bash Fix the workbook command replacement in the audit brief generator
Bash Generate the first audit briefs of B and C and print B's
Bash Fix the date replacement and regenerate the audit briefs
Bash Print the scope and binding part of the C audit brief
Brief đã đúng. Lấy nguyên văn phần thân hai brief để khởi chạy:
Bash Diff the two audit brief bodies
Agent Pool B audit batch 1
Agent Pool C audit batch 1
Đang chạy: [B] audit lô 1 (B-001..B-020) và [C] audit lô 1 (C-001..C-025). Sau đó còn [B] 1 lô và [C] 4 lô, rồi dừng để bạn xác nhận nhãn.
[C] audit lô 1 xong (24 VALID, 1 INCOMPLETE ở C-001: thiếu read-back cho `description` / `imageUrl`). Kiểm lại, commit, rồi chạy lô 2:
Bash Re-check C audit batch 1, check diff scope, write run record
Bash Spot-check three C audit rows
Các lý do trích nguồn đúng. Commit, rồi chạy [C] audit lô 2 (C-026..C-050):
Bash Commit C audit batch 1 and generate the batch 2 brief
Agent Pool C audit batch 2
Bash Locate cart, checkout, order handlers and table schemas
Bash Read the cart, checkout and order handlers
Bash Read the product and category GET handlers
Bash Record read-back shapes in code facts and resolve Q9, Q10 in pool B
Lệnh dừng ở `git pull` vì lô audit 1 của B chưa commit, nên chưa có gì bị ghi. Mình commit lô B trước (kèm review), rồi chạy lại phần ghi `code-facts` và §2:
Bash Review and commit pool B audit batch 1
Bash Record read-back shapes and resolve Q9, Q10 for pool B, commit
Ghi xong (401e219, dbd092e). Chạy [B] audit lô 2 (B-021..B-041):
Bash Generate the pool B audit batch 2 brief with the read-back shape points
Agent Pool B audit batch 2
Đang chạy: [B] audit lô 2 (B-021..B-041) và [C] audit lô 2 (C-026..C-050).
[C] audit lô 2 xong (24 VALID, 1 INCOMPLETE ở C-035 theo quyết định 09/12). Kiểm lại, commit, rồi chạy lô 3 (C-051..C-075):
Bash Review and commit C audit batch 2, generate batch 3 brief
Agent Pool C audit batch 3
Đang chạy: [B] audit lô 2 và [C] audit lô 3 (C-051..C-075).
[C] audit lô 3 xong (18 VALID, 7 INCOMPLETE). Lý do INCOMPLETE hợp lý: C-065 và C-066 sửa theo quyết định 09/12; C-071..C-073 dùng path id sai dạng nhưng read-back không chứng minh được giá trị gửi đi không bị lưu vào đâu. Commit, rồi chạy lô 4:
Bash Review and commit C audit batch 3, generate batch 4 brief
Bash Final check of pool B with corrections, update audit counts
Bash Review and commit pool B audit batch 2
**[B] đã tới điểm dừng: audit xong, chờ bạn xác nhận nhãn.** [C] chạy tiếp lô 4 (C-076..C-100):
Agent Pool C audit batch 4
Trong lúc chờ, mình soạn sẵn brief lô 5 của C và thêm dòng AI-02 cho phần audit của B:
Bash Generate C audit batch 5 brief, add AI-02 row for the pool B audit
Đang chạy: [C] audit lô 4 (C-076..C-100). Brief lô 5 đã sẵn.
[C] audit lô 4 xong (20 VALID, 5 INCOMPLETE). Có một điểm không nhất quán để bạn quyết: PUT với path id sai dạng (C-071..C-073) bị gắn INCOMPLETE vì read-back yếu, nhưng DELETE cùng loại (C-077..C-079) lại là VALID. Sub-agent lập luận rằng DELETE không gửi dữ liệu nào để tìm lại. Commit, rồi chạy lô cuối:
Bash Review and commit C audit batch 4
Agent Pool C audit batch 5
Đang chạy lô audit cuối của [C] (C-101..C-124). Xong lô này cả hai pool sẽ cùng ở điểm dừng xác nhận nhãn.
[C] audit lô cuối xong (16 VALID, 8 INCOMPLETE). Sub-agent tự báo một lệnh grep sang file audit của pool khác và đã bị chặn. Kiểm cả pool C sau khi áp mọi bản sửa, cập nhật bảng đếm, rồi commit:
Bash Final check of pool C with corrections, update audit counts
Bash Commit C audit batch 5, rebuild and commit the workbook
Thêm dòng AI-02 cho phần audit của C:
Bash Add AI-02 row #38 for the pool C audit and commit
Cả hai pool đã tới điểm dừng: **audit xong, chờ bạn xác nhận nhãn**.

## Kết quả

| | [B] FR-08 | [C] FR-15 |
| --- | --- | --- |
| Quyết định về marker mở đã ghi | 961adc4 | 96f3693 |
| Các lô audit | 2 lô (7ff10b6, 429e0cd) | 5 lô (241fd78 … 7da385f) |
| **Nhãn đề xuất** | **29 VALID / 0 INVALID / 12 INCOMPLETE** | **104 VALID / 0 INVALID / 20 INCOMPLETE** |
| Kiểm cả pool sau khi áp mọi bản sửa | 41 case, 0 lỗi | 124 case, 0 lỗi |

Các commit khác trong lượt này:
- 2 sửa đổi skill (a09f19c, 4e12183).
- `code-facts.md`: JWT và dạng read-back (5f81985, 401e219).
- Workbook dựng lại (b7aabf0): không còn case nào chưa audit.
- AI-02: #S8, #37, #38.

**Điều phối đọc code** (từ bước audit được phép; chỉ dùng cho precondition và dạng read-back, không dùng làm oracle):
- JWT không có hạn và khóa ký nằm cứng trong code. Vì vậy token hết hạn phải tự ký với `exp` ở quá khứ.
- Giỏ hàng, danh sách đơn và danh sách sản phẩm đều trả về mảng; trường id của đơn hàng là `id`.

Khi đọc code, mình thấy nhiều chỗ nhiều khả năng sẽ fail khi chạy. Đây chưa phải kết quả và chưa phải bug, phải chạy thật mới kết luận:
- endpoint ghi sản phẩm không kiểm token;
- `GET /api/orders/:id` không kiểm token;
- checkout lưu `total_amount` do client gửi;
- giỏ hàng không bị xóa sau checkout;
- token sai trả `403` thay vì `401`.

**Lệch phạm vi:** 2 sub-agent mỗi con có 1 lệnh định chạm ra ngoài phạm vi (log cũ, file audit của pool khác) và đã bị hệ thống quyền chặn. Không có gì bị đọc.

## Cần bạn quyết định

Trả lời "đồng ý hết" hoặc nêu số dòng muốn đổi:

| # | Pool | Điểm | Đề xuất |
| ---: | --- | --- | --- |
| 1 | B | Xác nhận 41 nhãn. INCOMPLETE: B-019, B-025..B-029, B-031..B-034, B-037, B-041 | Xác nhận |
| 2 | B | Sub-agent tự áp dụng dạng `read-back (buyer token): …` cho B-025..B-029 (case gửi token thiếu hoặc sai, nên read-back phải dùng token của buyer) và `(other user's token)` cho B-034. §2 không có quyết định riêng cho các case này | Chấp nhận, đúng tinh thần của skill vừa sửa |
| 3 | B | B-031 (token admin): read-back cũ không thể fail vì admin có thể đã có đơn từ trước. Bản sửa yêu cầu `<cart total>` khác mọi đơn cũ của admin | Chấp nhận |
| 4 | C | Xác nhận 124 nhãn. INCOMPLETE: C-001, C-035, C-065, C-066, C-071..C-073, C-084, C-086, C-087, C-091, C-096, C-101, C-107, C-108, C-119, C-121..C-124 | Xác nhận |
| 5 | C | C-071..C-073 (PUT, id sai dạng) là INCOMPLETE vì read-back yếu, nhưng C-077..C-079 (DELETE, id sai dạng) là VALID | Giữ như vậy: DELETE không gửi giá trị nào để tìm lại, nên kiểm sản phẩm setup vẫn còn là đủ |
| 6 | B, C | Kết quả "không lộ `password` / `token`" (B-035, C-109..C-111) chỉ dựa trên [OWASP-API] API3 | Giữ, kèm `[ASSUMPTION]` |
| 7 | B, C | **Bảng mã lỗi của §0** (400 / 401 / 403 / 404 theo [SLIDE] tr. 24, tr. 17), tương tự quyết định đã chốt ở pool A | Chấp nhận như đã viết. Case nào chỉ fail vì mã giả định sẽ được ghi là chỗ trống của đặc tả, không phải bug |
| 8 | B, C | `no internal detail` chỉ dựa trên [OWASP-API] API8 (quy ước của §0, giống pool A) | Giữ |

## Bước tiếp theo: mở rộng
Phần này là của bạn ([ĐỀ] §6.3): **≥ 5 case mỗi pool, kèm lý do "vì sao AI bỏ sót"**. Như pool A (#13), mình sẽ cho 1 sub-agent mỗi pool liệt kê **gợi ý lỗ hổng độ phủ** vào `apis/pool-<x>/03_extension.md`. Những gợi ý đã biết:
- [C] Chưa có case PUT nào đổi danh mục.
- [C] Chưa có case xóa sản phẩm đang nằm trong giỏ hoặc trong đơn hàng.
- [B] Các trạng thái FR-10 sau `pending` không có case, vì không do API checkout thực hiện.

Sau đó bạn tự viết hoặc chọn case, mình định dạng và chạy kiểm.

Prompt log của phiên này mình vẫn để ghi lúc kết thúc phiên.
```

- **Used in:** `apis/pool-b/02_audit.md`, `apis/pool-c/02_audit.md` §1, §2; `code-facts.md`; `skills/api-test-design/SKILL.md`, `check_cases.py`, `skills/api-test-automation/SKILL.md`; AI-02 Artifact #S8, #37, #38

---

## Prompt049 – Claude Code (claude-opus-5-5)

- **Prompt sent:** 01:23 09/12/2026
- **Output received:** 01:23 09/12/2026
- **Task / step:** Pools B, C – Extend: which files to read for the added cases
- **Purpose:** Ask which files to check before writing the five added cases, as cases were already given for pool A
- **Prompt (verbatim):**

```text
file nào cần tôi check để đưa ra 5 casse? tôi đã đưa ra 5 case trước đó rồi mà
```

- **AI output (verbatim):**

```text
Mình kiểm xem các case tự thêm hiện nằm ở đâu, và B/C đã có case nào chưa:
Bash Count extension cases per pool and show their history
5 case bạn đưa trước đó (A-070..A-075, bạn viết 6 case) chỉ tính cho **pool A**. [ĐỀ] §6 yêu cầu pipeline cho **từng API** ("For each of your three selected APIs… Add at least five test cases of your own"), nên B và C mỗi pool cần ≥ 5 case riêng. Hiện `apis/pool-b/03_extension.md` và `apis/pool-c/03_extension.md` đều chưa có case nào.

**Các file nên xem để chọn case cho mỗi pool:**

| Xem gì | File | Để làm gì |
| --- | --- | --- |
| Chỗ còn trống trong độ phủ | `apis/pool-<x>/01_generation.md` §5.1 (checklist theo endpoint) và §5.2 (độ phủ mô hình) | Thấy dòng nào chỉ có N/A hoặc phủ mỏng |
| Những gì đã chốt | `apis/pool-<x>/02_audit.md` §2 | Tránh viết case trái với quyết định đã có |
| Những gì AI đã viết | `apis/pool-<x>/01_generation.md` §1.3–§4 (mỗi lô có bảng đối chiếu ngắn) | Tránh trùng case |
| Yêu cầu gốc | B: [SRS] FR-07..FR-11, SEC-01..07; C: FR-12, FR-14, FR-15, SEC-01..07 | Tìm quy tắc AI bỏ sót, nhất là về bảo mật và chuyển trạng thái (§6.3 nhấn mạnh hai phần này) |

**Gợi ý đã có** (từ review và audit):
- [C] Chưa có case PUT nào **đổi danh mục**.
- [C] Chưa có case **xóa sản phẩm đang nằm trong giỏ hoặc trong đơn hàng**.
- [B] Các trạng thái FR-10 sau `pending` (hủy, xác nhận) không có case, vì không do API checkout thực hiện.

Bạn không cần viết đúng định dạng 12 cột. Như ở pool A, bạn chỉ cần mô tả mỗi case bằng lời và ghi lý do "vì sao AI bỏ sót" (prompt quality, model limitation, hay characteristic of the API); mình sẽ chuyển sang định dạng case, chạy kiểm rồi đưa bạn duyệt.

Nếu bạn muốn, mình có thể làm trước bước như pool A (a9ecb49): cho mỗi pool 1 sub-agent đọc §5 và liệt kê **gợi ý lỗ hổng độ phủ** vào `03_extension.md`. Khi đó bạn chỉ cần xem một chỗ là đủ.

8 điểm quyết định về audit ở tin trước vẫn đang chờ bạn trả lời.
```

- **Used in:** Answer in chat only (no file changed)

---

## Prompt050 – Claude Code (claude-opus-5-5)

- **Prompt sent:** 01:43 09/12/2026
- **Output received:** 01:49 09/12/2026
- **Task / step:** Pool B – Extend: the student's eight cases; submission note
- **Purpose:** Keep orchestration-rules.md out of the zip; check the student's pool B cases for duplicates and complete the extension file
- **Prompt (verbatim):**

```text
ghi chú là ko bỏ file orchestratiion-rules vào folder zip khi nộp bài
bổ sung các TC cho pool B mà có thể AI còn thiếu, hãy check lại và đảm bảo các TC mà tôi đưa ra bên dưới ko bị trùng với các TC đã có và có thể chỉnh sửa câu từ, chi tiết cho rõ ràng hơn nếu cần thiết; sau đó hoàn chỉnh file extension 
1. địa chỉ giao hàng có tiếng việt có dấu và định dạng địa chỉ thực tế (ví dụ "12/4A Lê Lợi, P. Bến Nghé, Q.1, TP.HCM"): kiểm tra đặt hàng thành công, lưu đúng tổng tiền và trạng thái pending, giỏ hàng được làm trống. Lý do AI bỏ sót: model limitation, AI chỉ dùng chuỗi mẫu ASCII đơn giản hoặc payload giả lập lỗi/injection.
2. địa chỉ giao hàng có khoảng trắng dư ở đầu/cuối quanh địa chỉ hợp lệ (ví dụ " 123 Le Loi, TP.HCM "): kiểm tra hành vi xử lý của hệ thống và đảm bảo không có lỗi nội bộ. Lý do AI bỏ sót: prompt quality / thói quen người dùng, B-013 chỉ kiểm chuỗi toàn dấu cách mà quên trường hợp copy-paste dính khoảng trắng hai đầu.
 3. trường total_amount truyền kiểu boolean (true hoặc false) hoặc số rất lớn: kiểm tra hệ thống vẫn bỏ qua giá trị client gửi lên, tính lại tổng tiền từ giỏ hàng và tạo đơn hợp lệ. Lý do AI bỏ sót: model limitation, mới kiểm sai kiểu với chuỗi "abc" ở B-005.
4. sau khi đã có 1 đơn hàng thành công và thêm lại sản phẩm vào giỏ, thực hiện một lần checkout không hợp lệ (ví dụ thiếu shipping_address): request bị từ chối, không tạo đơn mới, giỏ hàng hiện tại được giữ nguyên và đơn cũ vẫn giữ trạng thái pending. Lý do AI bỏ sót: đặc điểm luồng nghiệp vụ, các case chuỗi trạng thái hiện tại chưa ghép cặp trạng thái đã có đơn + có giỏ mới rồi gọi checkout lỗi.
5. người mua gọi GET /api/orders/:id với id của chính đơn hàng mình vừa đặt thành công: kiểm tra truy cập được đơn của bản thân với thông tin khớp đơn vừa tạo. Lý do AI bỏ sót: prompt quality, mới kiểm xem đơn của người khác (B-032) mà chưa có case đối xứng cho đơn của chính mình.
6. địa chỉ giao hàng chứa ký tự xuống dòng như "123 Le Loi\nTP.HCM": kiểm tra hành vi của hệ thống và đảm bảo không lộ lỗi nội bộ; nếu bị từ chối thì không tạo đơn và giữ nguyên giỏ hàng, nếu được chấp nhận thì tạo 1 đơn pending và làm trống giỏ hàng. Lý do AI bỏ sót: model limitation, AI chỉ thử chuỗi rỗng, toàn dấu cách, chuỗi SQLi/HTML mà quên ký tự điều khiển như xuống dòng trong địa chỉ thực tế.
7. sau khi gọi checkout thất bại vì giỏ hàng rỗng, người dùng thêm sản phẩm vào giỏ rồi gọi checkout lại hợp lệ: kiểm tra đặt hàng thành công, tạo 1 đơn pending với tổng tiền tính từ giỏ hàng và làm trống giỏ hàng sau khi đặt. Lý do AI bỏ sót: đặc điểm luồng nghiệp vụ, B-015 chỉ kiểm giỏ rỗng bị từ chối mà chưa có chuỗi nối tiếp thêm hàng vào giỏ rồi đặt lại thành công.
8. người mua đặt hàng thành công, sau đó kiểm tra danh sách đơn hàng của một người dùng khác: đảm bảo đơn hàng mới không xuất hiện ở danh sách đơn hàng của người dùng khác. Lý do AI bỏ sót: prompt quality, mới kiểm quyền đọc đơn qua id ở B-032 mà chưa kiểm chéo danh sách đơn hàng của người khác sau khi đặt hàng thành công
```

- **AI output (verbatim):**

```text
Mình làm hai việc:
1. Ghi chú loại `orchestration-rules.md` khỏi file zip nộp bài.
2. Đối chiếu 8 case của bạn với B-001..B-041, rồi giao sub-agent định dạng và chạy kiểm.

Trước hết xem quy tắc nộp bài đang được ghi ở đâu:
Bash Find where submission exclusions are written
Bash Record the zip exclusion in CLAUDE.md and PLAN.md, commit
Đã ghi vào `CLAUDE.md` và `PLAN.md` (8c9766d). Quy tắc này cũng thuộc nhóm "những gì không đưa vào zip" trong memory, nên mình cập nhật memory đó:
Bash Read the submission-exclusion memory
Edit /home/hg/.claude/projects/-home-hg-source-software-testing/memory/submission-excludes-vi-copies-and-materials.md
Bash Update the memory index line
Giờ đối chiếu 8 case với các case B đã có. Mình xem Target, Request data và Expected của những case có thể trùng, cùng cách pool A ghi case của bạn:
Bash Show pool B cases that may overlap the student's cases
Bash Show pool A extension format and how A-071 was decided
Write /home/hg/source/software-testing/week06/apis/pool-b/agent-runs/12_extension_brief.md
Bash Extract the brief body and confirm the checker reads extension cases
Agent Pool B format student's extension cases
Ghi chú về zip đã lưu (8c9766d, và memory). Sub-agent đang định dạng 9 case B-042..B-050 vào `apis/pool-b/03_extension.md`. Mình sẽ review và báo khi xong.
9 case B-042..B-050 đã viết xong. Báo cáo có ghi "`1e20` (2^53 − 1)", đây là sai: 2^53 − 1 ≈ 9.007 × 10^15, còn `1e20` lớn hơn nhiều. Mình kiểm câu chữ trong file và chạy lại phần kiểm:
Bash Re-check pool B final cases and inspect B-045 to B-047 wording
Bash Commit pool B extension, rebuild and commit the workbook
Bash Add AI-02 row #39 and commit
Đã hoàn chỉnh file extension của pool B và ghi lại chú ý về file zip.

## Ghi chú nộp bài
`orchestration-rules.md` **không đưa vào zip**, file vẫn giữ trong repo. Đã ghi vào `CLAUDE.md` và checklist trước khi nộp trong `PLAN.md` (8c9766d), và cập nhật memory để các bài sau cũng áp dụng.

## Kết quả đối chiếu trùng 8 case của bạn với B-001..B-041

| Case của bạn | Kết quả | ID |
| --- | --- | --- |
| 1. Địa chỉ tiếng Việt có dấu, định dạng thật | Không trùng: B-001 chỉ dùng ASCII | B-042 |
| 2. Khoảng trắng hai đầu địa chỉ | Không trùng: B-013 là địa chỉ chỉ toàn dấu cách | B-043 |
| 3. `total_amount` boolean hoặc số rất lớn | **Tách 2 case** vì có 2 lớp: 3a `true` (kiểu mới so với `"abc"` của B-005); 3b `1e20`, vượt khoảng số nguyên an toàn. Nếu chỉ là "số lớn" thông thường thì cùng lớp với B-002 | B-044, B-045 |
| 4. Đã có đơn + giỏ mới, rồi checkout lỗi | Không trùng: B-021, B-022, B-023 là các chuỗi khác | B-046 |
| 5. `GET /api/orders/:id` đơn của chính mình | Không trùng: đối xứng với B-032 | B-047 |
| 6. Xuống dòng trong địa chỉ | Không trùng | B-048 |
| 7. Giỏ rỗng bị từ chối → thêm hàng → đặt lại | Không trùng: B-015 và B-022 khác chuỗi | B-049 |
| 8. Danh sách đơn của người khác không chứa đơn mới | **Trùng một phần với B-033**: dòng read-back cuối của B-033 đã kiểm điều này, nhưng trong request có cài `user_id` giả. Giữ lại, ghi trong Target là trường hợp gốc không giả mạo | B-050 |

**Câu chữ đã chỉnh:**
- Target viết rõ bằng tiếng Anh, bắt đầu bằng "Student's case N:".
- "Lưu đúng tổng tiền" được ghi thành "tổng tính lại từ giỏ".
- Case 5 chỉ kiểm `total_amount` và `status`, theo quyết định Q9.
- Cột "Why the AI missed it" dịch sát lý do của bạn và giữ nguyên phân loại bạn chọn: model limitation / prompt quality / characteristic of the API (cho "đặc điểm luồng nghiệp vụ").

**Kiểm tra:** chạy kiểm cả pool B (case AI + bản sửa audit + case của bạn): **50 case, 0 lỗi**. Commit 925390b; workbook dựng lại (06fd010); AI-02 #39.

## Cần bạn chốt
Đây là 2 kết quả bạn để mở ("kiểm tra hành vi"); một case chỉ được có một kết quả mong đợi:

| Case | Lựa chọn | Đề xuất |
| --- | --- | --- |
| B-043 khoảng trắng hai đầu địa chỉ | a) chấp nhận, `2xx`, tạo 1 đơn `pending` / b) từ chối, `4xx` | **a**: sau khi bỏ khoảng trắng, địa chỉ vẫn không rỗng (Q7 chỉ yêu cầu không rỗng) |
| B-048 xuống dòng trong địa chỉ | a) chấp nhận, `2xx`, 1 đơn `pending`, giỏ trống / b) từ chối, `4xx`, không tạo đơn, giữ giỏ | **a**: không nguồn nào cấm ký tự xuống dòng |

8 điểm quyết định về nhãn audit ở tin trước (B 29/0/12, C 104/0/20, bảng mã lỗi §0, …) vẫn đang chờ bạn. Pool C cũng cần ≥ 5 case của bạn. Bạn gửi theo cách giống lần này là được, mình sẽ đối chiếu trùng và định dạng.
```

- **Used in:** `CLAUDE.md`, `PLAN.md` (zip note); `apis/pool-b/03_extension.md` B-042..B-050; AI-02 Artifact #39

---

## Prompt051 – Claude Code (claude-opus-5-5)

- **Prompt sent:** 01:51 09/12/2026
- **Output received:** 01:57 09/12/2026
- **Task / step:** Pool B decisions; pool C – Extend: the student's eight cases; what is left
- **Purpose:** Decide B-043 and B-048, check the student's pool C cases for duplicates, and ask what is left of the homework
- **Prompt (verbatim):**

```text
- phần chốt của mình cho 2 case của pool B là chọn đề xuất a cho cả hai TC
- tiếp tục trong lúc đó mình sẽ bổ sung các TC mà AI có thể bỏ sót trong pool C, tương tự với pool B, nếu có TC nào bị trùng lặp với nhau/ với các TC đã có trước đó hoặc ko phủ hợp bạn có thể hỏi ý kiến của mình đề xuất xóa TC hoặc chỉnh sửa gì đó; sau đó thì bổ sung vào docs để hoàn chỉnh tài liệu cho từng pool
1. Trường name chứa tiếng Việt có dấu tự nhiên kèm dấu ngoặc/đơn vị thực tế (ví dụ "Áo thun polo nam 240gsm (Bản giới hạn) ") trên POST /api/products: kiểm tra tạo sản phẩm thành công, đọc lại khớp name, price, category_id. Lý do AI bỏ sót: model limitation, ở C-010 AI chỉ tạo chuỗi đệm lặp ký tự 'ệ' thay vì tên sản phẩm tiếng Việt tự nhiên có dấu ngoặc và ký tự thực tế.
2. Trường name có khoảng trắng dư ở đầu và cuối quanh chuỗi tên hợp lệ (ví dụ " Áo sơ mi trắng  ") trên POST /api/products: kiểm tra hành vi xử lý của hệ thống và đảm bảo không có lỗi nội bộ. Lý do AI bỏ sót: prompt quality / thói quen người dùng, C-006 chỉ kiểm chuỗi toàn dấu cách mà quên trường hợp tên hợp lệ bị dính khoảng trắng hai đầu.
3. Trường price truyền kiểu boolean (true hoặc false) trên POST /api/products: yêu cầu bị từ chối, không lộ lỗi nội bộ và không lưu sản phẩm mới. Lý do AI bỏ sót: model limitation, ở C-018..C-020 AI mới kiểm price rỗng, "abc" và "100000" mà bỏ qua kiểu boolean.
4. Trường category_id truyền kiểu boolean (true) trên PUT /api/products/:id: yêu cầu bị từ chối, không lộ lỗi nội bộ và sản phẩm setup giữ nguyên tên ban đầu. Lý do AI bỏ sót: model limitation, ở C-054..C-057 AI mới kiểm category_id ngoài danh sách, null, "" và chuỗi số mà thiếu kiểu boolean.
5. Trường description hoặc imageUrl truyền kiểu boolean (true hoặc false) trên POST /api/products: yêu cầu bị từ chối, không lộ lỗi nội bộ và không lưu sản phẩm mới. Lý do AI bỏ sót: model limitation, C-029 và C-034 mới kiểm sai kiểu với số 12345 mà chưa kiểm kiểu boolean.
6. Chuỗi có ký tự xuống dòng (\n hoặc \r\n) trong name hoặc description trên POST /api/products: đảm bảo không lộ lỗi nội bộ; nếu bị từ chối thì không tạo sản phẩm mới, nếu được chấp nhận thì tạo thành công và lưu đúng giá trị. Lý do AI bỏ sót: model limitation, AI chỉ thử chuỗi rỗng, toàn dấu cách, chuỗi SQLi/HTML mà quên ký tự xuống dòng trong dữ liệu nhập thực tế.
7. Chuỗi thao tác thực tế của admin: tạo sản phẩm bằng POST, cập nhật lần 1 bằng PUT, cập nhật lần 2 bằng PUT, sau đó xóa bằng DELETE và kiểm tra đọc lại không còn sản phẩm đó. Lý do AI bỏ sót: đặc điểm luồng nghiệp vụ, các case hiện tại mới tách lẻ từng bước hoặc dừng ở create -> update -> update (C-082) hoặc update -> delete (C-084), chưa nối trọn chuỗi create -> update -> update -> delete.
8. Sau khi DELETE /api/products/:id thành công, gọi GET /api/products/:id với id sản phẩm vừa xóa: kiểm tra sản phẩm đã xóa không còn tồn tại (bổ sung cho kiểm tra search ở C-076). Lý do AI bỏ sót: prompt quality, C-076 mới kiểm tra đọc lại qua GET /api/products?search= mà chưa kiểm thêm GET /api/products/:id của id vừa xóa.
- mình nhận thấy TC cho các pool gần như đã được hoàn chỉnh và cũng đã được execute, còn việc nào để hoàn thành bài tập tuần này
```

- **AI output (verbatim):**

```text
Ghi nhận cả hai việc. Trước khi làm, mình xem lại `PLAN.md` để trả lời chính xác câu hỏi "còn việc gì".

Cần nói rõ một điểm: **mới chỉ pool A đã chạy test**. Pool B và C mới xong thiết kế và audit; chưa có request Postman nào và chưa chạy lần nào.
Bash List the PLAN.md checklist and sections
Trước tiên ghi quyết định của bạn cho B-043 và B-048: thêm dòng §2, bỏ marker trong case và trích quyết định vào Source, giống cách pool A đã làm (20622f0):
Bash Show the Source and Flag of B-043 and B-048
Bash Apply the B-043 and B-048 decisions, re-check, commit
Đã ghi quyết định cho B-043 và B-048 (4e839b4); pool B vẫn 50 case, 0 lỗi. Giờ đối chiếu 8 case của bạn cho pool C với các case có thể trùng:
Bash Show pool C cases that may overlap the student's cases
Bash Write the pool C extension brief from the pool B one
Còn sót chữ "cart" (mang từ brief của B sang) ở quy tắc chung. Sửa lại rồi chạy:
Bash Fix the leftover wording and print the brief parts
Bash Print the middle part of the C extension brief
Agent Pool C format student's cases 1-6
Mình đã ghi lựa chọn a cho B-043 và B-048 (4e839b4); pool B giờ đủ 50 case, kiểm 0 lỗi. Sub-agent đang định dạng 8 case của pool C (C-125..C-132), khi xong mình sẽ review rồi mới commit.

## Pool C: đối chiếu 8 case của bạn

| Case | Kết quả | Xử lý |
| --- | --- | --- |
| 1. Tên tiếng Việt tự nhiên, có ngoặc và đơn vị | Không trùng (C-010 chỉ là chuỗi đệm `ệ`) | Đã bỏ khoảng trắng cuối trong tên ví dụ, vì khoảng trắng đó thuộc lớp của case 2 và làm case có hai lỗi một lúc → C-125 |
| 2. Khoảng trắng hai đầu tên | Không trùng (C-006 là tên toàn dấu cách) | C-126. Kết quả còn mở, đề xuất **a: chấp nhận**, giống B-043 |
| 3. `price` boolean | Không trùng | C-127 |
| 4. `category_id` boolean trên PUT | Không trùng | C-128 |
| 5. `description` hoặc `imageUrl` boolean | 2 lớp nên tách | C-129, C-130 |
| 6. Xuống dòng trong `name` hoặc `description` | 2 lớp nên tách | C-131 (`\n`), C-132 (`\r\n`). Kết quả còn mở, đề xuất **a: chấp nhận**, giống B-048 |
| **7. Chuỗi POST → PUT → PUT → DELETE → đọc lại** | **Trùng gần hết.** C-082 đã có tạo → sửa → sửa; C-084 có tạo → sửa → xóa → đọc lại. Mọi chuyển trạng thái trong chuỗi đều đã có case; phần thêm vào chỉ là chuỗi dài hơn | **Cần bạn chọn:** a) bỏ case này *(đề xuất)*; b) giữ, ghi là kịch bản đầu-cuối của admin |
| **8. `GET /api/products/:id` sau khi xóa** | **Trùng request với C-076** (cùng lệnh DELETE). Skill quy định read-back kỳ vọng thất bại là một dòng kiểm của case gốc, không phải case riêng | **Cần bạn chọn:** a) không tính là case mới, mà thêm vào C-076 dòng kiểm `read-back: GET /api/products/:id → body.name absent` (sửa ở bước audit); b) giữ thành case riêng trên `GET /api/products/:id` với status `404` (giả định theo [SLIDE] tr. 24; đặc tả không có status cho id đã xóa) *(đề xuất, vì kiểm được cả status)* |

Bạn cũng xác nhận giúp lựa chọn a cho C-126, C-131, C-132. Dù bỏ case 7, pool C vẫn có 8–9 case của bạn, vượt mức tối thiểu 5.

## Việc còn lại của bài tuần này

Các pool **chưa execute hết**: chỉ pool A đã chạy (74 case, 6 bug, đã đăng issue #1–#6). B và C mới xong thiết kế + audit + mở rộng, chưa có request Postman và chưa chạy lần nào.

| # | Việc | Ai làm |
| ---: | --- | --- |
| 1 | Chốt các quyết định đang chờ: 8 điểm về nhãn audit B/C (tin trước), case 7 và 8 của C, lựa chọn a cho C-126/C-131/C-132 | **Bạn** |
| 2 | Tự động hóa B, C: thiết kế collection (dữ liệu test, thứ tự folder), viết request theo từng folder, review | Agent; **bạn** duyệt dữ liệu test |
| 3 | Chạy: agent chạy thử, rồi **lần chạy chính thức do bạn tự chạy** (`scripts/with_backend.sh …`) → `04_execution.md` | Agent + **bạn** |
| 4 | Phân loại lỗi (bug thật hay chỗ trống của đặc tả), sau đó bug report và đăng issue kèm ảnh | Agent soạn; **bạn** xác nhận phân loại và duyệt từng issue |
| 5 | CI: thêm B, C vào workflow; 2 commit mẫu (1 lần pass hết, 1 lần fail đúng 1 case); `ci/CI_REPORT.md` | Agent; **bạn** chụp ảnh |
| 6 | Tính năng Postman: workspace, monitor, mock server trên tài khoản của bạn; điền `postman/POSTMAN_FEATURES.md` | **Bạn** chạy, agent ghi lại |
| 7 | Bộ sinh test ([ĐỀ] §7): `generator/DESIGN.md` + pseudocode; **sơ đồ do bạn tự vẽ**; video demo nếu muốn | Agent viết chữ; **bạn** vẽ sơ đồ |
| 8 | Tài liệu: `HW06_Report.md` phần B, C; test summary và bảng tự đánh giá trong README; AI Critique 200–300 chữ; AI-03, AI-05; cột 5 của AI-02 (còn ~28 ô); prompt log | Agent soạn nháp; **bạn** viết lại các phần của bạn |
| 9 | Nộp: xuất PDF, `git_log.txt`, chuyển repo sang public, zip (bỏ bản tiếng Việt, tài liệu môn học, `orchestration-rules.md`) | Agent chuẩn bị; **bạn** nộp |

Ngoài ra lint Spectral cho file OpenAPI vẫn bị chặn quyền, cần bạn tự chạy lệnh đã ghi trong `spec/openapi_audit.md`.
Pool C đã định dạng xong 8 case (C-125..C-132). Có một lỗi do brief của mình: lý do của C-126 bị thêm cụm "khi copy-paste". Cụm này có trong lý do bạn viết cho case B, còn lý do của case C chỉ ghi "thói quen người dùng". Mình sửa lại cho đúng nguyên văn của bạn trước khi commit:
Bash Show the C-126 why-missed text
Bash Fix C-126 wording, review, commit, rebuild workbook
Thêm dòng AI-02 cho phần case của pool C, đồng thời ghi quyết định B-043/B-048 vào #39:
Bash Update AI-02 #39 and add #40, commit
Đã định dạng xong 6 case đầu của pool C thành 8 case **C-125..C-132**, đã commit (99b09f3). Kiểm cả pool C: **132 case, 0 lỗi**. Workbook đã dựng lại (ec74353): A 75 / B 50 / C 132 case. AI-02 thêm #40.

Mình đã sửa một lỗi của chính mình trước khi commit. Brief chép từ pool B nên ghi rằng lý do của case 2 có nhắc "copy-paste", trong khi bạn chỉ viết "thói quen người dùng". Sub-agent đã thêm cụm đó vào C-126; mình xóa đi để cột "Why the AI missed it" giữ đúng lời bạn.

Câu chữ đã chỉnh so với bản gốc:
- C-125: bỏ khoảng trắng cuối trong tên ví dụ, vì khoảng trắng đó thuộc lớp của case 2.
- Case 5 và 6 tách đôi: C-129 / C-130 (`description` / `imageUrl` gửi `true`) và C-131 / C-132 (`\n` trong `name`, `\r\n` trong `description`).
- C-127 chỉ gửi `true`; `false` thuộc cùng lớp.

## Còn chờ bạn chốt (pool C)

| # | Điểm | Đề xuất |
| ---: | --- | --- |
| 1 | C-126: tên hợp lệ có khoảng trắng hai đầu | a) chấp nhận, `2xx` (giống B-043) |
| 2 | C-131, C-132: xuống dòng trong `name` / `description` | a) chấp nhận, lưu nguyên văn, `2xx` (giống B-048) |
| 3 | Case 7 (POST → PUT → PUT → DELETE): mọi chuyển trạng thái đã có ở C-082 và C-084 | a) bỏ |
| 4 | Case 8 (`GET /api/products/:id` sau khi xóa): cùng request DELETE với C-076 | b) giữ thành case riêng trên `GET /api/products/:id`, status `404` (giả định theo [SLIDE] tr. 24), vì kiểm được cả status |

8 điểm về nhãn audit B/C ở tin trước cũng vẫn đang chờ. Sau khi bạn chốt hết, việc tiếp theo là **thiết kế tự động hóa cho B và C**. Bước này dừng một lần để bạn duyệt dữ liệu test và cách reset dữ liệu.
```

- **Used in:** `apis/pool-b/02_audit.md` §2, `apis/pool-b/03_extension.md`; `apis/pool-c/03_extension.md` C-125..C-132; AI-02 Artifact #39, #40

---

## Prompt052 – Claude Code (claude-opus-5-5)

- **Prompt sent:** 01:58 09/12/2026
- **Output received:** 02:02 09/12/2026
- **Feature / step:** Pool B and C – Extend: decisions on the added cases; Postman Desktop question
- **Purpose:** Record the decisions on the student's added cases and ask whether the brief requires running Postman by hand
- **Prompt (verbatim):**

```text
việc cần chốt với các TC được thêm thựuc hiện theo đề xuất của bạn đi
yêu cầu đề bài có bắt buộc mình tự chạy postman ko, cung cấp lệnh để tôi download postman desktop, máy mình chưa có
/logging-ai-prompts
```

- **AI output (verbatim):**

````text
Skill
Bash Record pool C added-case decisions and clear the decided markers
Đã ghi quyết định (d64d7a6). Giao sub-agent định dạng case 8 thành C-133:
Bash Write the brief for the student's pool C case 8
Agent Pool C format student's case 8
Trong lúc sub-agent chạy, mình ghi prompt log bằng script của skill dự án, chỉ định đúng transcript của phiên này theo session id:
Bash Read the project prompt-extract script usage and locate this session's transcript
Bash Preview the prompt-log entries of this session
Bash Write the new prompt-log entries and list their TODO fields
Điền các field TODO, theo đúng kiểu của các mục trước:
Bash Show the field style of an earlier prompt-log entry
Bash Fill the TODO fields and list AI-02 logged-later references
Bash List every logged-later reference and the new prompt times
Bash Replace logged-later references in AI-02 with prompt numbers
Bash Commit the prompt log and AI-02 prompt numbers
Bash Check OS, architecture and available package managers
Đang chờ sub-agent định dạng case 8 (C-133). Trong lúc đó, đây là câu trả lời về Postman.

## Đề bài có bắt buộc tự chạy Postman không?

**Không bắt buộc dùng ứng dụng Postman Desktop để chạy test**, nhưng có phần bắt buộc chính bạn phải chạy:

| Yêu cầu | Đề nói gì | Cách đáp ứng |
| --- | --- | --- |
| Chạy test case | §6.4: "Run the test cases with Postman + Newman", tạo report Newman / HTML | Newman (dòng lệnh) là đủ. Pool A đã làm như vậy |
| Output Newman là thật | §11: không được do AI tạo hay bịa ra, hostname `localhost` | **Bạn tự chạy** lần chạy chính thức bằng lệnh mình đưa (đã chốt ngày 08/12) |
| Ảnh console có `X-Student-Id` | §11: "a console screenshot from your pre-request script" | Đã có ảnh terminal Newman (chốt 08/12) |
| **Tính năng Postman** | §6: "as many as you reasonably can": workspace, collection, biến, environment, chạy theo data file, **monitor, mock server**; liệt kê trong báo cáo | **Đây là phần cần Postman**: workspace, monitor và mock server chỉ có trên tài khoản Postman của bạn. Đề không bắt buộc đủ hết, nhưng càng nhiều càng tốt cho điểm |

Vậy, cài Postman Desktop là để **lấy bằng chứng tính năng Postman** (import collection, workspace, Collection Runner với data file, mock server, và chụp ảnh màn hình), không phải để thay Newman. Lưu ý: monitor chạy trên cloud của Postman nên không gọi được `localhost`; với monitor chỉ chụp được phần cấu hình, hoặc phải dùng mock server.

## Lệnh cài Postman Desktop (Ubuntu 26.04, x86_64)

**Cách 1: Snap, gọn nhất (khuyên dùng):**
```bash
sudo snap install postman
postman &
```

**Cách 2: Tải bản chính thức dạng tar.gz** (không cần snap):
```bash
cd ~/Downloads
wget -O postman-linux-x64.tar.gz https://dl.pstmn.io/download/latest/linux_64
tar -xzf postman-linux-x64.tar.gz -C ~/
~/Postman/Postman &
```

Sau khi mở Postman, bạn đăng nhập tài khoản và tạo workspace `HW06`. Sau đó import `postman/HW06_EShop_API.postman_collection.json` và `postman/environments/local.postman_environment.json`. Phần làm tiếp với các tính năng mình sẽ hướng dẫn khi đến bước đó.

## Đã làm trong lượt này
- **Chốt các case thêm của pool C theo đề xuất** (d64d7a6):
  - C-126, C-131, C-132 chọn a (chấp nhận, `2xx`).
  - Case 7 bỏ, vì C-082 và C-084 đã phủ.
  - Case 8 giữ thành case riêng trên `GET /api/products/:id` (`404`, giả định): sub-agent đang định dạng thành **C-133**. Mình sẽ review rồi commit.
- **Prompt log:** thêm Prompt044–Prompt051. Lượt "tiếp tục" lúc 00:58 bị bạn ngắt giữa chừng nên script bỏ qua. Lượt hiện tại sẽ được ghi ở lần chạy sau, khi đã xong.

Vẫn đang chờ bạn chốt **8 điểm về nhãn audit B/C** (tin trước, đề xuất "xác nhận / chấp nhận"). Sau đó mình chuyển sang **thiết kế tự động hóa cho B và C**.
C-133 đã viết xong, nhưng làm phát sinh 3 lỗi kiểm. Lý do: C-133 đưa endpoint `GET /api/products/:id` vào danh sách được kiểm, mà bảng độ phủ §5.1 (đã khóa) chưa có dòng nào cho endpoint này. Pool B không gặp lỗi này vì §5.1 của B đã có sẵn các dòng cho `GET /api/orders/:id`. Mình xem script đọc các dòng độ phủ từ những file nào, để thêm các dòng N/A đúng chỗ:
Bash Read how the checker collects coverage checklist rows
Bash Commit C-133, rebuild workbook, update AI-02 #40
C-133 đã vào file extension (67659d2). Pool C hiện có **9 case của bạn (C-125..C-133)**, tổng 133 case; workbook đã dựng lại (5576ccf).

## Một điểm cần bạn duyệt: lỗi thật của script kiểm

C-133 chạy trên `GET /api/products/:id`, một endpoint chưa có case nào khác. Script kiểm yêu cầu mỗi endpoint phải có dòng trong bảng độ phủ cho mọi nhóm (happy path, lỗi dữ liệu, xác thực…). Nhưng script **chỉ đọc bảng độ phủ trong file sinh**, mà file này đã khóa. Vì vậy 3 lỗi "thiếu dòng N/A cho `GET /api/products/:id`" không có cách sửa. Sub-agent đã làm đúng quy trình: sau 2 vòng sửa thì gắn `[BLOCKED] check:` vào C-133. Tuy vậy script vẫn tính chúng là lỗi chứ không phải lỗi đã chặn, nên lần kiểm cuối của pool C hiện báo exit 1.

**Đề xuất sửa skill** (áp dụng khi bạn duyệt):

| Lỗi đã xảy ra | Quy tắc đã để lọt | Sửa nhỏ nhất |
| --- | --- | --- |
| C-133 (case bạn thêm trên endpoint mới) để lại 3 lỗi độ phủ không ai sửa được | `check_cases.py` (`checklist_rows`, l. 111–124) chỉ đọc bảng độ phủ của file sinh; mục Extend của skill không nói gì về endpoint mới | 1) `check_cases.py` đọc thêm bảng độ phủ (có cột "Checklist item") trong file extension. 2) Skill › Extend thêm 1 câu: "case thêm trên endpoint mà file sinh không phủ thì ghi các dòng checklist của endpoint đó vào file extension". Sau đó thêm vào `apis/pool-c/03_extension.md` 3 dòng N/A cho `GET /api/products/:id` (endpoint hỗ trợ, chỉ C-133 nhắm tới) và bỏ 3 marker `[BLOCKED]` |

Nếu bạn đồng ý, lần kiểm cuối của pool C sẽ về 0 lỗi.

## Tình trạng các quyết định
- **Đã chốt:** toàn bộ case thêm của B và C (d64d7a6, 4e839b4).
- **Còn chờ:**
  1. Đề xuất sửa script ở trên.
  2. **8 điểm về nhãn audit B/C** (tin trước): xác nhận nhãn B 29/0/12, C 104/0/20; dạng read-back bằng token buyer cho B-025..B-029 và B-034; read-back admin của B-031; C-077..C-079 để VALID; `[ASSUMPTION]` về không lộ `password` / `token`; bảng mã lỗi của §0; `no internal detail`. Đề xuất cho tất cả là chấp nhận.

Khi bạn chốt xong, bước tiếp theo là **thiết kế tự động hóa (collection Postman) cho B và C**. Bước này dừng một lần để bạn duyệt dữ liệu test và cách reset dữ liệu.
````

- **Used in:** apis/pool-b/03_extension.md, apis/pool-c/03_extension.md (decision rows); install commands for Postman Desktop given in the answer

---

## Prompt053 – Claude Code (claude-opus-5-5)

- **Prompt sent:** 02:04 09/12/2026
- **Output received:** 02:18 09/12/2026
- **Feature / step:** Skill fix for extension coverage rows; audit labels of pools B and C; Postman collection design
- **Purpose:** Approve the check_cases.py / skill change, the C-133 coverage rows and the eight audit-label points, then design the pool B and C collection with test data and reset
- **Prompt (verbatim):**

```text
1. ddồng ý với đề xuất sửa skill và check_cases.py: cập nhật script để đọc thêm bảng độ phủ trong file extension, bổ sung quy tắc vào mục Extend của skill, thêm 3 dòng N/A cho api GET /api/products/:id vào file extension của pool C, đồng thời cũng gỡ các marker blocked trên C-133 và chạy lại kiểm tra Pool C về 0 lỗi
2. Chấp nhận toàn bộ 8 điểm đề xuất về nhãn audit của Pool B và Pool C (nhãn B 29/0/12 và C 104/0/20; dạng read-back bằng token buyer cho B-025..B-029 và B-034; read-back admin của B-031; giữ VALID cho C-077..C-079; `[ASSUMPTION]` về không lộ `password` / `token`; bảng mã lỗi ở §0; và assertion `no internal detail`).
Sau khi cập nhật xong các phần này, hãy chuyển sang bước thiết kế collection postman cho Pool B và Pool C, chuẩn bị sẵn phần dữ liệu test và cách reset dữ liệu rồi dừng lại chờ mình duyệt
```

- **AI output (verbatim):**

```text
Mình làm theo thứ tự: (1) sửa script, skill và file extension của C; (2) ghi xác nhận nhãn audit; (3) thiết kế collection cho B và C rồi dừng.

Trước tiên xem hàm `one_file` mà script dùng để đọc file:
Bash Read one_file and the Extend section of the skill
Bash Check extension files for checklist-item table headers
Bash Update check_cases.py and the skill, re-run the checks
Bash Find the Extend bullet in the VI copy
Bash Show the VI Extend bullets
Bash Update the VI copy and commit the skill and script change
Bash Show pool B coverage rows for its support GET endpoint
Bash Add the coverage rows, clear the BLOCKED markers, re-run the final check of pool C
Pool C về **133 case, 0 lỗi**. Commit kèm log kiểm, dựng lại workbook:
Bash Commit the pool C coverage fix and rebuild the workbook
Giờ ghi xác nhận nhãn audit theo cách pool A đã làm: bỏ "(proposed)", thêm dòng xác nhận dưới bảng đếm, và ghi các điểm đã chốt vào §2:
Bash Confirm the audit labels of pools B and C and record the extra decisions
Bash Show the remaining "(proposed)" mention
Chữ "(proposed)" còn lại chỉ nằm trong ghi chú của template. Commit từng pool, dựng lại workbook:
Bash Commit confirmed labels of B and C and rebuild the workbook
Cập nhật AI-02: thêm #S9 cho lần sửa skill, ghi xác nhận nhãn vào #37/#38, và ghi phần sửa độ phủ vào #40:
Bash Update AI-02 rows and add #S9, commit
Phần 1 và 2 đã xong. Giờ sang **thiết kế collection Postman cho B và C**. Mình đọc brief thiết kế collection của pool A và cấu trúc `postman/COLLECTION_DESIGN.md`:
Bash Read pool A's collection design brief and the design file outline
Bash Read key parts of the existing collection design
Write /home/hg/source/software-testing/week06/apis/pool-b/agent-runs/13_collection-design_brief.md
Bash Write the pool C collection design brief from pool B's
Agent Pool B collection design
Agent Pool C collection design
Phần 1 và 2 đã xong. Hai sub-agent đang thiết kế collection song song cho B và C. Khi có kết quả, mình review, ghép vào `postman/COLLECTION_DESIGN.md` rồi dừng để bạn duyệt dữ liệu test và cách reset.
Bản thiết kế B đã xong. Có 3 sự kiện từ code mà sub-agent cần nhưng `code-facts.md` chưa có:
- giá trị khóa ký JWT;
- số sản phẩm được seed;
- dạng response của `GET /api/orders/:id`.

Đây là việc mình làm được ở vai trò điều phối. Mình tra code:
Bash Count seeded products and read the JWT key line
Bash Record the JWT key, seed products and read shapes in code facts
Đã ghi (7b00996). Giờ xem các chỗ trong bản nháp B cần cập nhật theo các sự kiện mới:
Bash Find lines in the pool B draft touched by the new code facts
Mình sửa các dòng `[BLOCKED]` về khóa ký JWT trong bản nháp, rồi thêm phần review của điều phối ở cuối §9:
Bash Show how P1/P2 prices are read and the B-028 risk row
Bash Resolve the key BLOCKED lines and add the orchestrator review to the B draft
Bash Show remaining BLOCKED mentions and the B-043/B-048 Target text
Bash Fix the last BLOCKED mention and the stale Target wording of B-043, B-048
Bản nháp B đã cập nhật xong. Ghép vào `postman/COLLECTION_DESIGN.md` thành §9, sửa dòng giữ chỗ "Pools B and C" để trỏ tới §9/§10, rồi commit kèm run record:
Bash Merge the pool B design into COLLECTION_DESIGN.md and commit
Bash Read the categories handler and table, check the C draft for BLOCKED items
Bash Record categories shape, review and merge the pool C design, commit
Cả hai bản thiết kế đã ghép vào `postman/COLLECTION_DESIGN.md` (§9 B: cb35ae1, §10 C: f558c5b). Thêm dòng AI-02:
Bash Add AI-02 rows #41, #42 and commit
Cả ba phần đã xong. Cả hai pool đang **dừng để bạn duyệt thiết kế collection, dữ liệu test và cách reset dữ liệu**.

## 1. Sửa skill, script và file extension của pool C
- `check_cases.py` giờ đọc thêm bảng độ phủ trong file extension khi kiểm case cuối cùng. Mục Extend của skill có thêm quy tắc tương ứng (74e1b5a).
- `apis/pool-c/03_extension.md` thêm 21 dòng độ phủ cho `GET /api/products/:id`: C-133 phủ mục "Resource not found", các mục còn lại là N/A. Đã gỡ 3 marker `[BLOCKED]` trên C-133 (0e4c591).
- Kiểm cuối: **pool C 133 case, 0 lỗi**. Pool A (75) và B (50) vẫn 0 lỗi như trước.

## 2. Nhãn audit đã chốt
Đã bỏ "(proposed)" và ghi dòng xác nhận cùng các điểm đã chốt vào §2 (0967104, 5f5a0b1). Workbook dựng lại (93b1144): **A 63/0/6, B 29/0/12, C 104/0/20**, tổng 258 case.

## 3. Thiết kế collection (`postman/COLLECTION_DESIGN.md` §9, §10)

| | [B] FR-08 | [C] FR-15 |
| --- | --- | --- |
| Folder | `Pool B – FR-08 Checkout`: Setup + 6 folder case đơn + 2 folder chạy theo data file | `Pool C – FR-15 Product management`: Setup + `FR-15 Main` (8 folder con, case injection chạy cuối) + 3 folder data file |
| Tự động hóa | 50/50 case | 128/133 case (C-066..C-070 chờ Q6) |
| Data file | `fr08_accepted_bodies.json` (12 dòng), `fr08_rejected_bodies.json` (9 dòng) | `fr15_post_rejections.json` (29), `fr15_put_rejections.json` (27), `fr15_delete_rejections.json` (9) |
| Dữ liệu test | Mỗi case tự đăng ký một buyer mới; P1, P2 là 2 sản phẩm seed đầu tiên | Mỗi case tự tạo sản phẩm, tên gắn run id; tài khoản admin / user seed chỉ đăng nhập đúng mật khẩu |
| Reset | 3 lượt Newman, **mỗi lượt một lần `with_backend.sh`** (backend khởi động là seed lại DB và xóa giỏ hàng trong bộ nhớ) | 4 lượt Newman, cũng mỗi lượt một lần `with_backend.sh` |

**Mình đã review và bổ sung bằng sự kiện đọc từ code** (ghi vào `code-facts.md`; chỉ dùng cho setup, không làm kết quả mong đợi):
- khóa ký JWT (gỡ được chỗ `[BLOCKED]` của token hết hạn);
- database seed 5 sản phẩm và 3 danh mục;
- `GET /api/products/:id` trả `price` dạng **chuỗi** với id chẵn, nên phép tính `<cart total>` của pool B phải chuyển sang số trước;
- dạng response của danh mục và đơn hàng.

Mình cũng ghi nhận một lỗi brief của mình (C-119/C-124); sub-agent đã làm đúng theo case.

## Cần bạn duyệt

**Chung cho B + C:**

| # | Quyết định | Đề xuất |
| ---: | --- | --- |
| 1 | Reset: mỗi lượt Newman một lần `with_backend.sh`; B và C không bao giờ chạy chung lượt hay chung một lần khởi động backend | Chấp nhận |
| 2 | Folder data file như bảng trên; ma trận xác thực của C gộp vào folder theo method | Chấp nhận |
| 3 | Khóa JWT lưu trong biến collection `bJwtKey` / `cJwtKey`, ghi rõ nguồn (`server.js:9`, giá trị nằm cứng trong code công khai của hệ thống, không phải credential của bạn) | Chấp nhận |
| 4 | Chạy thử các case khó trước khi viết request: header `Bearer ` rỗng, `text/plain`, `1e20`, `\n`, tiếng Việt trong `?search=`, token tự ký / token giả | Chấp nhận (giống pool A) |
| 5 | Mỗi pool dùng token riêng (`bAdminToken`, `cAdminToken`…), không dùng `adminToken` / `userToken` của environment | Chấp nhận |
| 6 | Các giá trị agent tự chọn (run id = `Date.now()`, tên request đọc lại, sửa ký tự **đầu** của chữ ký khi tạo token giả…), liệt kê ở §9.7 mục 7 và §10.8 mục 10 | Chấp nhận |

**[B] riêng:**
- **7.** P1/P2 đọc một lần mỗi lượt trong Setup, không cần nhánh tạo sản phẩm (vì có 5 sản phẩm seed). Đề xuất: chấp nhận.
- **8.** B-028 thêm một request kiểm chứng: cùng payload nhưng `exp` ở tương lai thì phải được chấp nhận, để chứng minh lỗi `401` đến từ việc hết hạn chứ không phải sai khóa. Đề xuất: chấp nhận.

**[C] riêng:**
- **9.** Case injection chạy cuối, vì nếu hệ thống có lỗ hổng thì các case này có thể sửa hoặc xóa mọi sản phẩm. Đề xuất: chấp nhận.
- **10.** C-066..C-070 (PUT thiếu trường) chưa tự động hóa cho tới khi bạn chốt §1.1 Q6 (PUT sửa toàn phần hay một phần). Lựa chọn: a) để ngoài; b) chốt "sửa một phần" ngay để tự động hóa luôn. Đề xuất: a.
- **11.** C-125 thêm request kiểm trước rằng tên đó chưa tồn tại, tránh pass giả do dữ liệu cũ. Đề xuất: chấp nhận.
- **12.** Folder Setup dùng chung, tên test là `FR-15 setup precondition: …`. Đề xuất: chấp nhận.

Chi tiết từng mục (vấn đề, lý do bạn quyết, các lựa chọn) nằm ở §9.7 và §10.8 của `postman/COLLECTION_DESIGN.md`. Sau khi bạn duyệt, bước tiếp theo là chạy thử các case khó, rồi viết request theo từng folder.
```

- **Used in:** skills/api-test-design/SKILL.md and scripts/check_cases.py; apis/pool-c/03_extension.md; apis/pool-b/02_audit.md, apis/pool-c/02_audit.md; postman/COLLECTION_DESIGN.md §9, §10 (AI-02 #41, #42); sub-agent briefs and run records: [apis/pool-b/agent-runs/](apis/pool-b/agent-runs/) 13_*, [apis/pool-c/agent-runs/](apis/pool-c/agent-runs/) 24_*

---

## Prompt054 – Claude Code (claude-opus-5-5)

- **Prompt sent:** 02:18 09/12/2026
- **Output received:** 02:19 09/12/2026
- **Feature / step:** Planning – manual work
- **Purpose:** Ask which steps must be run by hand and what is left of the homework
- **Prompt (verbatim):**

```text
có phần nào cần tôi chạy tay ko, còn các việc nào nữa để hoàn thành bài tập này
```

- **AI output (verbatim):**

```text
Hiện có 2 việc cần bạn trước. Còn chạy tay thì **chưa có gì phải làm ngay**; các phần chạy tay chỉ đến ở bước chạy test và cuối bài. Dưới đây là toàn bộ phần còn lại, xếp theo thứ tự.

## Các phần bắt buộc bạn tự chạy hoặc tự làm

| # | Việc | Khi nào | Tình trạng |
| ---: | --- | --- | --- |
| 1 | **Lần chạy Newman chính thức** của pool B và C (bằng chứng [ĐỀ] §11). Mình đưa đúng lệnh `scripts/with_backend.sh … --run-by human`; bạn chạy trong terminal và để nguyên output | Sau khi mình viết request và chạy thử xong | Pool A đã chạy; B, C chưa |
| 2 | **Postman Desktop**: cài app, đăng nhập, tạo workspace, import collection và environment, chạy Collection Runner với data file, tạo mock server (monitor nếu được), chụp ảnh từng tính năng | Sau khi collection B, C hoàn chỉnh | Chưa cài |
| 3 | **Ảnh chụp CI**: trang GitHub Actions của 2 lần chạy mẫu (1 lần pass hết, 1 lần fail đúng 1 case). Mình tạo commit và push, bạn chụp ảnh | Sau khi B, C chạy xong | Chưa |
| 4 | **Lint Spectral** cho file OpenAPI: lệnh của agent bị chặn quyền, bạn chạy lệnh đã ghi trong `spec/openapi_audit.md` | Lúc nào cũng được | Chưa |
| 5 | **Sơ đồ bộ sinh test** ([ĐỀ] §7): bạn tự thiết kế và tự vẽ, mình chỉ viết phần chữ và pseudocode | Cuối bài | Chưa |
| 6 | **Ảnh trang Issues** trên GitHub (để nộp) | Sau khi đăng bug B, C | Chưa |
| 7 | Video demo agent skill (tùy chọn, [ĐỀ] §7) | Cuối bài | Tùy bạn |

Ảnh console `X-Student-Id` đã có từ lần chạy chính thức của pool A, đủ cho [ĐỀ] §11.

## Các việc còn lại để hoàn thành bài

| Bước | Việc | Ai làm |
| --- | --- | --- |
| **Bây giờ** | Duyệt **12 quyết định** về thiết kế collection (tin trước; đề xuất cho tất cả là chấp nhận, mục 10 chọn a) | **Bạn** |
| Tự động hóa | Chạy thử các case khó (header, ký tự đặc biệt, token tự ký), sau đó viết request Postman theo từng folder của B, C, review request | Agent |
| Chạy | Agent chạy thử để sửa lỗi script, rồi **bạn chạy lần chính thức** (việc tay #1) | Agent + **bạn** |
| Phân loại | Bảng kết quả và đề xuất từng case fail là bug thật hay chỗ trống của đặc tả. Code đã cho thấy nhiều chỗ khả năng fail: ghi sản phẩm không kiểm token, checkout lưu tổng tiền client gửi, giỏ không bị xóa… | Agent đề xuất; **bạn xác nhận** |
| Bug | Viết bug report B, C kèm ảnh chụp, đăng issue lên GitHub | Agent soạn; **bạn duyệt từng issue** |
| CI | Thêm B, C vào workflow GitHub Actions, 2 commit mẫu, `ci/CI_REPORT.md` | Agent; **bạn chụp ảnh** (việc tay #3) |
| Postman | Điền `postman/POSTMAN_FEATURES.md` từ ảnh của bạn | Agent ghi; **bạn chụp** (việc tay #2) |
| Bộ sinh test | `generator/DESIGN.md` + pseudocode | Agent viết chữ; **bạn vẽ sơ đồ** (việc tay #5) |
| Tài liệu | `HW06_Report.md` phần B, C; bảng tổng hợp test và bảng tự đánh giá trong README; AI Critique 200–300 chữ; AI-03, AI-05; prompt log | Agent soạn nháp; **bạn viết lại** critique và điểm tự đánh giá |
| Phần của bạn trong form | Cột 5 của AI-02 (khoảng 30 ô "[SV điền]") | **Bạn** |
| Nộp | Xuất PDF, `git_log.txt`, chuyển repo sang public, zip (bỏ bản tiếng Việt, tài liệu môn học, `orchestration-rules.md`), nộp Moodle | Agent chuẩn bị; **bạn nộp** |

Thứ tự làm đề xuất: duyệt 12 quyết định → tự động hóa và chạy B, C (lần chạy chính thức) → phân loại và bug → CI → Postman Desktop → bộ sinh test → tài liệu → nộp.

Bạn chỉ cần trả lời "đồng ý 12 điểm" (hoặc nêu điểm muốn đổi) là mình bắt đầu bước tự động hóa.
```

- **Used in:** not used (answer in chat)

---

## Prompt055 – Claude Code (claude-opus-5-5)

- **Prompt sent:** 02:19 09/12/2026
- **Output received:** 03:01 09/12/2026
- **Feature / step:** Pools B and C – Automation: pre-runs, requests in batches, dev runs, request review
- **Purpose:** Approve the collection designs and continue: pre-runs of the at-risk cases, request batches R1–R5 (B) and R1–R7 (C), request review
- **Prompt (verbatim):**

```text
đồng ý với các đề xuất của bạn, làm tiếp đi
```

- **AI output (verbatim):**

```text
Mình ghi quyết định của bạn vào thiết kế trước, rồi sang bước chạy thử các case khó. Xem pool A đã ghi quyết định về thiết kế theo cách nào:
Bash See how pool A recorded its design decisions
Bash Locate the pool B and C decision sections
Bash Mark pool B decisions as decided and inspect pool C's heading
Bash Mark pool C decisions as decided and commit
Dòng Status vẫn còn câu cũ "Every item … is still open", không còn đúng. Sửa lại:
Bash Fix the stale status sentence and commit
Bash Inspect the echo listener and pool A's pre-run command
Bash Read run_with_evidence.sh usage and pool A's pre-run README
Soạn brief chạy thử cho B; brief của C dựng từ đó, thay danh sách case và cổng:
Write /home/hg/source/software-testing/week06/apis/pool-b/agent-runs/14_prerun_brief.md
Bash Derive the pool C pre-run brief from pool B's
Bash Fix the leftover port in the C brief and print it
Còn một lỗi do phép thay chuỗi: brief C ghi "không mở `apis/pool-c/`", đúng ra phải là `apis/pool-b/`. Sửa rồi chạy cả hai:
Bash Fix the excluded folder in the C pre-run brief
Agent Pool B pre-run of at-risk cases
Agent Pool C pre-run of at-risk cases
Hai sub-agent đang chạy thử song song (B: cổng 3998, C: cổng 3997). Trong lúc chờ, mình đọc brief viết request của pool A để chuẩn bị bước sau:
Bash Read pool A's first request brief and the collection's top-level layout
Write /home/hg/source/software-testing/week06/scripts/collection_pool.py
Chạy thử script trên một folder giả rồi khôi phục lại nguyên trạng, để chắc rằng `put` và `stage` chỉ đụng phần của một pool:
Bash Test put/stage on dummy fragments, then restore
Bash Commit the collection script and the CLAUDE.md pointer
Script đã commit (631ac1a). Đang chờ kết quả chạy thử của hai pool.
Pool C chạy thử xong: cả 11 điểm đều đạt. Một kết quả làm thay đổi thiết kế: **thứ tự folder trong collection quyết định folder nào chạy trước**, còn thứ tự các cờ `--folder` không có tác dụng. Vì vậy `FR-15 Setup` phải đứng đầu trong folder của pool. Mình kiểm lại bằng chứng rồi commit phần của C:
Bash Verify the pool C pre-run evidence
Bash Write C pre-run record, merge §10.10, commit C probes and evidence
Đã commit phần chạy thử của C (00207a0). Đang chờ pool B.
Bash Check pool B pre-run exit codes, status and ports
Bash Re-open cited evidence lines
Bash Read the scratch raw listener script
Bash Copy listener into probes; check extract script and design headings
Bash Merge pool B pre-run results into the design file
Bản chạy thử của pool B đã qua đủ 11 điểm. Tôi đang ghi run record và commit, sau đó chuyển sang bước viết request cho cả hai pool.
Bash Show extract script usage
Bash Extract run record, commit and push pool B pre-run
Bash Fix brief link in run record and commit
Bash Inspect last AI-02 rows
Bash Read the pool A pre-run row and #41 row in full
Bash Add AI-02 rows #43 and #44 and commit
Pool B đã commit xong (8c35631) và đã thêm dòng AI-02 #43, #44. Bây giờ tôi soạn brief viết request theo lô cho B và C, dựa trên brief của pool A.
Bash Read pool A request batch brief
Bash Read pool B design intro and folder plan
Bash Read pool C design intro and folder plan
Bash Read backend wrapper and pool collection script
Bash Check variable keys for prefix collisions
Bash List recorded decisions in the design
Cập nhật dòng Status cũ của §9 và §10 (vẫn ghi "chưa review") để sub-agent không hiểu nhầm, rồi soạn brief.
Bash Update stale status lines of §9 and §10
Bash Generate request-batch briefs R1 for pools B and C
Agent Pool B requests batch R1
Agent Pool C requests batch R1
Cả hai pool đã qua bước chạy thử, và tôi đã chuyển sang bước viết request.

**[B] Chạy thử:** đạt cả 11 điểm, đã commit (8c35631). Dữ liệu gửi đi đúng như thiết kế:
- `Bearer ` vẫn giữ dấu cách cuối khi rời Newman.
- `text/plain` chỉ có một header.
- Giá trị `1e20` gửi đi nguyên văn.
- `\n` được gửi thành hai ký tự `\` và `n`, không thành ký tự xuống dòng.
- Địa chỉ tiếng Việt gửi đúng UTF-8.

Token cũng đúng như mong đợi: token hết hạn bị từ chối vì hết hạn (`TokenExpiredError`), token đối chứng hợp lệ, token giả bị từ chối vì sai chữ ký.

Có hai điểm cần biết:
- **Listener thứ hai:** listener cũ dùng module `http` của Node, module này tự cắt dấu cách cuối của header nên không thấy được dấu cách đó. Sub-agent viết thêm một listener đọc thẳng byte nhận được. Tôi đã đọc script này (nó chỉ nghe trên `127.0.0.1`) rồi chép vào `postman/probes/raw_listener.js`, để lần chạy đó làm lại được từ repo.
- **Cho bước phân loại lỗi sau này:** backend cũng là server Node, nên B-029 sẽ nhận header là `Bearer` không có dấu cách. Đây chỉ là thông tin để phân loại lỗi, không phải kết quả mong đợi.

**[C] Chạy thử:** đạt cả 11 điểm, đã commit trước đó (00207a0).

**Các việc khác đã xong:**
- Kết quả chạy thử của B nằm ở `postman/COLLECTION_DESIGN.md` §9.10.
- Dòng Status của §9 và §10 trước đây vẫn ghi "chưa review"; tôi đã sửa thành "đã quyết định, đã chạy thử".
- Đã thêm dòng AI-02 #43 (B) và #44 (C).
- Run record của B ban đầu bị sai link tới brief; đã sửa ở 186cbee.

**Đang chạy: lô R1 viết request, mỗi pool một sub-agent.**
- [B] lô R1 gồm `FR-08 Setup` và 6 case B-015..B-020. Cả lô có 5 lô, cho 50 case.
- [C] lô R1 gồm `FR-15 Setup` và 16 case POST. Cả lô có 7 lô, cho 128 case được tự động hóa; C-066..C-070 vẫn chưa tự động hóa.

Mỗi sub-agent chỉ được sửa folder và biến của pool mình trong collection chung, qua `scripts/collection_pool.py put`. Lần chạy dev nào cũng đi qua `scripts/with_backend.sh`, nên hai pool không bao giờ dùng backend cùng lúc. Khi có kết quả, tôi sẽ review, commit từng pool riêng rồi chạy lô tiếp theo.
Bash Re-check pool C R1 evidence and state
Bash Check evidence and compare internal-detail patterns across pools
Bash Print pool A's internal-detail check block
Bash Look at pool A request commit messages and AI-02 row
Bash Extract run records and scan for forbidden reads
Lô R1 của cả hai pool đã chạy xong. Tôi đang review và commit; bên dưới là kết quả.
Bash Stage and commit each pool's batch R1 separately, then push
Bash Inspect leftover collection diff
Bash Confirm the leftover diff is only variable order
Bash Make variable order deterministic in collection_pool.py
Bash Add AI-02 rows #45 and #46
Bash Record batch R1 reviews and naming/pattern rules in the design
Bash Re-open cited failure lines
Bash Generate R2 briefs with the R1 review changes
Bash Let pool C brief read §9.11 rules only
Agent Pool B requests batch R2
Agent Pool C requests batch R2
Lô R1 của cả hai pool đã viết xong request, chạy thử trên backend và được tôi review. Đã commit và push. Lô R2 của hai pool đang chạy.

**[B] Lô R1** (85f6deb): 6 case B-015..B-020, cả 6 đều fail. Request và assertion khớp với case đã chốt, nên đây là ứng viên lỗi sản phẩm. Bạn sẽ quyết định ở bước phân loại:
- B-015: checkout với giỏ rỗng vẫn trả `200`, và hệ thống tạo một đơn có tổng tiền 0.
- B-016..B-019: giỏ hàng không được xóa sau khi checkout thành công. Tổng tiền đơn đúng theo giá catalogue, trạng thái `pending` đúng.
- B-020: không gửi `shipping_address` vẫn tạo được đơn, địa chỉ lưu là `null`.
- Một ghi nhận ngoài case: ở B-017, thêm P1 hai lần tạo ra hai dòng trong giỏ thay vì cộng số lượng. Hành vi này thuộc FR-07 và không case nào kiểm tra.

**[C] Lô R1** (b556725): 16 case POST, 15 pass. C-029 gửi `"description": 12345` (kiểu số) vẫn được `200` và sản phẩm được lưu. Đây là ứng viên lỗi sản phẩm hoặc phát hiện về đặc tả, chờ bạn phân loại.

**Hai chỗ tôi sửa sau khi review, áp dụng từ lô R2:**
- Mỗi pool tự viết danh sách mẫu kiểm tra "không lộ chi tiết nội bộ", và cả hai đều ngắn hơn danh sách của pool A: thiếu mẫu câu SQL và mẫu stack trace dạng trang HTML. Lô R2 thay bằng đúng danh sách của pool A, rồi chạy lại các case của lô R1 để kiểm tra.
- Request setup đặt tên bắt đầu bằng `FR-08` hoặc `FR-15` bị script tổng hợp kết quả đếm thành một case. Pool B đã tự đổi sang `Pool B setup …`; pool C sẽ đổi tương tự ở lô R2.

Ngoài ra, tôi sửa `scripts/collection_pool.py` để xếp biến theo thứ tự pool. Trước đó, khi hai pool lần lượt ghi vào collection, file trên đĩa bị lệch thứ tự so với bản đã commit (c986b29).

Kết quả review từng lô ghi ở `postman/COLLECTION_DESIGN.md` §9.11 và §10.11. Đã thêm dòng AI-02 #45 cho pool B và #46 cho pool C.
Bash Re-check pool C R2 evidence
Bash Commit pool C batch R2
Bash Record C R2 review and update AI-02 row
Now the C R3 brief (the generator gets the standing rules and the "only these script calls" line).
Bash Add standing rules to generator and write C R3 brief
Agent Pool C requests batch R3
[C] Lô R2 đã commit (94bb4e8). 22/29 case pass (đã chạy lại cả các case của R1):
- Lỗi mới: 6 case PUT chỉ fail ở `body.price`, vì `GET /api/products/:id` trả giá dạng chuỗi khi id sản phẩm là số chẵn. Đây là ứng viên lỗi sản phẩm.
- Cần lưu ý: case nào lộ ra lỗi này tùy vào id của sản phẩm setup chẵn hay lẻ. Nếu chọn folder khác khi chạy, một case có thể chuyển từ pass sang fail hoặc ngược lại. Với cùng lựa chọn folder trên backend vừa khởi động thì kết quả luôn như nhau.
- C-029 vẫn fail như ở R1; các case khác của R1 vẫn pass sau khi thay danh sách mẫu kiểm tra "không lộ chi tiết nội bộ".
- Sub-agent gọi nhầm `with_backend.sh --help`. Lệnh này khởi động rồi dừng một backend mà không gửi request nào, nên không ảnh hưởng gì. Các brief sau đã ghi rõ chỉ được gọi script này bằng các lệnh chạy dev cho sẵn.

Lô R3 của C đang chạy, lô R2 của B cũng đang chạy.
Bash Re-check pool B R2 evidence lines
Bash Commit pool B R2, record review and AI-02
Bash Write pool B R3 brief
Agent Pool B requests batch R3
[B] Lô R2 (11 case) đã chạy xong và đã commit (4bed5ae). Lần chạy cuối có 17 case vì gồm cả 6 case của R1 chạy lại: 3 pass (B-025, B-029, B-030), 14 fail. Sub-agent tự sửa một lỗi ở phía test: token của B-028 ra rỗng vì khai báo lại tên `CryptoJS` bị trùng với biến có sẵn trong Newman. Sau khi sửa, token hết hạn và token đối chứng đều đúng.

14 case fail đều do hệ thống trả khác với case đã chốt; request và assertion khớp case. Tôi chia theo đề xuất như sau, bạn chốt ở bước phân loại:
- **Ứng viên lỗi sản phẩm:**
  - Giỏ hàng không được xóa sau checkout: B-023, B-024, B-031 (cùng lỗi với B-016..B-019 ở R1).
  - B-021: checkout lần thứ hai được `200` và tạo thêm một đơn mới.
- **B-022 chưa kiểm được điều case muốn kiểm.** Bước chuẩn bị của nó cần checkout thiếu `shipping_address` bị từ chối, nhưng hệ thống lại trả `200` (giống B-020). Vì bước này fail nên phần chính của B-022 không được kiểm.
- **Phát hiện về đặc tả:** B-026, B-027, B-028 nhận `403`, trong khi case giả định `401`.
- **Case của R1 chạy lại:** B-015..B-020 vẫn fail như cũ. B-015 và B-020 vẫn qua kiểm tra không lộ chi tiết nội bộ với danh sách mẫu mới.
- **Chưa kiểm được:** nhánh lặp của B-031 không chạy, vì tài khoản admin trên backend vừa khởi động chưa có đơn nào.

Đang chạy: lô R3 của B (12 case bảo mật, schema và các case bạn thêm) và lô R3 của C.
Bash Check C-071/C-074 cases and setup body definitions
Bash Verify and commit pool C R3
Bash Record C R3 review and AI-02 update
Bash Write pool C R4 brief
Agent Pool C requests batch R4
[C] Lô R3 đã chạy xong và đã commit (4297cbd): 4 trên 13 case pass. Kết quả chính:
- **C-083:** PUT với `price` 0 vẫn được `200`, và giá mới được lưu. Đây là ứng viên lỗi sản phẩm.
- **8 case nhận `200`** trong khi case giả định `400` hoặc `404`. Các bước đọc lại cho thấy không có gì bị lưu hay khôi phục, nên đây là phát hiện về đặc tả.

Có một điểm cần bạn quyết định. Bước đọc lại thứ hai của C-071..C-074 luôn fail, dù hệ thống trả gì. Dòng này kiểm tra rằng không sản phẩm nào có description vừa gửi. Nhưng sản phẩm setup của chính case đó được tạo bằng body mặc định có đúng description ấy (`## 0`, dòng 31–32). Lỗi nằm ở phần sửa audit mà tôi đã review nhưng bỏ sót. Có hai cách sửa:
- (a) Sửa audit để sản phẩm setup của các case này dùng một description khác.
- (b) Đổi dòng kiểm tra sang tên vừa gửi: `none body[*].name == "HW06-C <ID> <run id>"`. Tôi đề xuất cách này, vì tên gửi đi đã khác tên setup và không phải đổi `## 0`.

Request vẫn giữ đúng như case hiện tại cho đến khi bạn chốt. Tôi sẽ hỏi lại điểm này cùng các điểm khác khi cả hai pool tới điểm dừng. Lô R4 của C và lô R3 của B đang chạy; các case trong hai lô này không phụ thuộc vào quyết định trên.
Bash Verify and commit pool B R3
Bash Re-open B-041 and B-032 evidence lines
Bash Read B-032 and B-041 responses from report.json
Bash Record B R3 review, AI-02, write B R4 brief
Agent Pool B requests batch R4
[B] Lô R3 đã commit (68d53d4): 12 case, chỉ B-047 pass. Có hai ứng viên lỗi mới; tôi đã tự đọc lại response trong `report.json` để xác nhận cả hai:
- **B-032:** buyer đọc được đơn hàng của user khác qua `GET /api/orders/:id`. Đây là lỗi truy cập theo đối tượng (BOLA).
- **B-041:** gửi body dạng `text/plain` thì nhận `500`, kèm một trang HTML có stack trace và đường dẫn tuyệt đối trên máy.

Các case fail còn lại lặp lại lỗi đã thấy ở R1–R2:
- B-046: checkout thiếu `shipping_address` vẫn được chấp nhận.
- B-049: bước chuẩn bị (checkout giỏ rỗng phải bị từ chối) đã fail vì hệ thống trả `200`, nên phần chính của case chưa được kiểm.
- 7 case khác fail vì giỏ hàng không được xóa sau checkout.

Lô R4 của B (12 dòng dữ liệu của body hợp lệ) và lô R4 của C đang chạy.
Bash Verify and commit pool B R4
Bash Check the 1e20 and UTF-8 bodies in report
Bash Record B R4 review, AI-02, write B R5 brief
Launch B R5 first, then review C R4.
Agent Pool B requests batch R5
Bash Verify pool C R4 evidence responses
Bash Commit C R4, record review, AI-02, write C R5 brief
Agent Pool C requests batch R5
Đã review và commit lô R4 của cả hai pool. Tôi đã tự đọc lại response của các case fail trong `report.json`.

**[B] Lô R4** (77e6a9c): 12 dòng body hợp lệ chạy từ file dữ liệu, cả 12 đều fail. Request và assertion khớp với case đã chốt, nên đây là ứng viên lỗi sản phẩm:
- Ở cả 12 dòng, giỏ hàng không được xóa sau khi checkout.
- Ở 8 dòng, hệ thống lưu nguyên `total_amount` client gửi lên thay vì tự tính tổng giỏ. Các giá trị đã lưu là `1`, `null`, `"abc"`, `0`, `-200000`, `1e20` và `1` (từ giá trị `true`).
- Lần chạy này cũng xác nhận được điểm còn treo từ lần chạy thử: khi gửi qua file dữ liệu, `1e20` và địa chỉ tiếng Việt vẫn đi ra nguyên vẹn.

**[C] Lô R4** (c229ea9): 14 case, 9 pass. Các case fail:
- **C-118:** POST body rỗng vẫn tạo được sản phẩm (`200`). Ứng viên lỗi sản phẩm.
- **C-119, C-124:** gửi body dạng `text/plain` thì nhận `500`, kèm trang HTML có stack trace, giống B-041 của pool B. Ứng viên lỗi sản phẩm.
- **C-129:** `description` gửi kiểu boolean được lưu thành `"1"`, cùng loại với C-029.
- **C-133:** đọc sản phẩm đã xóa trả `200 {}`. Đây là phát hiện về đặc tả, vì mã `404` chỉ là giả định.

Đang chạy: lô R5 của B (lô cuối của B, 9 dòng body bị từ chối) và lô R5 của C (các case injection và 9 dòng DELETE bị từ chối).
Bash Verify and commit pool B R5
Bash Record B R5 review; read pool A request-review brief
Bash Write pool B request-review brief
Agent Pool B request review
[B] Lô R5 đã commit (105e131), nên cả 50 case của pool B đều đã có request. 9 dòng body bị từ chối đều fail, và đều là ứng viên lỗi sản phẩm:
- **B-008, B-039:** đúng là trả `400`, nhưng nội dung là trang HTML có stack trace và đường dẫn tuyệt đối, nên fail ở kiểm tra "không lộ chi tiết nội bộ".
- **7 dòng còn lại:** body thiếu hoặc sai `shipping_address`, body dạng mảng hoặc body rỗng vẫn tạo được đơn (`200`).

Tính trên toàn pool B, lần chạy dev chỉ có 4 case pass. Mọi case fail đã được phân loại sơ bộ; riêng B-022 và B-049 chưa kiểm được phần chính, vì bước chuẩn bị của chúng fail do lỗi sản phẩm.

Đang chạy: một sub-agent review toàn bộ request của B (bước pool A cũng đã làm), và lô R5 của C. Review xong là pool B tới điểm dừng: bạn chạy Newman chính thức.
Bash Verify C R5 DELETE auth rows in report
Bash Commit C R5, record review and AI-02
Bash Write pool C R6 brief
Agent Pool C requests batch R6
[C] Lô R5 đã chạy xong và đã commit (a2958e7). Lô này cho phát hiện nghiêm trọng nhất của pool C đến giờ.

`DELETE /api/products/:id` xóa được sản phẩm ở cả 5 trường hợp sau, mỗi lần đều trả `200 Product deleted` và đọc lại thì sản phẩm đã mất:
- không gửi token;
- token sai dạng;
- token giả;
- token hết hạn;
- token của user thường.

Tôi đã tự xem lại `report.json` và xác nhận request gửi đúng loại token mà từng case yêu cầu. Đây là ứng viên lỗi sản phẩm về kiểm soát truy cập (SEC-02, SEC-03), và kết luận này không phụ thuộc vào mã lỗi giả định.

Các case còn lại của lô:
- **4 case DELETE với id sai** (C-077..C-080) và **2 case injection qua path** (C-113, C-114): đều nhận `200` thay vì `400` / `404` theo giả định, nhưng không dữ liệu nào bị đổi. Đây là phát hiện về đặc tả.
- **Injection không làm đổi dữ liệu:** các ký tự SQL được lưu nguyên dạng chữ.

Lô R6 của C đang chạy (29 dòng POST bị từ chối). Sau đó còn lô R7 (27 dòng PUT bị từ chối). Bên B, sub-agent review request vẫn đang chạy.
```

- **Used in:** postman/COLLECTION_DESIGN.md §9.7, §9.10–§9.11, §10.7, §10.10–§10.11; postman/HW06_EShop_API.postman_collection.json; postman/data/fr08_*.json, fr15_*.json; postman/probes/; postman/REQUEST_REVIEW.md; evidence/runs/*_prerun-pool-b-*, *_prerun-pool-c-*, *_dev-pool-b-*, *_dev-pool-c-* (AI-02 #43–#46); sub-agent briefs and run records: [apis/pool-b/agent-runs/](apis/pool-b/agent-runs/) 14–16_*, [apis/pool-c/agent-runs/](apis/pool-c/agent-runs/) 25–27_*

---

## Prompt056 – Claude Code (claude-opus-5-5)

- **Prompt sent:** 03:05 09/12/2026
- **Output received:** 03:18 09/12/2026
- **Feature / step:** Orchestration – automatic resume
- **Purpose:** Ask the agent to resume by itself at 6 am if the token budget runs out
- **Prompt (verbatim):**

```text
nếu có hết token giữa chừng, hãy tự hoàn thành tiếp tục vào 6h sáng
```

- **AI output (verbatim):**

```text
ToolSearch select:CronCreate,CronList
CronCreate
Bash Verify and commit pool C R6
Bash Record C R6 review, AI-02, write R7 brief
Agent Pool C requests batch R7
Tôi đã đặt một lịch tự tiếp tục chạy một lần lúc 6:03 sáng nay (09/12):
- Đến giờ đó, tôi sẽ xem lại git log, git status, các brief chưa có run record và các evidence mới nhất. Việc nào đã xong thì bỏ qua; việc còn dở thì làm tiếp tới điểm dừng kế tiếp, là lúc bạn chạy Newman chính thức.
- Nếu đến 6h mọi việc đã xong hoặc vẫn còn sub-agent đang chạy, tôi chỉ báo trạng thái chứ không làm lại.
- Lịch này chỉ sống trong phiên hiện tại. Nếu phiên Claude Code bị đóng trước 6h thì lịch mất. Nó cũng chỉ chạy khi phiên đang rảnh, không chen vào giữa một lượt đang làm.

**[C] Lô R6** đã chạy và commit (a45a814). Cả 29 dòng POST lẽ ra bị từ chối đều fail, và tôi đề xuất xếp tất cả vào ứng viên lỗi sản phẩm:
- **21 dòng:** body không hợp lệ vẫn tạo được sản phẩm, và giá trị sai được lưu nguyên.
- **C-088..C-092:** POST vẫn tạo được sản phẩm khi không có token, token sai dạng, token giả, token hết hạn hay token của user thường. Lỗi này giống lỗi của DELETE ở lô R5.
- **C-115, C-117:** response là trang HTML có stack trace.
- **C-116:** body dạng mảng tạo ra một sản phẩm mà mọi trường đều `null`.

Đang chạy hai việc:
- [C] Lô R7, 27 dòng PUT lẽ ra bị từ chối. Đây là lô cuối của pool C.
- [B] Review toàn bộ request.
Bash Compare internal-detail lists across pools; inspect review files
Bash Re-open citations of the review
Bash Merge pool B review into REQUEST_REVIEW.md and commit
Bash Update AI-02 #45 with the B review
[B] Pool B đã tới điểm dừng. Bước review request đã xong và đã commit (35962ad): đủ 8 mục kiểm tra, không có lỗi nào ở request. Phần sub-agent chưa tự kiểm được, tôi đã kiểm thay: danh sách mẫu "không lộ chi tiết nội bộ" giống hệt nhau ở cả 3 pool.

Bên C đang chạy lô R7, sau đó sẽ review request của C. Tôi đợi C tới điểm dừng để báo các quyết định của cả hai pool một lần. Các điểm của B cần bạn quyết định:
- **#2:** B-021, B-023 và B-046 mới chỉ kiểm lần checkout đầu trả `2xx`, chưa kiểm giỏ đã được xóa. Vì hệ thống không xóa giỏ, các case này chạy trên trạng thái sai, và kết quả fail trông như lỗi của chính lớp đang kiểm. Hai hướng:
  - (a) Thêm bước đọc giỏ và danh sách đơn ngay sau lần checkout đầu, làm precondition. Như vậy case sẽ báo "precondition không đạt", giống B-022 / B-049 hiện nay. Tôi đề xuất (a).
  - (b) Giữ nguyên, ghi chú ở bước phân loại lỗi.
- **#3:** đi kèm #2. Nếu chọn (a), thêm kiểm tra "chưa có đơn" sau các lần checkout bị từ chối của B-022, B-024, B-049.
- **#1:** test `exp is in the past` của B-028 luôn đúng theo cách viết. Đây chỉ là ghi chú; nếu chọn (a) thì sửa luôn bằng cách giải mã token thật được gửi đi.
Bash Verify pool C R7 evidence
Bash Commit C R7, record review, AI-02
Now the pool C request review (brief derived from pool B's).
Bash Derive pool C request-review brief from pool B's
Agent Pool C request review
[C] Lô R7 đã chạy xong và đã commit (897e7d1). Như vậy cả 128 case tự động hóa của pool C đều đã có request; C-066..C-070 vẫn chưa tự động hóa.

Ở lô R7, cả 27 dòng PUT lẽ ra phải bị từ chối đều fail. Tôi đề xuất xếp tất cả vào ứng viên lỗi sản phẩm:
- **18 dòng:** body không hợp lệ vẫn được cập nhật vào sản phẩm.
- **C-093..C-097:** PUT không cần token hợp lệ vẫn sửa được sản phẩm. Như vậy POST, PUT và DELETE sản phẩm đều thiếu kiểm soát truy cập.
- **C-120, C-122:** response là trang HTML có stack trace.
- **C-121, C-123:** gửi body dạng mảng hoặc body rỗng thì mọi trường của sản phẩm bị ghi thành `null`.

Hiện sub-agent đang review toàn bộ request của C. Review xong là hai pool cùng tới điểm dừng, và tôi sẽ gửi bạn danh sách quyết định của cả B và C một lần.
Bash Merge pool C review, commit, update AI-02
ToolSearch select:CronDelete
CronDelete
Cả hai pool đã viết xong request, đã chạy thử trên backend, đã review và đã commit, push. Bây giờ cần bạn quyết định một số điểm trước khi chạy Newman chính thức. Tôi đã hủy lịch tự tiếp tục lúc 6h vì việc đã xong trước giờ đó.

**Tình trạng**

| | Đã có request | Pass ở lần chạy dev | Review request |
| --- | --- | --- | --- |
| [B] FR-08 | 50/50 case | 4 (B-025, B-029, B-030, B-047) | 8/8 mục đạt, 0 lỗi request (35962ad) |
| [C] FR-15 | 128 case; C-066..C-070 chưa tự động hóa | khoảng 39 | 8/8 mục đạt, 0 lỗi request (007f414) |

Tôi đề xuất xếp mọi case fail vào ứng viên lỗi sản phẩm hoặc phát hiện về đặc tả. Request và assertion đều khớp với case đã chốt, và tôi đã đọc lại response trong `report.json`. Các phát hiện nặng nhất:
- **[C]** POST, PUT và DELETE sản phẩm đều chạy được khi không có token, hoặc với token sai dạng, token giả, token hết hạn hay token của user thường.
- **[B]** B-032: buyer đọc được đơn hàng của người khác (BOLA).
- **[B]** Giỏ hàng không được xóa sau khi checkout. Hệ thống lưu nguyên `total_amount` client gửi lên (`1`, `"abc"`, `1e20`…), và vẫn tạo đơn khi thiếu `shipping_address`.
- **[B] [C]** Gửi body `text/plain` hoặc JSON hỏng thì nhận trang HTML có stack trace và đường dẫn tuyệt đối.
- **[C]** Giá trả về là chuỗi khi id sản phẩm là số chẵn. C-121 và C-123 (PUT với body mảng hoặc body rỗng) làm mọi trường của sản phẩm thành `null`.

Bạn sẽ chốt phân loại cuối cùng ở bước phân loại lỗi, sau lần chạy chính thức.

**Các điểm cần bạn quyết định**

- **[B] 1. Precondition sau lần checkout đầu (B-021, B-023, B-046)**
  - Vấn đề: bước chuẩn bị mới chỉ kiểm lần checkout đầu trả `2xx`. Vì hệ thống không xóa giỏ, ba case này thực ra chạy trên một trạng thái khác với điều case giả định. Khi fail, kết quả trông như lỗi của chính lớp đang kiểm, dù gốc là lỗi giỏ.
  - Vì sao cần bạn quyết: đây là thay đổi ở thiết kế precondition của case.
  - Lựa chọn:
    - (a) Thêm bước đọc giỏ và danh sách đơn làm precondition. Khi đó case báo "precondition không đạt", giống B-022 và B-049 hiện nay.
    - (b) Giữ nguyên, ghi chú ở bước phân loại.
  - **Đề xuất: (a).** Nếu chọn (a), tôi sửa luôn test `exp is in the past` của B-028 (hiện luôn đúng) bằng cách giải mã token thật được gửi đi.

- **[B] 2. Kiểm tra "chưa có đơn" sau các lần checkout bị từ chối (B-022, B-024, B-049)**
  - Vấn đề: hiện chỉ kiểm mã `4xx`.
  - Lựa chọn: làm theo điểm 1. Chọn (a) thì thêm kiểm tra "chưa có đơn"; chọn (b) thì giữ nguyên.
  - **Đề xuất: theo điểm 1.**

- **[C] 3. Dòng đọc lại thứ hai của C-071..C-074 luôn fail**
  - Vấn đề: sản phẩm setup trong `## 0` có cùng description với body gửi đi, nên dòng kiểm tra "không sản phẩm nào có description này" không bao giờ đạt. Lỗi nằm ở phần sửa audit mà tôi đã review nhưng bỏ sót.
  - Vì sao cần bạn quyết: phải sửa lại audit của case.
  - Lựa chọn:
    - (a) Sản phẩm setup dùng một description khác.
    - (b) Đổi dòng kiểm tra sang tên vừa gửi: `none body[*].name == "HW06-C <ID> <run id>"`.
  - **Đề xuất: (b)**, vì không phải đổi `## 0`.

- **[C] 4. Hai test trùng tên ở C-105**
  - Vấn đề: hai dòng assertion của case giống hệt nhau, nên khi fail, bảng kết quả không nói được sản phẩm nào sai.
  - Lựa chọn:
    - (a) Giữ nguyên; khi phân loại thì xem tên request trong `console.log`.
    - (b) Sửa audit cho hai dòng khác nhau.
  - **Đề xuất: (a).**

Các ghi chú để dùng ở bước phân loại nằm trong `postman/REQUEST_REVIEW.md`. Ví dụ: một số case pass hay fail tùy id sản phẩm chẵn hay lẻ; một vài lớp chưa kiểm được vì lỗi giỏ không được xóa.

**Tiếp theo:** khi bạn chốt 4 điểm trên, tôi sẽ:
1. Cho sub-agent sửa request.
2. Ghi quyết định của bạn vào file audit.
3. Đưa bạn lệnh chạy Newman chính thức cho từng pool. Lệnh này dùng `--run-by human` và chạy qua `scripts/with_backend.sh`. Theo brief §11, lần chạy chính thức này phải do chính bạn chạy.
```

- **Used in:** not used (a one-shot schedule, cancelled when both pools reached their pause point)

---

## Prompt057 – Claude Code (claude-opus-5-5)

- **Prompt sent:** 03:22 09/12/2026
- **Output received:** 03:30 09/12/2026
- **Feature / step:** Pools B and C – request review decisions and full dev runs
- **Purpose:** Apply the recommended request-review decisions and run each pool once as the official run will
- **Prompt (verbatim):**

```text
tiếp tục theo các đề xuất của bạn
```

- **AI output (verbatim):**

````text
Bash See how pool A applied request review decisions
Bash Show pool A's audit decision commit
Bash Inspect C audit header and rows, B/C decision tables
Bash Read full C-071..C-074 audit rows and C-074 expected
Bash Record request review decisions in both audit files
Tôi đã ghi các quyết định của bạn vào file audit của B và C. Giờ tôi chạy lại bước kiểm tra case, rồi commit cùng workbook.
Bash Show check_cases usage
Bash Re-run case checks for pools B and C
Bash Commit audit decisions and rebuild workbook
Bash Write request-fix and full dev run briefs for both pools
Bash List brief scratch folder
Write /tmp/claude-1000/s/535116457231/scratchpad/briefs/make_fix_brief.py
Bash Generate and spot-check the fix briefs
Agent Pool B request fixes and full run
Agent Pool C request fixes and full run
Tôi đã ghi 4 quyết định của bạn vào file audit:
- **[B]** Thêm một dòng quyết định vào §2 của audit (7f0d549). Không dòng case nào thay đổi, vì precondition "giỏ đã xóa" và "chưa có đơn" vốn đã ghi sẵn trong case; request sẽ kiểm thêm các điều đó.
- **[C]** Dòng kiểm tra trong danh sách đầy đủ của C-071..C-074 nay kiểm **tên** vừa gửi thay vì description. Nhãn của C-074 đổi từ VALID sang INCOMPLETE, nên số đếm thành VALID 103 / INCOMPLETE 21 (2baae8e).
- Đã chạy lại kiểm tra case của cả hai pool, không có lỗi. Đã build lại workbook.

Hai sub-agent đang chạy song song, mỗi pool một sub-agent:
- **[B]** Thêm các kiểm tra precondition cho B-021..B-024, B-046, B-049, và sửa test `exp` của B-028 để giải mã token thật được gửi đi.
- **[C]** Đổi test đọc lại theo tên cho C-071..C-074.

Sửa xong, mỗi sub-agent chạy dev **toàn bộ pool** đúng như lần chạy chính thức: B gồm 3 lượt Newman, C gồm 4 lượt, có xuất báo cáo HTML. Sau đó nó so kết quả với các lần chạy theo lô trước đây.

Khi có kết quả, tôi sẽ review, commit, rồi đưa bạn lệnh chạy Newman chính thức.
Bash Verify pool B full dev runs
Bash Commit pool B fixes and full dev run
Bash Verify and commit pool C fixes and full dev run
Bash Find how pool A official runs were invoked
Bash Look for an official-run script and pool A run README
Đã commit phần sửa và lần chạy dev toàn bộ của cả hai pool. Giờ tôi ghi lại kết quả review và chuẩn bị lệnh chạy chính thức cho bạn.
Bash Record decisions and full dev runs in design and AI-02
Cả hai pool đã sẵn sàng cho lần chạy Newman chính thức. Đây là điểm dừng: lần chạy này bạn phải tự chạy (brief §11).

**Kết quả lần chạy dev toàn bộ pool** (agent chạy, giống hệt cách chạy chính thức, đã commit):
- **[B] FR-08:** 3 lượt Newman, 4/50 case pass (f0b84cd). Không case nào đổi kết quả so với khi chạy theo lô. Riêng B-021, B-023, B-046 giờ báo "precondition không đạt" (giỏ không được xóa), đúng ý của quyết định (a).
- **[C] FR-15:** 4 lượt Newman, 39/128 case pass (a180713). Cũng không case nào đổi kết quả. C-071..C-074 giờ chỉ còn fail ở mã trạng thái giả định.

Quyết định của bạn đã nằm trong file audit (7f0d549, 2baae8e) và trong request (2d61753, 08cb515).

**Lệnh chạy chính thức.** Chạy từ thư mục `week06`, khi không có backend nào khác đang chạy ở cổng 3000. Mỗi lượt Newman tự khởi động một backend mới rồi tắt đi:

```bash
cd ~/source/software-testing/week06
TS=$(date +%Y%m%d-%H%M)
run() {  # $1 = tên lượt, các tham số còn lại = --folder / -d
  local tag=$1; shift
  local R=evidence/runs/${TS}_official-$tag
  scripts/with_backend.sh -- skills/scripts/run_with_evidence.sh $R --run-by human \
    --info "base URL=http://localhost:3000" --info "system commit=85af3ba" --version-cmd "npx newman --version" -- \
    npx newman run postman/HW06_EShop_API.postman_collection.json -e postman/environments/local.postman_environment.json \
      "$@" -r cli,json,htmlextra --reporter-json-export $R/report.json --reporter-htmlextra-export $R/report.html
}
# Pool B
run pool-b-main --folder "FR-08 Setup" --folder "FR-08 Domain – cart, owner, default address" --folder "FR-08 State transitions" --folder "FR-08 Security – auth matrix" --folder "FR-08 Security – object level, exposure, injection" --folder "FR-08 Schema and errors" --folder "FR-08 Added cases"
run pool-b-accepted --folder "FR-08 Setup" --folder "FR-08 Accepted bodies (data-driven)" -d postman/data/fr08_accepted_bodies.json
run pool-b-rejected --folder "FR-08 Setup" --folder "FR-08 Rejected bodies (data-driven)" -d postman/data/fr08_rejected_bodies.json
# Pool C
run pool-c-main   --folder "FR-15 Setup" --folder "FR-15 Main"
run pool-c-post   --folder "FR-15 Setup" --folder "FR-15 POST rejections (data-driven)"   -d postman/data/fr15_post_rejections.json
run pool-c-put    --folder "FR-15 Setup" --folder "FR-15 PUT rejections (data-driven)"    -d postman/data/fr15_put_rejections.json
run pool-c-delete --folder "FR-15 Setup" --folder "FR-15 DELETE rejections (data-driven)" -d postman/data/fr15_delete_rejections.json
```

- Mỗi lượt chạy mất khoảng 10–40 giây. Lượt nào cũng kết thúc với exit code 1, vì có case fail; đó là kết quả bình thường.
- Nếu bạn cần ảnh chụp console có `X-Student-Id` cho pool B / C, hãy chụp terminal trong lúc lượt `pool-b-main` hoặc `pool-c-main` đang chạy, rồi lưu vào `evidence/x-student-id/`.

**Chạy xong, bạn báo tôi.** Tôi sẽ:
1. Tạo `results.md` và mục kết quả trong README cho từng thư mục evidence.
2. So kết quả chính thức với lần chạy dev toàn bộ pool.
3. Soạn `apis/pool-b/04_execution.md` và `apis/pool-c/04_execution.md`, kèm bảng phân loại lỗi đề xuất để bạn chốt.

Sau đó mới tới bước bug report.
````

- **Used in:** apis/pool-b/02_audit.md, apis/pool-c/02_audit.md (§2 last rows, C-071..C-074 corrections); collection (B-021..B-024, B-028, B-046, B-049, C-071..C-074); evidence/runs/*_dev-pool-b-full-*, *_dev-pool-c-full-* (AI-02 #45, #46); sub-agent briefs and run records: [apis/pool-b/agent-runs/](apis/pool-b/agent-runs/) 17_*, [apis/pool-c/agent-runs/](apis/pool-c/agent-runs/) 28_*

---

## Prompt058 – Claude Code (claude-opus-5-5)

- **Prompt sent:** 03:33 09/12/2026
- **Output received:** 03:34 09/12/2026
- **Feature / step:** Pool B – Execute: official run and terminal screenshots
- **Purpose:** Ask whether Postman Desktop is also needed and check the two terminal screenshots of the pool B official run
- **Prompt (verbatim):**

```text
chạy newman bằng lệnh này xong tôi còn cần phải chạy trên postman desktop đúng ko?
check hai ảnh chụp màn hình gần nhất cho terminal của lần chạy newman chính thức cho các endpoint trong pool B, check xem đã đủ thông tin chưa, nếu chưa thì tôi sẽ chụp thêm nếu cần thiết
```

- **AI output (verbatim):**

````text
Bash Locate recent screenshots and official run folders
Read /home/hg/Pictures/Screenshots/Screenshot From 2026-12-09 03-32-02.png
Read /home/hg/Pictures/Screenshots/Screenshot From 2026-12-09 03-32-20.png
Bash Check official B runs and brief screenshot rules
Bash Read brief rules on Postman and evidence
Bash Build results.md for B official runs and compare with dev
Bash Write README results for B official runs and copy screenshots
Bash Fix counts line, commit B official runs and screenshots
**1. Có phải chạy thêm trên Postman Desktop không?** Không. Phần chạy test và bằng chứng của pool B đã đủ:
- Brief §6 bước 4 chỉ yêu cầu chạy bằng "Postman + Newman" và tạo báo cáo Newman / HTML. Lệnh bạn vừa chạy đã làm đủ, mỗi lượt có kèm `report.html`.
- Brief §11 yêu cầu ảnh chụp console của pre-request script. Ngày 08/12 bạn đã chốt dùng ảnh chụp terminal của lần chạy Newman chính thức thay cho Postman Desktop.
- Postman Desktop chỉ hữu ích cho phần **tùy chọn** ở brief §6: "dùng càng nhiều tính năng Postman càng tốt", như workspace, Collection Runner, monitor, mock server. Phần này cộng điểm chất lượng, không bắt buộc. Nếu muốn làm, ta làm sau khi xong cả hai pool, ở bước `POSTMAN_FEATURES.md`.

**2. Hai ảnh chụp terminal của pool B:** đủ, không cần chụp thêm.

| Yêu cầu | Ảnh 03:32:02 (đầu lượt `pool-b-main`) | Ảnh 03:32:20 (cuối lượt `pool-b-rejected`) |
| --- | --- | --- |
| Có `X-Student-Id: 23120046` do pre-request script in ra (§11) | ✓ `'X-Student-Id:', '23120046', '->', 'GET', 'http://localhost:3000/api/products'` | ✓ có ở request `read-back cart` |
| Hostname khớp `localhost` (§11) | ✓ URL là `localhost:3000`; prompt và tiêu đề cửa sổ là `hg@hg` | ✓ |
| Lần chạy là của bạn, thời điểm thật | ✓ đồng hồ Dec 9 03:31, có lệnh `--run-by human`, có dòng `with_backend: lock taken … fresh seed` | ✓ có bảng tổng kết: 9 iterations, 81 requests, 16 assertion fail |

Tôi không cần ảnh bảng tổng kết của lượt `main` và `accepted`, vì toàn bộ output đã nằm trong `console.log` và `report.html` của từng thư mục evidence.

**Đã xử lý lần chạy chính thức của B:**
- Đã tạo `results.md` cho 3 thư mục evidence và viết mục kết quả trong README (b5b3522).
- Kết quả: main 4/29 case pass, accepted 0/12, rejected 0/9. Mọi case có cùng kết quả và cùng lỗi đầu tiên như lần chạy dev toàn bộ. Không có lần nào mất kết nối backend (`ECONNREFUSED`).
- Hai ảnh được chép vào `evidence/x-student-id/` với tên `pool-b-newman-console-x-student-id.png` và `pool-b-newman-summary-rejected.png` (1d0899e).

**Việc tiếp theo của bạn: chạy 4 lượt của pool C.** Nếu vẫn dùng terminal cũ thì hàm `run` vẫn còn. Chỉ cần đặt lại `TS` để tên thư mục mang đúng giờ chạy:

```bash
TS=$(date +%Y%m%d-%H%M)
run pool-c-main   --folder "FR-15 Setup" --folder "FR-15 Main"
run pool-c-post   --folder "FR-15 Setup" --folder "FR-15 POST rejections (data-driven)"   -d postman/data/fr15_post_rejections.json
run pool-c-put    --folder "FR-15 Setup" --folder "FR-15 PUT rejections (data-driven)"    -d postman/data/fr15_put_rejections.json
run pool-c-delete --folder "FR-15 Setup" --folder "FR-15 DELETE rejections (data-driven)" -d postman/data/fr15_delete_rejections.json
```

Bạn chụp hai ảnh giống như pool B: một ảnh đầu lượt `pool-c-main` (thấy lệnh và dòng `X-Student-Id`), một ảnh bảng tổng kết. Chạy xong báo tôi. Sau đó tôi soạn `04_execution.md` cho cả hai pool, kèm bảng phân loại lỗi đề xuất để bạn chốt.
````

- **Used in:** evidence/runs/20261209-0331_official-pool-b-* (results.md, README); evidence/x-student-id/pool-b-*.png

---

## Prompt059 – Claude Code (claude-opus-5-5)

- **Prompt sent:** 03:38 09/12/2026
- **Output received:** 03:48 09/12/2026
- **Feature / step:** Pool C – Execute: official run; execution files and proposed triage of pools B and C
- **Purpose:** Report the end of the pool C official run and ask again about Postman Desktop
- **Prompt (verbatim):**

```text
đã chạy xong
nhưng tôi chưa chạy trên postman desktop mà? hay đơi file json rồi bạn chạy giúp mình?
```

- **AI output (verbatim):**

```text
Bash Locate pool C official runs and screenshots
Read /home/hg/Pictures/Screenshots/Screenshot From 2026-12-09 03-37-41.png
Read /home/hg/Pictures/Screenshots/Screenshot From 2026-12-09 03-37-55.png
Bash Build results.md for C official runs and compare with dev
Bash Write C README results, copy screenshots, commit
Bash Inspect pool A execution file and skill templates
Bash Read B execution skeleton and pool A header/triage format
Đã commit lần chạy chính thức của pool C. Tôi đang giao cho sub-agent soạn file `04_execution.md` (kết quả và bảng phân loại lỗi đề xuất) cho cả hai pool.
Bash Write execution-file briefs for pools B and C
Agent Pool B execution file and triage
Agent Pool C execution file and triage
**Về Postman Desktop:** bạn không cần chạy lại trên Postman Desktop. Tôi cũng không được chạy thay bạn.
- File `postman/HW06_EShop_API.postman_collection.json` chính là collection Postman. Newman là công cụ dòng lệnh của Postman để chạy đúng file đó. Vì vậy, lần chạy Newman bạn vừa làm đã đáp ứng brief §6 bước 4 ("Postman + Newman … Produce the Newman / HTML report"). Mỗi lượt đều đã có `report.html`.
- Lần chạy chính thức phải do chính bạn chạy (brief §11: TA kiểm tra output Newman và ảnh chụp console). Nếu tôi chạy thay, bằng chứng đó không còn là của bạn.
- Postman Desktop chỉ dùng cho phần **tùy chọn** "dùng càng nhiều tính năng Postman càng tốt" (workspace, Collection Runner, monitor, mock server). Phần này cần tài khoản Postman của bạn và bạn tự làm trên app. Nếu muốn lấy điểm này, ta làm sau, ở bước `POSTMAN_FEATURES.md`: bạn import file collection JSON vào app, chạy Collection Runner với file dữ liệu và chụp màn hình. Đây là cách làm thêm, không phải bắt buộc.

**Hai ảnh chụp của pool C:** đủ.
- **Ảnh 03:37:41:** thấy lệnh, `hg@hg`, các dòng `with_backend` khởi động backend mới, và nhiều dòng `X-Student-Id: 23120046 -> … http://localhost:3000/...`.
- **Ảnh 03:37:55:** bảng tổng kết của lượt PUT (27 iterations, 189 requests, 52 assertion fail).

Đã chép hai ảnh vào `evidence/x-student-id/`, đặt tên `pool-c-newman-console-x-student-id.png` và `pool-c-newman-summary-put.png` (ba96d03).

**Lần chạy chính thức của C** đã được ghi lại và commit (91fa231):
- main: 39/63 case pass.
- POST, PUT, DELETE theo file dữ liệu: 0 dòng pass.
- Mọi case có cùng kết quả và cùng lỗi đầu tiên như lần chạy dev toàn bộ. Không có lần nào mất kết nối backend (`ECONNREFUSED`).

**Đang chạy:** hai sub-agent soạn `apis/pool-b/04_execution.md` và `apis/pool-c/04_execution.md`. Mỗi file gồm bảng kết quả, bảng phân loại lỗi đề xuất cho từng case fail, và danh sách ứng viên lỗi sản phẩm được đánh số kèm nguyên nhân trong `server.js`. Xong bước này là điểm dừng để bạn chốt phân loại lỗi, trước khi viết bug report.
Bash Re-open server.js citations and check B execution file
Bash Commit pool B execution file
[B] File `04_execution.md` của pool B đã commit (a4f8614). Tôi đã mở lại `server.js` để kiểm tra nguyên nhân mà sub-agent dẫn ra, và thấy đúng:
- checkout ở dòng 297–309 lưu nguyên `total_amount` và `shipping_address` lấy từ body, không đọc giỏ và không xóa giỏ;
- `GET /api/orders/:id` ở dòng 344–345 không kiểm token và không lọc theo người sở hữu đơn.

Còn chờ file của pool C. Xong file đó, tôi sẽ build lại workbook, thêm dòng AI-02, rồi gửi bạn các điểm cần chốt về phân loại lỗi của cả hai pool.
Bash Verify, commit C execution file, rebuild workbook
Bash Add AI-02 rows #47 and #48
Bash Extract open points for the student from both files
Cả hai pool đã có file kết quả và bảng phân loại lỗi đề xuất, đã commit và push. Đây là điểm dừng: bạn chốt phân loại lỗi trước khi tôi viết bug report và tạo issue trên GitHub.

**Kết quả chạy chính thức** (do bạn chạy; trùng khớp hoàn toàn với lần chạy dev toàn bộ):

| Pool | Chạy / pass / fail | File | Commit |
| --- | --- | --- | --- |
| [B] FR-08 | 50 / 4 / 46 | `apis/pool-b/04_execution.md` | a4f8614 |
| [C] FR-15 | 128 / 39 / 89 (5 case không tự động hóa) | `apis/pool-c/04_execution.md` | 5e5a0e8 |

Workbook đã build lại với cột kết quả (db446ee). Đã thêm dòng AI-02 #47 và #48. Phần nguyên nhân trong `server.js` mà sub-agent nêu, tôi đã tự mở lại code để kiểm, và đều khớp.

**Ứng viên lỗi sản phẩm (đề xuất):**

[B] Pool B:
- (1) Giỏ hàng không được xóa sau checkout. 17 case fail vì lỗi này, thêm 3 case không đạt precondition.
- (2) Server lưu nguyên `total_amount` client gửi lên: 8 case.
- (3) Không kiểm `shipping_address`: 8 case, thêm 1 case không đạt precondition.
- (4) Checkout giỏ rỗng vẫn tạo đơn: B-015, thêm B-049 không đạt precondition.
- (5) Lỗi trả về trang HTML có stack trace: B-008, B-039, B-041.
- (6) BOLA: đọc được đơn hàng của người khác qua `GET /api/orders/:id` (B-032).
- Phát hiện về đặc tả: B-026..B-028 nhận `403` trong khi case giả định `401`.

[C] Pool C:
- (1) POST, PUT, DELETE sản phẩm không kiểm token hay vai trò: 15 case.
- (2) Không kiểm giá trị trong body: 33 case.
- (3) Không kiểm kiểu JSON: 13 case.
- (4) Lỗi trả về có stack trace: 6 case.
- (5) Giá trả về dạng chuỗi khi id chẵn: 7 case.
- Phát hiện về đặc tả: 15 case nhận `200` trong khi case giả định `400` / `404`.

**Các điểm cần bạn quyết định:**

| # | Pool | Điểm | Lựa chọn | Đề xuất |
| --- | --- | --- | --- | --- |
| 1 | [B] | Xác nhận 6 ứng viên lỗi (1)–(6) | (a) xác nhận, mỗi lỗi một bug report và một issue; (b) đổi phân loại | (a) |
| 2 | [B] | Lỗi (3) và (4) dựa trên quyết định audit của bạn (§1.1 Q3, Q7, Q16), không dựa trên câu chữ trong [API] / [SRS] | (a) xếp là lỗi sản phẩm: request không bị từ chối mà còn tạo đơn, nên dù quy định mã lỗi nào case cũng fail; (b) xếp là phát hiện về đặc tả | (a), trong report có dẫn quyết định |
| 3 | [B] | Lỗi (5) cùng gốc với BUG-04 của pool A (không có middleware xử lý lỗi) | (a) thêm bằng chứng B-008, B-039, B-041 làm comment vào issue BUG-04; (b) mở bug mới | (a) |
| 4 | [B] | `500` của B-041 | (a) gộp vào (5); (b) tách thành bug riêng | (a) |
| 5 | [B] | 3 case `403` thay cho `401` | (a) giữ kết quả mong đợi, ghi là phát hiện về đặc tả; (b) đổi mã giả định | (a) |
| 6 | [C] | Xác nhận 5 ứng viên lỗi (1)–(5) | (a) xác nhận cả 5; (b) xác nhận một phần, phần còn lại đưa về audit | (a) |
| 7 | [C] | Lỗi (2) và (3) có cùng nguyên nhân trong code | (a) hai report riêng, vì (3) dựa trên quyết định của bạn về kiểu dữ liệu; (b) gộp một report | (a) |
| 8 | [C] | Lỗi (5): [API] không mô tả response của `GET /:id` | (a) lỗi sản phẩm: [SRS] FR-15 l. 196 quy định giá là số, và cùng một dòng dữ liệu là số trong danh sách và khi id lẻ; (b) phát hiện về đặc tả | (a) |
| 9 | [C] | `500` của C-119, C-124 | (a) gộp vào report (4), giống quyết định 2-a của pool A; (b) chỉ ghi là phát hiện về đặc tả | (a) |
| 10 | [C] | C-116, C-118 chỉ fail ở test mã trạng thái; dòng dữ liệu toàn `null` chỉ thấy trong `report.json` | (a) xếp vào lỗi (2), dùng `report.json` làm bằng chứng; (b) phát hiện về đặc tả | (a) |
| 11 | [C] | 15 phát hiện về đặc tả | (a) giữ kết quả mong đợi, giống quyết định 3-a của pool A; (b) sửa audit | (a) |
| 12 | [B] [C] | Ghi nhận ngoài case | Có báo cáo hay không, từng mục: login trả về mật khẩu dạng chữ thường (pool A đã có BUG-06, có thể thêm comment); thêm cùng một sản phẩm hai lần tạo hai dòng giỏ (FR-07, nằm ngoài FR-08) | Bạn chọn |

Sau khi bạn chốt, bước tiếp theo là bug report. Mỗi lỗi được xác nhận sẽ có một mục trong `bugs/BUG_REPORT.md` và một issue trên `thhuon/hcmus-software-testing-hw06`, kèm ảnh chụp màn hình. Lỗi trùng với BUG-04 / BUG-06 của pool A thì thêm comment vào issue có sẵn.
```

- **Used in:** evidence/runs/20261209-0337_official-pool-c-*; evidence/x-student-id/pool-c-*.png; apis/pool-b/04_execution.md, apis/pool-c/04_execution.md (AI-02 #47, #48); sub-agent briefs and run records: [apis/pool-b/agent-runs/](apis/pool-b/agent-runs/) 18_*, [apis/pool-c/agent-runs/](apis/pool-c/agent-runs/) 29_*

---

## Prompt060 – Claude Code (claude-opus-5-5)

- **Prompt sent:** 03:58 09/12/2026
- **Output received:** 04:12 09/12/2026
- **Feature / step:** Pools B and C – Triage decisions; bug report drafts
- **Purpose:** Confirm points 1–11 of the triage (option a) and decide the two observations outside the cases
- **Prompt (verbatim):**

```text
từ mục 1 - 11 mình chọn a hết
riêng mục cuối cho việc ghi nhận ngoài case, quyết định như sau
Login trả về mật khẩu plaintext (quan sát trong setup): thêm comment bổ sung bằng chứng vào issue BUG-06 của Pool A (không mở issue mới)
Thêm cùng sản phẩm hai lần tạo hai dòng giỏ (FR-07): chỉ ghi nhận ngắn gọn dưới dạng observation ngoài phạm vi trong tài liệu thực thi, không mở bug report hay issue mới vì nằm ngoài phạm vi FR-08 và FR-15
```

- **AI output (verbatim):**

```text
Bash See how pool A bugs were reported
Bash Read bug-reporting skill rules and report overview
Bash Find how pool A bug screenshots were captured
Bash Read triage headers, points and observations
Bash Record triage decisions in both execution files
Bash Commit triage decisions per pool
Tôi đã ghi các quyết định phân loại lỗi vào file kết quả của từng pool (c622b39, 5e8b424). Giờ tôi soạn brief để sub-agent viết nháp bug report.
Bash Read BUG-04 detail format and end of bug report
Bash Write bug-draft briefs for pools B and C
Agent Pool B bug report drafts
Agent Pool C bug report drafts
Tôi đã ghi các quyết định của bạn vào file kết quả của từng pool (c622b39, 5e8b424):
- Mục 1–11 đều theo phương án a.
- Login trả mật khẩu dạng chữ thường: thêm bằng chứng vào issue BUG-06 dưới dạng comment, không mở issue mới.
- Thêm cùng sản phẩm hai lần tạo hai dòng giỏ (FR-07): chỉ ghi chú ngắn là ngoài phạm vi, không viết bug report và không mở issue.

**Đang chạy:** hai sub-agent viết nháp bug report, mỗi pool một sub-agent. Các sub-agent chỉ viết nháp và chụp ảnh, **không đăng gì lên GitHub**.

| Pool | Bug mới | Comment vào issue có sẵn |
| --- | --- | --- |
| [B] | BUG-07 giỏ không xóa; BUG-08 lưu `total_amount` của client; BUG-09 không kiểm `shipping_address`; BUG-10 checkout giỏ rỗng; BUG-11 BOLA đơn hàng | #4 (BUG-04, stack trace); #6 (BUG-06, mật khẩu chữ thường) |
| [C] | BUG-12 không kiểm soát truy cập ghi sản phẩm; BUG-13 không kiểm giá trị; BUG-14 không kiểm kiểu JSON; BUG-15 giá dạng chuỗi khi id chẵn | #4; #6 |

Mỗi bug sẽ có một ảnh chụp thẻ request bị lỗi trong `report.html`, với token đã được che. Mức severity / priority chỉ là đề xuất, chờ bạn chốt.

Cần bạn xác nhận một điểm ở pool C. Lỗi (4), stack trace trong response lỗi của `/api/products`, có cùng nguyên nhân và cùng hành vi sai với BUG-04. Đây cũng là trường hợp bạn đã chọn comment cho pool B (mục 3-a). Vì vậy tôi cho viết nháp nó dưới dạng **comment vào #4**, thay vì mở issue mới như mục 6-a ("mỗi lỗi một issue"). Bạn xác nhận cùng lúc với severity nhé.

Khi có bản nháp, tôi sẽ review, gộp vào `bugs/BUG_REPORT.md`, rồi gửi bạn nội dung issue và comment để duyệt trước khi đăng.
Read /home/hg/source/software-testing/week06/bugs/screenshots/B-032.png
Bash Extract B bugs run record and scan drafts for tokens
[B] Bản nháp bug của pool B đã xong và tôi đã review:
- 5 bug mới (BUG-07..BUG-11).
- 2 comment, vào issue #4 và #6.
- 7 ảnh chụp.

Tôi đã mở ảnh `B-032.png` để kiểm tra: ảnh có `X-Student-Id: 23120046`, token đã được che, và response trả về đơn hàng `user_id` 21 cho buyer khác. Trong các bản nháp không còn JWT thật nào. Đang chờ bản nháp của pool C, rồi tôi sẽ gộp cả hai vào `bugs/BUG_REPORT.md`.
Bash Inspect draft structure of both pools
Bash Read overview rows and existing-entry lines of drafts
Bash Locate merge anchors in BUG_REPORT.md
Bash Merge B and C bug drafts into BUG_REPORT.md
Bash Read header rows to update
Bash Update bug report header rows
Bash Commit screenshots and merged bug report; check case maps
Bash Check how pool A uploaded issue images
Bash Read pool A bug AI-02 row and image hosting in issue #1
Bash Add AI-02 rows #49/#50 and fix code-facts line
Bash Fix design line ref; list bug severities and issue titles
Đã viết xong bản nháp bug report cho cả hai pool và đã commit; **chưa có gì được đăng lên GitHub**. Đây là điểm dừng: cần bạn duyệt trước khi tôi tạo issue.

**Những gì đã có trong repo:**
- `bugs/BUG_REPORT.md` có thêm BUG-07..BUG-15. Bằng chứng của pool B và C cũng đã được thêm vào hai mục BUG-04 và BUG-06 (5900fcc).
- 13 ảnh chụp thẻ request trong `report.html`, đã che token (dadb661, 56c70f9). Tôi đã mở lại ảnh `B-032.png` để kiểm tra; trong các bản nháp không còn JWT thật nào.
- Đã quyết định phân loại vào hai file `04_execution.md`, thêm dòng AI-02 #49 và #50.
- Sub-agent phát hiện `code-facts.md` ghi sai số dòng của `server.js` (163, đúng là 162). Tôi đã sửa (86a4f0e).

**1. Severity / priority đề xuất.** Thang đo dùng chung với pool A; "nhóm" là tracker nhóm HW02.

| Bug | Nội dung | Đề xuất | Lý do | Trùng tracker nhóm |
| --- | --- | --- | --- | --- |
| BUG-07 | [B] Giỏ không được xóa sau checkout | Medium / P2 | Sai quy tắc nhưng vẫn có cách tránh (tự xóa giỏ); đơn hàng tạo ra vẫn đúng | #14 (medium) |
| BUG-08 | [B] Lưu `total_amount` do client gửi | High / P1 | Tổng tiền sai và người dùng không tránh được. Issue #12 của chính bạn ở nhóm dùng Critical, bạn có thể nâng lên | #12, #13 |
| BUG-09 | [B] Không kiểm `shipping_address` | Medium / P2 | Vi phạm quy tắc validate | mới |
| BUG-10 | [B] Checkout giỏ rỗng tạo đơn tổng 0 | Medium / P3 | Đơn không có sản phẩm, không có tiền | #116 (medium) |
| BUG-11 | [B] BOLA: đọc được đơn của người khác | Critical / P1 | Lộ dữ liệu, vượt qua phân quyền | #130 (high) |
| BUG-12 | [C] Ghi sản phẩm không cần token hay quyền admin | Critical / P1 | Vượt qua phân quyền | #18–#20 (critical) |
| BUG-13 | [C] Không kiểm giá trị sản phẩm | High / P2 | Hệ thống nhận dữ liệu sai | #21–#29… (high) |
| BUG-14 | [C] Không kiểm kiểu JSON | Medium / P3 | Cùng mức với BUG-03 | mới |
| BUG-15 | [C] Giá trả về dạng chuỗi khi id chẵn | Medium / P2 | Sai kiểu dữ liệu, vẫn có cách tránh | mới |

Comment vào issue có sẵn: #4 (BUG-04, stack trace) nhận bằng chứng của B và C; #6 (BUG-06, mật khẩu dạng chữ thường) nhận bằng chứng của B và C.

**2. Lỗi (4) của pool C nên là comment vào #4 hay issue mới?** Tôi đã cho viết nó thành comment, giống quyết định của bạn cho pool B ở mục 3-a: cùng nguyên nhân, cùng hành vi sai, chỉ khác endpoint. Mục 6-a của bạn lại ghi "mỗi lỗi một issue". Lựa chọn:
- (a) Comment vào #4. Tôi đề xuất cách này.
- (b) Mở issue mới BUG-16.

**3. Đồng ý cho tôi đăng lên `thhuon/hcmus-software-testing-hw06` không?** Nếu đồng ý, tôi sẽ:
- tạo 9 issue mới bằng `gh issue create`, gắn label `bug`, `severity: …`, `pool: B|C`;
- đăng 4 comment vào #4 và #6;
- nhúng ảnh bằng link `github.com/…/blob/<sha>/…?raw=true`, giống cách đã làm với pool A.

Sau đó tôi ghi link issue vào bug report, vào hai file `04_execution.md` và vào workbook. Bạn có thể đọc trước nội dung từng issue và comment ở các file sau:
- `/tmp/claude-1000/s/535116457231/scratchpad/pool-b-bugs/` (`issue-BUG-07.md` … `issue-BUG-11.md`, `comment-BUG-04-pool-b.md`, `comment-BUG-06-pool-b.md`)
- `/tmp/claude-1000/s/535116457231/scratchpad/pool-c-bugs/` (`issue-BUG-12.md` … `issue-BUG-15.md`, `comment-BUG-04-pool-c.md`, `comment-BUG-06-pool-c.md`)

Một điểm tùy chọn: tiêu đề của #4 hiện chỉ nhắc forgot / reset-password. Bạn có muốn đổi thành tiêu đề rộng hơn, ví dụ "… on several endpoints", không?
```

- **Used in:** apis/pool-b/04_execution.md, apis/pool-c/04_execution.md §3, §5; bugs/BUG_REPORT.md BUG-07..BUG-15; bugs/screenshots/B-*.png, C-*.png (AI-02 #49, #50); sub-agent briefs and run records: [apis/pool-b/agent-runs/](apis/pool-b/agent-runs/) 19_*, [apis/pool-c/agent-runs/](apis/pool-c/agent-runs/) 30_*

---

## Prompt061 – Claude Code (claude-opus-5-5)

- **Prompt sent:** 04:21 09/12/2026
- **Output received:** 04:23 09/12/2026
- **Feature / step:** Pools B and C – Bugs: severity and filing
- **Purpose:** Confirm the severities, the pool C stack-trace comment on #4, and approve filing issues #7–#15 and four comments
- **Prompt (verbatim):**

```text
1. Severity / priority (BUG-07..BUG-15): chấp nhận toàn bộ mức đề xuất trong bảng (BUG-07 Medium/P2, BUG-08 High/P1, BUG-09 Medium/P2, BUG-10 Medium/P3, BUG-11 Critical/P1, BUG-12 Critical/P1, BUG-13 High/P2, BUG-14 Medium/P3, BUG-15 Medium/P2).
2. Lỗi (4) của Pool C (stack trace): chọn (a) — đăng thành comment vào issue #4 (comment-BUG-04-pool-c.md), thống nhất với cách xử lý của Pool B và Pool A.
3. Đăng lên thhuon/hcmus-software-testing-hw06: đồng ý — tạo 9 issue mới (BUG-07..BUG-15) bằng gh issue create với đủ label (bug, severity: ..., pool: B|C), đăng 4 comment vào #4 và #6, nhúng ảnh qua link ...?raw=true, sau đó cập nhật link issue vào bugs/BUG_REPORT.md, hai file 04_execution.md và workbook.
4. Tùy chọn đổi tiêu đề #4: giữ nguyên tiêu đề hiện tại của #4 (chỉ thêm comment bằng chứng).
```

- **AI output (verbatim):**

```text
Bash Inspect issue/comment drafts, labels and existing issues
Bash Record confirmed severities and push
Bash Build final issue and comment bodies with image links
Bash Verify every screenshot is in the pushed commit
Mọi ảnh đều đã có trong commit đã push. Giờ tôi tạo 9 issue.
Bash Create the nine GitHub issues
Bash Post the four comments on issues 4 and 6
Bash Verify filed issues and find placeholders to update
Bash Write issue links into BUG_REPORT.md
Bash Verify overview links and commit
Bash See how bug IDs are linked in execution files and workbook
Đã tạo 9 issue (#7–#15) và đăng 4 comment; link đã được ghi vào bug report. Giờ tôi gắn mã bug vào từng case trong hai file `04_execution.md`.
Bash Inspect case-bug map values and table headers
Bash Link failed cases to bug IDs in both execution files
Bash Commit bug links, rebuild workbook, update AI-02
Đã đăng lên GitHub đúng như bạn duyệt. Phần bug report của pool B và C đã xong.

**Trên `thhuon/hcmus-software-testing-hw06`:**
- 9 issue mới, [#7–#15](https://github.com/thhuon/hcmus-software-testing-hw06/issues). Mỗi issue có label `bug`, `severity: …`, `pool: B|C` và đã gán cho `thhuon`. Tôi đã liệt kê lại danh sách issue để kiểm: label và người được gán đều đúng.
  - Pool B: #7 giỏ không xóa, #8 lưu `total_amount` của client, #9 không kiểm `shipping_address`, #10 checkout giỏ rỗng, #11 BOLA đơn hàng.
  - Pool C: #12 ghi sản phẩm không cần quyền, #13 không kiểm giá trị, #14 không kiểm kiểu JSON, #15 giá dạng chuỗi khi id chẵn.
- 4 comment bằng chứng: 2 comment vào #4 (stack trace, cho pool B và pool C) và 2 comment vào #6 (mật khẩu dạng chữ thường, cho pool B và pool C). Tiêu đề #4 giữ nguyên.
- Ảnh được nhúng bằng link `blob/f70da56…/bugs/screenshots/…?raw=true`, trỏ tới commit đã push.

**Trong repo (đã commit và push):**
- Mức severity bạn chốt đã được ghi lại (f70da56). Link issue và link comment đã nằm trong `bugs/BUG_REPORT.md` (a4b7b45).
- Đã gắn mã bug vào từng case fail: 43 case ở B (90b38d3) và 74 case ở C (0deaeb0). Các case "phát hiện về đặc tả" không gắn bug.
- Workbook đã build lại: tổng cộng 141 case gắn bug (7ddcd00). Đã cập nhật dòng AI-02 #49 và #50.

**Bạn tự làm (cần tài khoản GitHub của bạn):**
1. Mở thử một issue, ví dụ [#11](https://github.com/thhuon/hcmus-software-testing-hw06/issues/11), và xem ảnh có hiện không. Repo đang để private, và lúc làm pool A tôi chưa kiểm được trên trình duyệt rằng ảnh hiện ra.
2. Chụp lại trang Issues (lọc `[23120046]`) để có cả #1–#15, ghi đè `bugs/screenshots/issues-hw06.png`. Chụp thêm từng issue mới nếu bạn muốn có bằng chứng như pool A.

**Còn lại để hoàn thành bài** (theo `CLAUDE.md`, các việc dưới đây làm sau khi cả hai pool xong):
- CI: thêm các case lỗi đã biết của B và C vào nhóm known-defects; tạo 2 commit mẫu (tất cả pass / đúng 1 case fail); viết `ci/CI_REPORT.md`.
- Báo cáo: các mục pool B và C trong `HW06_Report.md`, test summary tổng trong `README.md`.
- AI Critique và bảng tự đánh giá điểm: tôi viết nháp, bạn sửa lại.
- `postman/POSTMAN_FEATURES.md`: tùy chọn, cần Postman Desktop nếu muốn dùng thêm tính năng.
- Thiết kế bộ sinh test (brief §7): sơ đồ phải do bạn tự vẽ.
- Ghi prompt log cho phiên này, rồi xuất file và nộp bài.

Bạn muốn tôi làm tiếp phần nào trước? Tôi đề xuất làm **báo cáo pool B và C, rồi tới CI**.
```

- **Used in:** GitHub issues #7–#15 and comments on #4, #6; bugs/BUG_REPORT.md; apis/pool-b/04_execution.md, apis/pool-c/04_execution.md (bug links); test-cases/HW06_Test_Cases.xlsx (AI-02 #49, #50)

---

## Prompt062 – Claude Code (claude-opus-5-5)

- **Prompt sent:** 04:42 09/12/2026
- **Output received:** 04:55 09/12/2026
- **Feature / step:** Report sections of pools B and C; CI workflow
- **Purpose:** Continue with the report sections, then CI
- **Prompt (verbatim):**

```text
ok làm tiếp đi
```

- **AI output (verbatim):**

```text
Bash Inspect report and README structure
Bash Read pool A report sections and README summary
Bash Locate the writing-test-reports skill
Bash Write report-section briefs for pools B and C
Agent Pool B report sections
Agent Pool C report sections
Hai sub-agent đang viết nháp phần báo cáo của pool B và C. Trong lúc chờ, tôi xem lại trạng thái CI để chuẩn bị bước kế tiếp.
Bash Inspect CI workflow, CI environment and CI report
Bash Read collection-level CI script and rest of workflow and report
Tôi đã đọc lại cấu hình CI. Khi thêm pool B và C vào CI có một rủi ro cần lường trước. Ở CI, các case lỗi đã biết bị bỏ qua trong nhóm gate, nên số sản phẩm được tạo ra trước mỗi case sẽ khác với lần chạy chính thức. Vì vậy id của sản phẩm setup có thể đổi từ lẻ sang chẵn. Khi đó, khoảng 9 case của pool C đang pass "nhờ id lẻ" (lỗi BUG-15) có thể fail ở nhóm gate. Tôi sẽ cho chạy CI thật rồi đưa bạn phương án xử lý.

Đang chờ hai sub-agent viết nháp phần báo cáo B và C.
No response requested.
Write /tmp/claude-1000/s/535116457231/scratchpad/pool-c-report/report-draft.md
Bash Inspect pool B report draft structure
Bash Merge B and C sections and summary rows into the report and README
Bash Extract run records and spot-check §5.4
Bash Commit report sections and AI-02 row
Báo cáo B và C đã gộp xong (ad7d13f). Giờ tôi chuyển sang bước CI.
Bash Read CI report §4 and recent workflow runs
Bash Write the CI brief for pools B and C
Agent CI workflow for pools B and C
Phần báo cáo pool B và C đã xong và đã commit, push (ad7d13f):
- Đã gộp mục §5 (API B), §6 (API C), các dòng bug ở §9 và dòng test summary ở §11 vào `HW06_Report.md`, cùng các dòng B, C và dòng tổng trong `README.md` §2.
- Tổng 3 API: AI sinh 234 case; nhãn audit 195 VALID / 0 INVALID / 39 INCOMPLETE; bạn thêm 24 case, thành 258 case cuối. Đã chạy 252 case: 82 pass, 170 fail, ứng với 15 bug.
- Mọi số khớp với workbook. Đã thêm dòng AI-02 #51.

Văn bản viết theo ngôi thứ nhất như mục của pool A. Bạn nên đọc lại và sửa giọng văn ở §5 và §6.

**Đang chạy:** một sub-agent thêm pool B và C vào CI:
- thêm 135 case fail của B và C vào danh sách lỗi đã biết;
- thêm các bước Newman của B và C vào workflow;
- chạy thử cục bộ đúng như job CI, trên một backend dùng chung;
- cập nhật `ci/CI_REPORT.md` §1.

Nếu nhóm gate có case fail vì vấn đề id chẵn / lẻ đã nói ở trên, sub-agent sẽ chỉ báo lại kèm các phương án, không tự sửa. Khi đó tôi sẽ hỏi bạn.
Bash Verify gate C failures and pending changes
Bash Commit local CI check evidence and run records
Đã thêm pool B và C vào CI. Sub-agent chạy thử cục bộ đúng như job trên GitHub và phát hiện một vấn đề cần bạn quyết định. Tôi **chưa commit và chưa push** workflow, vì push lúc này sẽ cho ra một lần chạy CI màu đỏ.

**Đã làm (chưa commit):**
- Danh sách lỗi đã biết `knownDefectCases` tăng từ 35 lên 170 ID: pool A 35, pool B 46, pool C 89, đúng bằng các case fail trong lần chạy chính thức.
- Workflow có thêm 14 bước: 7 bước gate và 7 bước known-defects cho B và C, với đúng các folder và file dữ liệu của lần chạy chính thức.
- Đã cập nhật `ci/CI_REPORT.md` §1.

**Kết quả chạy thử cục bộ** (20 lượt Newman trên một backend, đã commit ở 2caca7d):
- Nhóm gate: pool A 39/39 pass, pool B 4/4 pass, **pool C 34/39 pass**.
- Nhóm known-defects: 170 case chạy, 167 fail và 3 pass. Ba case pass là C-045, C-046, C-061, vì lần này id sản phẩm của chúng là số lẻ.
- Không case nào nằm ở cả hai nhóm, và không case nào bị sót.

**Cần bạn quyết định: 5 case gate của pool C fail ở CI** (C-036, C-041, C-049, C-062, C-082).
- **Vấn đề:** các case này đọc lại sản phẩm bằng `GET /api/products/:id`, và API trả `price` dạng chuỗi khi id chẵn (BUG-15). Ở nhóm gate, các case lỗi đã biết bị bỏ qua nên không tạo sản phẩm, làm id của sản phẩm setup bị lệch. Ví dụ, C-036 được id 22 thay vì 23 như lần chạy chính thức.
- **Vì sao bạn quyết:** việc case nào thuộc nhóm nào, và có đổi cách thiết kế case hay không, là quyết định của bạn (`CLAUDE.md` › CI/CD). Cách xử lý ảnh hưởng trực tiếp đến commit mẫu "tất cả pass".
- **Lựa chọn:**
  - **(a) Đề xuất:** chuyển 8 case gate của pool C có đọc `body.price` theo id vào known-defects, ghi lý do là BUG-15: C-036, C-041, C-044, C-049, C-059, C-062, C-065, C-082. Ba case C-044, C-059, C-065 tuy chưa fail, nhưng sẽ lệch theo khi 5 case kia bị bỏ qua. Gate của pool C còn 31 case và không còn phụ thuộc id chẵn / lẻ. Tôi sẽ ghi chú trong CI_REPORT rằng danh sách lỗi đã biết khác bảng phân loại ở 8 case này.
  - (b) Chỉ chuyển đúng 5 case đang fail. Cách này không ổn định: id của các case sau lại lệch tiếp, và mỗi lần chỉnh phải chạy thử lại.
  - (c) Sửa phần setup để luôn tạo sản phẩm có id lẻ. Cách này đổi case và collection, và che mất BUG-15 trong các case đó.
  - (d) Giữ nguyên và chấp nhận job đỏ. Khi đó không có được commit mẫu "tất cả pass" mà brief yêu cầu.

Một thay đổi nhỏ khác: sub-agent đổi tên các bước của pool A thành "Gate – pool A …" để thống nhất. Các thư mục báo cáo của pool A không đổi.

Khi bạn chọn, tôi sẽ áp dụng, chạy thử cục bộ lại, rồi commit, push và theo dõi lần chạy thật trên GitHub Actions. Sau đó là hai commit mẫu: một lần tất cả pass, một lần có đúng 1 case fail.
```

- **Used in:** HW06_Report.md §5, §6, §9, §11; README.md §2; .github/workflows/api-tests.yml, postman/environments/ci.postman_environment.json, ci/CI_REPORT.md §1 (AI-02 #51, #52); sub-agent briefs and run records: [apis/pool-b/agent-runs/](apis/pool-b/agent-runs/) 20–21_*, [apis/pool-c/agent-runs/](apis/pool-c/agent-runs/) 31–32_*

---

## Prompt063 – Claude Code (claude-opus-5-5)

- **Prompt sent:** 05:09 09/12/2026
- **Output received:** 05:24 09/12/2026
- **Feature / step:** CI – id-parity gate cases
- **Purpose:** Choose option (a): list the eight id-parity cases of pool C under known defects, note it in the CI report, accept the pool A step rename
- **Prompt (verbatim):**

```text
Chốt chọn phương án (a) cho vấn đề 5 case gate của Pool C fail ở CI:
1. Chuyển cả 8 case gate của Pool C có đọc `body.price` theo id (C-036, C-041, C-044, C-049, C-059, C-062, C-065, C-082) sang nhóm `knownDefectCases` (ghi lý do là BUG-15), giữ nhóm gate của Pool C gồm 31 case ổn định, không phụ thuộc id chẵn/lẻ.
2. Ghi chú rõ trong `ci/CI_REPORT.md` việc danh sách lỗi đã biết trên CI khác với bảng phân loại gốc ở 8 case này.
3. Chấp nhận việc đổi tên các bước của Pool A sang "Gate – pool A …" để thống nhất mà vẫn giữ nguyên các thư mục báo cáo của Pool A.
sau đó hãy thực hiện các bước tiếp theo
```

- **AI output (verbatim):**

```text
Bash Write the CI parity-decision brief
Agent Apply CI parity decision and recheck
Đã giao việc áp dụng phương án (a) cho một sub-agent, gồm ba phần:
- Thêm 8 case vào danh sách lỗi đã biết, nâng tổng lên 178 ID.
- Ghi chú trong `ci/CI_REPORT.md` về 8 case khác với bảng phân loại gốc, và về việc đổi tên các bước của pool A.
- Chạy lại bản sao cục bộ của job CI. Mục tiêu là nhóm gate không còn case fail: pool A 39, pool B 4, pool C 31.

Khi lần chạy cục bộ sạch, tôi sẽ commit, push và theo dõi lần chạy thật trên GitHub Actions. Sau đó tôi làm hai commit mẫu cho CI report: một lần tất cả pass, và một lần có đúng 1 case fail.
Bash Verify the list, commit the second local check
Bash Commit and push the CI change, list the triggered run
Bash Watch the GitHub Actions run until it finishes
Lần chạy thật trên GitHub có màu xanh. Tôi tải artifact về để lấy số liệu.
Bash Download CI artifact and count cases per call
Bash Commit the one-failing sample and push
Bash Watch the one-failing run and check its counts
Bash Check all gate counts, revert the sample and push
Bash Watch the restore run and get run times
Bash Read CI report §2–§3
Bash Fill CI report §2–§3 and commit
Bash Add AI-02 row #52 for CI
Phần CI cho pool B và C đã xong. Cả hai lần chạy mẫu trên GitHub Actions đều ra đúng như mong đợi.

| Lần chạy | Commit | Kết quả |
| --- | --- | --- |
| Tất cả pass | `546507b` · [run 48174194085](https://github.com/thhuon/hcmus-software-testing-hw06/actions/runs/48174194085) | ✅ Xanh. Gate 74/74 pass (A 39, B 4, C 31). Nhóm known-defects chạy 178 case, 170 fail; 8 case lệch chẵn / lẻ pass vì lần này có id lẻ. |
| Đúng 1 case fail | `7e9d14a` (bỏ B-032 khỏi danh sách lỗi đã biết) · [run 48174786774](https://github.com/thhuon/hcmus-software-testing-hw06/actions/runs/48174786774) | ❌ Đỏ. Chỉ bước "Gate – pool B main folders" fail, và chỉ case B-032 fail (BOLA, BUG-11). |
| Khôi phục | `12f1feb` (đưa B-032 trở lại danh sách) · [run 48175369218](https://github.com/thhuon/hcmus-software-testing-hw06/actions/runs/48175369218) | ✅ Xanh |

Tôi chọn B-032 cho lần chạy mẫu fail vì lỗi này luôn xuất hiện, không phụ thuộc thứ tự chạy hay id. Bạn muốn dùng case khác thì báo tôi.

**Đã ghi vào repo:**
- `ci/CI_REPORT.md` §1 có ghi chú về 8 case khác với bảng phân loại gốc (quyết định (a) của bạn) và về việc đổi tên các bước của pool A.
- §2–§3 ghi commit, link lần chạy và số case lấy từ artifact của từng lần chạy (92f56dc).
- Đã thêm dòng AI-02 #52.

**Cần bạn chụp màn hình** (trang GitHub Actions cần đăng nhập, nên tôi không chụp được):
1. Lần chạy xanh [48174194085](https://github.com/thhuon/hcmus-software-testing-hw06/actions/runs/48174194085), lưu thành `ci/screenshots/run-all-passing.png`.
2. Lần chạy đỏ [48174786774](https://github.com/thhuon/hcmus-software-testing-hw06/actions/runs/48174786774), mở bước "Gate – pool B main folders" để thấy B-032 fail, lưu thành `ci/screenshots/run-one-failing.png`.
3. Trang Issues có đủ #1–#15, ghi đè `bugs/screenshots/issues-hw06.png`. Lúc đó mở thử một issue, ví dụ #11, xem ảnh có hiện không.

Bạn chụp xong thì báo, tôi sẽ commit.

**Việc còn lại:**
- Viết nháp AI Critique (brief §10) và bảng tự đánh giá điểm; bạn sửa lại sau.
- `postman/POSTMAN_FEATURES.md`: phần tùy chọn, dùng Postman Desktop.
- Thiết kế bộ sinh test (brief §7): sơ đồ phải do bạn tự vẽ.
- Ghi prompt log cho phiên này.
- Xuất PDF, tạo `git_log.txt` và đóng file zip để nộp.

Bạn muốn tôi làm tiếp phần nào? Tôi đề xuất ghi **prompt log** trước, vì phiên này đã dài, rồi viết nháp **AI Critique và bảng tự đánh giá**.
```

- **Used in:** postman/environments/ci.postman_environment.json; ci/CI_REPORT.md §1–§3; GitHub Actions runs 48174194085, 48174786774, 48175369218 (AI-02 #52); sub-agent briefs and run records: [apis/pool-b/agent-runs/](apis/pool-b/agent-runs/) 22_*, [apis/pool-c/agent-runs/](apis/pool-c/agent-runs/) 33_*

---

## Prompt064 – Claude Code (claude-opus-5-5)

- **Prompt sent:** 05:36 09/12/2026
- **Output received:** 05:36 09/12/2026
- **Feature / step:** Bugs – which tracker
- **Purpose:** Ask whether the bugs were filed on the group repository or the personal one
- **Prompt (verbatim):**

```text
bạn báo bug lên repo nhóm hay repo cá nhân
```

- **AI output (verbatim):**

```text
Tôi báo bug lên **repo cá nhân của bạn**, [`thhuon/hcmus-software-testing-hw06`](https://github.com/thhuon/hcmus-software-testing-hw06/issues), không phải repo nhóm. Có ba điểm:
- **Issue mới chỉ nằm trên repo cá nhân.** BUG-01..BUG-06 của pool A là #1–#6. BUG-07..BUG-15 của pool B và C là #7–#15. Bốn comment bổ sung bằng chứng (pool B và C) cũng nằm trên #4 và #6 của repo này.
- **Lý do không dùng repo nhóm:** ngày 08/12/2026 bạn đã chốt cho HW06 dùng trang Issues của repo này, theo brief §6.5 ("your GitHub Issues page"). Điều này đã ghi trong `CLAUDE.md` › Bug reports. HW04 và HW05 dùng repo nhóm HW02, còn HW06 thì không.
- **Repo nhóm `angquoc/software-testing-2026-HW02-group` chỉ được đọc để đối chiếu.** Tôi tìm xem bug đã có ai báo chưa, rồi ghi "same defect as group #n" vào cột Outcome của `bugs/BUG_REPORT.md`. Ví dụ: BUG-07 trùng #14, BUG-11 trùng #130, BUG-12 trùng #18–#20. Tôi **không** tạo issue hay comment nào trên repo nhóm.

Nếu bạn muốn báo thêm lên repo nhóm (ví dụ comment bằng chứng vào các issue trùng), đó là việc đăng ra ngoài. Tôi sẽ soạn nội dung để bạn duyệt trước rồi mới gửi.
```

- **Used in:** not used (answer in chat)

---

## Prompt065 – Claude Code (claude-opus-5-5)

- **Prompt sent:** 05:36 09/12/2026
- **Output received:** 05:37 09/12/2026
- **Feature / step:** Bugs – which tracker
- **Purpose:** Ask the agent to check the brief and the earlier homework on where to file issues
- **Prompt (verbatim):**

```text
check lại yêu cầu đề bài báo issue lên repo nhóm hay cá nhân, các bài trước dùng repo nhóm
```

- **AI output (verbatim):**

```text
Bash Search the brief for issue tracker and group rules
Bash Compare issue rules in earlier homework briefs
Bash Find HW04/HW05 briefs and form field
Bash See why HW04/HW05 used the group repo
Bash Check group repo README for HW06 rules (read-only)
README của repo nhóm có nhắc HW06, tôi đọc mục 8 để xem quy định cụ thể.
Bash Read group README section 8 (HW06) and its last change
Bash Read the rest of group §8.4 and existing HW06 issues
Tôi đã đọc lại, và có một điểm lệch cần bạn quyết định. Đề bài nói chung chung, còn quy định của nhóm thì yêu cầu báo bug HW06 lên **repo nhóm**, nhưng tôi đã báo hết lên repo cá nhân.

**Các nguồn nói gì:**

| Nguồn | Nội dung |
| --- | --- |
| Đề HW06 §6.5 (bài cá nhân, "Individual Assignment") | "Report any genuine bugs … on **your** GitHub Issues page" — không ghi rõ repo nhóm hay repo cá nhân |
| Đề HW02 §4 (để so sánh) | "on **your group's** GitHub Issues page" — ghi rõ repo nhóm |
| README repo nhóm `angquoc/software-testing-2026-HW02-group` **§8.4 HW06** | "Bug của HW06 **báo ở repo này**, template Bug report, nền tảng API (backend)". Bug đã có issue: **không tạo issue mới**, comment vào issue cũ, ghi rõ "HW06", tên request và ảnh. Label: `severity`, `pool`, `platform: api`, `technique: …`, `hw: HW06`, và `ai: missed` nếu chỉ case bạn tự thêm mới tìm ra |
| Thực tế nhóm | An và Ngọc đã báo bug HW06 lên repo nhóm (#124–#133, label `hw: HW06`) |
| HW04, HW05 của bạn | Đều báo lên repo nhóm (README nhóm §6, §7.4) |
| `CLAUDE.md` HW06 | Ghi bạn chốt ngày 08/12 dùng repo cá nhân, dựa theo chữ "your" trong đề. Tôi đã làm theo dòng này, nên 15 issue (#1–#15) hiện **chỉ có trên repo cá nhân** |

**Cần bạn quyết định:**
- **Vấn đề:** cách làm hiện tại khớp với chữ trong đề, nhưng trái quy định nhóm §8.4.
- **Vì sao bạn quyết:** đây là quy ước của nhóm, và việc đăng lên repo nhóm là đăng ra ngoài.
- **Lựa chọn:**
  - **(a) Đề xuất: giữ #1–#15 ở repo cá nhân, và báo thêm lên repo nhóm theo §8.4.** Bug nào nhóm đã có issue thì comment ghi "HW06" kèm bằng chứng, như tracker nhóm đã ghi trong cột Outcome của bug report:

    | Bug | Issue nhóm sẽ comment |
    | --- | --- |
    | BUG-01 | #3 |
    | BUG-02 | #2, #8 |
    | BUG-05 | #91 |
    | BUG-06 | #121 |
    | BUG-07 | #14 |
    | BUG-08 | #12, #13 |
    | BUG-10 | #116 |
    | BUG-11 | #130 |
    | BUG-12 | #18–#20 |
    | BUG-13 | #21–#29, #32, #38, #39 |

    Tạo issue mới trên repo nhóm cho các bug nhóm chưa có: BUG-03, BUG-04 (cho các endpoint forgot/reset, checkout, products), BUG-09, BUG-14, BUG-15. Cách này đáp ứng cả đề lẫn quy định nhóm, và không phải sửa lại những gì đã nộp.
  - (b) Chỉ dùng repo nhóm: báo lại lên repo nhóm, rồi đóng #1–#15 ở repo cá nhân kèm link sang repo nhóm. Cách này nhiều thay đổi hơn và mất phần bằng chứng đang nằm cùng repo nộp bài.
  - (c) Giữ nguyên, chỉ dùng repo cá nhân. Cách này trái §8.4 của nhóm.

Nếu chọn (a), tôi sẽ soạn nội dung các comment và issue cho repo nhóm theo đúng mẫu §8.4 (tiếng Việt như các issue của nhóm, đủ label), gửi bạn duyệt trước rồi mới đăng. Sau đó tôi cập nhật `CLAUDE.md` và bug report.

**Hai điểm nhỏ khác ở README nhóm:**
- Dòng của bạn trong bảng phân công §8.1 vẫn trống. Bạn chọn FR-03 / FR-08 / FR-15; bạn tự điền, hoặc tôi soạn để bạn duyệt.
- Quy ước commit nhóm §8.3 dùng `[A-FR01][gen]`, `[CI][pipeline]`…, còn repo của bạn đang dùng `[A-FR03][generate]`, `[ci]` theo `CLAUDE.md`. Các commit đã có thì không sửa lại được. Bạn có muốn đổi sang quy ước nhóm cho các commit từ giờ không?
```

- **Used in:** not used (answer in chat: brief §6.5, group README §8.4)

---

## Prompt066 – Claude Code (claude-opus-5-5)

- **Prompt sent:** 05:38 09/12/2026
- **Output received:** 05:39 09/12/2026
- **Feature / step:** Bugs – which tracker
- **Purpose:** Check that grading relies on the issue screenshots, not on the repository
- **Prompt (verbatim):**

```text
theo tôi hiểu, thầy check việc tạo issue bằng ảnh chụp màn hình được đính kèm đúng ko, chứ làm ở repo nào thì ko quan trọng?
```

- **AI output (verbatim):**

```text
Đúng phần lớn. Theo câu chữ của đề, cái được chấm là **bằng chứng bug đã được báo kèm ảnh**, còn đề không quy định phải báo ở repo nào.

**Đề HW06 yêu cầu:**
- §6.5: báo bug "both in the Markdown report and on your GitHub Issues page, with a screenshot attached to each issue". Tức là mỗi issue phải có ảnh.
- §14, phần nộp bài: "Bug report, with screenshots of the bugs on the GitHub Issues page". Tức là cần ảnh chụp trang Issues.
- Đề **không** ghi phải dùng repo nhóm. HW02 thì ghi rõ "your group's", còn HW06 chỉ ghi "your", và HW06 là bài cá nhân.

Vì vậy, báo ở repo cá nhân vẫn đáp ứng đề, miễn là đủ hai thứ dưới đây.

**Hai điều cần lưu ý để bằng chứng trên repo cá nhân đủ:**
1. **Ảnh trong issue phải hiện được.** Ảnh được nhúng bằng link tới file trong repo. Repo đang private nên chỉ bạn xem được; khi chuyển sang public lúc nộp (§14 yêu cầu link repo public) thì ai cũng xem được. Bạn nên mở thử một issue, ví dụ #11, để chắc ảnh hiện. Repo public còn có lợi là thầy / TA bấm link sẽ thấy issue thật, không chỉ thấy ảnh chụp.
2. **Ảnh chụp trang Issues có đủ #1–#15.** Repo cá nhân chỉ chứa issue của HW06, nên không cần lọc label như ở repo nhóm.

**Phần không liên quan tới điểm, nhưng liên quan tới nhóm:** README nhóm §8.4 là quy ước nội bộ của nhóm, không phải yêu cầu của đề. Nếu không theo, bạn không mất điểm theo đề, nhưng lệch với An và Ngọc, vì hai bạn đều báo lên repo nhóm.

**Đề xuất của tôi:** giữ nguyên repo cá nhân làm nơi báo bug chính, đúng như bạn chốt ngày 08/12, vì nó đã đủ theo đề. Việc comment thêm lên repo nhóm chỉ là để giữ quy ước nhóm. Có thể làm sau, hoặc bỏ qua nếu nhóm không bắt buộc. Bạn muốn:
- (a) giữ nguyên, chỉ dùng repo cá nhân; hay
- (b) giữ repo cá nhân và comment thêm lên các issue trùng ở repo nhóm (tôi soạn để bạn duyệt trước khi gửi)?
```

- **Used in:** not used (answer in chat)

---

## Prompt067 – Claude Code (claude-opus-5-5)

- **Prompt sent:** 05:39 09/12/2026
- **Output received:** 05:39 09/12/2026
- **Feature / step:** Submission – repository link
- **Purpose:** Ask whether the brief requires the repository link
- **Prompt (verbatim):**

```text
yêu cầu bài này có yêu cầu là đính kèm link repo như bài tập trước ko
```

- **AI output (verbatim):**

```text
Bash Read the brief's submission section and link requirements
Bash Check repo link in README and repo visibility
Có. Đề §14 liệt kê link repo trong danh sách nội dung bắt buộc của file zip:

> "The public GitHub repository link (collections, scripts, and reports)."

Link này phải là repo **public**, chứa collection, script và các report.

**Hiện trạng:**
- Link đã có ở `README.md` dòng 9: `https://github.com/thhuon/hcmus-software-testing-hw06`. README nằm trong zip, nên phần "đính kèm link" đã đủ.
- Repo **vẫn đang PRIVATE** (tôi vừa kiểm). Theo quyết định trước đó, bạn để private khi làm và chuyển sang public lúc nộp. README nhóm §8.2 cũng ghi như vậy.

**Vì sao việc chuyển public quan trọng với các câu bạn vừa hỏi:**
- Issue #1–#15 nằm trong chính repo này. Khi repo public, thầy / TA bấm link sẽ xem được issue thật cùng ảnh nhúng trong đó. Như vậy báo bug ở repo cá nhân càng hợp lý.
- CI report (§14: "with screenshots and links") có link tới các lần chạy GitHub Actions. Link này chỉ mở được khi repo public.
- Nếu quên chuyển, mọi link (issue, lần chạy CI, file evidence) đều báo 404 với người chấm, và chỉ còn ảnh chụp làm bằng chứng.

**Bạn tự làm lúc nộp**, vì đổi chế độ hiển thị repo là việc của tài khoản bạn: Settings → General → Danger Zone → *Change repository visibility* → Public. Trước khi chuyển, chạy bước dọn dẹp đã ghi trong `CLAUDE.md`: xóa các bản `*.vi.md` và tài liệu môn học khỏi repo. Tôi sẽ nhắc lại bước này trong danh sách kiểm tra khi đóng gói bài nộp.
```

- **Used in:** not used (answer in chat: brief §14)

---

## Prompt068 – Claude Code (claude-opus-5-5)

- **Prompt sent:** 05:41 09/12/2026
- **Output received:** 05:41 09/12/2026
- **Feature / step:** Submission – repository link
- **Purpose:** Ask whether the earlier homework's split of repositories was a problem
- **Prompt (verbatim):**

```text
vậy ở bài tập trước, mình nộp link repo cá nhân nhưng issue được tạo ở repo nhóm thì có sao ko
```

- **AI output (verbatim):**

```text
Bash Check group repo visibility and earlier reports' issue links
Không sao. Cách bạn làm ở HW04 và HW05 vẫn ổn, vì người chấm vẫn lần ra và xem được issue:

- **Repo nhóm đang PUBLIC** (tôi vừa kiểm), nên thầy / TA mở link là xem được issue thật cùng ảnh đính kèm.
- **Bài nộp có link trỏ thẳng tới issue ở repo nhóm**, nên không cần tự đi tìm:
  - `week04/README.md` dòng 35: "GitHub Issues: HW02 group repo, label `hw: HW04`", kèm link lọc sẵn theo label.
  - `week05/README.md` dòng 40 có link tới #119. `HW05_Report.md` ghi rõ tracker là repo nhóm (README nhóm §7.4).
- **Ảnh chụp trang Issues** (lọc theo `hw: HW04` / `hw: HW05`) nằm trong zip, đúng phần "screenshots of the bugs on the GitHub Issues page".
- **Link repo cá nhân** vẫn là repo chứa bài làm (script, report). Đề chỉ yêu cầu link repo đó.

Còn một điều tôi không kiểm được: file đề của HW04 và HW05 không có trong thư mục `week04/` và `week05/`, nên tôi không đọc được câu chữ gốc về nơi báo issue của hai bài đó. Kết luận trên dựa vào việc repo nhóm public và bài nộp có link rõ ràng tới issue. Cả hai điều này đều đúng với HW04 và HW05.

Với HW06 thì đơn giản hơn: issue nằm ngay trong repo cá nhân mà bạn nộp link. Chỉ cần nhớ chuyển repo sang public lúc nộp.
```

- **Used in:** not used (answer in chat)

---

## Prompt069 – Claude Code (claude-opus-5-5)

- **Prompt sent:** 05:44 09/12/2026
- **Output received:** 05:44 09/12/2026
- **Feature / step:** Submission – repository link
- **Purpose:** Ask whether the earlier homework submitted both repository links
- **Prompt (verbatim):**

```text
tức là bài tập trước nộp cả link repo cá nhân và repo nhóm? chúng có ở chung 1 chỗ ko
```

- **AI output (verbatim):**

```text
Bash Check where HW04/HW05 READMEs list both repo links
Đúng, ở bài trước bạn đưa cả hai link, và cả hai đều nằm trong cùng một file `README.md` của bài nộp. Đây là hai repo khác nhau:

| Bài | Link repo cá nhân (nơi chứa bài làm) | Link repo nhóm (nơi chứa issue) |
| --- | --- | --- |
| HW04 | `README.md` dòng 9: **Public repository:** `thhuon/hcmus-software-testing-hw04` | `README.md` dòng 35: "GitHub Issues: HW02 group repo, label `hw: HW04`", có link lọc sẵn trên `angquoc/software-testing-2026-HW02-group` |
| HW05 | `README.md` dòng 9: **Public repository:** `thhuon/hcmus-software-testing-hw05` | `README.md` dòng 40: link tới issue [#119](https://github.com/angquoc/software-testing-2026-HW02-group/issues/119) của repo nhóm |

- Bài làm (script, report, CI) nằm ở repo cá nhân của từng bài. Đây là link mà đề yêu cầu.
- Issue nằm ở repo nhóm dùng chung (`angquoc/…-HW02-group`). README bài nộp chỉ trỏ link sang đó; issue không nằm trong repo cá nhân.
- Người chấm mở `README.md` sẽ thấy cả hai link. Ảnh chụp trang Issues thì nằm trong zip.

**HW06 thì gọn hơn:** bài làm và issue #1–#15 ở **cùng một repo** `thhuon/hcmus-software-testing-hw06`. `README.md` chỉ cần một link (đã có ở dòng 9). Phần bug của README trỏ tới `bugs/BUG_REPORT.md` và trang Issues của chính repo này.
```

- **Used in:** not used (answer in chat)

---

## Prompt070 – Claude Code (claude-opus-5-5)

- **Prompt sent:** 05:48 09/12/2026
- **Output received:** 05:49 09/12/2026
- **Feature / step:** CI and bugs – the student's screenshots
- **Purpose:** Check the three screenshots (CI runs, Issues page) and save the ones that meet the brief
- **Prompt (verbatim):**

```text
mình đã chụp xong các ảnh màn hình, là 3 ảnh chụp màn hình gần đây nhất, hãy check xem đã đúng yêu cầu đề bài chưa
- nếu đúng rồi thì đổi tên và lưu vào folder bài tập rồi commit
- nếu chưa thì nói mình chụp lại cho đúng
mình nhớ yêu cầu đề bài có mục tự chạy postman, nhưng mình ko hiểu tại sao lại chưa thấy yêu cầu cho việc đó?
```

- **AI output (verbatim):**

```text
Bash List the newest screenshots
Read /home/hg/Pictures/Screenshots/Screenshot From 2026-12-09 05-45-49.png
Read /home/hg/Pictures/Screenshots/Screenshot From 2026-12-09 05-46-09.png
Read /home/hg/Pictures/Screenshots/Screenshot From 2026-12-09 05-46-33.png
Bash Read brief §6 Postman lines and current features file
Bash Save and commit the two accepted screenshots
Tôi đã xem 3 ảnh: 2 ảnh đạt và đã lưu, 1 ảnh cần chụp lại.

**Kết quả kiểm tra:**

| Ảnh | Đánh giá | Đã làm |
| --- | --- | --- |
| 05:45:49 – lần chạy CI xanh | ✅ Đạt. Thấy URL run `48174194085`, commit `546507b`, Status **Success**, tiêu đề commit. Mục "10 errors" trong Annotations là exit code của các bước known-defects (`continue-on-error`), không phải lỗi; tôi đã ghi chú điều này trong CI report. | Lưu thành `ci/screenshots/run-all-passing.png`, link vào CI report (3933f96) |
| 05:46:33 – trang Issues | ✅ Đạt. Thấy đủ 15 issue (#1–#15), tiêu đề `[23120046]…`, label severity / pool, tên repo trên URL | Ghi đè `bugs/screenshots/issues-hw06.png` (0753d7b) |
| 05:46:09 – lần chạy CI đỏ | ❌ **Chụp lại.** Ảnh chỉ thấy "Failure", chưa thấy **case nào** fail. Đề yêu cầu "one test case failing", nên ảnh phải chỉ ra được đúng 1 case. | Chưa lưu |

**Cách chụp lại ảnh lần chạy đỏ:**
1. Mở [run 48174786774](https://github.com/thhuon/hcmus-software-testing-hw06/actions/runs/48174786774), bấm vào job **api-tests** ở cột trái.
2. Bấm mở bước **"Gate – pool B main folders"** (bước duy nhất có dấu ❌), rồi cuộn xuống cuối log, tới bảng tổng kết của Newman và danh sách lỗi. Phần này có dòng `B-032 status 403 (assumption)`, `B-032 body.total_amount absent`…
3. Chụp sao cho thấy cùng lúc: dấu ❌ của bước đó, bảng tổng kết và các dòng lỗi của B-032. Thanh địa chỉ có URL run thì càng tốt.

**Thêm một việc nhỏ:** bạn mở thử issue [#11](https://github.com/thhuon/hcmus-software-testing-hw06/issues/11), xem ảnh nhúng trong issue có hiện không, rồi báo tôi.

---

**Về việc "tự chạy Postman":** yêu cầu này có trong đề, nhưng là yêu cầu chất lượng, không phải một bước chạy bắt buộc riêng. Đề có hai chỗ nhắc tới Postman:

1. **§6 bước 4 "Execute":** "Run the test cases with Postman + Newman". Bạn đã làm xong phần này bằng Newman (công cụ chạy collection Postman từ dòng lệnh), có báo cáo HTML. Không cần chạy lại cùng các case đó trên Postman Desktop.
2. **§6 "technical requirements":** "**Exercise as many Postman features as you reasonably can** — workspaces, collections, variables, environments, data-driven runs (**the Collection Runner with a data file**), monitors, and mock servers. List the Postman features you used in your report."

Mục 2 là chỗ bạn nhớ tới. Lý do tôi chưa nhắc: nó thuộc nhóm việc làm sau khi xong cả hai pool, và file `postman/POSTMAN_FEATURES.md` vẫn còn trống. Mục này cũng ảnh hưởng tới điểm chất lượng (§2 "Quality over completion").

| Tính năng | Tình trạng |
| --- | --- |
| Collection, folder, biến, environment, pre-request script, test script, chạy bằng file dữ liệu qua Newman, báo cáo HTML | **Đã có**, chỉ cần điền bằng chứng vào bảng |
| Workspace, Collection Runner trên app, monitor, mock server | **Chỉ làm được trên Postman Desktop / Postman cloud** bằng tài khoản của bạn. Tôi không làm thay được. README nhóm §8.5 lưu ý: monitor và mock server chạy trên cloud nên không gọi được `localhost`; monitor có thể chạy vào mock server |

Nếu bạn muốn làm phần này, tôi đề xuất:
1. Cài Postman Desktop.
2. Import `postman/HW06_EShop_API.postman_collection.json` và `postman/environments/local.postman_environment.json` vào một workspace.
3. Chạy **Collection Runner** cho một folder data-driven (ví dụ `FR-08 Accepted bodies (data-driven)` cùng `postman/data/fr08_accepted_bodies.json`), rồi chụp màn hình.
4. Tùy chọn: tạo một mock server và một monitor chạy vào mock đó, rồi chụp màn hình.

Tôi sẽ soạn hướng dẫn từng bước và điền `POSTMAN_FEATURES.md` từ ảnh bạn chụp.
```

- **Used in:** ci/screenshots/run-all-passing.png; bugs/screenshots/issues-hw06.png; ci/CI_REPORT.md §2

---

## Prompt071 – Claude Code (claude-opus-5-5)

- **Prompt sent:** 05:53 09/12/2026
- **Output received:** 05:54 09/12/2026
- **Feature / step:** CI – the failing-run screenshot; Postman + Newman question
- **Purpose:** Pick the better screenshot of the failing run and ask what the brief means by Postman + Newman and what to capture in Postman Desktop
- **Prompt (verbatim):**

```text
mình đã chụp lại ảnh CI failed, là 2 ảnh chụp màn hình gần nhất, cái nào có nhiều thông tin hơn thì bạn lấy vào folder bài tập và đổi tên file
yêu cầu đề bài theo tôi hiểu là chạy trên cả postman và newman vì có dấu + giữa chúng có đúng ko?
mình đã cài postman desktop và đang chờ import collection - mình cần chụp màn hình cái gì để  làm bằng chứng
```

- **AI output (verbatim):**

````text
Bash List the two newest screenshots
Read /home/hg/Pictures/Screenshots/Screenshot From 2026-12-09 05-49-59.png
Read /home/hg/Pictures/Screenshots/Screenshot From 2026-12-09 05-50-11.png
Bash Save and commit the failing-run screenshot
**1. Ảnh CI failed:** tôi chọn ảnh lúc **05:50:11** và lưu thành `ci/screenshots/run-one-failing.png`, đã link vào CI report và commit (218289b). Ảnh này có nhiều thông tin hơn ảnh 05:49:
- bảng tổng kết Newman (63 assertion, 3 fail);
- cả 3 dòng lỗi của **B-032** (`status 403 (assumption)` nhận `200`, rồi `total_amount`, `shipping_address`), tức đúng 1 case fail;
- dòng `X-Student-Id: 23120046`;
- dấu ❌ ở bước "Gate – pool B main folders" và URL run.

Ảnh 05:49 chỉ thêm danh sách các bước còn lại đều xanh. Cả ba ảnh CI và Issues giờ đã đủ.

**2. "Postman + Newman" có phải là chạy trên cả hai không?** Không hẳn. Theo tôi, "Postman + Newman" là **một bộ công cụ**, không phải hai lần chạy:
- Câu đề là "Run the test cases with Postman + Newman (**or** Karate / RestAssured)". Phương án thay thế là Karate **hoặc** RestAssured, mỗi cái một công cụ. Vì vậy vế "Postman + Newman" cũng là một lựa chọn: soạn test bằng **Postman** (collection, script) rồi chạy bằng **Newman**, công cụ dòng lệnh của Postman. Sau đó "Produce the Newman / HTML report".
- Không có câu nào bắt chạy từng case hai lần.
- Tuy vậy, việc chạy trên Postman Desktop vẫn có ích, vì đề có mục riêng: "Exercise as many Postman features as you reasonably can … data-driven runs (**the Collection Runner with a data file**), monitors, mock servers". Bạn chạy Collection Runner trên app là đáp ứng mục này và có thêm bằng chứng cho phần "Postman".

**3. Cần chụp gì trên Postman Desktop**

*Chuẩn bị:*
1. Bấm **Import**, chọn `postman/HW06_EShop_API.postman_collection.json` và `postman/environments/local.postman_environment.json`. Chọn environment **local** ở góc trên bên phải. Nên tạo một workspace riêng (Private), đặt tên kiểu `HW06 EShop API – 23120046`.
2. Bật backend trong một terminal và **để nguyên terminal đó** trong lúc làm. Backend vẫn chạy qua script khóa như các lần trước:
   ```bash
   cd ~/source/software-testing/week06
   scripts/with_backend.sh -- bash -c 'read -p "Backend đang chạy – Enter để tắt "'
   ```
3. Mở **Postman Console** (View → Show Postman Console, hoặc `Ctrl+Alt+C`).

*Ảnh cần chụp (lưu với tên `postman-01.png`, `postman-02.png`… rồi báo tôi):*

| # | Chụp gì | Chứng minh tính năng |
| --- | --- | --- |
| 1 | Sidebar workspace có collection, mở các folder Pool A / B / C | Workspace, collection, folder |
| 2 | Tab Environments, mở `local`: `baseUrl`, `studentId = 23120046` | Environment, biến |
| 3 | Bấm vào collection, chọn tab **Scripts → Pre-request**: đoạn `X-Student-Id`. Thêm tab **Variables** (các biến `a…`, `b…`, `c…`) | Pre-request script, biến collection |
| 4 | Gửi 1 request, ví dụ `B-047 …` (chạy trước `FR-08 Setup`) hoặc `Pool C setup login admin`. Chụp response cùng tab **Test Results**, và **Postman Console** có dòng `X-Student-Id: 23120046 -> … localhost:3000…` | Gửi request, test script, console |
| 5 | **Collection Runner có file dữ liệu**: chuột phải folder `Pool C – FR-15 Product management` → Run. Chỉ tick `FR-15 Setup` và `FR-15 DELETE rejections (data-driven)`. Data chọn `postman/data/fr15_delete_rejections.json`; Iterations tự thành 9. Chụp **màn hình cấu hình** trước khi chạy | Collection Runner + data file |
| 6 | **Màn hình kết quả** của lần Runner đó: 9 iteration, các dòng pass / fail | Data-driven run |
| 7 | *(tùy chọn)* Mock server tạo từ collection: URL mock và một request gửi tới mock trả về đúng | Mock server |
| 8 | *(tùy chọn)* Monitor chạy vào URL mock server (monitor chạy trên cloud nên không gọi được `localhost`) | Monitor |

Các case trong lần Runner ở ảnh 6 sẽ fail, vì đó là lỗi sản phẩm đã báo (BUG-12 v.v.). Đây là kết quả đúng, không cần chạy lại. Ảnh 4 cũng là một bằng chứng `X-Student-Id` bổ sung, chụp từ chính Postman.

Chụp xong bạn nhấn Enter ở terminal backend để tắt nó. Sau đó tôi sẽ đặt tên lại, lưu vào `evidence/postman/` và điền `postman/POSTMAN_FEATURES.md` cùng mục §7.2 của report.
````

- **Used in:** ci/screenshots/run-one-failing.png; ci/CI_REPORT.md §3

---

## Prompt072 – Claude Code (claude-opus-5-5)

- **Prompt sent:** 06:04 09/12/2026
- **Output received:** 06:05 09/12/2026
- **Feature / step:** Postman Desktop – help
- **Purpose:** Ask where the collection script is and how to open the Postman Console
- **Prompt (verbatim):**

```text
- bước 3 mở ko thấy có gì ở đó
- làm sao mở postman console
```

- **AI output (verbatim):**

```text
**Bước 3 không thấy gì:** gần như chắc là bạn đang mở một **folder**, không phải **collection gốc**. Script `X-Student-Id` gắn ở cấp collection; các folder như `Pool A – …`, `Pool B – …` không có script riêng nên tab Scripts của chúng trống. Cách mở đúng:

1. Ở sidebar bên trái (mục **Collections**), bấm vào **tên collection ở trên cùng**, `HW06 EShop API`, tức dòng nằm trên ba folder Pool A / B / C. Đừng bấm vào folder.
2. Phần bên phải mở ra một tab có tên collection, với các tab con: **Overview · Authorization · Scripts · Variables · Runs**.
3. Chọn **Scripts**, rồi chọn **Pre-request** trong cột nhỏ bên trái. Bạn sẽ thấy đoạn code bắt đầu bằng `// pre-request (collection level): the header every request must carry…`, có `pm.request.headers.upsert({ key: 'X-Student-Id' …`. Chụp ảnh này.
4. Chọn tab **Variables** sẽ thấy danh sách biến `aUser1Name…`, `bBuyerPassword…`, `cJwtKey…`. Chụp thêm ảnh này.

Nếu đã bấm đúng collection gốc mà tab Scripts vẫn trống, bạn chụp màn hình gửi tôi để kiểm tra xem lúc import có chọn nhầm file không. File đúng là `postman/HW06_EShop_API.postman_collection.json`, không phải các file trong `postman/probes/`.

**Mở Postman Console:** dùng một trong ba cách sau.
- Bấm nút **Console** ở **thanh dưới cùng, góc trái** cửa sổ Postman (biểu tượng ô vuông có dấu `>_`).
- Phím tắt **`Ctrl + Alt + C`**.
- Menu ☰ (góc trên bên trái) → **View** → **Show Postman Console**.

Console mở thành một khung ở dưới cùng (hoặc cửa sổ riêng). Sau đó gửi một request, ví dụ `Pool C setup login admin` trong folder `FR-15 Setup`. Console sẽ hiện dòng `X-Student-Id: 23120046 -> POST http://localhost:3000/api/login`. Nhớ là backend phải đang chạy ở terminal đã bật trước đó.
```

- **Used in:** not used (answer in chat)

---

## Prompt073 – Claude Code (claude-opus-5-5)

- **Prompt sent:** 06:12 09/12/2026
- **Output received:** 06:14 09/12/2026
- **Feature / step:** Postman features – the student's screenshots
- **Purpose:** Check the Postman Desktop screenshots, save them and list the remaining work
- **Prompt (verbatim):**

```text
mình đã chụp xong ảnh postman, check giúp mình, thứ tự có hơi lộn xộn vì có ảnh mình chụp lại vì ảnh trước đó ko chứa đủ thông tin
nếu ảnh đạt yêu cầu hãy đồi tên ảnh và bỏ vào folder bài tập
các việc còn lại cần được hoàn thành?
```

- **AI output (verbatim):**

```text
Bash List screenshots taken after the CI ones
Read /home/hg/Pictures/Screenshots/Screenshot From 2026-12-09 05-56-50.png
Read /home/hg/Pictures/Screenshots/Screenshot From 2026-12-09 05-57-09.png
Read /home/hg/Pictures/Screenshots/Screenshot From 2026-12-09 06-02-19.png
Read /home/hg/Pictures/Screenshots/Screenshot From 2026-12-09 06-06-56.png
Read /home/hg/Pictures/Screenshots/Screenshot From 2026-12-09 06-07-06.png
Read /home/hg/Pictures/Screenshots/Screenshot From 2026-12-09 06-07-26.png
Read /home/hg/Pictures/Screenshots/Screenshot From 2026-12-09 06-07-39.png
Read /home/hg/Pictures/Screenshots/Screenshot From 2026-12-09 06-07-44.png
Read /home/hg/Pictures/Screenshots/Screenshot From 2026-12-09 06-08-32.png
Read /home/hg/Pictures/Screenshots/Screenshot From 2026-12-09 06-09-16.png
Read /home/hg/Pictures/Screenshots/Screenshot From 2026-12-09 06-10-40.png
Read /home/hg/Pictures/Screenshots/Screenshot From 2026-12-09 06-11-06.png
Bash Copy and rename the accepted Postman screenshots
Cả 10 ảnh Postman đều đạt và đã được lưu vào `evidence/postman/`. Giờ tôi điền `POSTMAN_FEATURES.md` và mục §7 của report.
Write /home/hg/source/software-testing/week06/postman/POSTMAN_FEATURES.md
Bash Fix timestamp and fill report §7
Bash Commit Postman evidence, features list, report §7, AI-02
Bash Check which report and submission parts remain
Đã kiểm tra 12 ảnh Postman. Tôi giữ **10 ảnh đạt yêu cầu**, đổi tên và lưu vào `evidence/postman/` (2e25c30). Hai ảnh trùng nội dung thì bỏ: ảnh 06:07:06 trùng 06:07:26 nhưng có thêm thông báo "Run completed", và ảnh 06:07:39 là tab Passed.

| File | Ảnh gốc | Nội dung |
| --- | --- | --- |
| `postman-01-workspace-collection.png` | 05:56:50 | Workspace `hw06`, collection với 3 folder pool, 636 request |
| `postman-02-environment.png` | 05:57:09 | Environment `EShop local (HW06)`: `baseUrl`, `studentId = 23120046` |
| `postman-03-collection-prerequest-script.png` | 06:08:32 | Script `X-Student-Id` cấp collection |
| `postman-04-collection-variables.png` | 06:09:16 | Biến collection `a…`, `b…` |
| `postman-05-request-response.png` | 06:02:19 | `Pool C setup login user` → 200, Test Results 3/3 |
| `postman-06-request-test-results.png` | 06:10:40 | Tab Test Results: 3 test PASSED |
| `postman-07-console-x-student-id.png` | 06:11:06 | Postman Console có các dòng `X-Student-Id: 23120046 -> … localhost:3000` |
| `postman-08-runner-config-data-file.png` | 06:06:56 | Collection Runner: 9 iteration, file `fr15_delete_rejections.json` |
| `postman-09-runner-results-all.png` | 06:07:26 | Kết quả Runner: 108 test, 94 pass, 14 fail |
| `postman-10-runner-results-failed.png` | 06:07:44 | Tab Failed: các case DELETE fail, đúng các lỗi đã biết |

Tôi cũng đã điền `postman/POSTMAN_FEATURES.md` (14 tính năng, mỗi dòng kèm bằng chứng; monitor và mock server ghi "không dùng" kèm lý do) và các mục §7.1–§7.3 của report. Đã thêm dòng AI-02 #53. Tất cả đã commit và push.

Hai điểm nhỏ, không cần chụp lại:
- Ảnh `postman-05` có token JWT của backend cục bộ và mật khẩu `Test1234!`. Mật khẩu này là tài khoản seed công khai trong SRS §1, nên không lộ gì riêng của bạn.
- Hai dòng đầu trong Console có một request `register` báo lỗi màu đỏ và một request `my-orders` trả `401`. Đây là lúc bạn thử gửi riêng request của B-047 khi chưa chạy setup. Đó là log thật, cứ để nguyên.

---

**Việc còn lại:**

| # | Việc | Ai làm | Ghi chú |
| --- | --- | --- | --- |
| 1 | **Prompt log** của phiên này | Tôi | Phiên dài, nhiều prompt chưa ghi. AI-02 đang có các dòng "logged later" cần thay bằng số prompt |
| 2 | **Report §8 CI/CD**: tóm tắt và link tới `ci/CI_REPORT.md` | Tôi | Ngắn |
| 3 | **Thiết kế bộ sinh test** (brief §7, 10 điểm): `generator/DESIGN.md` và pseudocode; report §10; README §3 | Tôi viết nháp, bạn sửa | `generator/DESIGN.md` đã có. Cần kiểm tra lại nội dung |
| 4 | **Sơ đồ bộ sinh test** `generator/diagram.png` | **Bạn tự vẽ** (brief §11: không được do AI tạo) | Tôi chỉ mô tả các thành phần bằng chữ |
| 5 | **AI Critique** (200–300 từ, brief §10) trong report §12 và `AI_Critique.md` | Tôi viết nháp, bạn viết lại | Dựa trên AI-02 và các lỗi AI đã mắc |
| 6 | **Bảng tự đánh giá** trong README §4 và mức điểm trong tên file zip | Tôi đề xuất, bạn chốt | |
| 7 | **Các form AI-03, AI-05**, cột "Bản SV sửa" của AI-02 | Bạn | Form của môn học |
| 8 | **Đóng gói nộp bài**: xóa `*.vi.md` và tài liệu môn học khỏi repo; xuất PDF (report, AI Critique, AI-02); tạo `git_log.txt`; đóng zip `23120046_HW06_AI_API_<điểm>.zip` (không gồm `orchestration-rules.md`); **chuyển repo sang Public** | Tôi chuẩn bị, bạn chuyển Public và nộp Moodle | Làm cuối cùng |
| 9 | *(Tùy chọn)* Video demo Agent Skill (brief §7) | Bạn quay | Cộng điểm ở tiêu chí 4 |

Tôi đề xuất làm theo thứ tự **1 → 2 → 3 → 5 → 6**, rồi tới bước đóng gói. Bạn đồng ý thì tôi bắt đầu với prompt log.
```

- **Used in:** evidence/postman/postman-01..10.png; postman/POSTMAN_FEATURES.md; HW06_Report.md §7 (AI-02 #53)

---

## Prompt074 – Claude Code (claude-opus-5-5)

- **Prompt sent:** 00:58 09/12/2026
- **Output received:** 00:58 09/12/2026 (UNFINISHED – run the skill again after this turn to complete)
- **Feature / step:** Pools B and C – orchestration
- **Purpose:** Continue with the proposed next steps (the turn was interrupted by the student, so its output is partial)
- **Prompt (verbatim):**

```text
tiếp tục
```

- **AI output (verbatim):**

```text
Câu "tiếp tục" mình hiểu là đi tiếp sang bước audit. Bạn chưa trả lời 7 câu hỏi mở và 2 đề xuất sửa skill, nên mình sẽ **không tự coi là đã duyệt**:
- 7 câu hỏi được đưa vào audit dưới dạng "(proposed)", chờ bạn chốt.
- Skill chưa sửa.

Trước tiên mình xem pool A đã chạy audit thế nào:
Bash Read pool A audit briefs
```

- **Used in:** not used (interrupted; the work went on in Prompt048)

---

## Prompt075 – Claude Code (claude-opus-5-5)

- **Prompt sent:** 06:17 09/12/2026
- **Output received:** 06:24 09/12/2026
- **Feature / step:** Prompt log; report CI/CD; generator design; AI Critique; self-assessment
- **Purpose:** Approve the order of the remaining work and log the session's prompts
- **Prompt (verbatim):**

```text
đồng ý, làm theo thứ tự bạn đề xuất đi
/logging-ai-prompts
```

- **AI output (verbatim):**

```text
Skill
Bash Preview prompts to be logged from this session
Bash Append the new prompts to the log
Bash See the field layout of a new entry and an older one
Bash Read an earlier entry's filled fields
Bash List the AI-02 'logged later' references
Bash Fill the TODO fields of the 22 new entries
Bash Replace AI-02 'logged later' references with prompt numbers
Bash Check how earlier entries link sub-agent run records
Bash List the field names used across log entries
Bash List brief numbers for pools B and C
Bash Link run records in log entries and commit the log
Bash Read the logging skill's review rubric
Đã ghi prompt log. Tôi làm tiếp mục 2 (report §8 CI/CD).
Bash Fill report §8 CI/CD and commit
Mục 2 đã xong (ac18f42). Giờ sang mục 3: thiết kế bộ sinh test. Tôi xem lại `generator/DESIGN.md` hiện có.
Bash Read the current generator design file
Bash Write the generator design brief
Agent Draft AI test generator design
Bash Check the current AI Critique file
Bash Write the AI critique brief
Agent Draft the AI critique
Prompt log đã xong và đã commit (c1b722f). Mục 2 (report §8 CI/CD) cũng đã xong (ac18f42).

**Kết quả ghi log:**
- Thêm **Prompt052–Prompt073**: 22 prompt của phiên này, từ 01:58 đến 06:12 ngày 09/12. Nội dung prompt và output là bản nguyên văn do script trích từ transcript. Tôi đã điền các trường Feature / step, Purpose và Used in; các prompt điều phối có thêm link tới brief và run record của sub-agent.
- Trong AI-02, các chỗ "(logged later)" đã được thay bằng số prompt thật (Prompt053, 055, 057, 059–063, 073). Còn một chỗ "prompt 08/12 15:01 (logged later)" ở dòng #22, thuộc phiên làm việc khác nên tôi để nguyên.
- Script bỏ qua 2 lượt chưa hoàn tất:
  - lượt "tiếp tục" lúc 00:58, lúc đó bạn đã dừng giữa chừng;
  - lượt hiện tại lúc 06:17. Lượt này sẽ được ghi khi chạy lại skill vào cuối phiên.

**Tự đánh giá theo rubric của skill:**

| ID | Score | Evidence | Action |
| --- | --- | --- | --- |
| LOG-1 | 2 | `--list` ra 22 prompt, ghi đủ 22 (Prompt052–073); 2 lượt chưa xong được nêu ở trên | – |
| LOG-2 | 2 | Đúng phiên của transcript `87a5de8a…`, các prompt HW06 ngày 09/12 | – |
| LOG-3 | 2 | Nội dung do script ghi, không sửa tay | – |
| LOG-4 | 2 | Giờ dạng `HH:MM dd/mm/yyyy` theo UTC+7, giờ gửi ≤ giờ nhận | – |
| LOG-5 | 2 | Số tiếp nối sau Prompt051, không đánh số lại | – |
| LOG-6 | 2 | Hai lượt chưa xong được bỏ qua và báo ở trên | Chạy lại skill cuối phiên |
| LOG-12 | N/A | Không có prompt nào bạn dặn không ghi log | – |
| LOG-7 | 2 | Không còn trường `** TODO` (kiểm bằng `grep`) | – |
| LOG-8 | 2 | Không yêu cầu ảnh chụp phiên làm việc | – |
| LOG-9 | N/A | Chỉ dùng Claude Code | – |
| LOG-10 | 2 | Chỉ đọc transcript qua `extract_prompts.py` | – |
| LOG-11 | 2 | Đã commit `[forms] Log Prompt052–Prompt073` và push. Repo này commit ngay, theo quy ước của bạn | Nếu bạn sửa log, commit riêng: `[forms] <nội dung sửa>` |

**Gate:** các tiêu chí M đều đạt 2.

---

**Đang chạy song song** (mục 3 và mục 5):
- Một sub-agent viết nháp `generator/DESIGN.md` và `generator/pseudocode.md` cho bộ sinh test (brief §7). Các quyết định thiết kế được ghi là "đề xuất, chờ bạn xác nhận". Phần thành phần và luồng dữ liệu được mô tả **bằng chữ** để bạn tự vẽ `diagram.png`; tôi không vẽ sơ đồ.
- Một sub-agent viết nháp AI Critique (200–300 từ, ngôi thứ nhất). Mỗi ý có kèm Artifact / case / bug làm bằng chứng; bạn sẽ viết lại bằng lời của mình.

Khi hai bản nháp xong, tôi sẽ review rồi gửi bạn. Sau đó tôi soạn bảng tự đánh giá (mục 6).
Bash Verify two claims of the critique draft
Bash Extract run record and inspect critique draft
Bash Put the critique draft into AI_Critique.md and commit
Bash Review the generator design drafts
Bash Commit generator design and fill report §10
Bản nháp thiết kế bộ sinh test và AI Critique đã xong và đã commit. Giờ tôi soạn bảng tự đánh giá (mục 6).
Bash Propose self-assessment and add AI-02 row #54
Tôi đã làm xong các mục 1–6 theo thứ tự đã thống nhất. Tất cả đã commit và push. Phần còn lại cần bạn tự làm, rồi tới bước đóng gói nộp bài.

| # | Việc | Kết quả |
| --- | --- | --- |
| 1 | Prompt log | Thêm Prompt052–073; các chỗ "(logged later)" trong AI-02 đã thay bằng số prompt (c1b722f) |
| 2 | Report §8 CI/CD | Tóm tắt pipeline, 2 nhóm gate / known-defects, 2 lần chạy mẫu kèm link và ảnh (ac18f42) |
| 3 | Thiết kế bộ sinh test | `generator/DESIGN.md` gồm 16 quyết định thiết kế, 14 thành phần và 17 luồng dữ liệu mô tả bằng chữ, 9 giới hạn. Kèm `generator/pseudocode.md` và report §10 (f95b246, f5820a0) |
| 5 | AI Critique | Đoạn nháp 289 từ trong `AI_Critique.md`, kèm bảng bằng chứng 18 dòng (f91d86b) |
| 6 | Tự đánh giá | README §4 đề xuất **30 / 30 / 29 / 8 = 97**, mỗi mục có lý do (01483f0) |

Đã thêm dòng AI-02 #54. Hai ý trong AI Critique tôi đã kiểm lại với file gốc: dòng audit B-031 và quyết định Q8 của pool A.

**Phần bạn cần làm:**
1. **Vẽ sơ đồ bộ sinh test** `generator/diagram.png` (thêm file nguồn nếu có, ví dụ draw.io). Brief §11 yêu cầu bạn tự vẽ. `generator/DESIGN.md` §2.1 và §2.2 liệt kê sẵn 14 thành phần và 17 mũi tên để bạn vẽ theo.
2. **Đọc và sửa các quyết định thiết kế** ở `DESIGN.md` §1. Đây đang là đề xuất của tôi; brief §7 yêu cầu bạn tự đưa ra quyết định thiết kế.
3. **Viết lại AI Critique bằng lời của bạn** (200–300 từ). Bảng bằng chứng bên dưới giúp bạn kiểm từng ý. Viết xong thì tôi chép vào report §12.
4. **Chốt điểm tự đánh giá.** Tôi đề xuất trừ 1 điểm ở API 3, vì C-066..C-070 chưa tự động hóa, và trừ 2 điểm ở Agent Skills, vì chưa có sơ đồ và video demo. Có thể nâng lại nếu bạn vẽ sơ đồ hoặc quay video (tùy chọn). Điểm chốt sẽ nằm trong tên file zip.
5. **Các form AI-03, AI-05** và cột "Bản SV sửa" của AI-02.

**Bước đóng gói** (tôi chuẩn bị sau khi bạn xong các việc trên):
- Xóa các file `*.vi.md` và tài liệu môn học khỏi repo.
- Xuất PDF cho report, AI Critique và AI-02.
- Tạo `git_log.txt`.
- Đóng zip `23120046_HW06_AI_API_<điểm>.zip`, không kèm `orchestration-rules.md`.
- Cuối cùng, bạn chuyển repo sang **Public** và nộp lên Moodle.
```

- **Used in:** prompt_log.md (Prompt052–Prompt073); AI-02; HW06_Report.md §8, §10; generator/DESIGN.md, generator/pseudocode.md; AI_Critique.md; README.md §4 (AI-02 #54)

---

## Prompt076 – Claude Code (claude-opus-5-5)

- **Prompt sent:** 06:47 09/12/2026
- **Output received:** 06:47 09/12/2026
- **Feature / step:** Generator – diagram requirements
- **Purpose:** Ask what the generator diagram must show and which criteria of the brief it must meet
- **Prompt (verbatim):**

```text
sơ đồ cần thể hiện được điều gì và cần có các tiêu chí đáp ứng được yêu cầu đề bài là igf
```

- **AI output (verbatim):**

````text
Bash Read the components and arrows of the design
**Đề bài yêu cầu gì về sơ đồ:**

| Nguồn | Yêu cầu |
| --- | --- |
| §7 | Thiết kế một bộ sinh test API **dùng AI**: "given the API specification, it produces test cases automatically". Nộp **sơ đồ tự vẽ** và **pseudocode** |
| §7 (chú thích) | "Self-drawn" nghĩa là **bạn tự đưa ra các quyết định thiết kế**. Dùng công cụ vẽ nào cũng được, nhưng **bản thân sơ đồ không được do AI tạo** |
| §11 | Sơ đồ là một trong 3 thứ TA kiểm tra chống gian lận, cùng với ảnh `X-Student-Id` và output Newman |
| §14 | Định dạng nộp: "PNG / Mermaid + `.md` / `.py`" |
| §15 | Tiêu chí 4 "Agent Skills (AI-driven test generator)" chiếm 10 điểm |
| §13 | Có thể bị gọi vấn đáp 5–7 phút, nên bạn phải giải thích được sơ đồ |

**Thông điệp chính sơ đồ cần thể hiện:** đầu vào là **đặc tả API** (cùng SRS và SEC-01–07), đi qua một **quy trình AI có nhiều bước, có kiểm tra**, đầu ra là **các test case**. Người xem phải thấy ngay vì sao đây là quy trình được dẫn dắt từng bước có kiểm soát, chứ không phải gõ "một prompt chung chung".

**Checklist tự kiểm (đủ hết là đạt):**
1. **Đầu vào rõ ràng:** `api_specification.md`, SRS (FR-xx, SEC-01–07), các quyết định của bạn.
2. **Đầu vào bị loại trừ** (nên vẽ tách riêng, không có mũi tên đi vào): code backend, bug report cũ, file OpenAPI. Điều này cho thấy thiết kế black-box có chủ ý.
3. **Các bước sinh theo thứ tự** (cốt lõi của "AI-driven"): mô hình input/output → lớp tương đương và biên → case domain theo lô → chuyển trạng thái → bảo mật → schema và bảng độ phủ.
4. **Vai trò của AI:** orchestrator giao từng bước cho một sub-agent, kèm brief, theo quy tắc trong Agent Skill `api-test-design`.
5. **Vòng kiểm tra tự động:** `check_cases.py` sau mỗi lô, sửa tối đa 2 lần, sau đó gắn `[BLOCKED]`. Đây là điểm khác biệt về chất lượng.
6. **Điểm dừng cho người:** bạn duyệt sau bước mô hình, sau bảng lớp, và sau khi sinh xong (hoặc sớm hơn khi có `[BLOCKED]`).
7. **Đầu ra:** file case `01_generation.md` theo định dạng 12 cột, bảng độ phủ, log tự kiểm, workbook Excel.
8. **Bước sau (ngoài bộ sinh):** audit và bổ sung case do bạn làm. Vẽ mờ hoặc nét đứt để phân biệt.
9. *(Nên có)* Chú thích kiểu nét: mũi tên dữ liệu, vòng lặp, hình người cho bước con người duyệt.

**Gợi ý bố cục**, chia 3 vùng từ trái sang phải. Bạn không cần đủ 14 khối như trong `DESIGN.md`; gộp còn khoảng 8–10 khối cho dễ đọc:

```
[ĐẦU VÀO]                [BỘ SINH (AI)]                                   [ĐẦU RA]
Đặc tả API ─┐       ┌─ Orchestrator ── brief ──► Sub-agent (1 bước/lô) ─┐
SRS, SEC ───┼──────►│        ▲                          │               ├──► 01_generation.md
Quyết định ─┘       │   Agent Skill (thứ tự bước,       ▼               │    + bảng độ phủ
                    │   định dạng, quy tắc)       check_cases.py ⟲ ≤2   ├──► Workbook Excel
(Code, bug cũ,      │                                   │               │
 OpenAPI: loại trừ) └── 👤 Bạn duyệt ở 3 điểm dừng ◄────┘               └──► (sau đó: 👤 audit, extend)
```

Sơ đồ trên chỉ minh họa bố cục bằng chữ; bạn tự vẽ bản thật theo cách hiểu của mình.

**Công cụ:**
- draw.io / diagrams.net (lưu `.drawio` làm file nguồn và xuất `diagram.png`), Excalidraw, hoặc vẽ tay rồi chụp ảnh đều được.
- Nếu dùng **Mermaid**, bạn phải tự viết code Mermaid. Nếu AI viết thì vi phạm §11.

Đặt file vào `generator/diagram.png` (và `generator/diagram.drawio` nếu có), rồi báo tôi. Tôi sẽ kiểm theo checklist trên, commit, và đối chiếu lại `DESIGN.md` §2 với đúng những gì bạn vẽ. Nếu bạn gộp hay bỏ khối nào, tôi sửa phần chữ cho khớp với sơ đồ, vì sơ đồ của bạn là bản chính.
````

- **Used in:** not used (answer in chat: checklist for the diagram)

---

## Prompt077 – Claude Code (claude-opus-5-5)

- **Prompt sent:** 07:12 09/12/2026
- **Output received:** 07:12 09/12/2026
- **Feature / step:** Generator – diagram, parallel pools
- **Purpose:** Ask whether the sub-agents run one after another or in parallel
- **Prompt (verbatim):**

```text
các subagent làm việc tuần tự chứu ko phải song song nhau hả? mình quan sát thấy orchestrator agent điều phối các agent làm việc song song mà
```

- **AI output (verbatim):**

```text
Cả hai đều đúng, tùy bạn nhìn ở mức nào:

**Trong cùng một pool: tuần tự.**
- Mỗi pool chỉ có **tối đa một sub-agent chạy tại một thời điểm** (`CLAUDE.md` › Parallel sessions).
- Các bước phải nối tiếp nhau vì bước sau đọc kết quả đã commit của bước trước. Ví dụ, lô case domain cần bảng lớp đã được bạn duyệt; lô R2 viết request trên collection đã có lô R1.
- Pool A chạy một mình trước, nên các sub-agent của pool A chạy hoàn toàn tuần tự.

**Giữa các pool: song song.** Đây là điều bạn quan sát được:
- Pool B và pool C chạy cùng lúc, **mỗi pool một luồng**. Ví dụ, sub-agent lô R3 của B và lô R3 của C chạy đồng thời, orchestrator review bên nào xong trước.
- Một vài việc không phụ thuộc nhau cũng chạy song song, như bản nháp thiết kế bộ sinh test và AI Critique.

**Những chỗ phải xếp hàng dù chạy song song** (cơ chế chống đụng nhau):

| Tài nguyên dùng chung | Cách xử lý |
| --- | --- |
| Backend (1 cổng, 1 database, mỗi lần khởi động là seed lại) | `scripts/with_backend.sh` có khóa: một bên chạy Newman thì bên kia chờ |
| Collection Postman (một file JSON chung) | `scripts/collection_pool.py put` có khóa, mỗi pool chỉ sửa folder và biến của mình |
| File Markdown chung (bug report, report, AI-02…) | Sub-agent viết nháp ra file tạm, orchestrator gộp lại |

**Gợi ý cho sơ đồ:** vẽ orchestrator ở giữa, phát ra **hai làn song song** (Pool B, Pool C). Trong mỗi làn, các bước nối tiếp nhau (mô hình → lớp → các lô → …), và ghi chú "tối đa 1 sub-agent/pool". Bên dưới hai làn có các tài nguyên dùng chung kèm biểu tượng khóa. Cách vẽ này đúng với những gì đã chạy, và cũng là điểm thiết kế bạn giải thích được khi vấn đáp.

Lưu ý: `generator/DESIGN.md` hiện chỉ mô tả luồng của **một** API, chưa nói tới việc chạy song song nhiều pool. Nếu bạn vẽ hai làn song song, tôi sẽ thêm vào `DESIGN.md` một mục về chạy song song (khóa backend, khóa collection, gộp file chung) cho khớp với sơ đồ.
```

- **Used in:** not used (answer in chat)

---

## Prompt078 – Claude Code (claude-opus-5-5)

- **Prompt sent:** 07:25 09/12/2026
- **Output received:** 07:25 09/12/2026
- **Feature / step:** Generator – diagram, first draft
- **Purpose:** Ask how to show parallel pools and sequential sub-agents on the drawing
- **Prompt (verbatim):**

```text
mình đã vẽ song, mình cần thêm câu các pool chạy song song, còn các subagent cùng 1  pool thì tuần tự nhưng chưa biết trình bày như thế nào trên sơ đồ cho đúng
[1 image(s) attached]
```

- **AI output (verbatim):**

```text
Cách đúng là dùng **làn song song (swimlane)** cho các pool, và **mũi tên nối tiếp** cho các sub-agent bên trong mỗi làn. Bạn có thể vẽ như sau (đây chỉ là gợi ý bố cục, bạn tự vẽ):

**1. Song song giữa các pool: các làn đặt cạnh nhau.**
- Thay khung nét đứt đang có bằng **2–3 khung đứng cạnh nhau**, mỗi khung là một làn: `Pool B – FR-08`, `Pool C – FR-15` (và `Pool A – FR-03` nếu muốn).
- Từ orchestrator, vẽ một **thanh ngang đậm (fork bar)** rồi tách ra một mũi tên đi vào **mỗi** làn. Trong sơ đồ hoạt động UML, ký hiệu này có nghĩa là "các nhánh chạy song song".
- Cuối các làn có thể vẽ thêm một thanh ngang thứ hai (join bar) để gom về, trước khi tới "human review".
- Ghi một nhãn ngắn cạnh thanh fork, ví dụ: *"pools run in parallel"*.

**2. Tuần tự trong một pool: mũi tên nối các khung theo thứ tự.**
- Trong sơ đồ hiện tại, 4 khung `subagent 1…n` nằm trong một khung mà **không có mũi tên nối nhau**. Người xem sẽ không biết chúng chạy cùng lúc hay lần lượt.
- Trong mỗi làn, xếp các khung theo chiều dọc và nối bằng **mũi tên liền**: `model → equivalence & boundary → domain (lô 1…k) → states → security → schema & coverage`.
- Ghi chú ở đầu mỗi làn: *"≤ 1 sub-agent running per pool (sequential)"*.

**3. Thêm các chi tiết cho khớp với cách đã chạy:**
- **Khóa tài nguyên chung:** một khung nằm dưới các làn, ví dụ `shared: backend (lock), collection (lock)`. Vẽ mũi tên nét đứt từ mỗi làn xuống khung này, ghi nhãn *"wait for lock"*. Nhờ vậy người xem hiểu vì sao chạy song song mà không đụng nhau.
- **Thứ tự thực tế của bài này:** pool A chạy trước, một mình; sau đó B và C chạy song song. Nếu muốn vẽ đúng, có thể để làn A ở trước thanh fork, hoặc ghi chú *"Pool A first; B ∥ C"*.
- **Human review:** vẽ mũi tên từ **trong** làn (sau bước model và sau bảng class) sang `human review`, rồi mũi tên quay về orchestrator. Như vậy thể hiện được các điểm dừng giữa chừng, không chỉ duyệt một lần ở cuối.

**Theo checklist lần trước, sơ đồ hiện còn thiếu:**
- **đầu vào** (đặc tả API, SRS, SEC) ở bên trái mũi tên vàng;
- **đầu ra** (`01_generation.md`, bảng độ phủ, workbook);
- **vòng tự kiểm** `check_cases.py` ⟲ sửa tối đa 2 lần, có thể vẽ là một mũi tên vòng nhỏ cạnh mỗi khung sub-agent;
- **đầu vào bị loại trừ** (code, bug cũ, OpenAPI), vẽ tách riêng, không có mũi tên.

Vẽ xong bạn gửi ảnh, tôi sẽ kiểm lại theo checklist. Sau đó tôi cập nhật `generator/DESIGN.md` cho khớp với sơ đồ, gồm thêm mục chạy song song nhiều pool và các khóa tài nguyên.
```

- **Used in:** not used (drawing advice in chat)

---

## Prompt079 – Claude Code (claude-opus-5-5)

- **Prompt sent:** 07:45 09/12/2026
- **Output received:** 07:45 09/12/2026
- **Feature / step:** Generator – diagram, second draft
- **Purpose:** Ask the agent to check the redrawn diagram
- **Prompt (verbatim):**

```text
mình đã vẽ lại sơ đồ, check giúp mình
[1 image(s) attached]
```

- **AI output (verbatim):**

```text
Sơ đồ đã đủ khung chính: đầu vào black-box, Claude skills, orchestrator, các làn pool, vòng kiểm tra, người duyệt, vòng approve/adjust. Còn vài điểm cần sửa, xếp theo mức độ quan trọng:

**Cần sửa (để đúng yêu cầu và đúng với cách đã chạy):**

1. **Chưa thể hiện tuần tự trong pool.** Đây là điểm bạn muốn vẽ, nhưng các khung `subagent 1 → 2 → 3 → n` vẫn **không có mũi tên nối**, nên người xem không biết chúng chạy lần lượt. Hãy thêm mũi tên ↓ giữa các khung trong mỗi pool. Ở đầu khung pool A, thêm nhãn: *"sequential – ≤ 1 sub-agent running per pool"*.
2. **Thiếu đầu ra.** Đề §7 yêu cầu "produces test cases", nhưng sơ đồ chưa có khung kết quả. Thêm một khung, ví dụ sau human review hoặc bên phải, với nội dung: `01_generation.md (test cases, 12-column format) + coverage table + Excel workbook`.
3. **Nội dung khung human review chưa đúng.** Bạn **không** duyệt sau mỗi lô. Orchestrator mới là bên review mỗi lô. Bạn duyệt ở các điểm dừng: *"after model, after class table, after all case batches; early on [BLOCKED]"*. Có thể thêm một dòng nhỏ trong orchestrator: *"reviews every batch"*.
4. **Mũi tên đầu vào đang đi qua Claude skills.** Hiện tại input → Claude skills → orchestrator, nghĩa là dữ liệu đi xuyên qua skill. Thực tế skill là **luật**: nó "enforce" lên orchestrator và sub-agent, còn dữ liệu đi thẳng vào orchestrator. Nên vẽ input → orchestrator, và để Claude skills đứng riêng với mũi tên "enforce" chỉ vào orchestrator (và vào khung pools).

**Nên sửa (cho rõ hơn, dễ trả lời khi vấn đáp):**

5. **Vòng sửa lỗi chưa có mũi tên quay lại.** Khung `check_cases.py` ghi "retries 2 times", nhưng không có mũi tên từ check quay về sub-agent. Thêm một mũi tên nhỏ quay ngược về khung pools, ghi *"fix (≤ 2)"*.
6. **"auto-fix" dễ hiểu nhầm** là script tự sửa. Thực tế script chỉ kiểm tra, còn sub-agent mới sửa. Nên ghi *"checks format & coverage; sub-agent fixes"*.
7. **Tên khung "validation loop & shared resources"** nhưng bên trong không có tài nguyên chung nào. Có hai cách:
   - đổi tên thành *"validation & review"*; hoặc
   - thêm một khung nhỏ *"shared resources (locks): backend, collection"*. Nếu chọn cách này, nên ghi chú khung đó thuộc giai đoạn chạy test, không thuộc giai đoạn sinh case.
8. **Đầu vào:** "SRS + spec" và "API specification" bị trùng ý. Nên ghi `SRS (FR-xx, SEC-01–07)`, `API specification`, `human decisions`. Nếu còn chỗ, liệt kê những gì bị loại trừ: *"excluded: code, old bug reports, OpenAPI"*.
9. *(Tùy chọn)* Để đúng thứ tự thực tế, ghi chú *"pool A ran first; B ∥ C"*.

**Lỗi chính tả:** "validiation" → "validation"; "after every batches" → sửa theo điểm 3; "is the same as every pool" → "is the same in every pool".

Sửa xong, bạn xuất **PNG** và lưu file nguồn (ví dụ `.excalidraw`), rồi đặt vào:
- `generator/diagram.png`
- `generator/diagram.excalidraw`

Hoặc báo tôi đường dẫn ảnh, tôi sẽ chép vào. Sau đó tôi kiểm lại một lần, cập nhật `generator/DESIGN.md` §2 cho khớp đúng các khối bạn vẽ, rồi commit.
```

- **Used in:** not used (review in chat)

---

## Prompt080 – Claude Code (claude-opus-5-5)

- **Prompt sent:** 07:50 09/12/2026
- **Output received:** 07:52 09/12/2026 (UNFINISHED – run the skill again after this turn to complete)
- **Feature / step:** Generator – final diagram; submission
- **Purpose:** Hand over the final diagram and ask to finish and submit (the turn was interrupted by the student during the PDF export)
- **Prompt (verbatim):**

```text
xong, hoàn chỉnh và nộp đi, lấy ảnh png ở folder screenshots
[1 image(s) attached]
```

- **AI output (verbatim):**

```text
Bash Find the diagram PNG and check PDF tools and forms
Read /home/hg/Pictures/Screenshots/Screenshot From 2026-12-09 07-49-44.png
Bash Save diagram, check markdown module and repo size
Bash Measure tracked size by folder and evidence type
Bash Learn how earlier homework zips were split
Sơ đồ đã được lưu thành `generator/diagram.png`. Giờ tôi cập nhật phần chữ cho khớp sơ đồ, rồi chuẩn bị PDF và file zip theo cách đã làm ở HW05.
Bash Find how earlier PDFs were exported
Bash Check how HW05 PDFs were produced
Bash Look for a markdown renderer already installed
Bash Create a scratch venv with the markdown package
Bash Install markdown and show the error
Bash Diagnose venv creation and npm availability
Đang dựng công cụ chuyển Markdown sang PDF (dùng `marked` và Chrome headless, giống cách làm PDF ở HW05).
Bash Install marked in scratch and test a table
Bash Describe the diagram in DESIGN.md and commit it
Bash Locate the critique paragraph lines
Bash Put the critique paragraph in report §12
Bash Fill appendix and list ignored local files
Giờ tôi xuất PDF (report, AI Critique, AI-02, AI-03, AI-05, README, prompt log), giống bộ PDF của HW05.
Bash Convert the Markdown documents to PDF with Chrome
```

- **Used in:** generator/diagram.png; generator/DESIGN.md §2; HW06_Report.md §12, §13

---

## Prompt081 – Claude Code (claude-opus-5-5)

- **Prompt sent:** 07:52 09/12/2026
- **Output received:** 07:53 09/12/2026
- **Feature / step:** Forms – AI-03
- **Purpose:** Fill the empty parts of the AI disclosure form for the student's review
- **Prompt (verbatim):**

```text
check lại docs AI-03 có mục chưa điền, dựa vào kết quả làm việc hãy điển vào phần đó rồi mình sẽ review
```

- **AI output (verbatim):**

```text
Bash Check what the interrupted PDF command left behind
Bash See the student's uncommitted edits to the forms
Read /home/hg/source/software-testing/week06/AI-03_AI_Disclosure_Form.md
Bash Read how HW05's AI-03 was filled
Bash Read the rest of HW05's AI-03 and early HW06 prompts
Bash Read HW05 §5 style and list HW06 prompts' first lines
Đang điền AI-03. Tôi lấy nguyên văn 3 prompt quan trọng từ `prompt_log.md` và đối chiếu cách điền form của HW05.
Bash Extract verbatim text of candidate key prompts
Bash Fill the empty sections of AI-03
Bash Check whether earlier weeks' AI-03 forms were filled
Bash Count filled parts of earlier weeks' AI-03 forms
Tôi đã điền xong `AI-03_AI_Disclosure_Form.md`, **chưa commit** để bạn đọc lại trước. Tôi cũng **chưa xuất PDF**; từ giờ chỉ xuất khi bạn yêu cầu.

Trước khi bạn dừng, lệnh xuất PDF đã kịp tạo 3 file chưa commit trong `pdf/`: `HW06_Report.pdf`, `AI_Critique.pdf`, `AI-02_AI_Audit_Report.pdf`. Các file này đã cũ so với nội dung hiện tại. Lúc bạn yêu cầu xuất, tôi sẽ tạo lại; còn nếu bạn muốn bỏ ngay thì tôi xóa.

**Các bài trước không bị để trống.** Form AI-03 của HW02–HW05 đều đã điền đủ:

| Bài | Chỗ "[Điền khi gần nộp]" | Dòng bảng §4 | Prompt dán ở §3 | Ý ở §5 |
| --- | ---: | ---: | ---: | ---: |
| HW02 | 0 | 11 | 3 | 5 |
| HW03 | 0 | 10 | 3 | 5 |
| HW04 | 0 | 10 | 3 | 6 |
| HW05 | 0 | 10 | 3 | 8 |

HW06 còn trống vì form này được lập từ đầu bài (06/12), với các mục ghi "[Điền khi gần nộp]", và đến giờ mới tới lúc điền.

**Những gì tôi đã điền**, theo cách điền của HW05:
- **Ngày:** 06/12/2026 – 09/12/2026 (cả ở mục 1 và ở dòng trích dẫn §6).
- **§2 Giai đoạn dùng AI:** tick outline, viết nháp, phản hồi, sửa chữa, code, phân tích dữ liệu, khác. **Không** tick thiết kế đồ hoạ, vì sơ đồ do bạn tự vẽ. Mỗi mục có một dòng giải thích.
- **§3 Prompt chính:** dán nguyên văn 3 prompt lấy từ `prompt_log.md`:
  - **Prompt044**: giao orchestrator điều phối pool B và C song song;
  - **Prompt050**: các case bạn tự thêm cho pool B;
  - **Prompt060**: quyết định phân loại lỗi.
- **§4 Bảng AI đóng góp / Tôi tự làm:** 12 dòng, từ chọn API, skill, sinh case, audit, case tự thêm, Postman/Newman, bug, CI, bộ sinh test, báo cáo, AI Critique đến chính form này. Câu "AI KHÔNG đóng góp vào" có bổ sung: các lần chạy Newman chính thức, ảnh Postman và GitHub, các case tự thêm, các quyết định phân loại lỗi và severity.
- **§5 Cách rà soát:** 7 ý: mỗi bước một prompt và một commit kèm điểm dừng, mọi giá trị có nguồn, sinh test hộp đen, kiểm bằng script, chạy thật, kiểm trùng bug, log trích bằng script.

Ngày ký và chữ ký bạn đã điền thì tôi giữ nguyên. Hai file AI-02 và AI-05 có chỉnh sửa của bạn chưa commit, tôi không đụng vào.

Bạn đọc xong thì báo, tôi sẽ commit: phần tôi điền một commit, phần bạn sửa một commit riêng.
```

- **Used in:** AI-03_AI_Disclosure_Form.md (§1 date, §2–§6)

---

## Prompt082 – Claude Code (claude-opus-5-5)

- **Prompt sent:** 07:55 09/12/2026
- **Output received:** 08:02 09/12/2026 (UNFINISHED – run the skill again after this turn to complete)
- **Feature / step:** Submission – commits, PDF, remaining work
- **Purpose:** Commit the forms, export every report to PDF and finish the submission (the turn was interrupted by the student during the zip check)
- **Prompt (verbatim):**

```text
đã đọc xong AI-03, commit cả các file báo cáo khác, sau đó xuất pdf toàn bộ các file báo cáo
hoàn thiện các công vịệc còn lại để nộp bài
```

- **AI output (verbatim):**

```text
Bash See all uncommitted changes before committing
Bash Commit the student's signatures, then the AI-03 fill
Bash Scan the deliverables for leftover placeholders
Bash Compare AI-02 column 5 with HW05 and see AI-02 structure
Bash Read AI-02 summary, conclusion and disclosure sections
Bash Read HW05's filled AI-02 sections 4–6 and the instructions
Bash Count AI-02 verdicts and unreviewed rows
AskUserQuestion
Đã nhận quyết định của bạn: điền giúp cột 5 của AI-02, chốt điểm 97, giữ nguyên các bản nháp. Tôi cập nhật các file theo đó.
Bash Fill AI-02 column 5, summary, conclusion and disclosure
Bash Finalize README grades and statuses
Bash Commit AI-02, README, critique and design updates
Đã commit các cập nhật cuối (AI-02, điểm 97, trạng thái các bản nháp). Giờ tôi xuất PDF cho toàn bộ các file báo cáo.
Bash Export every report document to PDF
Bash Check PDF page counts and render a sample page
Read /tmp/claude-1000/s/535116457231/scratchpad/rep-02.png
Bash Fix table wrapping and re-export the PDFs
Bash Render a page of the AI-02 PDF
Read /tmp/claude-1000/s/535116457231/scratchpad/ai02-05.png
Bash Adjust wrapping rules and re-export all PDFs
Read /tmp/claude-1000/s/535116457231/scratchpad/ai02b-05.png
Read /tmp/claude-1000/s/535116457231/scratchpad/rep3-02.png
PDF đã ổn: các bảng nằm gọn trong trang và có số trang. Tôi commit PDF, tạo `git_log.txt` rồi đóng gói zip.
Bash Commit PDFs and check zip and git_log rules
Bash Update PLAN checklist and add git_log.txt
Bash Build the two submission zip parts in scratch
Bash Retry building the zips and verify exclusions
Bash Check reports folder and README links before zipping
Bash Fix README links, re-export README PDF, refresh git log
Đang đóng gói lại 2 file zip từ trạng thái cuối của repo.
Bash Rebuild the zip parts and verify their contents
```

- **Used in:** AI-02 (column 5, §4–§6); README.md §4 (grade 97); pdf/; PLAN.md; git_log.txt; 23120046_HW06_AI_API_097_part1.zip, _part2.zip

---

## Prompt083 – Claude Code (claude-opus-5-5)

- **Prompt sent:** 08:02 09/12/2026
- **Output received:** 08:03 09/12/2026
- **Feature / step:** Submission – zip contents
- **Purpose:** Make sure the zip does not contain the EShop source
- **Prompt (verbatim):**

```text
ko nộp source của eshop
```

- **AI output (verbatim):**

```text
Bash Check the zips contain no EShop source
Bash Show which zip entry matched server.js
Hai file zip **không chứa source của EShop**. Tôi đã kiểm tra lại:
- `eshop-sut/` bị git-ignore (`.gitignore` dòng 17) và không có file nào trong repo (`git ls-files`: 0). Zip chỉ lấy file từ repo, nên không có mã nguồn EShop.
- Không có `node_modules`. Không có `server.js`, `database.js` hay `api_specification.md` của EShop.
- File duy nhất khớp khi tìm "server.js" là `postman/probes/echo_server.js`. Đây là listener nhỏ do agent viết cho bước chạy thử, không phải code của EShop.
- Báo cáo chỉ trích dẫn đường dẫn và số dòng kiểu `eshop-sut/backend/server.js l. 297`, không kèm file.

**Đã xong để nộp:**

| | Nội dung |
| --- | --- |
| `23120046_HW06_AI_API_097_part1.zip` (14,6 MB) | Report, README, các form AI, AI Critique, prompt log, `pdf/` (12 PDF), `apis/`, test case Excel, Postman collection và dữ liệu, CI, bộ sinh test và sơ đồ, bug report và ảnh, skills, `git_log.txt`. Không có `orchestration-rules.md` |
| `23120046_HW06_AI_API_097_part2.zip` (4,9 MB) | `evidence/runs/` của 10 lần chạy Newman chính thức (report HTML/JSON, console, results). Các lần chạy dev và chạy cục bộ bản sao CI chỉ nằm trên repo |

Cả hai file nằm trong `week06/`. Chúng bị git-ignore nên không bị đẩy lên repo.

Trong lượt này đã commit và push:
- điền giúp cột 5 của AI-02, kèm §4–§6;
- điểm tự đánh giá 97;
- 12 PDF;
- README trỏ tới các báo cáo Newman chính thức;
- `git_log.txt`;
- checklist trong `PLAN.md`.

**Còn lại bạn tự làm:**
1. Chuyển repo `thhuon/hcmus-software-testing-hw06` sang **Public** (Settings → General → Danger Zone → Change visibility). Khi đó link issue, ảnh nhúng trong issue và link các lần chạy CI mới mở được.
2. Nộp 2 file zip lên Moodle.
3. *(Tùy chọn)* Chạy lại `/logging-ai-prompts` để ghi nốt các prompt của lượt hiện tại vào prompt log. Nếu ghi thêm, tôi sẽ cập nhật `git_log.txt` và đóng lại zip.
```

- **Used in:** not used (check in chat: no eshop-sut file in either zip part)

---

## Prompt084 – Claude Code (claude-opus-5-5)

- **Prompt sent:** 08:03 09/12/2026
- **Output received:** 08:03 09/12/2026 (UNFINISHED – run the skill again after this turn to complete)
- **Feature / step:** Prompt log
- **Purpose:** Log the last prompts of the session
- **Prompt (verbatim):**

```text
/logging-ai-prompts
```

- **AI output (verbatim):**

```text
Bash Preview the prompts not yet logged
Bash Preview including interrupted turns
Bash Append the remaining prompts, marking interrupted ones
```

- **Used in:** prompt_log.md (Prompt074–Prompt084)

---
