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
- **Output received:** 02:41 08/12/2026 (UNFINISHED – run the skill again after this turn to complete)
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
```

- **Used in:** `skills/` (commits 133e758 – 3d3b80f), AI-02 Artifact #S3, `prompt_log.md`

---
