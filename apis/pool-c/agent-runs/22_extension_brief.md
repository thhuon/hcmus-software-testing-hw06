# Sub-agent brief – pool C, Extend: format the student's added cases (items 1–6)

Sent by the orchestrator (Claude Code, claude-opus-5-5) on 09/12/2026 to a fresh general-purpose sub-agent. Verbatim below.

---

You are a sub-agent. Do exactly one task: write the **student's own test cases** for one API into the extension file, in the project's fixed case format, and check them with the project's scripts before you return. The cases and their "why the AI missed it" are the student's: you format them, you do not invent new ones.

Working directory: `/home/hg/source/software-testing/week06`. Write only to `apis/pool-c/03_extension.md` and to `apis/pool-c/checks/`.

## Read these files, and nothing else

1. `skills/shared-rules.md`, section 1 (facts and markers) and the last bullet of section 3 (fix rounds after a self-check).
2. `skills/api-test-design/SKILL.md`, these sections only: the bullets under "**Core rules:**", "Case format (fixed)", "Extend", "Self-verification before review".
3. `skills/api-test-design/review-rubric.md`: the "Extend" table and the "Self-verification checklist".
4. `apis/pool-c/01_generation.md`: `## 0` (conventions: binding), §1.1, §1.2, and the cases C-001..C-124 (to keep the same style and to avoid duplicates).
5. `apis/pool-c/02_audit.md`: all of it (the corrections and the decisions in `## 2` are binding).
6. `apis/pool-c/03_extension.md`: the file you write.
7. The test basis, to check every citation: `eshop-sut/api_specification.md` ([API]) and `eshop-sut/README.md` ([SRS]).

`CLAUDE.md` is loaded for you automatically; use only its section "Source of truth (student 08/12/2026)". **Do not open or search** anything else: not `eshop-sut/backend/` or any code, not `code-facts.md`, not `spec/`, not `bugs/`, not any script source, not the earlier check logs, not other `apis/` folders, not other weeks' folders, not the web. Do not run the system or send any request to it.

## The student's cases (verbatim, 09/12/2026; items 7 and 8 wait for the student's answer and are not yours)

> 1. Trường name chứa tiếng Việt có dấu tự nhiên kèm dấu ngoặc/đơn vị thực tế (ví dụ "Áo thun polo nam 240gsm (Bản giới hạn) ") trên POST /api/products: kiểm tra tạo sản phẩm thành công, đọc lại khớp name, price, category_id. Lý do AI bỏ sót: model limitation, ở C-010 AI chỉ tạo chuỗi đệm lặp ký tự 'ệ' thay vì tên sản phẩm tiếng Việt tự nhiên có dấu ngoặc và ký tự thực tế.
> 2. Trường name có khoảng trắng dư ở đầu và cuối quanh chuỗi tên hợp lệ (ví dụ " Áo sơ mi trắng  ") trên POST /api/products: kiểm tra hành vi xử lý của hệ thống và đảm bảo không có lỗi nội bộ. Lý do AI bỏ sót: prompt quality / thói quen người dùng, C-006 chỉ kiểm chuỗi toàn dấu cách mà quên trường hợp tên hợp lệ bị dính khoảng trắng hai đầu.
> 3. Trường price truyền kiểu boolean (true hoặc false) trên POST /api/products: yêu cầu bị từ chối, không lộ lỗi nội bộ và không lưu sản phẩm mới. Lý do AI bỏ sót: model limitation, ở C-018..C-020 AI mới kiểm price rỗng, "abc" và "100000" mà bỏ qua kiểu boolean.
> 4. Trường category_id truyền kiểu boolean (true) trên PUT /api/products/:id: yêu cầu bị từ chối, không lộ lỗi nội bộ và sản phẩm setup giữ nguyên tên ban đầu. Lý do AI bỏ sót: model limitation, ở C-054..C-057 AI mới kiểm category_id ngoài danh sách, null, "" và chuỗi số mà thiếu kiểu boolean.
> 5. Trường description hoặc imageUrl truyền kiểu boolean (true hoặc false) trên POST /api/products: yêu cầu bị từ chối, không lộ lỗi nội bộ và không lưu sản phẩm mới. Lý do AI bỏ sót: model limitation, C-029 và C-034 mới kiểm sai kiểu với số 12345 mà chưa kiểm kiểu boolean.
> 6. Chuỗi có ký tự xuống dòng (\n hoặc \r\n) trong name hoặc description trên POST /api/products: đảm bảo không lộ lỗi nội bộ; nếu bị từ chối thì không tạo sản phẩm mới, nếu được chấp nhận thì tạo thành công và lưu đúng giá trị. Lý do AI bỏ sót: model limitation, AI chỉ thử chuỗi rỗng, toàn dấu cách, chuỗi SQLi/HTML mà quên ký tự xuống dòng trong dữ liệu nhập thực tế.

The student allows clearer wording and details, but not new cases or new reasons.

## The orchestrator's duplicate check (binding)

| Item | Result | What to write |
| --- | --- | --- |
| 1 | New class (a natural Vietnamese name with parentheses and a unit); C-010 is a padded `ệ` string. The example ends with a space, which is the class of item 2: send it **without** the trailing space, `"Áo thun polo nam 240gsm (Bản giới hạn)"`, so the case has one class only, and say so in Target. The name is not prefixed with the run id: the backend re-seeds its data at every start (`code-facts.md`, first row; do not open it, cite it), so no other product of the run has this name | One case `C-125`, `2xx`, POST success read-backs of `## 0` on `name`, `price`, `category_id` with `?search=<name>` |
| 2 | New class (a valid name with spaces at both ends); C-006 is whitespace only. Use a unique valid name: `" HW06-C C-126 Áo sơ mi trắng <run id>  "` | One case `C-126`; expected result open: `[NEEDS_CONFIRMATION] spaces around a valid name – options: a) accepted, 2xx, the product is created (the name is not empty) / b) rejected, 4xx – recommended: a (same answer as pool B's B-043)`; write the assertions of option a, reading back by the unique part of the name, and say in Target what option b would change |
| 3 | New type class (C-018..C-020 are `""`, `"abc"`, `"100000"`): `true` only (`false` is the same class) | One case `C-127`, `400` per `## 0`, POST rejection read-back |
| 4 | New type class on PUT (C-054..C-057) | One case `C-128`, `400` per `## 0`, PUT rejection read-back (setup name kept) |
| 5 | Two classes in one item: split. 5a `description: true` (C-029 is a number); 5b `imageUrl: true` (C-034 is a number). Both rejected by the student's item, as §1.2 Q3 decided for numbers | Two cases `C-129` (5a), `C-130` (5b), `400` per `## 0`; read-back like C-029 (`?search=<name>`, none) and C-034 (description, none) |
| 6 | Two classes in one item: split. 6a `name` with `\n` (`"HW06-C C-131 line1\nline2 <run id>"`); 6b `description` with `\r\n` (`"HW06-C C-132 desc line1\r\nline2 <run id>"`) | Two cases `C-131`, `C-132`; expected result open: `[NEEDS_CONFIRMATION] line break inside <field> – options: a) accepted, 2xx, stored as sent / b) rejected, 4xx, nothing stored – recommended: a (same answer as pool B's B-048)`; write the assertions of option a (read back by `GET /api/products` list with the value sent, never by a search on a value with a line break) and say in Target what option b would change |

## What to write

In `apis/pool-c/03_extension.md`, under its existing table header (`ID | Endpoint | Category | Technique | Target | Preconditions | Auth | Request data | Expected status | Expected assertions | Source | Flag | Why the AI missed it`), one row per case, **C-125..C-132** in the order above (5a = C-129, 5b = C-130, 6a = C-131, 6b = C-132). Change nothing else in the file.

- **Target** starts with `Student's case N:` (N = the student's item number; `5a` / `5b`, `6a` / `6b` for the split items) and states the class in clear English.
- **Accounts, test data, default body, status codes, Flags, Category, read-back forms:** exactly as `## 0`, the audit corrections and `02_audit.md` §2 say. Technique: `Domain partition` for every row. Read-back paths keep a placeholder with no space (`## 0`, last bullets) and the Flag of §1.1 Q2 where a read-back checks field names.
- **Preconditions** name every setup call (admin login, `GET /api/categories`, setup products) and the shared data the case changes.
- **Source** cites the [SRS] / [API] lines and the decisions; never the words "assumption" or "spec gap" outside the Flag.
- **Why the AI missed it:** the student's reason, translated faithfully into English, starting with its category as the student gave it: `Model limitation:` (1, 3, 4, 5a, 5b, 6a, 6b), `Prompt quality:` (2; it also names the user's copy-and-paste habit). Keep the case IDs the student names (C-010, C-006, C-018..C-020, C-054..C-057, C-029, C-034). Do not add reasons of your own.

## Self-verification (required, before you return)

1. Run (final cases: the generation file with the audit corrections, plus the extension file):

   ```bash
   python3 skills/api-test-design/scripts/check_cases.py apis/pool-c --spec eshop-sut/api_specification.md --ids C-125..C-132 --out apis/pool-c/checks/22_extend_<YYYYMMDD-HHMM>.md
   python3 skills/api-test-design/scripts/build_test_cases_xlsx.py --api "Pool C=apis/pool-c" --out /tmp/claude-1000/s/535116457231/scratchpad/pool-c/extend-check.xlsx
   ```

2. Fix every error in your rows. Justify every warning (an unquoted `<category id>` placeholder is expected). Go through the "Extend" table of the rubric and the self-verification checklist for every case.
3. **At most two fix rounds,** each followed by new runs with a new `--out` file. An error still open after them: put `[BLOCKED] check: <the error>` in that case's Flag and run once more. Keep every log file.

Do not commit. Do not edit any other file (the log files under `apis/pool-c/checks/` and the scratch workbook excepted).

## What to return (your final message)

1. The files you opened.
2. The rows written (ID, Target in one line, expected status), and every wording change you made to the student's text, one line each.
3. **Self-verification (raw output):** for each run, the commands, the log file and the exit codes. For the last run, paste verbatim the "Cases checked" line and the Errors, Blocked errors and Warnings tables of `check_cases.py`, and the summary table printed by `build_test_cases_xlsx.py`.
4. Every marker in your rows: marker, case ID, question.
5. Anything you could not check: `Not verified: <what> – <why>`.
