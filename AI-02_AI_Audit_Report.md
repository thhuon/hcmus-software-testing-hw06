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

Cột (1): `Artifact #n` cho sản phẩm bài làm, `Artifact #Sn` cho mỗi prompt thay đổi Agent Skill.

| (1) Prompt + Công cụ | (2) Output AI | (3) Verdict | (4) Lý do (ISTQB) | (5) Bản SV sửa |
| --- | --- | --- | --- | --- |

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
