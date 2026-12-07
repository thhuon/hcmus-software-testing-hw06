**Khoa Công nghệ Thông tin (FIT) – Trường Đại học Khoa học Tự nhiên (HCMUS)**

**CS423 / CSC13003 – Kiểm chứng Phần mềm (AI-augmented · 2026)**

**CHÍNH SÁCH AI · BIỂU MẪU — 2026 v1.0**

AI Audit Report — Mẫu 5 mục cho mỗi Artifact

*Phụ lục bắt buộc đính kèm cho mọi bài tập có dùng AI (HW#01–HW#06, Seminar).*

*Tài liệu được biên soạn lại từ Med Kharbach, PhD (2026) — Mẫu Chính sách Sử dụng AI cho Giáo dục Đại học. Giấy phép CC BY-NC-SA 4.0. Phiên bản này được FIT@HCMUS điều chỉnh cho môn CS423 / CSC15003 Kiểm chứng Phần mềm.*

## 1. Thông tin Sinh viên

| Mục | Giá trị |
| --- | --- |
| Họ tên sinh viên (in hoa): | HỒ THÙY HƯƠNG |
| MSSV: | 23120046 |
| Lớp / Khoá: | CQ2023/3 |
| Mã bài tập (ví dụ HW#00, HW#02): | HW06-AI |
| Ngày làm bài: | 06/12/2026 - |
| Công cụ AI đã dùng: | Claude Code (claude-opus-5-5) |
| Công cụ AI đã dùng: | [x] Có  [ ] Không |

## 2. Hướng dẫn (đọc trước khi điền)

- Thêm 1 hàng cho mỗi artifact AI sinh (test case, script, checklist, OpenAPI spec, Postman collection…).

- Dán nguyên văn prompt — KHÔNG paraphrase.

- Dán nguyên văn output AI (hoặc kèm screenshot có chú thích trong báo cáo).

- Gắn nhãn: VALID / INVALID / INCOMPLETE.

- Lý do phải dẫn chiếu slide, mục ISTQB, hoặc RFC kỹ thuật.

- Hiển thị bản sửa với phần thay đổi được tô sáng.

- Hàng mẫu in nghiêng — thay trước khi nộp.

## 3. Bảng Audit — 1 hàng / artifact

**Khai báo (theo Đề HW06 §9):** *"I use AI tools for the following tasks,"* — chi tiết từng tương tác (tool, ngày giờ, prompt, output) ở bảng dưới và trong `prompt_log.md`.

Nguồn dẫn chiếu trong cột (4):

- **[ĐỀ]**: `2026.HW06.API Testing_En.md` (đề HW06)
- **[POL]**: `___2026.Homework.Policies.md`
- **[SRS]**: `eshop-sut/README.md` (gồm SEC-01–SEC-07); **[API]**: `eshop-sut/api_specification.md`
- **[CODE]**: `eshop-sut/backend/server.js`, `database.js` (chỉ dùng từ bước Audit trở đi)
- **[SLIDE]**: `EN.API Testing (Redesigned) — Requirements, Techniques, Examples.pdf` (bài giảng API Testing, CSC13003)

Cột (1): `Artifact #n` cho sản phẩm bài làm, `Artifact #Sn` cho mỗi prompt thay đổi Agent Skill.

| (1) Prompt + Công cụ | (2) Output AI | (3) Verdict | (4) Lý do (ISTQB) | (5) Bản SV sửa |
| --- | --- | --- | --- | --- |
| **Artifact #1 – Đề bài HW06 dạng Markdown + bản đọc tiếng Việt, repo git + remote, hồ sơ dự án, kế hoạch, khung thư mục và file nộp**<br>Tool: Claude Code (claude-opus-5-5) + skill pdf, git-commit-conventions<br>Thời gian: prompt 06/12 21:36 (logged later)<br>Prompt: "đọc file yêu cầu được đặt trong folder week06, chuyển sang file md và thêm một bản tạm bằng tiếng việt để tôi có thể đọc<br>dựa vào các yêu cầu về các báo cáo, docs cần nộp và các task cần thực hiện tạo các folder, file cần thiết<br>gợi ý các skill cần được viết cho bài tập này<br>tôi đã tạo remote trên repo này git@github-home.com:thhuon/hcmus-software-testing-hw06.git, từng thay đổi tương ứng với 1 commit, ko dồn nhiều thay đổi vào 1 commit" | Đề bài: `2026.HW06.API Testing_En.md` (chuyển từ PDF 8 trang, giữ đủ 17 mục) và bản dịch `2026.HW06.API Testing_Vi.md` – cả hai git-ignore (tài liệu môn học, không nộp). Repo git nhánh `master`, remote `git@github-home:thhuon/hcmus-software-testing-hw06.git` (alias SSH `github-home`; `github-home.com` trong prompt không có trong `~/.ssh/config`), `.gitignore` (d028ede, 921308d). SUT `eshop-sut/` chép từ week05 (upstream 85af3ba = HEAD hiện tại), git-ignore. `CLAUDE.md` (c98f4b9): SUT, SEC-01–SEC-07 nằm ở `README.md` chứ không ở `api_specification.md` như đề §4 ghi, quy tắc sinh hộp đen (AI chỉ xem đặc tả lúc sinh), quy trình 5 bước / API và file, mã test case, Postman / Newman, `X-Student-Id`, CI/CD, bộ sinh test (sơ đồ SV tự vẽ), quy ước commit (đề xuất); `PLAN.md` (3ee12d2): các quyết định SV cần chốt, các giai đoạn, đối chiếu danh mục nộp §14. Khung: `apis/pool-{a,b,c}/01_generation.md … 04_execution.md` (085299f), `postman/` environment + `POSTMAN_FEATURES.md` (41c5858), `ci/CI_REPORT.md` (b8802ad), `generator/DESIGN.md` (425ee25), `bugs/BUG_REPORT.md` (26ae554), thư mục `evidence/`, `reports/newman/`, `test-cases/` (c302e9e), README có bảng test summary + tự đánh giá §15 (22fabef), `HW06_Report.md` (6771891), `AI_Critique.md` (1c27c17), AI-02 / AI-03 / AI-05 / `prompt_log.md` (83aea11, AI-05 chép câu trả lời HW05). Bản đọc tạm `CLAUDE.vi.md` (chỉ trên máy). Bổ sung khi SV thêm slide (prompt 06/12 ~22:00 (logged later): "tôi vừa thêm slide bài giảng vào, đọc tài liệu đó và đề xuất lại các skill cần có / ko cần làm file xlxs nữa, xóa file hiện tại nếu có"): slide vào `.gitignore` (c399269), `CLAUDE.md` mục bài giảng dẫn `[SLIDE] tr. N` cho từng chủ đề (a8b9e82); file Excel chọn API: SV dừng trước khi agent tạo, không có file để xóa | Đề xuất: VALID | (đề xuất) Phủ đủ danh mục nộp [ĐỀ] §14 (bảng đối chiếu `PLAN.md` §7) và quy trình 5 bước [ĐỀ] §6; tách bước sinh thành nhiều prompt theo [ĐỀ] §2, §6.1; các mục chống gian lận [ĐỀ] §11 để SV tự làm. Còn mở (`PLAN.md` §1): chọn 3 API và kiểm trùng trong nhóm, nơi báo bug, quy ước commit, cách CI xử lý case phát hiện bug thật | [SV điền] – chưa review |
| **Artifact #2 – Cài Newman + reporter htmlextra, chạy thử backend và Newman (PLAN Giai đoạn 0)**<br>Tool: Claude Code (claude-opus-5-5) + npm, `curl`, Newman<br>Thời gian: prompt 06/12 21:45 (logged later)<br>Prompt: "cài newman và chạy thử backend" | `package.json` + `package-lock.json`: Newman 6.2.3, `newman-reporter-htmlextra` 1.23.1 (dev dependency, commit 5867019); `npm audit` 21 lỗ hổng gián tiếp, cách "sửa" của npm là hạ xuống Newman 4.6.1 → giữ bản mới nhất. Chạy thử backend (khởi động theo PID, dừng bằng `kill`): 8 request `curl` có `X-Student-Id` – sản phẩm, danh mục, login user / admin, `/api/users/me` có / không token (200 / 401), `/api/admin/orders`, `/api/coupons` bằng token admin. Newman chạy collection tạm trong scratchpad (không commit): pre-request script cấp collection gắn `X-Student-Id: 23120046`, 3/3 assertion pass, report htmlextra có header `X-Student-Id`; phát hiện `console.log` in `{{baseUrl}}` chưa thay biến → ghi cách sửa (`pm.variables.replaceIn`) vào `CLAUDE.md` (ea59825); `PLAN.md` Giai đoạn 0 (e8acba6) | Đề xuất: VALID | (đề xuất) Đúng công cụ mặc định [ĐỀ] §8; cách gắn header bằng pre-request script theo [ĐỀ] §6.4; chạy trên `localhost` theo [ĐỀ] §11. Chưa phải bằng chứng nộp: ảnh console `X-Student-Id` và lần chạy Newman chính thức do SV tự làm sau khi có collection thật | [SV điền] – chưa review |
| **Artifact #3 – Kiểm 3 feature SV chọn (FR-03, FR-08, FR-15) theo đề bài**<br>Tool: Claude Code (claude-opus-5-5)<br>Thời gian: prompt 06/12 ~22:10 (logged later)<br>Prompt: "ko xưng anh/chị nữa, trở về bình thường coi<br>tôi vừa bổ sung 2 file csv để thống nhất phần chọn fr giữa các thành viên trong nhóm -&gt; check lại feature tôi chọn đã đáp ứng đúng yêu cầu đề bài chưa, chú ý là yêu cầu đề bài mới quan trọng chứ ko phải yêu cầu được tóm tắt bên trong file csv" | File nhóm `HW06_Chon_feature_Nhom.xlsx` (2 CSV, SV thêm; commit riêng). Bảng kiểm theo [ĐỀ] §4, §5, §6.1, §6.3 cho từng FR, ghi kết luận vào `PLAN.md` §1: cả 3 FR đạt (đúng pool, endpoint có trong [API], không trùng bộ của thành viên khác, đủ 4 nhóm test); 3 lưu ý: [API] không mô tả response của reset-password, checkout, CRUD sản phẩm (schema "khớp chính xác đặc tả" thiếu căn cứ → làm OpenAPI); FR-08 trạng thái mức vừa (phương án đổi sang FR-10); SEC-04 là yêu cầu hiển thị trên UI, qua API chỉ kiểm được dữ liệu lưu nguyên văn. Chỗ file nhóm khác đề: "khoảng 35" (đề: ≥ 35), không nhắc audit phải có lý do và bản sửa, phần giải thích vì sao AI bỏ sót, ảnh trong từng issue, Newman HTML report | Đề xuất: VALID | (đề xuất) Mọi nhận định dẫn đúng mục [ĐỀ] và mục [API] / [SRS]; không dùng bản tóm tắt trong CSV làm căn cứ | SV chốt (prompt 06/12 ~22:20: "giữ FR-08, làm OpenAPI cho 3 API"): giữ FR-08 · SV hỏi lại (prompt 07/12 (logged later): "quyết định chọn API cho từng pool theo file xlxs là đáp ứng đủ yêu cầu đề bài đúng ko, nếu đã quyết định xong ko có chỉnh sửa gì nữa thì hãy xóa đi các file xlxs"): agent xác nhận đạt, xóa 2 file CSV khỏi repo, sửa chỗ nhắc tới trong `CLAUDE.md`, `PLAN.md` (a955402) |
| **Artifact #4 – SV chốt 3 API; đặc tả OpenAPI cho 3 API (`spec/eshop-openapi.yaml`)**<br>Tool: Claude Code (claude-opus-5-5) + Python (kiểm YAML, `$ref`)<br>Thời gian: prompt 06/12 ~22:20 (logged later)<br>Prompt: "giữ FR-08, làm OpenAPI cho 3 API<br>đề có yêu cầu làm openapi cho các api đã chọn ko" | Ghi 3 API đã chốt (A FR-03, B FR-08, C FR-15) vào `CLAUDE.md`, README §1, `PLAN.md` §1, tiêu đề các file `apis/pool-*` (867a15f). OpenAPI 3.0.3 (commit `[spec]` riêng, lưu nguyên bản AI sinh): 12 operation – forgot / reset password, checkout, POST / PUT / DELETE sản phẩm + endpoint hỗ trợ (login, giỏ hàng, GET sản phẩm, danh mục); viết **chỉ từ [API] + [SRS]**, không đọc code; mỗi phần tử có `x-source` (dòng [API] / [SRS]), `x-assumption` (giá trị đặc tả không ghi, nêu lý do – mã lỗi lấy theo [SLIDE] tr. 24) hoặc `x-spec-gap` (chỗ đặc tả bỏ ngỏ: response thành công của reset-password, checkout, CRUD sản phẩm; mã lỗi; giỏ rỗng; thời hạn OTP; sửa toàn phần hay một phần). Kiểm: YAML đọc được, 14 `$ref` đều trỏ đúng, operationId không trùng; lệnh lint bằng Spectral (`npx`) bị chặn quyền nên chưa chạy lint chuẩn OpenAPI | Đề xuất: INCOMPLETE – chờ audit | (đề xuất) [ĐỀ] §14 cho phép OpenAPI tùy chọn, AI sinh thì phải audit → bước sau `spec/openapi_audit.md`; contract là yêu cầu theo [SLIDE] tr. 10, 23. Nhiều mã trạng thái là giả định từ [SLIDE] tr. 24, không phải từ đặc tả – SV quyết định giữ hay đổi trong audit | SV quyết định (prompt 07/12 (logged later): "tôi đồng ý với thứ tự trên / ko đưa file cho agent trong quá trình sinh test cho API / thựic hiện chỉnh sửa các điểm cần chỉnh sửa đã được xác định ở bên trên"): file OpenAPI không đưa cho AI ở bước sinh (3a6510c); audit theo pool – pool A ngay, B / C khi bắt đầu pool đó. Sửa pool A theo audit: bỏ `404` của forgot-password, chuyển thành `x-spec-gap` (5a5ada8); thêm `x-risk` SEC-07 cho OTP trong body (3ee3e83, 72e6e66). Phần pool B, C: chờ |
| **Artifact #5 – Review lại bản review OpenAPI; audit phần tử pool A (`spec/openapi_audit.md`); kế hoạch dữ liệu test giữa các pool**<br>Tool: Claude Code (claude-opus-5-5)<br>Thời gian: prompt 07/12 (logged later) ×2<br>Prompt: (1) SV dán bản review OpenAPI (15 nhận xét cũ + 5 nhận xét mới A–E) và hỏi: "check lại các nhận xét này, nếu có nhận xét nào ko cần thiết ngay thì đưa vị trí ưu tiên ra sau, chưa cần sửa, review lại review này"; (2) "tôi đồng ý với thứ tự trên / ko đưa file cho agent trong quá trình sinh test cho API / thựic hiện chỉnh sửa các điểm cần chỉnh sửa đã được xác định ở bên trên" | (1) Review của review (trả lời trong chat): kiểm số dòng và nguồn; chỉ ra 4 chỗ sai / quá tay của bản review – mục 1 đọc sai `CLAUDE.md` (FR-08 chỉ tới đơn `pending`; hủy đơn là FR-10, đổi trạng thái admin là FR-18 của thành viên khác → chỉ thêm GET đơn hàng), mục 4 là chuyện dữ liệu test chứ không phải spec (và bỏ sót rủi ro reset đổi mật khẩu tài khoản seed), mục E sai sự thật (mọi `2XX` đã có `x-spec-gap`) và sai phương pháp (lấy khung response từ code thì ca schema tự kiểm chính nó), mục B đưa header của đề vào hợp đồng API; 3 chỗ nguồn lỏng (D, 2, mục 11–15); thêm quyết định bị bỏ sót: có đưa OpenAPI cho AI lúc sinh test không. Xếp lại ưu tiên: ngay / pool B / pool C / bước Thực thi / bỏ. (2) `spec/openapi_audit.md` (commit `[spec]` riêng): 12 phần tử pool A – đề xuất 8 VALID, 1 INVALID (`404` không có nguồn), 3 INCOMPLETE; bảng chỗ trống của đặc tả là phát hiện audit; danh sách nhận xét chờ pool B, C, bước Thực thi, nhận xét bỏ kèm lý do. `PLAN.md` Giai đoạn 4: dữ liệu test giữa các pool (tài khoản riêng cho pool A, khóa 30 s, khởi động lại backend, thứ tự folder) (e1768be) | Đề xuất: VALID | (đề xuất) Mọi nhãn dẫn [API] / [SRS] / [SLIDE] tr. 9, 22, 24, 26; không đọc code (hộp đen); chỗ đặc tả bỏ trống ghi là phát hiện, không lấp bằng hành vi thật; audit theo phần tử như [ĐỀ] §14 yêu cầu audit file OpenAPI do AI sinh. Lint Spectral chưa chạy (lệnh `npx` bị chặn quyền) | SV đồng ý thứ tự ưu tiên (prompt 07/12, xem cột 1); nhãn audit pool A: [SV điền] – chưa review |
| **Artifact #S1 – 5 skill dùng lâu dài: `api-test-design`, `api-test-automation`, `automation-bug-reporting`, `git-commit-conventions`, `ai-session-logging`**<br>Tool: Claude Code (claude-opus-5-5) + Newman 6.2.3, Python (openpyxl)<br>Thời gian: prompt 07/12 12:05, 15:09, 15:16 (logged later)<br>Prompt: (1) "đề xuất các skill sẽ viết trước, chưa cần viết, chỉ viết khi tôi đã approve bạn sẽ viết các skill nào / chú ý các skill này được viết cho mục đích lâu dài và có thể tái sử dụng, ko bị bó hẹp trong bài tập này -&gt; ko nhắc đến tên bài tập, tên tôi, tên môn học,..... trong các skill, các skill cần được viết đủ tổng quát để agent ko bị ảnh hưởng context môn học quá nhiều"; (2) "dựa vào tài liệu, yêu cầu nào để bạn đề xuất các skill trên / đảm bảo các skill ko đc làm quá vấn đề, bịa, etc"; (3) "duyệt cả 5 skill, viết đi, với mỗi skill thêm một bản tạm bằng tiếng việt để tôi có thể đọc và duyệt" | (1) Danh sách 5 skill đề xuất (trả lời trong chat). (2) Bảng truy nguồn từng phần của skill về [ĐỀ] §2, §6, §7, §9, §12, §14 và [SLIDE]; tự nhận một chỗ sai (đã nói `automation-bug-reporting` cũ thiếu template, thực ra đã có); bỏ phần làm quá: ánh xạ REST Assured / Karate (chưa chạy thử được), idempotency và rate limit bắt buộc, phủ đủ OWASP Top 10, bước mô hình input/output tách riêng; các quy tắc chống bịa. (3) `skills/README.md`, `SOURCES.md` viết lại không còn tên môn / bài / số trang slide, mã [REF] thay cho slide (75a3082); xóa bản nháp `api-testing` chưa commit. `api-test-design` (323b8c6): Contract tùy chọn → Sinh 4 bước con (mô hình + phân hoạch miền, chuyển trạng thái, bảo mật, schema + response lỗi) → Audit → Mở rộng → workbook; 4 template; `build_test_cases_xlsx.py` (thử trên dữ liệu mẫu: áp bản sửa, đánh dấu case loại, dừng khi field lạ / ID trùng / audit hai lần). `api-test-automation` (6aebd93): thiết kế collection → request → review → chạy + phân loại → CI → tính năng; template collection, execution, `api-tests.yml` (YAML parse được); `newman_results.py` (thử trên 3 lần chạy Newman thật với backend local: pass, fail assertion, lỗi kết nối, lỗi script, data file 2 dòng, ID trong tên assertion); kiểm `jsonSchema`, `header`, `headers.upsert` chạy được trên Newman 6.2.3. `automation-bug-reporting` (210e305): thêm bằng chứng API (request / response, che token), bỏ tham chiếu bước nội bộ của skill UI. `git-commit-conventions` (7ce73dd): chép từ week05, sửa 1 chữ, định dạng message của dự án được ưu tiên. `ai-session-logging` (8b7583a): viết lại từ `logging-ai-prompts`, giờ theo múi giờ máy, field "Task / step" (thử `--list` trên phiên này, không ghi). `CLAUDE.md`: mục Skills (a9ea7e2), bước Sinh 4 bước con (8c7c708). Bản đọc tiếng Việt `skills/*/SKILL.vi.md` (chỉ trên máy) | Đề xuất: INCOMPLETE – chờ SV duyệt nội dung | (đề xuất) [ĐỀ] §2 khuyến khích Agent Skill, §7 bộ sinh test (sơ đồ vẫn do SV tự vẽ), §9 khuyến khích skill trích log; kỹ thuật theo ISTQB FL v4.0 §4.2.1, 4.2.2, 4.2.4, OWASP API Top 10 2023, RFC 9110 §15.5; skill không chứa tên môn / bài / SV / số trang slide (đã grep). Chưa chạy thử skill trên một API thật | [SV điền] – chưa review |
| **Artifact #S2 – Bổ sung skill theo 8 yêu cầu của SV: marker thiếu thông tin, bằng chứng chạy thật, đề xuất sửa skill + giới hạn vòng lặp, định dạng case cố định, bảng kiểm độ phủ theo endpoint, tự kiểm trước review**<br>Tool: Claude Code (claude-opus-5-5) + Newman 6.2.3, Python<br>Thời gian: prompt 08/12 00:34 (logged later)<br>Prompt: "trước khi tôi tự review lại, tôi cần bạn thực hiện các hành động này" + 8 ý (kế hoạch khi có kết quả chạy thực tế và thu thập bằng chứng thật; ghi rõ khi thiếu thông tin, ưu tiên fact từ docs, slide; đề xuất update skill từ lỗi cụ thể, giới hạn vòng lặp sinh TC → review; source of truth – đề xuất trước; quy tắc [NEEDS_CONFIRMATION] / BLOCKED; coverage checklist theo endpoint; Self-Verification Checklist + rubric; định dạng đầu ra cố định) | `skills/shared-rules.md` mới, mọi skill đọc trước: §1 marker `[ASSUMPTION]` / `[NEEDS_CONFIRMATION]` / `[BLOCKED]`, `Not verified` (fdc0aed); §2 kế hoạch chạy, báo `[BLOCKED] run` ngay khi không chạy được, thư mục bằng chứng mỗi lần chạy + `skills/scripts/run_with_evidence.sh` (lệnh, môi trường, `console.log`, exit code, README mục lục), `newman_results.py --console` thêm cột dòng console (b87c825); §3 đề xuất sửa skill chỉ từ lỗi cụ thể, tối đa 2 lần sinh lại (c4a5ae4). `api-test-design`: định dạng case cố định 12 cột, mỗi cột ánh xạ sang một phần request Postman, script workbook cập nhật (61796af); bảng kiểm độ phủ 4 nhóm × từng endpoint (0c88f9d); bước tự kiểm + `check_cases.py` (endpoint / status / field đối chiếu đặc tả, nguồn, marker, trùng, độ phủ) + bảng tự kiểm 10 mục (6bbb08d). README skill (8cfd12d); `CLAUDE.md` thư mục bằng chứng `evidence/runs/` (5a3a104). Chạy thử: `run_with_evidence.sh` + Newman thật với backend local (ghi đúng lỗi khi file collection mất, chặn ghi đè thư mục); `check_cases.py` trên bộ case mẫu cài sẵn lỗi: bắt endpoint bịa, status 404 không có trong đặc tả, assertion sai dạng, giả định không marker, field `otp` lạ, case trùng, ô độ phủ thiếu. Bản đọc tiếng Việt cập nhật (chỉ trên máy). Ý source of truth: chỉ đề xuất trong chat, chưa sửa skill | Đề xuất: INCOMPLETE – chờ SV duyệt nội dung skill | (đề xuất) Mỗi thay đổi ứng với một ý của SV; mã lỗi 4xx / 5xx không có trong `api_specification.md` lẫn `README.md` (grep 08/12: số 3 chữ số duy nhất là giá "500,000 ₫") nên phải qua marker; số liệu chạy thử lấy từ thư mục bằng chứng trong scratchpad (không commit). Chưa chạy skill trên API thật | SV duyệt source of truth (prompt 08/12 (logged later): "1. lấy status code cụ thể sau đó tôi sẽ audit sau / 2. coi là yêu cầu bắt buộc / 3. open ai ko là nguồn, treat nó như một file thân thiện, dễ đọc"): mã lỗi cụ thể lấy theo [SLIDE] tr. 24, gắn `[ASSUMPTION]`, SV audit sau; SEC-01–07 là yêu cầu bắt buộc; OpenAPI không là nguồn, chỉ là bản dễ đọc. Ghi vào `skills/SOURCES.md` (c2569d9), `CLAUDE.md` (a41041b, sửa ngày kiểm 67d86bb), `spec/openapi_audit.md` (4b94491). Nội dung skill: [SV điền] – chưa review |
| **Artifact #S3 – Sửa skill theo review của SV: tách bước sinh + chia lô, output thật của bước tự kiểm, thứ tự tự kiểm → commit → khóa, cột Auth, assertion cho danh sách, biên theo kiểu dữ liệu**<br>Tool: Claude Code (claude-opus-5-5) + Python<br>Thời gian: prompt 08/12 02:13 và 02:35 (logged later)<br>Prompt: (1) SV review skill ("skill đã ổn về mặt logic, chặt chẽ, bám sát thực tế và kiểm soát agent ổn, tuy nhiên có một số khuyết điểm, bạn hãy đề xuất chỉnh sửa" + 6 điểm: quá tải ở bước mô hình và phân hoạch; thiếu chỗ cho output thật của check_cases.py; mâu thuẫn commit nguyên bản và sửa hết lỗi; trùng lặp Auth / Request data; assertion cho mảng, tìm kiếm, lọc; biên của chuỗi, ngày giờ); (2) "chốt các điểm cần đưa quyết định: 1-a, 2-a, 3-a" | (1) Đề xuất trong chat, kèm 1 lỗi agent tự phát hiện thêm: `check_cases.py` báo lỗi độ phủ ngay sau bước con đầu nên quy tắc "0 lỗi mới review" không thể đạt. (2) 8 commit: tách bước Sinh thành 6 bước con (mô hình, bảng lớp – SV review cả hai trước khi viết case; case theo lô tối đa 5 input / 15 case, tạm thời) (133e758); `--partial`, `--ids`, `--out` cho `check_cases.py` (d0dcb14); mục "Self-verification (raw output)" và "Run evidence (raw output)" cố định trong câu trả lời, log `checks/…` commit cùng bước (b3c180a); thứ tự nháp → tự kiểm → tối đa 2 vòng sửa → `[BLOCKED] check:` → 1 commit → khóa file sinh (7d39ee4); lỗi của case đã `[BLOCKED] check:` tách riêng, không tính exit code (ac855f3); cột Auth chỉ ghi vai trò, cách truyền token ghi ở dòng "Auth transport" của mô hình (46ccc1f); 5 dạng assertion cho danh sách (9a2febc); bảng biên theo kiểu dữ liệu, đơn vị đếm độ dài chuỗi (3d3b80f). Chạy thử: `check_cases.py` các chế độ mới trên bộ case mẫu (lô A-005..A-007, khoảng ID sai bị chặn, lỗi bị chặn tách riêng, exit 0); regex assertion nhận 9 dạng hợp lệ, chặn 4 dạng sai; chạy lại 2 script trên dữ liệu mẫu cho kết quả như trước. Bản đọc tiếng Việt cập nhật (chỉ trên máy) | Đề xuất: INCOMPLETE – chờ SV duyệt nội dung | (đề xuất) Mỗi commit ứng với một điểm của SV hoặc lỗi cụ thể đã chỉ ra; giới hạn lô là đánh giá của agent, SV chốt 1-a. Ví dụ dẫn chứng lấy từ [API] dòng 59, 112, 167, 173 (header Bearer; §3.3 không ghi) và [SRS] FR-15 dòng 195 ("tối đa 255 ký tự") | SV chốt (prompt 08/12 02:35): ngưỡng lô 5 input / 15 case (tạm thời), dừng review sau mô hình và sau bảng lớp, commit log tự kiểm vào repo. Nội dung: [SV điền] – chưa review |

## 4. Tổng kết Độ chính xác AI

Tổng hợp verdict từ Mục 3 và điền vào bảng dưới.

| Chỉ số | Số lượng | Tỉ lệ |
| --- | --- | --- |
| Tổng artifact AI sinh đã audit | 0 | |
| VALID (đúng, dùng nguyên) | 0 | |
| INVALID (sai; loại bỏ) | 0 | |
| INCOMPLETE (chấp nhận sau khi sửa) | 0 | |

## 5. Kết luận — Khi nào nên / không nên dùng AI?

Viết 80–150 chữ mô tả pattern quan sát được. AI mạnh ở đâu? AI sai ở đâu? Khuyến nghị của bạn cho việc dùng AI trong loại công việc này?

[Điền khi gần nộp]

## 6. Mandatory Disclosure (dán nguyên văn)

*"[Điền khi gần nộp]"*

Chữ ký

| Họ tên sinh viên (in hoa): | HỒ THÙY HƯƠNG |
| --- | --- |
| MSSV: | 23120046 |
| Lớp / Khoá: | CQ2023/3 |
| Môn học: | CS423 / CSC13003 – Kiểm chứng Phần mềm |
| Giảng viên: | ThS. Lâm Quang Vũ |
| Ngày: | |
| Chữ ký: | |

Tham khảo

- Kharbach, M. (2026). AI Use Policy Templates for Higher Education. CC BY-NC-SA 4.0.

- ISTQB Foundation Level Syllabus (latest version).

- Hardman, P. (2025). A Post-AI Learning Taxonomy.

- Fuster Rabella, M. (2025). OECD Education Working Paper No. 338.

- Perkins, M., Roe, J., & Furze, L. (2025). AI Assessment Scale.

- Anthropic (2025). Building reliable AI test agents — engineering blog.

- DeepEval & Promptfoo documentation — testing frameworks for LLM systems.
