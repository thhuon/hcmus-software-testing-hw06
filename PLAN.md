# HW06-AI – Kế hoạch làm bài & ghi chú

> File nội bộ để theo dõi tiến độ — không bắt buộc nộp (có thể để trong zip như "supporting material").
> Đề bài: `2026.HW06.API Testing_En.md` (bản đọc tiếng Việt `2026.HW06.API Testing_Vi.md`, chỉ trên máy) · Quy định: `../___2026.Homework.Policies.md` · Hồ sơ dự án cho agent: `CLAUDE.md`
>
> Các bước được gọi bằng **tên**, không dùng mã viết tắt.

| Sinh viên | MSSV | Bài tập | Tên file nộp |
| --- | --- | --- | --- |
| HỒ THÙY HƯƠNG | 23120046 | HW06-AI (cá nhân) | `23120046_HW06_AI_API_097_part1.zip` + `_part2.zip` (`evidence/runs/` của các lần chạy chính thức) |

## 0. Nguyên tắc sắp việc

1. Mỗi API (pool A, B, C) đi trọn 5 bước của đề §6: **Sinh bằng AI → Audit → Mở rộng → Thực thi → Báo bug**. Làm trọn API A trước (rút kinh nghiệm prompt), sau đó B và C.
2. **Sinh bằng AI chia nhiều prompt** (đề §6.1 cấm một prompt chung): mô hình input / output của endpoint → phân hoạch miền từng tham số → chuyển trạng thái → bảo mật SEC-01–SEC-07 → schema response. Mỗi prompt một commit; output AI lưu **nguyên văn**.
3. **Sinh kiểu hộp đen**: lúc sinh, AI chỉ được xem đặc tả API + README (SRS, SEC-01–SEC-07), không đọc code backend hay issue cũ — để phần audit và "vì sao AI bỏ sót" có giá trị. Từ bước Audit trở đi mới đọc code. **File OpenAPI cũng không đưa cho AI lúc sinh** (SV 07/12): file do AI viết, có mã trạng thái giả định, sẽ lọt vào kết quả mong đợi; chỉ dùng từ bước Audit, làm căn cứ kiểm schema.
4. Mỗi bước một commit, push ngay; SV sửa thì commit riêng. Dòng AI-02 ghi cùng lượt với mỗi artifact. Chạy `prompt_log` cuối mỗi buổi.
5. Các mục chống gian lận (đề §11) **SV tự làm**: ảnh console `X-Student-Id`, lần chạy Newman trên máy mình, **sơ đồ bộ sinh test tự vẽ** (agent không vẽ).

## 1. Việc cần SV quyết định trước khi làm

| Quyết định | Trạng thái |
| --- | --- |
| Chọn 3 API (A, B, C) và kiểm không trùng bộ 3 của thành viên khác trong nhóm (đề §5) | SV chọn trong file nhóm `HW06_Chon_feature_Nhom.xlsx` (06/12; 2 file CSV xuất từ file này xóa khỏi repo 07/12 khi đã chốt): **A FR-03** quên / đặt lại mật khẩu, **B FR-08** thanh toán, **C FR-15** quản lý sản phẩm. Agent kiểm theo đề (không theo bản tóm tắt trong file nhóm): đạt §5 (đúng pool, có trong `api_specification.md` §1.3–1.4, §4.3, §3.3, không trùng bộ của Ngọc FR-01 / FR-07 / FR-18) và đủ 4 nhóm test của §6.1. Lưu ý (đề xuất): đặc tả không mô tả response của reset-password, checkout, thêm / sửa / xóa sản phẩm → phần schema "khớp chính xác đặc tả" thiếu căn cứ, nên làm OpenAPI (đề §14, tùy chọn) cho 3 API và ghi chỗ thiếu của đặc tả; FR-08 có chuyển trạng thái mức vừa (giỏ → đơn `pending`, giỏ bị xóa) – có thể đổi B sang FR-10 (hủy đơn, chưa ai chọn) nếu muốn mạnh phần trạng thái. **SV chốt 06/12: giữ FR-08, làm OpenAPI cho 3 API** (`spec/`) |
| Nơi báo bug: repo nhóm HW02 (như HW04, HW05) hay Issues của repo cá nhân `hcmus-software-testing-hw06` (đề §6.5 ghi "your GitHub Issues page") | **SV chốt 08/12: Issues của repo `hcmus-software-testing-hw06`** |
| Quy ước commit: `[A-FRxx][generate] …` theo README nhóm §3 (đề xuất) hay mục HW06 riêng nếu nhóm thêm | **SV chốt 08/12: giữ `[A-FRxx][generate] …`** |
| Công cụ: Postman + Newman (mặc định, đề §8) hay Karate / RestAssured | **SV chốt 08/12: Postman + Newman** |
| CI "pass toàn bộ": các test case phát hiện bug thật luôn fail → chạy CI trên folder nào / xử lý thế nào | **SV chốt 08/12 (1-a): hai nhóm Newman – nhóm gate (case pass trên hệ thống hiện tại, quyết định kết quả job) và nhóm known-defects (lỗi đã xác nhận + phát hiện về đặc tả, `continue-on-error`); danh sách ID trong environment riêng của CI, collection bỏ qua request bằng `pm.execution.skipRequest()`. Commit mẫu "1 fail": chuyển đúng 1 case lỗi thật vào gate. (2-a): viết workflow và chạy thật với pool A ngay; 2 commit mẫu + `ci/CI_REPORT.md` sau pool B, C** |
| Mã test case | **SV chốt 08/12: `<pool>-<NNN>` cho mọi case, AI sinh hay SV thêm đều đánh số chung một dãy; ai viết thì xem cột Origin trong workbook** |

## 2. Giai đoạn 0 – Chuẩn bị

- [x] Đề bài dạng Markdown + bản đọc tiếng Việt (06/12, git-ignore).
- [x] Repo git, nhánh `master`, remote `git@github-home:thhuon/hcmus-software-testing-hw06.git` (06/12). Để **PRIVATE** khi làm, chuyển **PUBLIC** lúc nộp (đề §14).
- [x] SUT `eshop-sut/` chép từ week05 (upstream `85af3ba`, vẫn là HEAD ngày 06/12), DB về bản gốc, git-ignore.
- [x] `CLAUDE.md`, `PLAN.md`, khung thư mục và file nộp.
- [x] Cài Newman + `newman-reporter-htmlextra` (06/12: Newman 6.2.3, htmlextra 1.23.1, dev dependency trong `package.json`, chạy `npx newman`). `npm audit` báo 21 lỗ hổng gián tiếp; cách "sửa" là hạ xuống Newman 4.6.1 nên giữ bản mới nhất (chỉ chạy trên máy với `localhost`).
- [ ] SV cài Postman desktop, đăng nhập tài khoản Postman, tạo workspace HW06.
- [x] Chạy thử backend (06/12): khởi động → DB seed lại (2 tài khoản, 3 danh mục, 5 sản phẩm, coupon, 0 đơn); gọi bằng `curl` có `X-Student-Id`: `GET /api/products` 200, `GET /api/categories` 200, login user và admin 200, `GET /api/users/me` có token 200 / không token 401, `GET /api/admin/orders` và `GET /api/coupons` bằng token admin 200. Newman chạy thử collection tạm (không commit): pre-request script cấp collection gắn `X-Student-Id: 23120046`, 3/3 assertion pass, report htmlextra xuất được. Đã dừng backend theo PID.
- [ ] Bài giảng API testing (nếu có) → `../materials/`, không commit.
- [x] Chọn 3 API (mục 1) → điền bảng "Selected APIs" trong `CLAUDE.md`, README §1 (06/12: FR-03, FR-08, FR-15).
- [x] (Tùy chọn) Đặc tả OpenAPI `spec/eshop-openapi.yaml` cho 3 API (06/12, AI viết) → audit `spec/openapi_audit.md` theo thứ tự SV duyệt 07/12: phần tử pool A ngay; pool B, pool C khi bắt đầu pool đó (danh sách nhận xét chờ ở cuối file audit).

## 3. Giai đoạn 1–3 – Từng API (lặp cho A, B, C)

| Bước | Việc | File | Commit (đề xuất) |
| --- | --- | --- | --- |
| Sinh – mô hình | AI đọc đặc tả, liệt kê tham số, ràng buộc, response mong đợi của endpoint | `apis/pool-x/01_generation.md` §1 | `[A-FRxx][generate] Add input and output model of <endpoint>` |
| Sinh – phân hoạch miền | Lớp hợp lệ / không hợp lệ trên **mọi** tham số, test case | §2 | `[A-FRxx][generate] Generate domain partition cases` |
| Sinh – chuyển trạng thái | FR-10 (pending → confirmed → shipping → delivered, quy tắc hủy) nếu API chạm tới; với API không có trạng thái: chuỗi gọi / trạng thái phiên (token, khóa tài khoản…) | §3 | `[A-FRxx][generate] Generate state transition cases` |
| Sinh – bảo mật | SEC-01–SEC-07: SQL injection, IDOR, leo thang quyền, thiếu / giả token… | §4 | `[A-FRxx][generate] Generate security cases` |
| Sinh – schema | Hình dạng response khớp đặc tả (field, kiểu, không thừa field nhạy cảm) | §5 | `[A-FRxx][generate] Generate schema validation cases` |
| Audit | Gắn VALID / INVALID / INCOMPLETE + lý do, sửa bản lỗi; SV duyệt nhãn | `02_audit.md` | `[A-FRxx][audit] Label and correct the AI-generated cases` |
| Mở rộng | ≥ 5 test case AI bỏ sót + vì sao bỏ sót (SV chốt lý do) | `03_extension.md` | `[A-FRxx][extend] Add cases the AI missed` |
| Thực thi | Request trong collection, chạy Newman, kết quả từng test case | `04_execution.md`, `postman/`, `reports/newman/` | `[A-FRxx][execute] Run the cases with Newman` |
| Báo bug | Bug report + issue có ảnh | `bugs/` | `[A-FRxx][bugs] Report <bug>` |

Mục tiêu: **≥ 35 test case AI sinh / API** (đề §6.1) + ≥ 5 test case SV thêm.

## 4. Giai đoạn 4 – Postman, CI/CD

- [ ] **Dữ liệu test giữa các pool** (ghi 07/12, từ review OpenAPI): ca reset-password của pool A đổi mật khẩu tài khoản bị reset → không dùng tài khoản seed `test@eshop.com` / `admin@eshop.com` cho pool A, đăng ký tài khoản riêng; đăng nhập sai 3 lần liên tiếp khóa tài khoản 30 giây ([SRS] FR-02) → ca login sai không dùng tài khoản mà pool B, C cần lấy token; khởi động lại backend (DB seed lại) trước mỗi lượt chạy chính thức; thứ tự folder trong collection: lấy token trước, các ca làm đổi trạng thái tài khoản chạy sau cùng.
- [ ] Collection-level pre-request script đặt `X-Student-Id` + `console.log`; **SV chụp terminal của lần chạy Newman chính thức** (dòng log `X-Student-Id` của pre-request script; chưa cài Postman Desktop, SV chọn 08/12) → `evidence/x-student-id/`.
- [ ] Tính năng Postman (đề §6): workspace, collection, folder, biến (collection / environment / global), environment, pre-request + test script, Collection Runner với file dữ liệu (`postman/data/`), monitor, mock server, … → `postman/POSTMAN_FEATURES.md` kèm ảnh / file.
- [ ] Newman HTML report (`reports/newman/`), hostname `localhost` / `127.0.0.1` (đề §11).
- [ ] GitHub Actions `.github/workflows/api-tests.yml` (dựng SUT trên runner, chạy Newman, upload report).
- [ ] 2 commit mẫu: một lần chạy pass hết, một lần chạy fail đúng 1 test case → `ci/CI_REPORT.md` + ảnh `ci/screenshots/` + link run.

## 5. Giai đoạn 5 – Bộ sinh test bằng AI (đề §7) và Agent Skill

- [ ] SV quyết định thiết kế; agent chỉ hỗ trợ mô tả bằng chữ và viết pseudocode theo quyết định của SV → `generator/DESIGN.md`, `generator/pseudocode.md` (hoặc `.py`).
- [ ] **SV tự vẽ sơ đồ** (draw.io / Excalidraw / Mermaid tự viết) → `generator/diagram.png` + file nguồn.
- [ ] (Khuyến khích) Hiện thực thành Agent Skill trong `skills/`, quay video demo sinh test cho 1 API, YouTube Unlisted.

## 6. Giai đoạn 6 – Báo cáo và nộp

- [ ] `HW06_Report.md` (báo cáo kiểm thử API + AI audit), `AI_Critique.md` (200–300 chữ), AI-02, AI-03, AI-05, `prompt_log.md`.
- [ ] `test-cases/HW06_Test_Cases.xlsx` (sinh bằng script) + test summary.
- [ ] README: bảng tự đánh giá + test summary (số API; test case sinh, thêm, chạy, pass, fail; số bug).
- [ ] Ảnh trang GitHub Issues (`bugs/screenshots/`).
- [x] **Dọn trước khi nộp** (09/12): các bản tiếng Việt, đề bài, tài liệu môn học không có trong repo (git-ignored) và không đưa vào zip.
- [x] Không đưa `orchestration-rules.md` vào zip nộp bài (SV 09/12/2026; file vẫn giữ trong repo).
- [x] PDF (`pdf/`: report, README, AI-02, AI-03, AI-05, AI Critique, bug report, CI report, Postman features, thiết kế bộ sinh test, prompt log), `git_log.txt`, zip `23120046_HW06_AI_API_097_part1.zip` + `_part2.zip` (09/12).
- [ ] Repo **PUBLIC** và nộp Moodle (SV).

## 7. Đối chiếu danh mục nộp (đề §14)

| Mục bắt buộc | File / thư mục |
| --- | --- |
| Báo cáo chính (MD + PDF), gồm AI audit | `HW06_Report.md`, `pdf/HW06_Report.pdf` |
| Link repo GitHub public | README (đầu file) |
| Postman collection `.json`, Newman HTML, danh sách tính năng Postman | `postman/`, `reports/newman/`, `postman/POSTMAN_FEATURES.md` |
| Báo cáo CI/CD ngắn (cấu hình + 2 lần chạy, ảnh, link) | `ci/CI_REPORT.md`, `ci/screenshots/`, `.github/workflows/` |
| Test case Excel + test summary | `test-cases/HW06_Test_Cases.xlsx`, README §2 |
| Sơ đồ + pseudocode bộ sinh test | `generator/` |
| (Tùy chọn) OpenAPI + audit | `spec/` |
| Bug report + ảnh trang GitHub Issues | `bugs/BUG_REPORT.md`, `bugs/screenshots/` |
| AI Critique, AI Audit Report (MD + PDF) | `AI_Critique.md`, `AI-02_AI_Audit_Report.md`, `pdf/` |
| Git commit log | `git_log.txt` |
| README: tự đánh giá + test summary | `README.md` |
| Bằng chứng chống gian lận | `evidence/x-student-id/`, `evidence/newman/`, `generator/diagram.png` |
