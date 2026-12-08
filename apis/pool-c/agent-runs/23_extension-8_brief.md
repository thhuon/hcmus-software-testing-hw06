# Sub-agent brief – pool C, Extend: format the student's added cases (item 8)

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

## The student's case (verbatim, 09/12/2026)

> 8. Sau khi DELETE /api/products/:id thành công, gọi GET /api/products/:id với id sản phẩm vừa xóa: kiểm tra sản phẩm đã xóa không còn tồn tại (bổ sung cho kiểm tra search ở C-076). Lý do AI bỏ sót: prompt quality, C-076 mới kiểm tra đọc lại qua GET /api/products?search= mà chưa kiểm thêm GET /api/products/:id của id vừa xóa.

The student allows clearer wording and details, but not a new case or a new reason.

## The student's decision on this case (binding, `02_audit.md` §2, row "§3 Student's case 8")

Kept as its own case on `GET /api/products/:id` ([API] §3.2 l. 84–85): Preconditions create a setup product with the admin token and delete it with `DELETE /api/products/:id` (both named); the request is `GET /api/products/:id` with the deleted id, Auth `none` (§1.1 Q18: the read-back GETs need no token); Expected status `404` with Flag `[ASSUMPTION] 404 – based on [SLIDE] p. 24 "resource does not exist"; [API] / [SRS] give no status for a deleted id`; assertions `no internal detail` and `body.name absent`, the latter with the read-back field-name Flag of §1.1 Q2. Category `State & data errors`, Technique `State transition` (the `Deleted` state of §2).

## What to write

In `apis/pool-c/03_extension.md`, under its existing table header (`ID | Endpoint | Category | Technique | Target | Preconditions | Auth | Request data | Expected status | Expected assertions | Source | Flag | Why the AI missed it`), one row, **C-133**, after C-132. Change nothing else in the file.

- **Target** starts with `Student's case 8:` and states in clear English that it adds a by-id check to C-076's search read-back.
- **Accounts, test data, default body, status codes, Flags, Category, read-back forms:** exactly as `## 0`, the audit corrections and `02_audit.md` §2 say.
- **Preconditions** name every setup call (admin login, `GET /api/categories`, setup products) and the shared data the case changes.
- **Source** cites the [SRS] / [API] lines and the decisions; never the words "assumption" or "spec gap" outside the Flag.
- **Why the AI missed it:** the student's reason, translated faithfully into English, starting with `Prompt quality:`; keep C-076 as named. Do not add words the student did not write.

## Self-verification (required, before you return)

1. Run (final cases: the generation file with the audit corrections, plus the extension file):

   ```bash
   python3 skills/api-test-design/scripts/check_cases.py apis/pool-c --spec eshop-sut/api_specification.md --ids C-133..C-133 --out apis/pool-c/checks/23_extend_<YYYYMMDD-HHMM>.md
   python3 skills/api-test-design/scripts/build_test_cases_xlsx.py --api "Pool C=apis/pool-c" --out /tmp/claude-1000/s/535116457231/scratchpad/pool-c/extend-check.xlsx
   ```

2. Fix every error in your rows. Justify every warning. Go through the "Extend" table of the rubric and the self-verification checklist for every case.
3. **At most two fix rounds,** each followed by new runs with a new `--out` file. An error still open after them: put `[BLOCKED] check: <the error>` in that case's Flag and run once more. Keep every log file.

Do not commit. Do not edit any other file (the log files under `apis/pool-c/checks/` and the scratch workbook excepted).

## What to return (your final message)

1. The files you opened.
2. The row written, and every wording change you made to the student's text, one line each.
3. **Self-verification (raw output):** for each run, the commands, the log file and the exit codes. For the last run, paste verbatim the "Cases checked" line and the Errors, Blocked errors and Warnings tables of `check_cases.py`, and the summary table printed by `build_test_cases_xlsx.py`.
4. Every marker in your row.
5. Anything you could not check: `Not verified: <what> – <why>`.
