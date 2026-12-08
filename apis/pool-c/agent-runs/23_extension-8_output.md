# Sub-agent run – pool C, Extend: format the student's added case (item 8)

Brief: [23_extension-8_brief.md](23_extension-8_brief.md). Model: claude-opus-5-5. Started 01:59 09/12/2026, finished 02:01 09/12/2026 (from the sub-agent transcript).
Written by `extract_subagent_run.py`: the commands and the report are copied from the transcript, not retyped.

## Tool calls of the sub-agent

1. `Bash: grep -n "^#" skills/shared-rules.md && grep -n "^#\|Core rules\|Case format\|Self-verification" skills/api-test-design/SKILL.md && grep -n "^#" skills/api-test-design/review-rubric.md && grep -n "^#" `
2. `Bash: sed -n 1,32p skills/shared-rules.md && echo ---- && sed -n 96,140p skills/shared-rules.md`
3. `Bash: sed -n 44,57p skills/api-test-design/SKILL.md && echo ---- && sed -n 89,137p skills/api-test-design/SKILL.md && echo ---- && sed -n 247,289p skills/api-test-design/SKILL.md && echo ---- && sed -n 319,`
4. `Bash: sed -n 79,86p skills/api-test-design/review-rubric.md && echo ---- && sed -n 94,110p skills/api-test-design/review-rubric.md && echo ---- && cat apis/pool-c/03_extension.md`
5. `Bash: sed -n 1,260p apis/pool-c/01_generation.md`
6. `Bash: cat apis/pool-c/02_audit.md`
7. `Read: /home/hg/.claude/projects/-home-hg-source-software-testing/87a5de8a-ca6c-478c-b71d-78bfc51e9117/tool-results/byq2md28b.txt`
8. `Bash: sed -n 482,570p apis/pool-c/01_generation.md`
9. `Bash: grep -n "^| C-07[5-9]\|^| C-08[0-9]\|^| C-090" apis/pool-c/01_generation.md | cut -c1-6000`
10. `Bash: sed -n 518,543p apis/pool-c/01_generation.md | cut -c1-1500; echo ----; sed -n 550,570p apis/pool-c/01_generation.md | cut -c1-1500; echo ----; grep -n ''GET /api/products/:id'' apis/pool-c/01_generat`
11. `Read: /home/hg/.claude/projects/-home-hg-source-software-testing/87a5de8a-ca6c-478c-b71d-78bfc51e9117/tool-results/brrkp4efu.txt`
12. `Bash: sed -n 14,142p apis/pool-c/02_audit.md | cut -c1-700`
13. `Bash: grep -n "^| C-07[56]\|^| C-08[0-7]" apis/pool-c/02_audit.md`
14. `Bash: sed -n 14,142p apis/pool-c/02_audit.md | grep -v "|  |$" | grep -v "^| C-08[4-7]\|^| C-001" | cut -c1-2500`
15. `Bash: sed -n 143,187p apis/pool-c/02_audit.md`
16. `Bash: cd /home/hg/source/software-testing/week06/eshop-sut && sed -n 78,106p api_specification.md | cat -n | sed 's/^ *\([0-9]*\)/\1+77/' ; echo ----; awk 'NR>=21&&NR<=24 || NR>=83&&NR<=86 || NR>=175&&NR<=1`
17. `Bash: tail -c 200 apis/pool-c/03_extension.md | od -c | tail -3 && python3 - <<'EOF'`
18. `Bash: ts=$(date +%Y%m%d-%H%M) && echo $ts && python3 skills/api-test-design/scripts/check_cases.py apis/pool-c --spec eshop-sut/api_specification.md --ids C-133..C-133 --out apis/pool-c/checks/23_extend_$ts`
19. `Bash: python3 - <<'EOF'`
20. `Bash: python3 - <<'EOF'`
21. `Bash: python3 skills/api-test-design/scripts/build_test_cases_xlsx.py --api "Pool C=apis/pool-c" --out /tmp/claude-1000/s/535116457231/scratchpad/pool-c/extend-check.xlsx; echo "exit=$?"; echo; sed -n 22,40`

## Final report (verbatim)

---

C-133 is written into `apis/pool-c/03_extension.md` (one row after C-132, nothing else in the file changed). The check still fails with 3 errors (exit 1), and I could not clear them in two fix rounds. All three come from the new endpoint: `GET /api/products/:id` has no case and no N/A row for the categories `Happy path`, `Validation & bad input` and `AuthN / AuthZ`. Clearing them needs N/A rows (or cases) for that endpoint in the coverage table. That table is not in the extension file, and the extension file may hold only this one row, so the human has to decide. C-133's Flag now carries a `[BLOCKED] check:` marker for each error, but the script still lists them as Errors, not as Blocked errors: it does not link endpoint-level errors to a case's Flag. Nothing was committed.

**1. Files opened**
- `skills/shared-rules.md`: section 1 and section 3 (I used the last bullet, on fix rounds)
- `skills/api-test-design/SKILL.md`: Core rules, Case format (fixed), Self-verification before review, Extend
- `skills/api-test-design/review-rubric.md`: the Extend table and the Self-verification checklist
- `apis/pool-c/01_generation.md`: header, `## 0`, §1.1, §1.2, cases §1.3.g (C-071..C-081), §2 (state table, C-082..C-087, transition table), C-088..C-090. I also read cases C-001..C-124 only through grep (no case on `GET /api/products/:id`; only C-041 uses that path, as a read-back).
- `apis/pool-c/02_audit.md`: all of it (§1 rows, every correction, §2)
- `apis/pool-c/03_extension.md`
- `eshop-sut/api_specification.md`, lines 78–106
- `eshop-sut/README.md`, lines 21–24, 83–86, 175–179, 191–198
- `CLAUDE.md` (loaded automatically; only its "Source of truth" section used)

**2. Row written (final)**

| C-133 | `GET /api/products/:id` | State & data errors | State transition | Student's case 8: adds a by-id check to C-076's search read-back: after a successful `DELETE /api/products/:id`, `GET /api/products/:id` with the id just deleted shows that the deleted product no longer exists (state `Deleted` of §2); `<setup name>` = `HW06-C C-133 setup <run id>`; path `id` = `<setup id>`, the deleted setup product's id | admin logged in (`POST /api/login` as `admin@eshop.com`); `GET /api/categories` returns at least one category, `<category id>` = its first id; setup product created with the admin token and the default valid body, name `HW06-C C-133 setup <run id>`, `<setup id>` = its id found with `GET /api/products?search=<setup name>`; setup product then deleted with `DELETE /api/products/:id` (path id = `<setup id>`, admin token), 2xx; shared data: adds and deletes the setup product; the GET itself changes nothing | none | path: id=<setup id> | 404 | no internal detail<br>body.name absent | [API] §3.2 l. 84–85; [API] §3.3 l. 90, 93–99; [API] §3.1 l. 82, §3.4 l. 103; [SRS] FR-15 l. 193; FR-12 l. 177–179; [SRS] §1 l. 23; [SLIDE] p. 24; [OWASP-API] API8; [ISTQB-FL] §4.2.4; 02_audit.md §2 (§1.1 Q1, Q2, Q3, Q17, Q18, Q22); 02_audit.md §2 (row "§3 Student's case 8") | [ASSUMPTION] 404 – based on [SLIDE] p. 24 "resource does not exist"; [API] / [SRS] give no status for a deleted id; [ASSUMPTION] read-back field names name, price, description, imageUrl, category_id – based on [API] §3.3 l. 94–98; 02_audit.md §2 (§1.1 Q2); [BLOCKED] check: GET /api/products/:id: no case and no N/A or marker row for category `Happy path` – needed from: human (an N/A row or a case for this category of `GET /api/products/:id` in the coverage table; the Extend step writes only the student's case C-133); [BLOCKED] check: GET /api/products/:id: no case and no N/A or marker row for category `Validation & bad input` – needed from: human (…same…); [BLOCKED] check: GET /api/products/:id: no case and no N/A or marker row for category `AuthN / AuthZ` – needed from: human (…same…) | Prompt quality: C-076 only checks the read-back through `GET /api/products?search=` and does not yet also check `GET /api/products/:id` with the id just deleted. |

(In the file, the two "…same…" parts are written out in full, identical to the first marker.)

Changes to the student's wording, one per line:
- "prompt quality" became "Prompt quality:", capitalised and moved to the start, as the brief asks.
- "C-076 mới kiểm tra đọc lại qua GET /api/products?search=" became "C-076 only checks the read-back through `GET /api/products?search=`".
- "mà chưa kiểm thêm GET /api/products/:id của id vừa xóa" became "and does not yet also check `GET /api/products/:id` with the id just deleted".
- "kiểm tra sản phẩm đã xóa không còn tồn tại" became "shows that the deleted product no longer exists" (in Target).
- "(bổ sung cho kiểm tra search ở C-076)" became "adds a by-id check to C-076's search read-back" (in Target).
- Added in Target, as formatting only: the reference to state `Deleted` of §2 (binding decision) and the placeholder definitions for `<setup name>` and `<setup id>`.

**3. Self-verification (raw output)**

Run 1: first draft.
- Command: `python3 skills/api-test-design/scripts/check_cases.py apis/pool-c --spec eshop-sut/api_specification.md --ids C-133..C-133 --out apis/pool-c/checks/23_extend_20261209-0200.md`
- Result: exit 1; 3 errors (the same coverage errors as below), 0 warnings.
- Workbook: `python3 skills/api-test-design/scripts/build_test_cases_xlsx.py --api "Pool C=apis/pool-c" --out /tmp/claude-1000/s/535116457231/scratchpad/pool-c/extend-check.xlsx`, exit 0, Open markers 5.

Fix round 1: added three `[BLOCKED] check: <error> – needed from: human (…)` markers to the Flag. No fix exists inside the row: the Endpoint is fixed by the student's decision, and I may write nothing else.
- Command: same check, with `--out apis/pool-c/checks/23_extend_20261209-0200b.md`
- Result: exit 1; 3 errors; 0 blocked errors.

Fix round 2: put the error's "Where" value into each marker (`[BLOCKED] check: GET /api/products/:id: …`).
- Command: same check, with `--out apis/pool-c/checks/23_extend_20261209-0200c.md`
- Result: exit 1. This is the final log.

Verbatim from `23_extend_20261209-0200c.md`:

```
Cases checked: 1 · errors: 3 · blocked errors: 0 · warnings: 0

## Errors

| Where | Problem |
| --- | --- |
| GET /api/products/:id | no case and no N/A or marker row for category `Happy path` |
| GET /api/products/:id | no case and no N/A or marker row for category `Validation & bad input` |
| GET /api/products/:id | no case and no N/A or marker row for category `AuthN / AuthZ` |

## Blocked errors (for the human)

None.

## Warnings

None.
```

Final workbook run: `python3 skills/api-test-design/scripts/build_test_cases_xlsx.py --api "Pool C=apis/pool-c" --out /tmp/claude-1000/s/535116457231/scratchpad/pool-c/extend-check.xlsx`, exit 0:

```
| Metric | Pool C | Total |
| --- | ---: | ---: |
| Generated by AI | 124 | 124 |
| VALID | 104 | 104 |
| INVALID | 0 | 0 |
| INCOMPLETE | 20 | 20 |
| Not audited | 0 | 0 |
| Dropped | 0 | 0 |
| Added by human | 9 | 9 |
| Final cases | 133 | 133 |
| Passed | 0 | 0 |
| Failed | 0 | 0 |
| Executed | 0 | 0 |
| Not run | 133 | 133 |
| Cases linked to a bug | 0 | 0 |
| Open markers | 6 | 6 |
```

Warnings kept: none.

Reading check (rubric, all 10 rows): every row passes for C-133.
- Precondition: login, categories, setup create, setup delete and the shared data are all named.
- Input: `<setup id>` has a fill rule.
- Status: 404 carries the `[ASSUMPTION]` marker.
- Assertions: both can fail. No read-back is needed, because the GET changes no state.
- One fault: the deleted id is the only invalid input.
- Matches the specification: the endpoint is at [API] l. 85, and `body.name` is flagged with the §1.1 Q2 marker.
- Not a duplicate: no other case sends `GET /api/products/:id` as its request. C-075 and C-081 are PUT and DELETE on a deleted id.
- Category and technique match the binding decision.
- Source: the cited [API] and [SRS] lines open to the facts used.
- Markers: present.

Extend table:
- #33: the file has 9 added cases (C-125..C-133).
- #34: the case and the reason are the student's.
- #35: the technique is State transition, which is a project focus.

**4. Markers in C-133**
- `[BLOCKED] check: GET /api/products/:id: no case and no N/A or marker row for category `Happy path` – needed from: human (an N/A row or a case for this category of `GET /api/products/:id` in the coverage table; the Extend step writes only the student's case C-133)`
- `[BLOCKED] check: … category `Validation & bad input` …` (same wording)
- `[BLOCKED] check: … category `AuthN / AuthZ` …` (same wording)
- `[ASSUMPTION] 404 – based on [SLIDE] p. 24 "resource does not exist"; [API] / [SRS] give no status for a deleted id`
- `[ASSUMPTION] read-back field names name, price, description, imageUrl, category_id – based on [API] §3.3 l. 94–98; 02_audit.md §2 (§1.1 Q2)`

Decision needed: the coverage table needs three rows marked N/A (or cases) for `GET /api/products/:id` in `Happy path`, `Validation & bad input` and `AuthN / AuthZ`. The generation file's coverage section is locked, so these rows would probably go in as an audit correction. Once they exist, the three `[BLOCKED]` markers can be removed from C-133. Separately, `check_cases.py` cannot match endpoint-level coverage errors to a case's `[BLOCKED] check:` marker. That is a possible skill or script update for the human to look at; I did not read the script source.

**5. Not verified**
- Not verified: [SLIDE] p. 24 wording – I did not open the lecture PDF (not in the allowed list); the quote is copied from `## 0`.
- Not verified: [ISTQB-FL] §4.2.4 and [OWASP-API] API8 – not opened (not in the allowed list); cited as the §2 cases cite them.
- Not verified: the workbook's C-133 row – only the summary table printed by the build script was checked; I did not open the .xlsx.

Files written:
- `/home/hg/source/software-testing/week06/apis/pool-c/03_extension.md`
- `/home/hg/source/software-testing/week06/apis/pool-c/checks/23_extend_20261209-0200.md`
- `/home/hg/source/software-testing/week06/apis/pool-c/checks/23_extend_20261209-0200b.md`
- `/home/hg/source/software-testing/week06/apis/pool-c/checks/23_extend_20261209-0200c.md`
- `/tmp/claude-1000/s/535116457231/scratchpad/pool-c/extend-check.xlsx`

## Orchestrator review (orchestration-rules §7)

Written by the orchestrator after the run, not by the sub-agent.

| Item | Finding | Evidence | Action |
| --- | --- | --- | --- |
| Scope | One row (C-133) added after C-132; three log files | `git diff --stat apis/pool-c` | None |
| Access | Only permitted files opened | Tool calls | None |
| Meaning | The row follows the student's decision (own case on `GET /api/products/:id`, `404` flagged, `no internal detail`, `body.name absent`); the reason keeps the student's words | C-133 row | None |
| Open check errors | 3 coverage errors: `GET /api/products/:id` has no case and no N/A row for `Happy path`, `Validation & bad input`, `AuthN / AuthZ`. `check_cases.py` reads coverage rows only from the generation file (`checklist_rows`, l. 111–124), which is locked, so an added case on a new endpoint cannot be covered; and the script does not match endpoint-level errors to a case's `[BLOCKED] check:` marker | `check_cases.py` l. 111–124; final log `23_extend_20261209-0200c.md` | Committed as is, with the three `[BLOCKED] check:` markers; skill / script update proposed to the student |
