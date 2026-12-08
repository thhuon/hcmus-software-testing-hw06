# Sub-agent run – pool C, Extend: format the student's added cases (items 1–6)

Brief: [22_extension_brief.md](22_extension_brief.md). Model: claude-opus-5-5. Started 01:53 09/12/2026, finished 01:56 09/12/2026 (from the sub-agent transcript).
Written by `extract_subagent_run.py`: the commands and the report are copied from the transcript, not retyped.

## Tool calls of the sub-agent

1. `Bash: grep -n "^#" skills/shared-rules.md | head -40; grep -n "^#\|Core rules" skills/api-test-design/SKILL.md | head -60; grep -n "^#" skills/api-test-design/review-rubric.md; grep -n "^#" apis/pool-c/01_g`
2. `Bash: sed -n 1,32p skills/shared-rules.md; echo ----; sed -n 96,140p skills/shared-rules.md`
3. `Bash: sed -n 44,57p skills/api-test-design/SKILL.md; echo ----; sed -n 89,137p skills/api-test-design/SKILL.md; echo ----; sed -n 247,289p skills/api-test-design/SKILL.md; echo -----; sed -n 319,325p skills`
4. `Bash: sed -n 79,86p skills/api-test-design/review-rubric.md; sed -n 94,110p skills/api-test-design/review-rubric.md; echo ----; cat apis/pool-c/03_extension.md`
5. `Bash: sed -n 1,260p apis/pool-c/01_generation.md`
6. `Read: /home/hg/.claude/projects/-home-hg-source-software-testing/87a5de8a-ca6c-478c-b71d-78bfc51e9117/tool-results/b0kz8yhfn.txt`
7. `Bash: sed -n 261,440p apis/pool-c/01_generation.md`
8. `Bash: grep -nE "^\| C-0(06|10|18|19|20|29|34|54|55|56|57|47|48) " apis/pool-c/01_generation.md`
9. `Bash: awk -F' \\| ' '/^\| C-[0-9]{3} /{print $1" | "$2" | "$5" | "$9}' apis/pool-c/01_generation.md | cut -c1-260; grep -nic "true\|false\|\\\\n\|boolean\|newline\|line break" apis/pool-c/01_generation.md`
10. `Bash: grep -nE "^\| C-10[34] " apis/pool-c/01_generation.md`
11. `Read: /home/hg/source/software-testing/week06/apis/pool-c/02_audit.md`
12. `Read: /home/hg/source/software-testing/week06/apis/pool-c/02_audit.md`
13. `Bash: sed -n 78,106p eshop-sut/api_specification.md | cat -n | sed 's/^ *\([0-9]*\)/\1+77/' ; echo ----; awk 'NR>=186 && NR<=199{print NR": "$0}' eshop-sut/README.md; awk 'NR>=21 && NR<=24{print NR": "$0}' `
14. `Bash: python3 -c 'print(len("Áo thun polo nam 240gsm (Bản giới hạn)"))'`
15. `Edit: /home/hg/source/software-testing/week06/apis/pool-c/03_extension.md`
16. `Bash: TS=$(date +%Y%m%d-%H%M) && echo $TS && python3 skills/api-test-design/scripts/check_cases.py apis/pool-c --spec eshop-sut/api_specification.md --ids C-125..C-132 --out apis/pool-c/checks/22_extend_$TS`
17. `Edit: /home/hg/source/software-testing/week06/apis/pool-c/03_extension.md`
18. `Edit: /home/hg/source/software-testing/week06/apis/pool-c/03_extension.md`
19. `Bash: sleep 60; TS=$(date +%Y%m%d-%H%M); ls apis/pool-c/checks/22_extend_$TS.md 2>/dev/null && TS=${TS}b; echo $TS; python3 skills/api-test-design/scripts/check_cases.py apis/pool-c --spec eshop-sut/api_spe`
20. `Bash: TS=$(date +%Y%m%d-%H%M); [ -e apis/pool-c/checks/22_extend_$TS.md ] && TS=${TS}-r2; echo $TS; python3 skills/api-test-design/scripts/check_cases.py apis/pool-c --spec eshop-sut/api_specification.md --`

## Final report (verbatim)

---

## 1. Files I opened
- `skills/shared-rules.md`: §1, and the last bullet of §3
- `skills/api-test-design/SKILL.md`: Core rules, Case format (fixed), Extend, Self-verification before review
- `skills/api-test-design/review-rubric.md`: the Extend table and the Self-verification checklist
- `apis/pool-c/01_generation.md`: header, `## 0`, §1.1, §1.2, and the C-001..C-124 rows (listed by ID, Target and status; C-006, C-010, C-018..C-020, C-029, C-034, C-054..C-057, C-103 and C-104 read in full)
- `apis/pool-c/02_audit.md`: all of it
- `apis/pool-c/03_extension.md`
- `eshop-sut/api_specification.md` l. 78–106 and `eshop-sut/README.md` l. 21–24, 176–179, 186–199, to check the citations

I opened nothing else and ran no request against the system. Only `03_extension.md` and the two log files changed. Nothing is committed.

## 2. Rows written (all `Domain partition`)
| ID | Target in one line | Expected status |
| --- | --- | --- |
| C-125 | Student's case 1: natural Vietnamese name `Áo thun polo nam 240gsm (Bản giới hạn)` (38 characters), sent without the trailing space so the case has one class; no run prefix, which is safe because the backend re-seeds at every start | 2xx |
| C-126 | Student's case 2: valid name with spaces at both ends, `" HW06-C C-126 Áo sơ mi trắng <run id>  "`; option a assertions; Target says what option b would change | 2xx |
| C-127 | Student's case 3: `price` = JSON boolean `true` on POST | 400 |
| C-128 | Student's case 4: `category_id` = `true` on PUT; the setup name is kept | 400 |
| C-129 | Student's case 5a: `description` = `true` on POST; read back by `?search=<name>` with `none` (like C-029) | 400 |
| C-130 | Student's case 5b: `imageUrl` = `true` on POST; read back by description with `none` (like C-034) | 400 |
| C-131 | Student's case 6a: `\n` (U+000A) inside `name`; option a; read back from the full `GET /api/products` list; Target says what option b would change | 2xx |
| C-132 | Student's case 6b: `\r\n` inside `description`; option a; read back from the full list; Target says what option b would change | 2xx |

Choices I made inside the brief:
- **C-125:** Preconditions say the backend re-seeds at every start and cite `code-facts.md`, first row (not opened).
- **C-126:** The sources don't say whether the stored name is trimmed, so `name` is not compared exactly. The read-back searches by the name without the outer spaces and checks `body length == 1` (fixed by the run id), plus description, price and category_id.
- **C-126, C-131, C-132:** Each has `no internal detail`, because the student's case says "không lộ lỗi nội bộ".

Wording changes to the student's text:
- **Item 1:** "chuỗi đệm lặp ký tự 'ệ'" became "a padding string that repeats the character 'ệ'". "dấu ngoặc và ký tự thực tế" became "diacritics, brackets and real-world characters": I added "diacritics" from the student's own case text ("tiếng Việt có dấu").
- **Item 2:** The category "prompt quality / thói quen người dùng" became "Prompt quality (user habit):". I added "as a user leaves them when copying and pasting": the student only wrote "bị dính khoảng trắng hai đầu", and copy-and-paste is the orchestrator's addition.
- **Item 3:** "bỏ qua kiểu boolean" became "skipped the boolean type"; I put the field name `price` in backticks.
- **Item 4:** "thiếu kiểu boolean" became "missed the boolean type".
- **Items 5a, 5b:** Both rows carry the same sentence: "C-029 and C-034 only check the wrong type with the number 12345 and do not check the boolean type yet."
- **Items 6a, 6b:** Both rows carry the same sentence. "chuỗi SQLi/HTML" became "SQLi / HTML strings"; "trong dữ liệu nhập thực tế" became "found in real input data".
- **Targets:** Item 5's "description hoặc imageUrl" is split into 5a and 5b, and item 6's "\n hoặc \r\n … name hoặc description" into 6a (`\n` in name) and 6b (`\r\n` in description), as the orchestrator's table says. Item 3 sends `true` only, with "`false` is the same class" in Target.

## 3. Self-verification (raw output)
**Run 1** (first draft):
- `python3 skills/api-test-design/scripts/check_cases.py apis/pool-c --spec eshop-sut/api_specification.md --ids C-125..C-132 --out apis/pool-c/checks/22_extend_20261209-0155.md`: exit 0, 0 errors, 7 warnings.
- `python3 skills/api-test-design/scripts/build_test_cases_xlsx.py --api "Pool C=apis/pool-c" --out /tmp/claude-1000/s/535116457231/scratchpad/pool-c/extend-check.xlsx`: exit 0.

**Fix round 1** (from the reading check, not the script): C-132's Target did not say what option b would change, so I added it. I also changed "read-backs" to "read-back" in C-131.

**Run 2** (final):
- Same `check_cases.py` command with `--out apis/pool-c/checks/22_extend_20261209-0156.md`: exit 0.
- Same `build_test_cases_xlsx.py` command: exit 0.

Last run, verbatim:
```
Cases checked: 8 · errors: 0 · blocked errors: 0 · warnings: 7

## Errors

None.

## Blocked errors (for the human)

None.

## Warnings

| Where | Problem |
| --- | --- |
| C-125 | the body is not valid JSON |
| C-126 | the body is not valid JSON |
| C-127 | the body is not valid JSON |
| C-129 | the body is not valid JSON |
| C-130 | the body is not valid JSON |
| C-131 | the body is not valid JSON |
| C-132 | the body is not valid JSON |
```
```
| Metric | Pool C | Total |
| --- | ---: | ---: |
| Generated by AI | 124 | 124 |
| VALID | 104 | 104 |
| INVALID | 0 | 0 |
| INCOMPLETE | 20 | 20 |
| Not audited | 0 | 0 |
| Dropped | 0 | 0 |
| Added by human | 8 | 8 |
| Final cases | 132 | 132 |
| Passed | 0 | 0 |
| Failed | 0 | 0 |
| Executed | 0 | 0 |
| Not run | 132 | 132 |
| Cases linked to a bug | 0 | 0 |
| Open markers | 8 | 8 |
```

**Warnings kept:** all 7 come from the unquoted `<category id>` placeholder in the body, which you said to expect. C-128 is the only row without it (its `category_id` is `true`), and it is the only row with no warning.

**Reading check (rubric Extend rows 33–35 and checklist rows 1–10):** everything passes after round 1.
- 8 cases, all the student's.
- "Why the AI missed it" comes from the student's text.
- Every row is `Domain partition` on body fields, the domain focus of `## 0`.

## 4. Markers in my rows
- `[NEEDS_CONFIRMATION]` C-126: spaces around a valid name. Options: a) accepted, 2xx / b) rejected, 4xx. Recommended: a (same answer as pool B's B-043).
- `[NEEDS_CONFIRMATION]` C-131: line break inside `name`. Options: a) accepted, 2xx, stored as sent / b) rejected, 4xx, nothing stored. Recommended: a (same answer as pool B's B-048).
- `[NEEDS_CONFIRMATION]` C-132: the same question for a line break inside `description`.
- `[ASSUMPTION]` 400 (based on [SLIDE] p. 24) in C-127, C-128, C-129, C-130.
- `[ASSUMPTION]` read-back field names (§1.1 Q2) in all 8 rows.

## 5. Not verified
- Not verified: the C-125 precondition "the backend re-seeds its data at every start" (`code-facts.md`, first row) – the brief forbids opening that file; the claim and the citation come from the orchestrator.
- Not verified: the text "same answer as pool B's B-043 / B-048" in the markers – copied from the brief; pool B's files are out of scope.
- Not verified: the C-125 search read-back with brackets and diacritics in `?search=` – the system was not run; it depends on URL-encoding at execution.

## Orchestrator review (orchestration-rules §7)

Written by the orchestrator after the run, not by the sub-agent.

| Item | Finding | Evidence | Action |
| --- | --- | --- | --- |
| Scope | 8 rows added to `apis/pool-c/03_extension.md`, nothing removed; two log files | `git diff --stat apis/pool-c` | None |
| Access | Only permitted files opened | Tool calls | None |
| Self-check | Re-run by the orchestrator on the whole pool (generation + audit corrections + extension): 132 cases, 0 errors | `check_cases.py apis/pool-c …` | None |
| Faithfulness – orchestrator defect | The brief (copied from pool B's) said item 2 "also names the user's copy-and-paste habit"; the student's pool C reason does not. The sub-agent added "as a user leaves them when copying and pasting" and said so in its report | C-126 "Why the AI missed it"; brief, last rule | Fixed by the orchestrator in the uncommitted file: the sentence now keeps only the student's words |
| Open markers | C-126 (spaces around a valid name), C-131, C-132 (line break): `[NEEDS_CONFIRMATION]`, the student decides; items 7 and 8 wait for the student's answer (overlap with C-082 / C-084 and C-076) | Flags; hand-over | Raised with the student |
