# Sub-agent run – pool B, Extend: format the student's added cases

Brief: [12_extension_brief.md](12_extension_brief.md). Model: claude-opus-5-5. Started 01:45 09/12/2026, finished 01:48 09/12/2026 (from the sub-agent transcript).
Written by `extract_subagent_run.py`: the commands and the report are copied from the transcript, not retyped.

## Tool calls of the sub-agent

1. `Bash: wc -l skills/shared-rules.md skills/api-test-design/SKILL.md skills/api-test-design/review-rubric.md apis/pool-b/01_generation.md apis/pool-b/02_audit.md apis/pool-b/03_extension.md eshop-sut/api_spec`
2. `Bash: sed -n 1,32p skills/shared-rules.md && echo ---- && sed -n 96,119p skills/shared-rules.md`
3. `Bash: sed -n 14,57p skills/api-test-design/SKILL.md | grep -n -A40 'Core rules' | head -60; echo ----; sed -n 89,137p skills/api-test-design/SKILL.md; echo ----; sed -n 247,289p skills/api-test-design/SKILL`
4. `Bash: sed -n 79,116p skills/api-test-design/review-rubric.md`
5. `Bash: sed -n 1,208p apis/pool-b/01_generation.md`
6. `Bash: cat apis/pool-b/02_audit.md; echo ----; cat apis/pool-b/03_extension.md`
7. `Read: /home/hg/.claude/projects/-home-hg-source-software-testing/87a5de8a-ca6c-478c-b71d-78bfc51e9117/tool-results/blm1f32t4.txt`
8. `Bash: sed -n 209,481p apis/pool-b/01_generation.md`
9. `Read: /home/hg/.claude/projects/-home-hg-source-software-testing/87a5de8a-ca6c-478c-b71d-78bfc51e9117/tool-results/bq2vfhg93.txt`
10. `Bash: grep -nE '^\| B-0(01|02|05|09|13|15|21|22|23|32|33|36|37) ' apis/pool-b/01_generation.md`
11. `Bash: grep -E '^\| B-0' apis/pool-b/01_generation.md | awk -F' \\| ' '{print $1" | "$2" | "$3" | "$4" | "$5" | "$7" | "$9}' | cut -c1-400`
12. `Bash: sed -n '9,32p;78,99p;110,148p' eshop-sut/api_specification.md | cat -A | sed 's/\$$//' | head -0; awk 'NR>=9&&NR<=32 || NR>=78&&NR<=99 || NR>=110&&NR<=148 {print NR": "$0}' eshop-sut/api_specification`
13. `Bash: awk 'NR>=19&&NR<=24 || NR>=93&&NR<=108 || NR>=140&&NR<=170 || NR>=276&&NR<=283 {print NR": "$0}' eshop-sut/README.md`
14. `Bash: mkdir -p /tmp/claude-1000/s/535116457231/scratchpad/pool-b && cat > /tmp/claude-1000/s/535116457231/scratchpad/pool-b/add_rows.py <<'PYEOF'`
15. `Bash: TS=$(date +%Y%m%d-%H%M) && echo "TS=$TS" && python3 skills/api-test-design/scripts/check_cases.py apis/pool-b --spec eshop-sut/api_specification.md --ids B-042..B-050 --out apis/pool-b/checks/12_exten`
16. `Bash: python3 - <<'EOF'`
17. `Bash: diff /tmp/claude-1000/s/535116457231/scratchpad/pool-b/03_extension.orig.md apis/pool-b/03_extension.md | grep -c '^>' ; diff /tmp/claude-1000/s/535116457231/scratchpad/pool-b/03_extension.orig.md api`

## Final report (verbatim)

---

I wrote the student's 8 cases as 9 rows (B-042..B-050) in `apis/pool-b/03_extension.md`. The check found 0 errors and 6 warnings, all caused by the `<cart total>` placeholder, so I needed no fix rounds and made one run. Nothing was committed.

## 1. Files opened
- `skills/shared-rules.md`: §1 and §3, including the bullet on loop limits and fix rounds.
- `skills/api-test-design/SKILL.md`: Core rules, Case format (fixed), Self-verification before review, Extend.
- `skills/api-test-design/review-rubric.md`: the Extend table, the Self-verification checklist and the short "Self-verification of the step" table next to it.
- `apis/pool-b/01_generation.md`: header, `## 0`, §1.1, §1.2 and the rows B-001..B-041.
- `apis/pool-b/02_audit.md`: all of it.
- `apis/pool-b/03_extension.md`.
- `eshop-sut/api_specification.md`: lines 9–32, 78–99 and 110–148 only.
- `eshop-sut/README.md`: lines 19–24, 93–108, 140–170 and 276–283 only.
- `CLAUDE.md`, loaded automatically.

Nothing else was opened: no code, no `code-facts.md`, no `spec/`, `bugs/`, script sources, old logs or other pools. Nothing was sent to the system.

## 2. Rows written (all on `POST /api/checkout` except B-047)

| ID | Target (one line) | Status |
| --- | --- | --- |
| B-042 | Case 1: Vietnamese address with diacritics and `/` (`"12/4A Lê Lợi, P. Bến Nghé, Q.1, TP.HCM"`). Order placed, total recomputed, `pending`, cart emptied | 2xx |
| B-043 | Case 2: valid address with spaces at both ends (`" 123 Le Loi, TP.HCM "`). Result open; assertions follow option a | 2xx |
| B-044 | Case 3a: `total_amount` is a JSON boolean `true`. Ignored, total recomputed | 2xx |
| B-045 | Case 3b: `total_amount` is `1e20`, beyond the safe integer range; that is what makes it differ from B-002 (`1`). Ignored, total recomputed | 2xx |
| B-046 | Case 4: one successful order, then a new cart (1 × P1), then a checkout without `shipping_address`. Refused; `my-orders` length 1 with total `<cart total 1>` and `pending`; cart length 1 | 400 |
| B-047 | Case 5 (`GET /api/orders/:id`): the buyer reads their own new order with `path: id=<own order id>`, taken from the field `id` in `my-orders`. Checks `body.total_amount == <cart total>` and `body.status == "pending"` | 2xx |
| B-048 | Case 6: line break inside the address (`"123 Le Loi\nTP.HCM"`). Result open; assertions follow option a; Target says option b would replace them with the rejection read-backs of `## 0` | 2xx |
| B-049 | Case 7: checkout refused for an empty cart, then 2 × P1 added, then a valid checkout. One `pending` order, cart emptied | 2xx |
| B-050 | Case 8: after the buyer's checkout, `read-back (other user's token): GET /api/orders/my-orders → body length == 0`. Target calls it the untampered baseline of B-033's last check | 2xx |

**Wording changes to the student's text**, all translation or clarification; no new cases or reasons:
- **All Target cells** start with "Student's case N:" (3a/3b for item 3) and name the class in English.
- **Case 1:** "lưu đúng tổng tiền" became "the recomputed total", the wording of `## 0`.
- **Case 2:** the user's habit became "(as left by a copy and paste)". "No internal error" became the assertion `no internal detail`. I added the same option-b sentence to Target as in case 6; your brief asked for it only on 6.
- **Case 3a:** the student's "true hoặc false" became "`true`; `false` is the same class".
- **Case 3b:** "số rất lớn" became `1e20` (2^53 − 1), as you directed.
- **Case 4:** "thiếu shipping_address" is the invalid input, and the request body is `{"total_amount": <cart total 2>}`. The precondition "(the catalogue price of P1 is not 0)" comes from B-023, so the old order's total can be told apart from the new cart's.
- **Case 5:** "thông tin khớp đơn vừa tạo" is reduced to the two fields that decision Q9 allows (`total_amount`, `status`).
- **Case 6:** "không lộ lỗi nội bộ" became `no internal detail`. `\n` is described as the JSON escape for a line feed.
- **Case 7:** the empty-cart first call uses `"total_amount": 0`, as in B-015.
- **Why the AI missed it:**
  - Item 2 reads "Prompt quality: user habit; B-013 checks only a string made of spaces and misses the copy-and-paste case where spaces stick to both ends of a valid address."
  - Items 4 and 7 render "đặc điểm luồng nghiệp vụ" as "Characteristic of the API: a feature of the business flow; …".
  - 3a and 3b carry the same reason: "the wrong type was tested only with the string "abc" in B-005."
  - The case IDs the student named (B-005, B-013, B-015, B-032) are kept.

## 3. Self-verification (raw output)

Only one run (round 0); no fix rounds were needed.

Commands:
```
python3 skills/api-test-design/scripts/check_cases.py apis/pool-b --spec eshop-sut/api_specification.md --ids B-042..B-050 --out apis/pool-b/checks/12_extend_20261209-0147.md
python3 skills/api-test-design/scripts/build_test_cases_xlsx.py --api "Pool B=apis/pool-b" --out /tmp/claude-1000/s/535116457231/scratchpad/pool-b/extend-check.xlsx
```
- Log: `/home/hg/source/software-testing/week06/apis/pool-b/checks/12_extend_20261209-0147.md`. `check_cases.py` exit code 0.
- Workbook: `/tmp/claude-1000/s/535116457231/scratchpad/pool-b/extend-check.xlsx`. `build_test_cases_xlsx.py` exit code 0.

Verbatim from `check_cases.py`:
```
Cases checked: 9 · errors: 0 · blocked errors: 0 · warnings: 6

## Errors

None.

## Blocked errors (for the human)

None.

## Warnings

| Where | Problem |
| --- | --- |
| B-042 | the body is not valid JSON |
| B-043 | the body is not valid JSON |
| B-046 | the body is not valid JSON |
| B-048 | the body is not valid JSON |
| B-049 | the body is not valid JSON |
| B-050 | the body is not valid JSON |
```

`build_test_cases_xlsx.py` summary:
```
| Metric | Pool B | Total |
| --- | ---: | ---: |
| Generated by AI | 41 | 41 |
| VALID | 29 | 29 |
| INVALID | 0 | 0 |
| INCOMPLETE | 12 | 12 |
| Not audited | 0 | 0 |
| Dropped | 0 | 0 |
| Added by human | 9 | 9 |
| Final cases | 50 | 50 |
| Passed | 0 | 0 |
| Failed | 0 | 0 |
| Executed | 0 | 0 |
| Not run | 50 | 50 |
| Cases linked to a bug | 0 | 0 |
| Open markers | 2 | 2 |
```

**Why the warnings stay:** each of the six bodies holds a `<cart total>`, `<cart total 1>` or `<cart total 2>` placeholder. With 200000 put in its place, all eight bodies parse as JSON (checked with Python `json.loads`). B-048's address parses to a string with a real line feed, and B-045's `1e20` is a valid JSON number. B-044 and B-045 send no placeholder and raise no warning.

**Reading checklist (rows 1–10), every case:**
- **Preconditions:** every setup call is named, as is the shared data each case changes.
- **Duplicates:** B-050 overlaps B-033 only partly, as stated in its Target.
- **Rubric Extend rows:** #33 is met (9 ≥ 5) and #34 is met (cases and reasons are the student's). For #35 (focus on security and state transitions), B-046 and B-049 are State transition, B-047 and B-050 are Security, and the rest are Domain partition, as the student chose.
- **Status and sources:** B-047's `2xx` cites [API] §4.5 l. 142–143, [SRS] FR-11 l. 166–167 and [RFC9110] §15.3 (2xx class). Every other `2xx` cites decision §1.1 Q8. B-046's `400` carries the `## 0` `[ASSUMPTION]`.
- **Line numbers:** every [API] and [SRS] line cited was checked against the files.
- **Nothing failed.**

**File change:** the diff against the original `03_extension.md` shows 9 lines added and 0 removed.

## 4. Markers in my rows

| Marker | Case | Question |
| --- | --- | --- |
| `[NEEDS_CONFIRMATION]` | B-043 | Spaces around a valid `shipping_address`: a) accepted, 2xx, one pending order / b) rejected, 4xx. Recommended: a |
| `[NEEDS_CONFIRMATION]` | B-048 | Line break inside `shipping_address`: a) accepted, 2xx, one pending order, cart emptied / b) rejected, 4xx, no order, cart kept. Recommended: a (no source forbids it) |
| `[ASSUMPTION]` | B-046 | 400, based on [SLIDE] p. 24 "malformed / invalid input" (the `## 0` mapping) |

## 5. Not verified
- Not verified: [RFC9110] §15.3 for B-047's 2xx class – I cited it from memory of RFC 9110's section numbers and did not open the RFC.
- Not verified: the full rubric of sources – I did not open `skills/SOURCES.md` (not in my reading list). The source codes I used ([RFC9110], [OWASP-API], [SLIDE]) are the ones B-001..B-041 already use.
- Not verified: whether the cases pass against the system – nothing was run, as the brief required.

## Orchestrator review (orchestration-rules §7)

Written by the orchestrator after the run, not by the sub-agent.

| Item | Finding | Evidence | Action |
| --- | --- | --- | --- |
| Scope | 9 rows added to `apis/pool-b/03_extension.md`, nothing removed; one log file | `git diff --stat apis/pool-b` | None |
| Access | Only permitted files opened | Tool calls | None |
| Self-check | Re-run by the orchestrator on the whole pool (generation + audit corrections + extension): 50 cases, 0 errors, 0 blocked, 39 warnings (placeholders) | `check_cases.py apis/pool-b …` | None |
| Faithfulness | Every row is one of the student's 8 items (item 3 split into 3a / 3b, as the orchestrator's duplicate check said); "Why the AI missed it" keeps the student's categories and named case IDs; B-050 says it is the untampered baseline of B-033's check | Rows B-042..B-050 | None |
| Report wording | The report paraphrases B-045 as "`1e20` (2^53 − 1)"; the row itself says correctly "beyond the safe integer range (2^53 − 1)" | B-045 Target | None (file correct) |
| Open markers | B-043 (spaces around the address) and B-048 (line break): `[NEEDS_CONFIRMATION]` with options, the student decides | Flags | Raised with the student |
