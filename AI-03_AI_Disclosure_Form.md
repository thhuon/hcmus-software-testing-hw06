**Khoa Công nghệ Thông tin (FIT) – Trường Đại học Khoa học Tự nhiên (HCMUS)**

**CS423 / CSC15003 – Kiểm chứng Phần mềm (AI-augmented · 2026)**

**CHÍNH SÁCH AI · BIỂU MẪU — 2026 v1.0**

Biểu mẫu Khai báo Sử dụng AI

*Đính kèm cho mọi bài tập có dùng AI ở bất kỳ mức nào.*

*Tài liệu được biên soạn lại từ Med Kharbach, PhD (2026) — Mẫu Chính sách Sử dụng AI cho Giáo dục Đại học. Giấy phép CC BY-NC-SA 4.0. Phiên bản này được FIT@HCMUS điều chỉnh cho môn CS423 / CSC15003 Kiểm chứng Phần mềm.*

## 1. Thông tin Môn học & Sinh viên

| Mục | Giá trị |
| --- | --- |
| Môn học: | CS423 / CSC13003 – Kiểm chứng Phần mềm |
| Mã bài tập: | HW06-AI |
| Tên bài tập: | HW06 – API Testing on EShop |
| Cấp độ AI (1–5): | Cấp 4 – AI hỗ trợ sản xuất |
| Ngày: | 06/12/2026 – 09/12/2026 |
| Họ tên sinh viên: | HỒ THÙY HƯƠNG |
| MSSV: | 23120046 |

## 2. Câu hỏi Khai báo

## 1. Công cụ AI đã dùng:

*Liệt kê mọi công cụ AI dùng cho bài tập này (ví dụ AI Tool (e.g., ChatGPT, Claude, Gemini), ChatGPT, GitHub Copilot, Cursor, Gemini).*

- Claude Code (model claude-opus-5-5), có dùng các Agent Skill tự viết (`skills/`).
- Postman, Newman và GitHub Actions là công cụ kiểm thử / CI, không phải AI.

## 2. Giai đoạn nào của bài tập có dùng AI:

*Tick tất cả: [ ] brainstorm  [ ] outline  [ ] viết nháp  [ ] phản hồi  [ ] sửa chữa  [ ] code  [ ] phân tích dữ liệu  [ ] thiết kế đồ hoạ  [ ] khác (ghi rõ).*

*Tick:* [ ] brainstorm  [x] outline  [x] viết nháp  [x] phản hồi  [x] sửa chữa  [x] code  [x] phân tích dữ liệu  [ ] thiết kế đồ hoạ  [x] khác

- **outline:** chuyển đề bài sang Markdown, thứ tự làm bài (`PLAN.md`), khung file nộp; quy trình điều phối (`orchestration-rules.md`, tôi viết bổ sung).
- **viết nháp:** test case của 3 API theo 6 bước con (mô hình input/output → lớp tương đương và biên → các lô case domain → chuyển trạng thái → bảo mật → schema và bảng độ phủ: A 69, B 41, C 124 case); nhãn audit đề xuất kèm lý do; định dạng các case tôi tự thêm; file OpenAPI và bản audit của nó; thiết kế collection; bảng phân loại lỗi đề xuất; bug report BUG-01..BUG-15, nội dung issue và comment; các mục của report và README; AI-02; nháp AI Critique; thiết kế và pseudocode của bộ sinh test (`generator/`); form này.
- **code:** Postman collection (request, pre-request và test script), file dữ liệu `postman/data/`, workflow GitHub Actions; script `scripts/with_backend.sh`, `scripts/collection_pool.py`; 5 Agent Skill trong `skills/` kèm script (`check_cases.py`, `build_test_cases_xlsx.py`, `newman_results.py`, `run_with_evidence.sh`, `extract_subagent_run.py`).
- **phản hồi / sửa chữa:** orchestrator review output của từng sub-agent (chạy lại bước tự kiểm, xem diff, mở lại trích dẫn), tìm lỗi trong request (lỗi test, mẫu kiểm tra không thống nhất, tên request setup bị đếm thành case) và sửa theo quyết định của tôi.
- **phân tích dữ liệu:** đọc `report.json` của Newman, lập bảng kết quả (`results.md`), đề xuất phân loại từng case fail (lỗi sản phẩm / khoảng trống đặc tả / chưa đạt tiền điều kiện) kèm nguyên nhân trong `server.js`.
- **khác:** chạy thử (pre-run) và chạy dev qua listener cục bộ và backend (không phải lần chạy chính thức); chạy bản sao cục bộ của job CI; chụp ảnh thẻ request từ `report.html` cho bug; đăng issue #7–#15 và comment lên #4, #6 bằng `gh` sau khi tôi duyệt; trích prompt log và run record của sub-agent từ transcript.

## 3. Prompt / nhiệm vụ chính cho AI:

*Dán nguyên văn 2–3 prompt quan trọng nhất. Để xem đầy đủ, đính kèm Phụ lục A (prompt_log.md).*

**Prompt044** – 15:38 08/12/2026 (giao cho orchestrator điều phối pool B và C song song, mỗi bước một sub-agent, dừng ở điểm dừng):

```text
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
```

**Prompt050** – 01:43 09/12/2026 (các case tôi tự thêm cho pool B, kèm lý do AI bỏ sót):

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

**Prompt060** – 03:58 09/12/2026 (quyết định phân loại lỗi của pool B và C):

```text
từ mục 1 - 11 mình chọn a hết
riêng mục cuối cho việc ghi nhận ngoài case, quyết định như sau
Login trả về mật khẩu plaintext (quan sát trong setup): thêm comment bổ sung bằng chứng vào issue BUG-06 của Pool A (không mở issue mới)
Thêm cùng sản phẩm hai lần tạo hai dòng giỏ (FR-07): chỉ ghi nhận ngắn gọn dưới dạng observation ngoài phạm vi trong tài liệu thực thi, không mở bug report hay issue mới vì nằm ngoài phạm vi FR-08 và FR-15
```

Toàn bộ: Phụ lục A `prompt_log.md` (Prompt001–Prompt073), `AI-02_AI_Audit_Report.md`, brief và run record của mọi sub-agent trong `apis/pool-<x>/agent-runs/`, `generator/agent-runs/`.

## 4. Phần cụ thể AI đóng góp:

*Càng cụ thể càng tốt. Ví dụ: 'AI sinh TC01–TC15 ở Mục 3.2; tôi viết lại TC04 và TC11; AI KHÔNG đóng góp vào Mục 1, 2, 4, hoặc AI Critique.'*

| Phần bài | AI đóng góp | Tôi tự làm |
| --- | --- | --- |
| Chọn API, kế hoạch | Kiểm 3 API đã chọn so với đề, file Excel chọn API, `PLAN.md` | Chọn FR-03 / FR-08 / FR-15 trong bảng của nhóm, quyết định giữ FR-08 |
| Agent Skills, quy trình | Viết 5 skill, rubric, script; sửa skill theo từng góp ý | Đề xuất yêu cầu cho skill (marker, định dạng case cố định, giới hạn vòng lặp…), viết bổ sung `orchestration-rules.md`, duyệt từng skill (AI-02 #S1…#S9) |
| Sinh test case (3 API) | Sinh 234 case qua 6 bước con, mỗi bước / lô một sub-agent, tự kiểm bằng `check_cases.py` | Duyệt mô hình và bảng lớp trước khi sinh case, trả lời các câu hỏi mở của đặc tả (§1.1, §1.2 của mỗi pool) |
| Audit | Đề xuất nhãn VALID / INVALID / INCOMPLETE kèm lý do và bản sửa | Xác nhận nhãn (195 / 0 / 39), quyết định mọi điểm mở (mã lỗi giả định, read-back, dữ liệu) |
| Case AI bỏ sót | Định dạng case theo mẫu, kiểm trùng | Đưa ra 24 case (A 6, B 9, C 9) và lý do AI bỏ sót |
| Postman, Newman | Thiết kế collection, viết request theo lô, chạy thử và chạy dev, review request | Duyệt thiết kế và các quyết định review; **tự chạy 10 lần chạy Newman chính thức** trên máy mình; chụp ảnh terminal `X-Student-Id`; dùng Postman Desktop (workspace, Collection Runner với file dữ liệu, Console) và chụp ảnh |
| Phân loại lỗi, bug | Đề xuất phân loại và nguyên nhân, soạn BUG-07..BUG-15, chụp ảnh từ `report.html`, đăng issue / comment bằng `gh` | Chốt phân loại (mục 1–11), mức severity / priority, quyết định comment vào #4, #6 thay vì mở issue mới, duyệt nội dung trước khi đăng; chụp ảnh trang Issues |
| CI/CD | Workflow, danh sách lỗi đã biết, chạy bản sao cục bộ, 2 commit mẫu | Chọn cách xử lý 8 case phụ thuộc id chẵn / lẻ (phương án a); chụp ảnh 2 lần chạy |
| Bộ sinh test | Nháp thiết kế và pseudocode (`generator/DESIGN.md`, `pseudocode.md`) | **Tự vẽ sơ đồ** `generator/diagram.png`, xác nhận các quyết định thiết kế |
| Báo cáo, README, AI-02 | Tóm tắt từ các file đã commit, đề xuất verdict, đề xuất điểm tự đánh giá | Review, sửa, chốt điểm |
| AI Critique | Nháp đoạn văn kèm bảng bằng chứng | Viết lại bằng lời của mình |
| AI-03 (form này) | Soạn nháp | Kiểm tra từng ý, ký |

**AI KHÔNG đóng góp vào:** sơ đồ bộ sinh test (tự vẽ, đề §11), ảnh console `X-Student-Id` và các lần chạy Newman chính thức trên máy tôi (đề §11), ảnh Postman Desktop và ảnh GitHub, chọn 3 API, các case tự thêm, các quyết định phân loại lỗi và severity, điểm tự đánh giá.

## 5. Cách tôi rà soát / chỉnh sửa / xác minh đầu ra AI:

*Mô tả phương pháp xác minh (chạy test, kiểm tra spec, hỏi TA, tra RFC, đối chiếu ISTQB syllabus, v.v.).*

- **Mỗi bước một prompt, một commit:** duyệt kết quả từng bước trước khi cho làm bước sau; dừng ở các điểm dừng (sau mô hình, sau bảng lớp, sau khi sinh xong, khi có `[BLOCKED]`); xem diff của từng commit.
- **Mọi giá trị phải có nguồn:** mỗi kết quả mong đợi dẫn [API], [SRS], SEC-xx hoặc quyết định của tôi; mã lỗi không có trong tài liệu lấy theo bảng của bài giảng ([SLIDE] p. 24) và đánh dấu `[ASSUMPTION]` – case chỉ fail vì mã giả định được xếp là khoảng trống đặc tả, không phải bug. File OpenAPI do AI viết không được dùng làm nguồn.
- **Sinh test hộp đen:** AI không được đọc code backend khi sinh case; code chỉ đọc từ bước audit để giải thích nguyên nhân, không để đổi kết quả mong đợi.
- **Kiểm tra bằng script:** `check_cases.py` (định dạng, nguồn, độ phủ) sau mỗi lô; orchestrator chạy lại và mở lại các trích dẫn; workbook build bằng script, không sửa tay.
- **Chạy thật:** chạy thử cơ chế gửi request qua listener cục bộ trước khi viết request; chạy dev và chạy cục bộ bản sao job CI; lần chạy chính thức do tôi chạy; kết quả chỉ lấy từ `report.json` qua `newman_results.py`, không sửa tay report.
- **Bug:** kiểm trùng trên tracker nhóm HW02, đối chiếu response trong `report.json`, duyệt nội dung và severity trước khi đăng; mở lại issue để kiểm label và ảnh.
- **Prompt log / run record:** prompt và output trích bằng script từ transcript, không chép tay; mỗi sub-agent có brief lưu trước và run record sau.

## 6. Trích dẫn (nếu môn yêu cầu):

*Môn Kiểm chứng Phần mềm dùng phong cách IEEE. Ví dụ: Anthropic. (2026). AI Tool (e.g., ChatGPT, Claude, Gemini) [Large language model]. https://claude.ai*

[1] Anthropic, "Claude Code (claude-opus-5-5)," [Large language model], 2026. Accessed: 06/12/2026 – 09/12/2026. [Online]. Available: https://claude.ai

## 3. Cam đoan Trung thực

*Bằng việc ký tên dưới đây, tôi cam đoan thông tin khai báo ở trên là chính xác và đầy đủ. Tôi hiểu rằng việc không khai báo hoặc khai báo sai lệch về việc dùng AI sẽ bị coi là vi phạm liêm chính học thuật và có thể dẫn đến điểm 0 cho bài tập cùng việc bị chuyển lên hội đồng kỷ luật.*

Chữ ký

| Họ tên sinh viên (in hoa): | HỒ THÙY HƯƠNG |
| --- | --- |
| MSSV: | 23120046 |
| Lớp / Khoá: | CQ2023/3 |
| Môn học: | CS423 / CSC13003 – Kiểm chứng Phần mềm |
| Giảng viên: | ThS. Lâm Quang Vũ |
| Ngày: | 9/12/2026 |
| Chữ ký: | Hồ Thùy Hương |

Tham khảo

Kharbach, M. (2026). AI Use Policy Templates for Higher Education. CC BY-NC-SA 4.0.

ISTQB Foundation Level Syllabus (latest version).

Hardman, P. (2025). A Post-AI Learning Taxonomy.

Fuster Rabella, M. (2025). OECD Education Working Paper No. 338.

Perkins, M., Roe, J., & Furze, L. (2025). AI Assessment Scale.

Anthropic (2025). Building reliable AI test agents — engineering blog.

DeepEval & Promptfoo documentation — testing frameworks for LLM systems.
