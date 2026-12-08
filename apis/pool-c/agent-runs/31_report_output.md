# Sub-agent run – pool C, Report sections

Brief: [31_report_brief.md](31_report_brief.md). Model: claude-opus-5-5. Started 04:42 09/12/2026, finished 04:46 09/12/2026 (from the sub-agent transcript).
Written by `extract_subagent_run.py`: the commands and the report are copied from the transcript, not retyped.

## Tool calls of the sub-agent

1. `Read: /home/hg/source/software-testing/week06/apis/pool-c/agent-runs/31_report_brief.md`
2. `Bash: cd /home/hg/source/software-testing; sed -n 1,400p .claude/skills/writing-test-reports/SKILL.md | head -150; echo ----; ls .claude/skills/writing-test-reports/ week06/skills/ 2>/dev/null`
3. `Bash: cd /home/hg/source/software-testing/week06; awk '/^## 1/,/^## 2/' skills/shared-rules.md; echo =====; cat HW06_Report.md; echo ====; awk '/^## 2/,/^## 3/' README.md`
4. `Bash: cd /home/hg/source/software-testing/week06/apis/pool-c; ls; ls agent-runs; wc -l *.md; sed -n 1,80p 01_generation.md; echo; grep -n '^#' 01_generation.md`
5. `Bash: cd /home/hg/source/software-testing/week06/apis/pool-c; sed -n 175,270p 01_generation.md`
6. `Bash: cd /home/hg/source/software-testing/week06/apis/pool-c; python3 - <<'EOF'`
7. `Bash: cd /home/hg/source/software-testing/week06/apis/pool-c; sed -n 518,530p 01_generation.md; sed -n 652,660p 01_generation.md; sed -n 671,680p 01_generation.md; sed -n 743,817p 01_generation.md | cut -c1`
8. `Bash: cd /home/hg/source/software-testing/week06/apis/pool-c; grep -n '^#' 02_audit.md; sed -n 1,40p 02_audit.md | cut -c1-600`
9. `Bash: cd /home/hg/source/software-testing/week06/apis/pool-c; cat 03_extension.md | cut -c1-900`
10. `Bash: cd /home/hg/source/software-testing/week06/apis/pool-c; python3 - <<'EOF'`
11. `Bash: cd /home/hg/source/software-testing/week06/apis/pool-c; python3 - <<'EOF'`
12. `Bash: cd /home/hg/source/software-testing/week06/apis/pool-c; grep -n '^#' 04_execution.md; sed -n 1,40p 04_execution.md | cut -c1-900`
13. `Bash: cd /home/hg/source/software-testing/week06/apis/pool-c; sed -n 60,88p 04_execution.md | cut -c1-300; sed -n 169,356p 04_execution.md | cut -c1-1500`
14. `Bash: cd /home/hg/source/software-testing/week06/apis/pool-c; sed -n 169,200p 04_execution.md | cut -c1-1200`
15. `Bash: cd /home/hg/source/software-testing/week06/apis/pool-c; awk 'NR>=200 && NR<=356' 04_execution.md | grep -v '^| C-' | cut -c1-2500; echo ====; python3 - <<'EOF'`
16. `Bash: cd /home/hg/source/software-testing/week06/apis/pool-c; awk 'NR>=302 && NR<=338' 04_execution.md | cut -c1-700; echo ===; grep -E '^\| C-1(2[5-9]|3[0-3]) ' 04_execution.md | cut -c1-400`
17. `Bash: cd /home/hg/source/software-testing/week06; grep -n '^#' bugs/BUG_REPORT.md | head -40; awk '/^## 2/,/^## 3/' bugs/BUG_REPORT.md | cut -c1-1500`
18. `Bash: cd /home/hg/source/software-testing/week06; sed -n 114,172p bugs/BUG_REPORT.md | grep -n -i 'pool c\|C-1\|comment' | cut -c1-900`
19. `Bash: cd /home/hg/source/software-testing/week06; python3 -c "`
20. `Bash: cd /home/hg/source/software-testing/week06; python3 -c "`
21. `Bash: cd /home/hg/source/software-testing/week06; python3 - <<'EOF'`
22. `Bash: cd /home/hg/source/software-testing/week06; sed -n 917,1116p postman/COLLECTION_DESIGN.md | cut -c1-700`
23. `Bash: cd /home/hg/source/software-testing/week06; sed -n 1339,1376p postman/COLLECTION_DESIGN.md | cut -c1-500`
24. `Bash: cd /home/hg/source/software-testing/week06; python3 - <<'EOF'`
25. `Bash: mkdir -p /tmp/claude-1000/s/535116457231/scratchpad/pool-c-report`
26. `Write: /tmp/claude-1000/s/535116457231/scratchpad/pool-c-report/report-draft.md`

## Final report (verbatim)

---

## 1. Files opened and file written

I opened these files:
- `/home/hg/source/software-testing/.claude/skills/writing-test-reports/SKILL.md`
- `/home/hg/source/software-testing/week06/skills/shared-rules.md` §1
- `/home/hg/source/software-testing/week06/HW06_Report.md`
- `/home/hg/source/software-testing/week06/README.md` §2
- `/home/hg/source/software-testing/week06/apis/pool-c/01_generation.md`, `02_audit.md`, `03_extension.md`, `04_execution.md`
- the file names in `/home/hg/source/software-testing/week06/apis/pool-c/agent-runs/`
- `/home/hg/source/software-testing/week06/bugs/BUG_REPORT.md` (§2, and the pool C lines of BUG-04 and BUG-06)
- `/home/hg/source/software-testing/week06/test-cases/HW06_Test_Cases.xlsx`, Summary sheet and sheet "Pool C FR-15", read with openpyxl
- `/home/hg/source/software-testing/week06/postman/COLLECTION_DESIGN.md` §10 (10.1–10.4 and 10.10)

**The draft file was not written.** The harness refused the Write to `/tmp/claude-1000/s/535116457231/scratchpad/pool-c-report/report-draft.md` ("Subagents should return findings as text"), so the full draft is below. Only the empty folder `/tmp/claude-1000/s/535116457231/scratchpad/pool-c-report/` was created. I edited no repository file and committed nothing.

### Draft (paste into HW06_Report.md §6)

## 6. API C

**Pool C – FR-15 Product management (CRUD):** `POST /api/products` (add), `PUT /api/products/:id` (edit) and `DELETE /api/products/:id` (delete) ([API] §3.3), with `GET /api/products/:id` and `GET /api/products?search=` as read-back ([API] §3.1–3.2). Working files: [apis/pool-c/](apis/pool-c/). Test cases with labels and results: sheet "Pool C FR-15" of [test-cases/HW06_Test_Cases.xlsx](test-cases/HW06_Test_Cases.xlsx).

### 6.1 Generation

- **Test basis given to the AI:** [API] §1.2, §3.1–3.4; [SRS] §1 (seed accounts), FR-05, FR-06 (read-back), FR-12 (admin access), FR-14 (categories), FR-15, SEC-01–SEC-07; my decisions on the open questions. Not given: the backend code, `code-facts.md`, earlier bug reports, the OpenAPI file and its audit ([01_generation.md](apis/pool-c/01_generation.md) header).
- **Guided in six sub-steps, one prompt each,** by an orchestrator with one sub-agent per sub-step or batch (briefs and run records in [agent-runs/](apis/pool-c/agent-runs/)): input and output model → 55 equivalence classes and boundaries (6 credential classes, 40 classes of the POST body fields, 2 PUT body rows that reuse them, 7 for the path id and the product state) → domain cases in seven batches → state transitions → security in two batches (auth matrix, other kinds) → schema and error responses with a coverage table. I reviewed the model and the class table before any case was written.
- **124 cases generated** (target ≥ 35, brief §6.1): domain C-001..C-081, state transitions C-082..C-087, security C-088..C-114 (auth matrix C-088..C-102, injection, HTML and data exposure C-103..C-114), schema and errors C-115..C-124. By category: 47 happy path, 56 validation and bad input, 15 AuthN / AuthZ, 6 state and data errors. No schema case: [API] documents no response body for the three endpoints, so success is asserted as the class `2xx` and the read-back checks the request's field names.
- **Error codes:** neither [API] nor [SRS] states any 4xx or 5xx code, so every rejection code comes from the lecture's table ([SLIDE] p. 24) and is marked `[ASSUMPTION]` (123 of the 124 cases carry an `[ASSUMPTION]`, for the status code or the read-back field names).

### 6.2 Audit

[02_audit.md](apis/pool-c/02_audit.md): every AI case labelled with its reason and the source it rests on. I confirmed the labels on 09/12/2026.

| Label | Count | Cases |
| --- | ---: | --- |
| VALID | 103 | |
| INVALID | 0 | |
| INCOMPLETE | 21 | C-001 (`description` and `imageUrl` sent but never read back), C-035, C-065 (open flag on the `id` read-back, closed by my decision), C-066 (values sent equal the setup values, so the read-back cannot show the PUT), C-071..C-074 (no full-list check that the values sent were stored nowhere), C-084 (read back by the updated name only), C-086, C-087 (deleted id reused, closed by my decision), C-091, C-096, C-101 (how to get an expired token), C-107, C-108 (HTML in a name or description), C-119, C-121..C-124 (a body that is not a JSON object or not declared as JSON) – each with its corrected version |

The audit also holds my decisions on the gaps of the specification (§2): the `[SLIDE]` status mapping (a case that fails only on an assumed code is a specification-gap finding), success as `2xx` with a read-back of the request fields, the product id found by a search on a unique name, a deleted id never reused, HTML stored as sent, a body that is not one JSON object refused. Full or partial `PUT` stays open, so C-066..C-070 (one field left out) keep their `[NEEDS_CONFIRMATION]`.

### 6.3 Cases the AI missed

[03_extension.md](apis/pool-c/03_extension.md): nine cases I added, C-125..C-133, each with "why the AI missed it" (seven model limitation, two prompt quality). My case 7, a POST → PUT → PUT → DELETE chain, was dropped before formatting because C-082 and C-084 already cover every transition in it.

| ID | What it tests | Result |
| --- | --- | --- |
| C-125 | A natural Vietnamese product name with diacritics, brackets and a unit | Pass |
| C-126 | A valid name with spaces at both ends | Pass |
| C-127 | `price` sent as the boolean `true` | Fail – [BUG-13](bugs/BUG_REPORT.md#bug-13) (stored with `price` `1`) |
| C-128 | `category_id` sent as the boolean `true` on PUT | Fail – [BUG-14](bugs/BUG_REPORT.md#bug-14) (product changed, `category_id` `1`) |
| C-129 | `description` sent as the boolean `true` | Fail – [BUG-14](bugs/BUG_REPORT.md#bug-14) (stored as `"1"`) |
| C-130 | `imageUrl` sent as the boolean `true` | Fail – [BUG-14](bugs/BUG_REPORT.md#bug-14) (stored as `"1"`) |
| C-131 | A line feed inside `name` | Pass |
| C-132 | A carriage return and line feed inside `description` | Pass |
| C-133 | `GET /api/products/:id` on the id just deleted | Fail – specification gap (`200` with `{}`, the assumed code is `404`) |

### 6.4 Execution and bugs

- **Automation:** [04_execution.md](apis/pool-c/04_execution.md). 63 cases have their own requests in the folder `FR-15 Main` (eight sub-folders), and 65 run as data rows: 29 POST, 27 PUT and 9 DELETE rejections, from [postman/data/fr15_post_rejections.json](postman/data/fr15_post_rejections.json), [fr15_put_rejections.json](postman/data/fr15_put_rejections.json) and [fr15_delete_rejections.json](postman/data/fr15_delete_rejections.json), in [postman/HW06_EShop_API.postman_collection.json](postman/HW06_EShop_API.postman_collection.json) ([postman/COLLECTION_DESIGN.md](postman/COLLECTION_DESIGN.md) §10).
  - Every case creates its own products with a run id in the name, and every request carries `X-Student-Id: 23120046`.
  - Before the requests were written, a pre-run against a local echo listener (not the system) checked 11 request mechanics: a `text/plain` body, broken JSON, an empty body, the expired and forged tokens and the folder order, among others. All of them worked (§10.10).
  - C-066..C-070 are not automated (`[NEEDS_CONFIRMATION]`: full or partial `PUT`).
- **Official run:** by me on 09/12/2026 at 03:37, against `localhost:3000`, system commit `85af3ba`, each call on a fresh backend. Four Newman calls, with evidence folders [main](evidence/runs/20261209-0337_official-pool-c-main/README.md), [post](evidence/runs/20261209-0337_official-pool-c-post/README.md), [put](evidence/runs/20261209-0337_official-pool-c-put/README.md) and [delete](evidence/runs/20261209-0337_official-pool-c-delete/README.md). Each folder holds the HTML report, `report.json`, the console and `results.md`. The results are the same as the agent's full dev run (`diff` of the `results.md` files).
- **Results: 128 executed, 39 passed, 89 failed** (`results.md` of the four runs: main 63 / 39 / 24, post 29 / 0 / 29, put 27 / 0 / 27, delete 9 / 0 / 9).
- **Triage, with verdicts confirmed by me** (§3 of the execution file):
  - **74 failed cases are product defects, reported as four new bugs (BUG-12..BUG-15)**, plus six cases that hit pool A's BUG-04. The missing values (BUG-13) and the wrong JSON types (BUG-14) share one root cause, but I chose two reports because BUG-14 rests on my own type decisions.
  - **15 failed cases are specification-gap findings:** C-071..C-075, C-077..C-081, C-086, C-087, C-113, C-114 and C-133 answer `200` where the assumed code is `400` or `404`, and their read-backs pass. Their expected results stay as written.
- **Classes not reached** (§4 of the execution file):
  - The read-back by id turns the price of an even id into a string. So the PUT cases that pass test "price stored as sent" for odd ids only, and a case can move between pass and fail when the ids change.
  - C-116 and C-118 fail on the status only; the null rows they stored are seen in `report.json`.
  - The DELETE cases C-077..C-079 cannot show whether another product was removed.
  - No product route checks a token, so the five credential classes reach the same code path. The forged and expired tokens were checked offline only.

| Bug | Title | Found by | Severity |
| --- | --- | --- | --- |
| [BUG-12](bugs/BUG_REPORT.md#bug-12) ([#12](https://github.com/thhuon/hcmus-software-testing-hw06/issues/12)) | `POST`, `PUT` and `DELETE /api/products` work with no token, a malformed, forged or expired token, or a `user` token | AI cases C-088..C-102 | Critical |
| [BUG-13](bugs/BUG_REPORT.md#bug-13) ([#13](https://github.com/thhuon/hcmus-software-testing-hw06/issues/13)) | `POST` and `PUT /api/products` store a product that breaks the FR-15 rules (missing, `null`, empty, blank or 256-character `name`; missing, zero, negative or non-numeric `price`; missing or unlisted `category_id`; array or empty body) | AI cases C-002, C-003, C-005, C-006, C-009, C-013, C-014, C-016..C-019, C-021..C-024, C-116, C-118 (POST), C-037, C-039, C-040, C-043, C-047, C-048, C-050..C-052, C-054..C-056, C-083, C-121, C-123 (PUT); my case C-127 | High |
| [BUG-14](bugs/BUG_REPORT.md#bug-14) ([#14](https://github.com/thhuon/hcmus-software-testing-hw06/issues/14)) | `POST` and `PUT /api/products` accept a field of the wrong JSON type and store it converted | AI cases C-004, C-020, C-025, C-029, C-034, C-038, C-053, C-057, C-060, C-064; my cases C-128, C-129, C-130 | Medium |
| [BUG-15](bugs/BUG_REPORT.md#bug-15) ([#15](https://github.com/thhuon/hcmus-software-testing-hw06/issues/15)) | `GET /api/products/:id` returns `price` as a string for an even id | AI cases C-042, C-045, C-046, C-058, C-061, C-063, C-105 | Medium |
| [BUG-04](bugs/BUG_REPORT.md#bug-04) ([#4 comment](https://github.com/thhuon/hcmus-software-testing-hw06/issues/4#issuecomment-7531661520)) | Malformed JSON, or a JSON body sent as `text/plain`, returns a stack trace with server paths (pool A's bug, also on `/api/products`) | AI cases C-115, C-117, C-119, C-120, C-122, C-124 | Medium |
| [BUG-06](bugs/BUG_REPORT.md#bug-06) ([#6 comment](https://github.com/thhuon/hcmus-software-testing-hw06/issues/6#issuecomment-7531662746)) | Login returns the password in clear text (pool A's bug, seen again in the seed admin's login) | Observed in the setup login `Pool C setup login admin`; no case | Critical |

## 2. Rows for §9, §11 and README §2 (verbatim)

§9:

| C – FR-15 | 4 (BUG-12..BUG-15) | 4 (BUG-12..BUG-15) | 0 | 0 |

Sentence under it:

Pool C also confirmed two of pool A's bugs, which I added as comments rather than new issues: BUG-04 on `/api/products` (AI cases C-115, C-117, C-119, C-120, C-122, C-124; [#4 comment](https://github.com/thhuon/hcmus-software-testing-hw06/issues/4#issuecomment-7531661520)) and BUG-06 in the seed admin's login ([#6 comment](https://github.com/thhuon/hcmus-software-testing-hw06/issues/6#issuecomment-7531662746)). Two of the four new bugs were already reported in the HW02 group tracker (BUG-12: #18, #19, #20; BUG-13: #21–#29, #32, #38, #39); BUG-14 and BUG-15 have no group issue (Outcome column of the bug report).

The §9 intro line now reads "(#1–#6 for pool A)". I suggest adding ", #12–#15 for pool C".

§11:

| C – FR-15 | 124 | 103 / 0 / 21 | 9 | 133 | 128 | 39 | 89 | 4 |

README §2:

| C | 124 | 103 / 0 / 21 | 9 | 128 | 39 | 89 | 4 |

**Bugs column:** I counted only the 4 new issues (BUG-12..BUG-15). BUG-04 and BUG-06 are left out because they are pool A's issues, with pool C comments. If the column should count every bug pool C hit, the value becomes 6.

## 3. Numbers checked across files: no mismatch

- **Workbook Summary sheet:** the cached values are empty. The cells hold formulas that were never calculated in Excel, so I evaluated each formula's logic on the "Pool C FR-15" sheet in Python. Result: 124 AI cases, 103 / 0 / 21 labels, 0 not audited, 0 dropped, 9 added, 133 final, 39 passed, 89 failed, 128 executed, 5 not run, 74 cases linked to a bug, 5 open markers (C-066..C-070).
- **The other files give the same numbers:**
  - `02_audit.md` label table;
  - `01_generation.md` header: 124 cases (81 / 6 / 27 / 10), and 123 cases with `[ASSUMPTION]`, all but C-007; I recounted both from the case tables;
  - `04_execution.md`: header 128 / 39 / 89, the §3 verdict counts (15+33+13+4+2+7 = 74 defect, 15 spec gap) and the Bug column;
  - `COLLECTION_DESIGN.md` §10.1: 63 single cases + 65 data rows = 128;
  - `BUG_REPORT.md` case lists for BUG-12..BUG-15 and the pool C part of BUG-04 match the triage lists case for case.
- **Sub-agent runs:** `agent-runs/` holds 36 finished runs, 01–30 with 26 split into R1..R7, each with an output file, plus this brief (31). 13 of them are generation runs: model, classes, seven domain batches, states, two security batches, schema and coverage.

## 4. Not verified

- Not verified: that the four evidence folder links (`evidence/runs/20261209-0337_official-pool-c-*/README.md`) and the `postman/data/fr15_*.json` files exist – I was not allowed to open files outside the list; the paths are copied from `04_execution.md` and `COLLECTION_DESIGN.md` §10.4.
- Not verified: the workbook's own calculated Summary values – none are cached in the file; I evaluated the formulas' logic in Python instead.
- Not verified: the content of the GitHub issues #4, #6, #12–#15 and of the two comments – no web or `gh` access in this brief; links and the "same defect as group #n" claims come from `bugs/BUG_REPORT.md`.
- Not verified: "I reviewed the model and the class table before any case was written" – it rests on the "Reviewed by the human before 1.2 / 1.3" comments in `01_generation.md` and the dated decisions in `02_audit.md` §2; I did not open the run records.
- Not verified: the 55-class split into 6 / 40 / 2 / 7 – it is my grouping of the §1.2 table rows (agent judgement); the file itself gives no class count.
