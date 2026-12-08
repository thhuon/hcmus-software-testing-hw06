# Sub-agent run – pool C, Review the requests

Brief: [27_request-review_brief.md](27_request-review_brief.md). Model: claude-opus-5-5. Started 03:10 09/12/2026, finished 03:18 09/12/2026 (from the sub-agent transcript).
Written by `extract_subagent_run.py`: the commands and the report are copied from the transcript, not retyped.

## Tool calls of the sub-agent

1. `Read: /home/hg/source/software-testing/week06/apis/pool-c/agent-runs/27_request-review_brief.md`
2. `Bash: cd /home/hg/source/software-testing/week06; grep -n "^#" skills/shared-rules.md | head -30; grep -n "^#\|Core rules" skills/api-test-automation/SKILL.md | head -60; grep -n "^#" skills/api-test-automa`
3. `Bash: cd /home/hg/source/software-testing/week06; sed -n 1,32p skills/shared-rules.md; echo ======; sed -n 36,43p skills/api-test-automation/SKILL.md; sed -n 83,127p skills/api-test-automation/SKILL.md; ech`
4. `Bash: cd /home/hg/source/software-testing/week06; sed -n 1,455p postman/COLLECTION_DESIGN.md`
5. `Read: /home/hg/.claude/projects/-home-hg-source-software-testing/87a5de8a-ca6c-478c-b71d-78bfc51e9117/tool-results/bltjoitay.txt`
6. `Bash: cd /home/hg/source/software-testing/week06; sed -n 898,914p postman/COLLECTION_DESIGN.md; echo =========; sed -n '915,$p' postman/COLLECTION_DESIGN.md`
7. `Read: /home/hg/.claude/projects/-home-hg-source-software-testing/87a5de8a-ca6c-478c-b71d-78bfc51e9117/tool-results/bmcyy7up1.txt`
8. `Read: /home/hg/.claude/projects/-home-hg-source-software-testing/87a5de8a-ca6c-478c-b71d-78bfc51e9117/tool-results/bmcyy7up1.txt`
9. `Bash: cd /home/hg/source/software-testing/week06; grep -n "^#" apis/pool-c/01_generation.md`
10. `Bash: cd /home/hg/source/software-testing/week06; sed -n 16,72p apis/pool-c/01_generation.md`
11. `Bash: cd /home/hg/source/software-testing/week06; sed -n 261,300p apis/pool-c/01_generation.md`
12. `Bash: cd /home/hg/source/software-testing/week06; wc -c apis/pool-c/02_audit.md apis/pool-c/03_extension.md; grep -n "^#" apis/pool-c/02_audit.md apis/pool-c/03_extension.md`
13. `Bash: cd /home/hg/source/software-testing/week06; sed -n 1,20p apis/pool-c/02_audit.md; echo ....; awk 'NR>=16 && NR<145' apis/pool-c/02_audit.md | grep -v "| VALID |" | cut -c1-3000`
14. `Bash: cd /home/hg/source/software-testing/week06; sed -n 145,193p apis/pool-c/02_audit.md | cut -c1-1800`
15. `Bash: cd /home/hg/source/software-testing/week06; cat apis/pool-c/03_extension.md`
16. `Bash: mkdir -p /tmp/claude-1000/s/535116457231/scratchpad/pool-c-review; cd /home/hg/source/software-testing/week06; python3 - <<'EOF'`
17. `Bash: cd /home/hg/source/software-testing/week06; cat > /tmp/claude-1000/s/535116457231/scratchpad/pool-c-review/dump_c.py <<'EOF'`
18. `Bash: wc -c /tmp/claude-1000/s/535116457231/scratchpad/pool-c-review/poolc_dump.txt; sed -n 14,200p /tmp/claude-1000/s/535116457231/scratchpad/pool-c-review/poolc_dump.txt`
19. `Bash: cd /home/hg/source/software-testing/week06; cat > /tmp/claude-1000/s/535116457231/scratchpad/pool-c-review/parse_cases.py <<'EOF'`
20. `Bash: cd /tmp/claude-1000/s/535116457231/scratchpad/pool-c-review; grep -o "pm.test([^,]*" poolc_dump.txt | sed 's/C-[0-9]\{3\}/C-NNN/g; s/{{caseId}}/CASE/g' | sed -E 's/HW06-C C-NNN[^"\\]*//g' | sort | uni`
21. `Bash: cd /home/hg/source/software-testing/week06; cat > /tmp/claude-1000/s/535116457231/scratchpad/pool-c-review/compare.py <<'EOF'`
22. `Bash: cd /tmp/claude-1000/s/535116457231/scratchpad/pool-c-review; python3 -c "`
23. `Bash: cd /home/hg/source/software-testing/week06; cat > /tmp/claude-1000/s/535116457231/scratchpad/pool-c-review/patterns_check.py <<'EOF'`
24. `Bash: cd /tmp/claude-1000/s/535116457231/scratchpad/pool-c-review; python3 - <<'EOF'`
25. `Bash: cd /home/hg/source/software-testing/week06; cat > /tmp/claude-1000/s/535116457231/scratchpad/pool-c-review/structure_check.py <<'EOF'`
26. `Bash: cd /tmp/claude-1000/s/535116457231/scratchpad/pool-c-review; grep -c . structure.txt; grep "IF near\|NO UNSET\|override\|request auth\|item auth\|unset in non" structure.txt; cut -d'|' -f2- structure.`
27. `Bash: cd /tmp/claude-1000/s/535116457231/scratchpad/pool-c-review; python3 -c "`
28. `Bash: cd /tmp/claude-1000/s/535116457231/scratchpad/pool-c-review; sed -n '/FOLDER Pool C – FR-15 Product management \/ FR-15 POST rejections/,$p' poolc_dump.txt | sed -E "s/  const patterns = \{/  [PATTERN`
29. `Bash: cd /home/hg/source/software-testing/week06; cat > /tmp/claude-1000/s/535116457231/scratchpad/pool-c-review/data_check.py <<'EOF'`
30. `Bash: cat /tmp/claude-1000/s/535116457231/scratchpad/pool-c-review/data_check.txt`
31. `Bash: cd /home/hg/source/software-testing/week06; cat > /tmp/claude-1000/s/535116457231/scratchpad/pool-c-review/body_check.py <<'EOF'`
32. `Bash: cd /tmp/claude-1000/s/535116457231/scratchpad/pool-c-review; python3 -c "`
33. `Bash: cd /tmp/claude-1000/s/535116457231/scratchpad/pool-c-review; python3 -c "`
34. `Bash: cd /home/hg/source/software-testing/week06; cat > /tmp/claude-1000/s/535116457231/scratchpad/pool-c-review/side_by_side.py <<'EOF'`
35. `Bash: cd /tmp/claude-1000/s/535116457231/scratchpad/pool-c-review; python3 - <<'EOF'`
36. `Bash: cd /tmp/claude-1000/s/535116457231/scratchpad/pool-c-review; python3 - <<'EOF'`
37. `Bash: cd /tmp/claude-1000/s/535116457231/scratchpad/pool-c-review; python3 - <<'EOF'`
38. `Bash: cd /tmp/claude-1000/s/535116457231/scratchpad/pool-c-review; sed -n 107,210p sbs3.txt`
39. `Bash: cd /tmp/claude-1000/s/535116457231/scratchpad/pool-c-review; sed -n 211,337p sbs3.txt | cut -c1-2500`
40. `Bash: cd /tmp/claude-1000/s/535116457231/scratchpad/pool-c-review; sed -n 338,465p sbs3.txt | cut -c1-2200 | grep -v "^  Preconditions: \[std admin+cat\] setup product created with the admin token and the d`
41. `Bash: cd /tmp/claude-1000/s/535116457231/scratchpad/pool-c-review; python3 -c "`
42. `Bash: cd /tmp/claude-1000/s/535116457231/scratchpad/pool-c-review; sed -n 466,612p sbs3.txt | cut -c1-2600`
43. `Bash: cd /tmp/claude-1000/s/535116457231/scratchpad/pool-c-review; sed -n 613,736p sbs3.txt | cut -c1-3000`
44. `Bash: cd /tmp/claude-1000/s/535116457231/scratchpad/pool-c-review; sed -n 737,845p sbs3.txt | cut -c1-3000`
45. `Bash: cd /tmp/claude-1000/s/535116457231/scratchpad/pool-c-review; sed -n '846,$p' sbs3.txt | cut -c1-3200`
46. `Bash: cd /tmp/claude-1000/s/535116457231/scratchpad/pool-c-review; grep -n "if (\|? pm.test\|&& pm.test\|forEach.*pm.test\|setTimeout\|headers.remove\|skipRequest\|setNextRequest" poolc_dump.txt | cut -c1-2`
47. `Bash: cd /home/hg/source/software-testing/week06/evidence/runs; for d in 20261209-0242_dev-pool-c-R2 20261209-0248_dev-pool-c-R3 20261209-0253_dev-pool-c-R4; do echo "=========== $d"; ls $d; cat $d/README.m`
48. `Bash: cd /home/hg/source/software-testing/week06/evidence/runs; for d in 20261209-0258_dev-pool-c-R5-injection 20261209-0259_dev-pool-c-R5-delete 20261209-0303_dev-pool-c-R6 20261209-0308_dev-pool-c-R7; do `
49. `Bash: cd /home/hg/source/software-testing/week06/evidence/runs; grep -n "C-105\|without" 20261209-0258_dev-pool-c-R5-injection/results.md | cut -c1-400; head -12 20261209-0242_dev-pool-c-R2/results.md | cut`
50. `Bash: cd /tmp/claude-1000/s/535116457231/scratchpad/pool-c-review; python3 - <<'EOF'`
51. `Bash: cd /tmp/claude-1000/s/535116457231/scratchpad/pool-c-review; python3 -c "`
52. `Write: /tmp/claude-1000/s/535116457231/scratchpad/pool-c-review/review.md`
53. `Bash: cd /tmp/claude-1000/s/535116457231/scratchpad/pool-c-review; grep -c "^=== REQUEST" poolc_dump.txt; grep -c "^######## FOLDER" poolc_dump.txt`
54. `Bash: cd /tmp/claude-1000/s/535116457231/scratchpad/pool-c-review; sed -i 's/(headers of all 251 pool C requests)/(headers of all 249 pool C requests)/' review.md; grep -c "249 pool C" review.md`

## Final report (verbatim)

---

## Pool C request review: report

The draft is at `/tmp/claude-1000/s/535116457231/scratchpad/pool-c-review/review.md` (section `## Pool C – FR-15`). The requests match the final cases on all eight checks. There are no request defects. I found 1 design point and 4 notes. I changed no file in the repository and made no commit.

### 1. Files opened and scripts run

**Opened:**
- `skills/shared-rules.md` §1.
- `skills/api-test-automation/SKILL.md`: Core rules, "Requests of one API", "From the case format to a request", "Review the requests".
- `review-rubric.md`: the two tables.
- `postman/COLLECTION_DESIGN.md`: header and §1–§8, Decisions, "Pre-run results (08/12/2026)", §9.11 and all of §10. The read tool also printed the Not verified and Orchestrator review sections between them.
- `apis/pool-c/01_generation.md` (`## 0` and the case tables), `02_audit.md` (§1 and §2), `03_extension.md`.
- `postman/data/fr15_*_rejections.json`.
- The collection, read only through my own scripts.
- `README.md` of the 7 dev runs, `results.md` of R2 (head) and R5-injection (lines for C-105), and the C-116 line of R6's `results.md`.

**Outside the brief, which you should know about:** `patterns_check.py` read the `no internal detail` pattern block from the pool A and pool B folders too, to compare it with pool C. No value from them was used beyond confirming that the block is the same.

**Scripts**, all in `/tmp/claude-1000/s/535116457231/scratchpad/pool-c-review/`:
- `dump_c.py`: dumps the pool C folder and the `c…` variables.
- `parse_cases.py`: builds the final cases (generated rows plus audit corrections plus added cases).
- `compare.py`: compares expected and actual test names per case, the `(assumption)` rule and the count.
- `data_check.py` and `body_check.py`: compare data rows with their cases.
- `structure_check.py`: unsets, auth headers, `X-Student-Id` overrides, `if` around `pm.test`, folder order, Content-Type and ppb.
- `patterns_check.py`: the six-pattern block.
- `side_by_side.py`: each case next to its requests, so I could read every test body.

### 2. Summary table

| # | Check | Result | How it was checked |
| --- | --- | --- | --- |
| 1 | Count | Pass: 63 single cases plus 65 data rows (D1 29, D2 27, D3 9) = 128. C-066..C-070 are not automated. No case is missing or extra, and none is both a single case and a data row. The sub-folder contents match §10.1. | `parse_cases.py` plus `compare.py` / `data_check.py`: set difference against C-001..C-133 |
| 2 | Names | Pass. Every case request and test starts with its ID. Data-row tests start with `{{caseId}}`. The setup requests are named `Pool C setup …` and the data folders keep the §10.4 names. There is one duplicate test name (finding 1). | `compare.py` |
| 3 | Assertions vs final case | Pass. The test names equal the Expected status plus each assertion line, with no test missing and none extra apart from `<ID> precondition:` tests. Every test body checks the field, list form and value its line gives. Data-row bodies, path ids, `auth`, status and `readBackDescription` equal the case's. No value is copied from a response. | `compare.py`, `data_check.py`, `body_check.py`, `side_by_side.py` |
| 4 | `(assumption)` | Pass. The suffix is on exactly the right tests: status tests with an `[ASSUMPTION] <code>` flag, field-name read-backs (including `id`), C-109..C-111 password/token absent, and C-133 `body.name absent`. `statusAssumption` is the JSON `true` exactly where the flag says so. No test joins checks from different sources. | `compare.py` (rule derived from each Flag), `data_check.py` |
| 5 | No always-true test, no `pm.test` in an `if` | Pass. Every `if` only sets variables, throws or upserts a header. List tests expect an array first. | `structure_check.py`, grep of `if (` |
| 6 | State | Pass. Every case has its read-backs and its own run-unique setup. The first request of every case unsets the four case variables. Setup bodies and `find id` URLs match their case ID. | `structure_check.py`, regex check of setup bodies and URLs |
| 7 | Header | Pass. The collection script upserts `X-Student-Id` from `studentId` and logs the resolved URL. No pool C request or folder overrides the header. The folder auth is `noauth`. | `dump_c.py`, `structure_check.py` (249 requests) |
| 8 | §10 design rules | Pass: Setup is the first folder and injection the last folder of Main. Each request sends the Auth its case or `auth` column gives, and no GET carries a token. C-119/C-124 send `text/plain` with `disabledSystemHeaders`. C-131/C-132 keep their escapes. The 255/256-character names follow the rule and the length guard. All §10.1 setup patterns are as designed. C-125's guard is in place. All 24 `no internal detail` tests use the same six-pattern block. | `structure_check.py`, `patterns_check.py`, `side_by_side.py` |

The known open point (`read-back 2` of C-071..C-074) is not repeated as a finding.

### Findings table

| # | Case | Check | Finding | Evidence | Proposed fix | Kind |
| --- | --- | --- | --- | --- | --- | --- |
| 1 | C-105 | 2 Names | Two tests share the name `C-105 read-back: GET /api/products/:id → body.price == 100000 (assumption)`: one is in `read-back 1` (by setup id), the other in `read-back 2` (by setup2 id). This is because case lines 2 and 4 are identical. The first-failure column then cannot say which product failed; in R5 the request had to be found in `console.log`. | Requests `C-105 read-back 1` and `read-back 2`; `01_generation.md` l. 623; R5-injection `results.md` l. 8 | (a) Keep it, and read the request name from `console.log` at triage. (b) Make an audit correction that tells the two lines apart, then rename the test. I recommend (a) (my judgement). | design point |
| 2 | C-074 | 2 Names | The read-backs are numbered by kind (`read-back 1` by id, `read-back 2` full list), but the case lists the full-list line first. §10.5 says to number "in the order of its lines" yet also lists "C-071..C-074: by id, then the full list". The test names are not affected. | Requests `C-074 read-back 1` / `read-back 2`; `01_generation.md` l. 489 | None needed. Optionally, swap the two request names (my judgement). | note |
| 3 | C-036, C-041, C-042, C-044, C-045, C-046, C-049, C-058, C-059, C-061, C-062, C-063, C-065, C-082, C-083, C-105 | 3 (dev evidence) | Id parity: each case checks `body.price` by id. Even ids return a string price, so each case tested the class on only one parity, and which case passes depends on how many products the run created before it. Even ids failed: C-042, C-045, C-046, C-058, C-061, C-063, C-105 (id 10). Odd ids passed: C-036, C-041, C-044, C-049, C-059, C-062, C-065, C-082. | R2, R3, R5-injection READMEs; `01_generation.md` l. 373, 378–382, 406, 409, 444–451, 544–545, 623 | No request change. At triage, read each case's setup id in the official run's `report.json` and give the verdict per parity. | note |
| 4 | C-116, C-118 | 3 (dev evidence) | The read-back cannot see the stored row. C-116 creates a row with every field `null`, yet its `none description` read-back passes. C-118 has no read-back and answered `200 … "id":11`. For both, only the assumed status code shows the defect. | R6 README C-116 row and `results.md` l. 30; R4 README C-118 row; `01_generation.md` l. 661, 663 | No request change. At triage, cite the stored row or the returned id from `report.json`. A stronger read-back would be an audit change. | note |
| 5 | C-071..C-073, C-077..C-079 | 3 (dev evidence) | PUT and DELETE on path ids `0`, `1.5` and `abc` answered 200. The read-backs check only the case's own setup product. No run compared other rows, for example seed product 1 for `1.5`. | R3 README Not verified (item 2); R5-delete README C-077..C-079 rows; `01_generation.md` l. 486–488, 492–494; `02_audit.md` §2 row "§1 C-077..C-079" | No request change. At triage, compare the seed rows in the full list that C-071..C-073 `read-back 2` returns. For C-077..C-079, say in the execution file that the run cannot show it. | note |

### 3. Not verified

- `Not verified: any pass/fail result – nothing was run (brief: no Newman, no backend); results come only from the dev-run READMEs and results.md files.`
- `Not verified: how newman_results.py handles two tests with the same name in one case beyond R5 results.md l. 8 – the script was not opened.`
- `Not verified: the setup-product ids of the official run – finding 3 depends on them.`
