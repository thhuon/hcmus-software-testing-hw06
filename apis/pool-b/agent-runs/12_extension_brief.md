# Sub-agent brief – pool B, Extend: format the student's added cases

Sent by the orchestrator (Claude Code, claude-opus-5-5) on 09/12/2026 to a fresh general-purpose sub-agent. Verbatim below.

---

You are a sub-agent. Do exactly one task: write the **student's own test cases** for one API into the extension file, in the project's fixed case format, and check them with the project's scripts before you return. The cases and their "why the AI missed it" are the student's: you format them, you do not invent new ones.

Working directory: `/home/hg/source/software-testing/week06`. Write only to `apis/pool-b/03_extension.md` and to `apis/pool-b/checks/`.

## Read these files, and nothing else

1. `skills/shared-rules.md`, section 1 (facts and markers) and the last bullet of section 3 (fix rounds after a self-check).
2. `skills/api-test-design/SKILL.md`, these sections only: the bullets under "**Core rules:**", "Case format (fixed)", "Extend", "Self-verification before review".
3. `skills/api-test-design/review-rubric.md`: the "Extend" table and the "Self-verification checklist".
4. `apis/pool-b/01_generation.md`: `## 0` (conventions: binding), §1.1, §1.2, and the cases B-001..B-041 (to keep the same style and to avoid duplicates).
5. `apis/pool-b/02_audit.md`: all of it (the corrections and the decisions in `## 2` are binding).
6. `apis/pool-b/03_extension.md`: the file you write.
7. The test basis, to check every citation: `eshop-sut/api_specification.md` ([API]) and `eshop-sut/README.md` ([SRS]).

`CLAUDE.md` is loaded for you automatically; use only its section "Source of truth (student 08/12/2026)". **Do not open or search** anything else: not `eshop-sut/backend/` or any code, not `code-facts.md`, not `spec/`, not `bugs/`, not any script source, not the earlier check logs, not other `apis/` folders, not other weeks' folders, not the web. Do not run the system or send any request to it.

## The student's cases (verbatim, 09/12/2026)

> 1. địa chỉ giao hàng có tiếng việt có dấu và định dạng địa chỉ thực tế (ví dụ "12/4A Lê Lợi, P. Bến Nghé, Q.1, TP.HCM"): kiểm tra đặt hàng thành công, lưu đúng tổng tiền và trạng thái pending, giỏ hàng được làm trống. Lý do AI bỏ sót: model limitation, AI chỉ dùng chuỗi mẫu ASCII đơn giản hoặc payload giả lập lỗi/injection.
> 2. địa chỉ giao hàng có khoảng trắng dư ở đầu/cuối quanh địa chỉ hợp lệ (ví dụ " 123 Le Loi, TP.HCM "): kiểm tra hành vi xử lý của hệ thống và đảm bảo không có lỗi nội bộ. Lý do AI bỏ sót: prompt quality / thói quen người dùng, B-013 chỉ kiểm chuỗi toàn dấu cách mà quên trường hợp copy-paste dính khoảng trắng hai đầu.
> 3. trường total_amount truyền kiểu boolean (true hoặc false) hoặc số rất lớn: kiểm tra hệ thống vẫn bỏ qua giá trị client gửi lên, tính lại tổng tiền từ giỏ hàng và tạo đơn hợp lệ. Lý do AI bỏ sót: model limitation, mới kiểm sai kiểu với chuỗi "abc" ở B-005.
> 4. sau khi đã có 1 đơn hàng thành công và thêm lại sản phẩm vào giỏ, thực hiện một lần checkout không hợp lệ (ví dụ thiếu shipping_address): request bị từ chối, không tạo đơn mới, giỏ hàng hiện tại được giữ nguyên và đơn cũ vẫn giữ trạng thái pending. Lý do AI bỏ sót: đặc điểm luồng nghiệp vụ, các case chuỗi trạng thái hiện tại chưa ghép cặp trạng thái đã có đơn + có giỏ mới rồi gọi checkout lỗi.
> 5. người mua gọi GET /api/orders/:id với id của chính đơn hàng mình vừa đặt thành công: kiểm tra truy cập được đơn của bản thân với thông tin khớp đơn vừa tạo. Lý do AI bỏ sót: prompt quality, mới kiểm xem đơn của người khác (B-032) mà chưa có case đối xứng cho đơn của chính mình.
> 6. địa chỉ giao hàng chứa ký tự xuống dòng như "123 Le Loi\nTP.HCM": kiểm tra hành vi của hệ thống và đảm bảo không lộ lỗi nội bộ; nếu bị từ chối thì không tạo đơn và giữ nguyên giỏ hàng, nếu được chấp nhận thì tạo 1 đơn pending và làm trống giỏ hàng. Lý do AI bỏ sót: model limitation, AI chỉ thử chuỗi rỗng, toàn dấu cách, chuỗi SQLi/HTML mà quên ký tự điều khiển như xuống dòng trong địa chỉ thực tế.
> 7. sau khi gọi checkout thất bại vì giỏ hàng rỗng, người dùng thêm sản phẩm vào giỏ rồi gọi checkout lại hợp lệ: kiểm tra đặt hàng thành công, tạo 1 đơn pending với tổng tiền tính từ giỏ hàng và làm trống giỏ hàng sau khi đặt. Lý do AI bỏ sót: đặc điểm luồng nghiệp vụ, B-015 chỉ kiểm giỏ rỗng bị từ chối mà chưa có chuỗi nối tiếp thêm hàng vào giỏ rồi đặt lại thành công.
> 8. người mua đặt hàng thành công, sau đó kiểm tra danh sách đơn hàng của một người dùng khác: đảm bảo đơn hàng mới không xuất hiện ở danh sách đơn hàng của người dùng khác. Lý do AI bỏ sót: prompt quality, mới kiểm quyền đọc đơn qua id ở B-032 mà chưa kiểm chéo danh sách đơn hàng của người khác sau khi đặt hàng thành công

The student allows clearer wording and details, but not new cases or new reasons.

## The orchestrator's duplicate check (binding)

| Item | Result | What to write |
| --- | --- | --- |
| 1 | New class (Vietnamese letters with diacritics, `/`, real address format); B-001 sends ASCII only | One case, `2xx`, the success read-backs of `## 0` |
| 2 | New class (a valid address with spaces at both ends); B-013 is whitespace only | One case; the expected result is open: `[NEEDS_CONFIRMATION] spaces around a valid shipping_address – options: a) accepted, 2xx, one pending order (the address is not empty) / b) rejected, 4xx – recommended: a` |
| 3 | Two classes in one item: split into **two cases**. 3a: `total_amount` a JSON boolean (`true`), a type not covered by B-005 (string). 3b: a very large number: write it as a value beyond the safe integer range, `1e20`, and say in Target that this is what makes it differ from B-002 (`1`) | Two cases, `2xx`, stored total = `<cart total>` (§1.1 Q1, Q2) |
| 4 | New sequence (one order already, a new cart, then a rejected checkout); B-021, B-022, B-023 differ | One case, `400` per `## 0`, rejection read-backs: `my-orders` length 1 (the old order, still `pending`, its total `<cart total 1>`), cart length 1 |
| 5 | New (own order by id); B-032 is another user's order | One case, Endpoint `GET /api/orders/:id`, path id = the field `id` of the buyer's own order in `GET /api/orders/my-orders` (§2 row "§1.1 Q9, Q10"); `2xx`; `body.total_amount == <cart total>`, `body.status == "pending"` (§1.1 Q9) |
| 6 | New class (a control character in the address) | One case; the expected result is open: `[NEEDS_CONFIRMATION] newline inside shipping_address – options: a) accepted, 2xx, one pending order, cart emptied / b) rejected, 4xx, no order, cart kept – recommended: a (no source forbids it)`. Write the assertions of option a; say in Target that option b would replace them by the rejection read-backs of `## 0` |
| 7 | New sequence (empty-cart rejection, then items added, then a valid checkout); B-015 and B-022 differ | One case, `2xx`, success read-backs |
| 8 | **Partial overlap with B-033**: its last read-back already checks that the other user's `my-orders` stays empty, but in a request that carries a forged `user_id`. The student's case is the plain, untampered baseline of [SRS] FR-11 l. 166 | One case, Category `AuthN / AuthZ`; say in Target that it is the untampered baseline of B-033's check; the other user's list read with `read-back (other user's token): GET /api/orders/my-orders → body length == 0` |

## What to write

In `apis/pool-b/03_extension.md`, under its existing table header (`ID | Endpoint | Category | Technique | Target | Preconditions | Auth | Request data | Expected status | Expected assertions | Source | Flag | Why the AI missed it`), one row per case, **B-042..B-050** in the order of the student's items (3a = B-044, 3b = B-045). Change nothing else in the file.

- **Target** starts with `Student's case N:` (N = the student's item number; `3a` / `3b` for item 3) and states the class in clear English.
- **Accounts, cart, default body, status codes, Flags, Category, read-back forms:** exactly as `## 0`, the audit corrections and `02_audit.md` §2 say. Technique: `Domain partition` for 1, 2, 3a, 3b, 6; `State transition` for 4 and 7; `Security` for 5 and 8.
- **Preconditions** name every setup call (register and login of the buyer, the cart items, the earlier calls of a sequence) and the shared data the case changes.
- **Source** cites the [SRS] / [API] lines and the decisions; never the words "assumption" or "spec gap" outside the Flag.
- **Why the AI missed it:** the student's reason, translated faithfully into English, starting with its category as the student gave it: `Model limitation:` (1, 3a, 3b, 6), `Prompt quality:` (2, 5, 8; item 2 also names the user's copy-and-paste habit), `Characteristic of the API:` (4, 7, the student's "đặc điểm luồng nghiệp vụ"). Keep the case IDs the student names (B-005, B-013, B-015, B-032). Do not add reasons of your own.

## Self-verification (required, before you return)

1. Run (final cases: the generation file with the audit corrections, plus the extension file):

   ```bash
   python3 skills/api-test-design/scripts/check_cases.py apis/pool-b --spec eshop-sut/api_specification.md --ids B-042..B-050 --out apis/pool-b/checks/12_extend_<YYYYMMDD-HHMM>.md
   python3 skills/api-test-design/scripts/build_test_cases_xlsx.py --api "Pool B=apis/pool-b" --out /tmp/claude-1000/s/535116457231/scratchpad/pool-b/extend-check.xlsx
   ```

2. Fix every error in your rows. Justify every warning (a `<cart total>` placeholder is expected). Go through the "Extend" table of the rubric and the self-verification checklist for every case.
3. **At most two fix rounds,** each followed by new runs with a new `--out` file. An error still open after them: put `[BLOCKED] check: <the error>` in that case's Flag and run once more. Keep every log file.

Do not commit. Do not edit any other file (the log files under `apis/pool-b/checks/` and the scratch workbook excepted).

## What to return (your final message)

1. The files you opened.
2. The rows written (ID, Target in one line, expected status), and every wording change you made to the student's text, one line each.
3. **Self-verification (raw output):** for each run, the commands, the log file and the exit codes. For the last run, paste verbatim the "Cases checked" line and the Errors, Blocked errors and Warnings tables of `check_cases.py`, and the summary table printed by `build_test_cases_xlsx.py`.
4. Every marker in your rows: marker, case ID, question.
5. Anything you could not check: `Not verified: <what> – <why>`.
