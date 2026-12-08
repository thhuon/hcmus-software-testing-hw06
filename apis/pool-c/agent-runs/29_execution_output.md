# Sub-agent run – pool C, Execution file and proposed failure triage

Brief: [29_execution_brief.md](29_execution_brief.md). Model: claude-opus-5-5. Started 03:39 09/12/2026, finished 03:47 09/12/2026 (from the sub-agent transcript).
Written by `extract_subagent_run.py`: the commands and the report are copied from the transcript, not retyped.

## Tool calls of the sub-agent

1. `Read: /home/hg/source/software-testing/week06/apis/pool-c/agent-runs/29_execution_brief.md`
2. `Bash: cd /home/hg/source/software-testing/week06; sed -n '1,200p' skills/shared-rules.md | head -150; echo ----; grep -n "Run and triage" -A80 skills/api-test-automation/SKILL.md | head -120`
3. `Bash: cd /home/hg/source/software-testing/week06; sed -n '151,220p' skills/api-test-automation/SKILL.md; echo ----; cat skills/api-test-automation/templates/execution.md; echo ----; cat apis/pool-a/04_execu`
4. `Bash: cd /home/hg/source/software-testing/week06; cat skills/api-test-automation/templates/execution.md; echo ----; wc -l apis/pool-a/04_execution.md`
5. `Read: /home/hg/source/software-testing/week06/apis/pool-a/04_execution.md`
6. `Bash: cd /home/hg/source/software-testing/week06/evidence/runs; ls -d 20261209-03*; for d in 20261209-0337_official-pool-c-*; do echo "=== $d"; ls $d; cat $d/README.md; cat $d/command.txt; cat $d/environmen`
7. `Bash: cd /home/hg/source/software-testing/week06/evidence/runs; for s in main post put delete; do echo "=== $s"; cat 20261209-0337_official-pool-c-$s/results.md; done`
8. `Bash: cd /home/hg/source/software-testing/week06/evidence/runs; for p in "0326_dev-pool-c-full-main main" "0326_dev-pool-c-full-post post" "0326_dev-pool-c-full-put put" "0327_dev-pool-c-full-delete delete"`
9. `Bash: cd /home/hg/source/software-testing/week06/postman; grep -n "^#" COLLECTION_DESIGN.md | sed -n '1,200p'`
10. `Bash: cd /home/hg/source/software-testing/week06/postman; sed -n '898,916p;1198,1216p;1339,1500p' COLLECTION_DESIGN.md`
11. `Bash: cat /home/hg/.claude/projects/-home-hg-source-software-testing/87a5de8a-ca6c-478c-b71d-78bfc51e9117/tool-results/bjel5arho.txt | sed -n '1,400p' | cut -c1-6000`
12. `Read: /home/hg/source/software-testing/week06/postman/COLLECTION_DESIGN.md`
13. `Read: /home/hg/source/software-testing/week06/postman/COLLECTION_DESIGN.md`
14. `Bash: cd /home/hg/source/software-testing/week06/postman; grep -n "^## " REQUEST_REVIEW.md; awk '/^## Pool C – FR-15/{f=1} f' REQUEST_REVIEW.md`
15. `Bash: cd /home/hg/source/software-testing/week06/apis/pool-c; wc -l *.md; ls; grep -n "^#" 02_audit.md 03_extension.md 01_generation.md | head -80`
16. `Read: /home/hg/source/software-testing/week06/apis/pool-c/02_audit.md`
17. `Read: /home/hg/source/software-testing/week06/apis/pool-c/02_audit.md`
18. `Bash: cd /home/hg/source/software-testing/week06/apis/pool-c; cat 03_extension.md; sed -n '16,72p' 01_generation.md`
19. `Bash: cd /home/hg/source/software-testing/week06; cat code-facts.md; grep -n "products\|app.use\|express.json\|authenticate\|isAdmin\|function\|role" eshop-sut/backend/server.js | head -80`
20. `Bash: cd /home/hg/source/software-testing/week06; sed -n '1,15p;95,111p;138,197p' eshop-sut/backend/server.js | cat -n | head -0; awk 'NR<=15 || (NR>=95&&NR<=111) || (NR>=138&&NR<=197) {printf "%4d  %s\n", `
21. `Bash: cd /home/hg/source/software-testing/week06/evidence/runs/20261209-0337_official-pool-c-main; sed -n '1,60p' console.log; grep -n "^\s*[0-9]*\. " console.log | head -40`
22. `Bash: mkdir -p /tmp/claude-1000/s/535116457231/scratchpad/c-exec; cd /tmp/claude-1000/s/535116457231/scratchpad/c-exec; cat > dump.py <<'EOF'`
23. `Bash: cd /tmp/claude-1000/s/535116457231/scratchpad/c-exec; grep -n "find id\|C-[0-9]* setup create\b" main.txt | head -5; grep -A2 "find id" main.txt | grep -o '"id":[0-9]*' | head -3; python3 - <<'EOF'`
24. `Bash: cd /tmp/claude-1000/s/535116457231/scratchpad/c-exec; grep -n "C-029\|C-042 \(PUT\|read\)\|C-071\|C-074\|C-075\|C-081\|C-083\|C-086\|C-087" main.txt | head -0; awk '/\[C-(029|071|072|073|074|075|081|0`
25. `Bash: cd /tmp/claude-1000/s/535116457231/scratchpad/c-exec; grep -n "^#" post.txt | head -8; python3 - <<'EOF'`
26. `Bash: cd /tmp/claude-1000/s/535116457231/scratchpad/c-exec; cat > fl.py <<'EOF'`
27. `Bash: cd /tmp/claude-1000/s/535116457231/scratchpad/c-exec; R=/home/hg/source/software-testing/week06/evidence/runs/20261209-0337_official-pool-c; python3 -I fl.py $R-main/console.log; python3 - <<'EOF'`
28. `Bash: cd /tmp/claude-1000/s/535116457231/scratchpad/c-exec; python3 - <<'EOF'`
29. `Bash: cd /home/hg/source/software-testing/week06; ls -la evidence/x-student-id/; for s in main post put delete; do f=evidence/runs/20261209-0337_official-pool-c-$s; echo "$s xsid=$(grep -c "'X-Student-Id:',`
30. `Bash: cd /tmp/claude-1000/s/535116457231/scratchpad/c-exec; sed -n '1,12p' main.txt | cut -c1-200; grep -n "C-105\|C-036 read" main.txt | cut -c1-300 | head -20; grep -n "it0 \[FR-15 PUT rejections setup fi`
31. `Bash: cd /home/hg/source/software-testing/week06/evidence/runs/20261209-0337_official-pool-c-main; sed -n '1990,2012p' console.log; sed -n '480,492p' console.log; grep -n "C-071 read-back\|C-072 read-back\|`
32. `Bash: cd /home/hg/source/software-testing/week06/eshop-sut; awk 'NR>=76 && NR<=106 {printf "%4d  %s\n", NR, $0}' api_specification.md; awk 'NR>=174 && NR<=200 || (NR>=276 && NR<=286) {printf "%4d  %s\n", NR`
33. `Bash: cd /tmp/claude-1000/s/535116457231/scratchpad/c-exec; python3 - <<'EOF'`
34. `Bash: cd /tmp/claude-1000/s/535116457231/scratchpad/c-exec; python3 - <<'EOF'`
35. `Bash: cd /tmp/claude-1000/s/535116457231/scratchpad/c-exec; grep -n "^❏" /home/hg/source/software-testing/week06/evidence/runs/20261209-0337_official-pool-c-*/console.log | sed 's/.*Product management \/ //`
36. `Bash: cd /tmp/claude-1000/s/535116457231/scratchpad/c-exec; cat > tables.py <<'EOF'`
37. `Bash: cd /tmp/claude-1000/s/535116457231/scratchpad/c-exec; grep -E "C-(125|133|105|113|076|084|109|118|119) " tables.md`
38. `Bash: cd /home/hg/source/software-testing/week06/eshop-sut/backend; grep -n "err, req, res\|NODE_ENV\|app.use(" server.js; wc -l server.js`
39. `Bash: cd /tmp/claude-1000/s/535116457231/scratchpad/c-exec; cat > triage.py <<'EOF'`
40. `Bash: cd /tmp/claude-1000/s/535116457231/scratchpad/c-exec; python3 - <<'EOF'`
41. `Bash: cd /tmp/claude-1000/s/535116457231/scratchpad/c-exec; python3 - <<'EOF'`
42. `Bash: cd /tmp/claude-1000/s/535116457231/scratchpad/c-exec; sed -i 's/the value converted to {stored}/the value read back as {stored}/; s/('report.json', read-back of the row)/('post' 'report.json', 'FR-15 `
43. `Bash: cd /tmp/claude-1000/s/535116457231/scratchpad/c-exec; sed -i 's/The rule broken is a JSON type rule from the student'"'"'s {rule}, not a \[SRS\] FR-15 value rule/The rule broken is a JSON type rule (t`
44. `Read: /home/hg/source/software-testing/week06/apis/pool-c/04_execution.md`
45. `Bash: cd /home/hg/source/software-testing/week06/evidence/runs; for s in main post put delete; do grep -n "^Cases:" 20261209-0337_official-pool-c-$s/results.md; done; grep -n "Pool C – FR-15" -m3 ../../post`
46. `Write: /tmp/claude-1000/s/535116457231/scratchpad/c-exec/template.md`
47. `Bash: cd /tmp/claude-1000/s/535116457231/scratchpad/c-exec; python3 - <<'EOF'`
48. `Bash: f=/home/hg/source/software-testing/week06/apis/pool-c/04_execution.md; grep -E "^\| C-(037|088|098|115|119|128|116|105|053) \| C-" $f`
49. `Bash: f=/home/hg/source/software-testing/week06/apis/pool-c/04_execution.md; sed -i 's/the setup product is changed, 'category_id' stored as '1'\./the setup product is changed, 'category_id' read back as '1`
50. `Bash: f=/home/hg/source/software-testing/week06/apis/pool-c/04_execution.md; awk '/^## 1\./,/^## 2\./' $f | grep -c "| Pass |"; awk '/^## 1\./,/^## 2\./' $f | grep -c "| Fail |"; awk '/^## 3\./,/^Count by v`

## Final report (verbatim)

---

I wrote the pool C execution file, `/home/hg/source/software-testing/week06/apis/pool-c/04_execution.md`, replacing the skeleton. Nothing was committed or staged, and I did not run Newman or the backend.

The official runs executed 128 cases: 39 passed and 89 failed. The 5 cases C-066..C-070 are not automated while §1.1 Q6 is open. The agent's full dev runs give the same results: their `results.md` files match the official ones exactly from line 2 on, console line numbers included. Each official run started on a fresh backend: the first product each run created got id 6, right after the 5 seed products.

## 1. Files

**Opened:**
- `skills/shared-rules.md`
- `skills/api-test-automation/SKILL.md` and its `templates/execution.md`
- `apis/pool-a/04_execution.md` (format model)
- The four official run folders `evidence/runs/20261209-0337_official-pool-c-{main,post,put,delete}/`: README, results, command, environment, `console.log`, `exit_code.txt`, `report.json` (read by script)
- The four dev runs `…-0326/0327_dev-pool-c-full-*` (`results.md` and `environment.txt` only)
- `postman/COLLECTION_DESIGN.md` §9.11 (rules), §10.6, §10.10 and §10.11
- `postman/REQUEST_REVIEW.md` › Pool C – FR-15
- `apis/pool-c/01_generation.md` §0 (conventions) and the line count only
- `apis/pool-c/02_audit.md` and `03_extension.md`
- `eshop-sut/api_specification.md` l. 76–106
- `eshop-sut/README.md` l. 174–200 and 276–286
- `code-facts.md`
- `eshop-sut/backend/server.js` (l. 1–15, 95–111, 138–197, plus greps)

Two things outside the list:
- I ran one `grep` on `postman/HW06_EShop_API.postman_collection.json`, which returned the pool C folder name (one line).
- I did not open the screenshots; I only listed the `evidence/x-student-id/` folder to check they exist.

**Written:** only `apis/pool-c/04_execution.md`. Scratch scripts are in `/tmp/claude-1000/s/535116457231/scratchpad/c-exec/`.

## 2. Candidate product defects (proposals; the student decides)

1. **No access control on product writes.** POST, PUT and DELETE `/api/products` succeed with no token, a malformed, forged or expired token, or a valid `user` token.
   - Rule: [SRS] FR-12 l. 177–179; SEC-02 l. 279; SEC-03 l. 280.
   - Root cause: `server.js` l. 167, 179 and 191 register the routes without `authenticateToken` (defined l. 100–110) and without any role check.
   - Cases: C-088..C-102 (15).
2. **Product body values not validated.** Bad values are stored or applied: missing, null, empty, whitespace-only or 256-character `name`; zero, negative or non-numeric `price`; missing, null, empty or unlisted `category_id`; array or empty bodies (null rows).
   - Rule: [SRS] FR-15 l. 195–197; decision §1.1 Q7; decision §4 C-121..C-123.
   - Root cause: `server.js` l. 168–171 and 180–183 pass the fields straight to INSERT / UPDATE; l. 174 and 186 always answer success.
   - Cases (33): C-002, C-003, C-005, C-006, C-009, C-013, C-014, C-016..C-019, C-021..C-024, C-116, C-118, C-127, C-037, C-039, C-040, C-043, C-047, C-048, C-050..C-052, C-054..C-056, C-083, C-121, C-123.
3. **JSON types not checked.** Wrong types are accepted and stored converted.
   - Rule: the student's decisions §1.1 Q11, §1.2 Q2 and §1.2 Q3 on the [API] §3.3 l. 94–98 types; C-128 from `03_extension.md`. This is not a [SRS] value rule.
   - Root cause: the same lines as (2).
   - Cases (13): C-004, C-020, C-025, C-029, C-034, C-129, C-130, C-038, C-053, C-057, C-060, C-064, C-128.
4. **Internal detail in error answers.** Invalid JSON gets a `400` HTML page with a SyntaxError and a stack; a `text/plain` body gets a `500` with a TypeError and a stack.
   - Rule: [OWASP-API] API8, the `## 0` convention.
   - Root cause: `server.js` l. 12 (`bodyParser.json`); l. 168 and 180 destructure an undefined `req.body`; there is no error-handling middleware.
   - Cases: C-115, C-117, C-120, C-122, plus C-119 and C-124 (also a spec gap on their `500`).
5. **String price for even ids.** `GET /api/products/:id` returns `price` as a string for even ids; the list endpoint returns the same rows as numbers.
   - Rule: [SRS] FR-15 l. 196; [API] §3.3 l. 95. The response shape of [API] §3.2 is not documented, so this is open as point 3 in the file.
   - Root cause: `server.js` l. 162.
   - Cases: C-042, C-045, C-046, C-058, C-061, C-063, C-105 (7).

## 3. Cases per verdict (89 failed)

| Verdict | Cases |
| --- | ---: |
| Product defect (1) | 15 |
| Product defect (2) | 33 |
| Product defect (3) | 13 |
| Product defect (4) | 4 |
| Product defect (4) + spec gap | 2 |
| Product defect (5) | 7 |
| Spec gap | 15 |
| Precondition not met | 0 |
| Test defect | 0 |
| Environment | 0 |

The 15 spec gaps are C-071..C-075, C-077..C-081, C-086, C-087, C-113, C-114 and C-133. Each answered `200` where an assumed `400` / `404` was expected, and every read-back passed.

The file also has a table of 6 open points for the student, each with options and a recommendation:
- confirm the five defects;
- keep (2) and (3) as separate reports or merge them;
- whether (5) is a defect or a spec gap;
- what to do with the `500` of C-119 and C-124;
- whether C-116 and C-118 count as defects when only their status test fails;
- keep the expected results of the 15 spec gaps.

Things worth knowing from §4 and §5:
- **Id parity:** in the official main run, C-083 has setup id 48, not 16 as in the batch run. Its failure is still its own class, defect (2).
- **C-116 and C-118:** the stored rows with every field null (ids 30 and 62) are visible only in `report.json`.
- **PUT on path ids `0`, `1.5`, `abc` (C-071..C-073):** the run shows no other row changed (full-list lines at `console.log` l. 923, 965, 1007, and the seed rows are intact).
- **C-105:** the failing check of its two same-named tests is in `C-105 read-back 1` (l. 2003).
- **Login answer:** it again returns the user record with the plaintext password. Pool A already reported this as BUG-06, so I flagged it only as possible extra evidence.

## 4. Not verified

- `Not verified: whether DELETE /api/products/0, /1.5 or /abc (C-077..C-079) removed another product – the delete run has no full-list request.`
- `Not verified: the content of the two X-Student-Id screenshots – not opened; described from the run READMEs and the file names.`
- `Not verified: why req.body is undefined for a text/plain body – body-parser in node_modules was not opened; the stack names server.js:168:11 / 180:11.`
- `Not verified: whether the stack trace depends on NODE_ENV – the backend environment was not inspected.`
- `Not verified: C-066..C-070 – not automated.`
