# Sub-agent run – pool C, Requests, batch R1

Brief: [26_requests-R1_brief.md](26_requests-R1_brief.md). Model: claude-opus-5-5. Started 02:32 09/12/2026, finished 02:38 09/12/2026 (from the sub-agent transcript).
Written by `extract_subagent_run.py`: the commands and the report are copied from the transcript, not retyped.

## Tool calls of the sub-agent

1. `Read: /home/hg/source/software-testing/week06/apis/pool-c/agent-runs/26_requests-R1_brief.md`
2. `Bash: cd /home/hg/source/software-testing/week06; grep -n '^#' skills/shared-rules.md; wc -l skills/shared-rules.md skills/api-test-automation/SKILL.md postman/COLLECTION_DESIGN.md code-facts.md apis/pool-c`
3. `Bash: cd /home/hg/source/software-testing/week06; ls skills/; ls skills/* -d`
4. `Read: /home/hg/source/software-testing/week06/skills/shared-rules.md`
5. `Read: /home/hg/source/software-testing/week06/skills/api-test-automation/SKILL.md`
6. `Bash: cd /home/hg/source/software-testing/week06; grep -n '^#' postman/COLLECTION_DESIGN.md`
7. `Read: /home/hg/source/software-testing/week06/postman/COLLECTION_DESIGN.md`
8. `Read: /home/hg/source/software-testing/week06/postman/COLLECTION_DESIGN.md`
9. `Bash: cd /home/hg/source/software-testing/week06; cat code-facts.md; echo ----; cat postman/environments/local.postman_environment.json`
10. `Bash: cd /home/hg/source/software-testing/week06; python3 -c "`
11. `Bash: cd /home/hg/source/software-testing/week06; python3 -c "`
12. `Bash: cd /home/hg/source/software-testing/week06; python3 -c "`
13. `Bash: cd /home/hg/source/software-testing/week06; grep -n '^#' apis/pool-c/01_generation.md`
14. `Read: /home/hg/source/software-testing/week06/apis/pool-c/01_generation.md`
15. `Read: /home/hg/source/software-testing/week06/apis/pool-c/01_generation.md`
16. `Bash: cd /home/hg/source/software-testing/week06; grep -n '^#' apis/pool-c/02_audit.md; grep -n 'C-001\b\|C-007\|C-008\|C-010\|C-011\|C-012\|C-015\|C-02[6-9]\|C-03[0-5]' apis/pool-c/02_audit.md | cut -c1-40`
17. `Bash: cd /home/hg/source/software-testing/week06; sed -n 1,25p apis/pool-c/02_audit.md; sed -n 54p apis/pool-c/02_audit.md; sed -n 100,193p apis/pool-c/02_audit.md`
18. `Bash: cd /home/hg/source/software-testing/week06; sed -n 54p apis/pool-c/02_audit.md | awk -F' \\| ' '{print $NF}'; echo; sed -n 145,193p apis/pool-c/02_audit.md | cut -c1-900`
19. `Bash: cd /home/hg/source/software-testing/week06; sed -n 54p apis/pool-c/02_audit.md | awk -F' \\| ' '{print $(NF)}' | head -c 3000; echo; echo ===; sed -n 54p apis/pool-c/02_audit.md | awk -F' \\| ' '{prin`
20. `Bash: cd /home/hg/source/software-testing/week06; cut -c1-300 apis/pool-c/03_extension.md`
21. `Bash: cd /home/hg/source/software-testing/week06; sed -n 20,35p eshop-sut/api_specification.md; sed -n 76,105p eshop-sut/api_specification.md`
22. `Bash: cd /home/hg/source/software-testing/week06; ls -la scripts/with_backend.sh skills/scripts/run_with_evidence.sh skills/api-test-automation/scripts/newman_results.py postman/data/ 2>&1; mkdir -p /tmp/cl`
23. `Write: /tmp/claude-1000/s/535116457231/scratchpad/pool-c/build_fragment.py`
24. `Edit: /tmp/claude-1000/s/535116457231/scratchpad/pool-c/build_fragment.py`
25. `Bash: cd /tmp/claude-1000/s/535116457231/scratchpad/pool-c && python3 build_fragment.py fragment.json && python3 -c "`
26. `Bash: cd /tmp/claude-1000/s/535116457231/scratchpad/pool-c && python3 - <<'EOF'`
27. `Bash: cd /tmp/claude-1000/s/535116457231/scratchpad/pool-c && python3 -c "`
28. `Bash: cd /tmp/claude-1000/s/535116457231/scratchpad/pool-c && python3 - <<'EOF'`
29. `Bash: cd /tmp/claude-1000/s/535116457231/scratchpad/pool-c && cat > check_js.js <<'EOF'`
30. `Bash: python3 scripts/collection_pool.py put c /tmp/claude-1000/s/535116457231/scratchpad/pool-c/fragment.json && python3 scripts/collection_pool.py show c && python3 -c "`
31. `Bash: TS=$(date +%Y%m%d-%H%M) && D=evidence/runs/${TS}_dev-pool-c-R1 && echo $D > /tmp/claude-1000/s/535116457231/scratchpad/pool-c/run1.txt && scripts/with_backend.sh -- \`
32. `Bash: D=evidence/runs/20261209-0236_dev-pool-c-R1 && python3 skills/api-test-automation/scripts/newman_results.py $D/report.json --console $D/console.log > $D/results.md; echo "exit $?"; cat $D/results.md; `
33. `Bash: D=evidence/runs/20261209-0236_dev-pool-c-R1 && grep -n 'C-029\|X-Student-Id' $D/console.log | head -8; grep -c "X-Student-Id:', '23120046'" $D/console.log; grep -n '❏\|AssertionError\|expected' $D/con`
34. `Bash: D=evidence/runs/20261209-0236_dev-pool-c-R1 && sed -n 240,260p $D/console.log | cut -c1-200`
35. `Bash: D=evidence/runs/20261209-0236_dev-pool-c-R1 && python3 - "$D/README.md" <<'EOF'`
36. `Bash: D=evidence/runs/20261209-0236_dev-pool-c-R1 && sed -i 's/'console.log' l. 362–377 summary table/'console.log' l. 358–376 summary table/' $D/README.md && grep -n 'summary table' $D/README.md; git statu`

## Final report (verbatim)

---

## Pool C batch R1: report

I wrote the requests for `FR-15 Setup` and `FR-15 Main` › `FR-15 Domain – POST` and ran them once against a fresh backend. 15 of the 16 cases passed. C-029 failed. Its request matches the final case, so it is a finding, not a test defect. No fix round was needed, so there is one evidence folder.

### 1. Files opened and written

**Opened:**
- The brief.
- `skills/shared-rules.md`.
- `skills/api-test-automation/SKILL.md`.
- `postman/COLLECTION_DESIGN.md`: l. 1–455 and §10, l. 898–1357. I did not read §9.
- `CLAUDE.md`, which was already loaded.
- `code-facts.md`.
- `postman/environments/local.postman_environment.json`.
- `postman/probes/pool-c_prerun.postman_collection.json` and the item names and collection event of `pool-a_prerun…`.
- The collection: only `info`, the collection-level event, the top-level folder names and the variable keys. There was no pool C folder yet.
- `apis/pool-c/01_generation.md`: header, `## 0`, §1.3.a–c.
- `apis/pool-c/02_audit.md`: label table, §1 rows of my cases, all of §2.
- `apis/pool-c/03_extension.md`: a skim.
- `eshop-sut/api_specification.md` §1.2 and §3.

I did not open the backend code, `spec/`, `bugs/`, pool A or pool B files, or the source of the scripts I ran.

**Written:**
- `/tmp/claude-1000/s/535116457231/scratchpad/pool-c/build_fragment.py` (the generator), `fragment.json`, `check_js.js` and `c007.js`.
- The collection, only through `python3 scripts/collection_pool.py put c …/fragment.json`. `show c` afterwards shows the sub-folders `['FR-15 Setup', 'FR-15 Main']` and the 13 `c…` variables. The other pools' folders and the collection-level scripts were not changed.
- `evidence/runs/20261209-0236_dev-pool-c-R1/`: written by the wrapper, plus `results.md` and the `## Results` section of its `README.md`.
- No data file: R1 has no data-driven folder.

### 2. Requests added (35)

**`FR-15 Setup`** is the first sub-folder of `Pool C – FR-15 Product management`, which has auth `noauth`. Its requests:
- **`FR-15 setup login admin`:** the pre-request script sets `cRunId = String(Date.now())` and unsets the stale `c…` values. The test script stores `cAdminToken` and builds `cExpiredToken` from `{id, role, exp: now−3600}` with HS256 and `cJwtKey`.
- **`FR-15 setup login user`:** stores `cUserToken` and builds `cForgedToken` (role set to admin, header and signature kept). It has the two precondition tests of §10.5.
- **`FR-15 setup categories`:** stores `cCategoryId` (the first id) and `cCategoryNotInList` (the largest id + 1000).

All setup tests are named `FR-15 setup precondition: …`.

**Variables** (§10.2):
- `cRunId`, `cAdminToken`, `cUserToken`, `cForgedToken`, `cExpiredToken`, `cCategoryId`, `cCategoryNotInList`, `cSetupId`, `cSetup2Id`, `cNewId`, `cLongName`: empty initial values.
- `cMalformedToken = not-a-jwt`.
- `cJwtKey` = the key from `code-facts.md`, with a description naming `server.js` l. 9 at commit `85af3ba`.

**`FR-15 Domain – POST`:**
- Every POST sends `Content-Type: application/json`, `Authorization: Bearer {{cAdminToken}}` and a raw JSON body as written in the case.
- The first request of each case unsets `cSetupId`, `cSetup2Id`, `cNewId` and `cLongName`.
- Status tests are named `<ID> status 2xx` or `<ID> status 400 (assumption)`.
- Each read-back is `GET /api/products?search=<name>` with no token, one `pm.test` per case line, named with the line verbatim. Each list test first expects an array.
- `(assumption)` is on every field-name line and on C-035's `none body[*].id == 999999` (decision 10). `body length == 2` has no suffix.

| Case | Requests | Tests |
| --- | --- | --- |
| C-001 | POST + read-back | 2xx; 5 lines (with the audit correction: description, imageUrl) |
| C-007 | POST | 2xx; no internal detail |
| C-008, C-010 | POST (pre-request builds `cLongName`, guard test `<ID> precondition: name has exactly 255 characters`) + read-back `?search={{cLongName}}` | 2xx; 3 lines |
| C-011 | `C-011 setup create` (precondition 2xx) + POST + read-back | 2xx; length == 2; every name (assumption) |
| C-012, C-015 | POST + read-back | 2xx; 3 lines (price 1 / 0.5) |
| C-026, C-028, C-030, C-033 | POST + read-back | 2xx; 3 lines |
| C-027, C-031, C-032 | POST + read-back | 2xx; 4 lines |
| C-029 | POST + read-back | status 400 (assumption); no internal detail; none name (assumption) |
| C-035 | POST (with `"id": 999999`) + read-back | 2xx; 4 lines |

**Static check:**
- The fragment parses, and all 52 scripts pass a `new Function` syntax check in node.
- All 16 case IDs are present.
- No test is always true.
- The two `if` blocks in the setup scripts only set variables; no test sits inside them.
- The setup folder is the first sub-folder.

### 3. Run evidence (raw output)

Folder `evidence/runs/20261209-0236_dev-pool-c-R1/`, exit code `1` (`exit_code.txt`).

Verbatim from `results.md`:
```
Run of `HW06 EShop API` started 2026-12-09T02:36:50+07:00: 1 iteration(s), 35 request(s), 75 assertion(s), 2 failed.
| C-029 | C-029 POST description wrong type (number)<br>C-029 read-back | 200 | 2 / 3 | Fail | C-029 status 400 (assumption): expected response to have status code 400 but got 200 | 242 |
Cases: 17 executed, 16 passed, 1 failed, 0 without assertions.
Requests without a case ID (setup, helpers): 0, 0 failed.
```
The script counts 17 cases because it reads the setup tests (`FR-15 setup precondition: …`) as a case with the ID `FR-15`: 3 requests, 6 assertions, all passed. The real count is **16 cases: 15 passed, 1 failed.**

Other checks in `console.log`:
- `FR-15 Setup` ran first (l. 5, before `FR-15 Domain – POST` at l. 41), with both folders nested under the pool folder.
- There are 35 `X-Student-Id: 23120046` lines for 35 requests.

### 4. Triage (proposed; the student decides)

**C-029: not a test defect.** It is a candidate product defect, or a specification-gap finding.
- The request sends `"description": 12345`, exactly as the final case states.
- The response is `200 {"message":"Product created","id":17}` (`console.log` l. 247–248, 380–381).
- The read-back finds the product, stored with `description "12345"` (`console.log` l. 257–258, 385–386; `report.json`, the `C-029 read-back` response).
- The rejection rests on decision §1.2 Q3 and on [API] §3.3 l. 96, where description is a string in the example. The exact `400` is an `[ASSUMPTION]`. Decision §1.1 Q21 says a rejected POST stores nothing, and this one was stored.

No request or assertion was changed. No fix round was used.

### 5. Not verified and points for you

- `Not verified: the expired and forged tokens against the backend – no case in R1 sends them; only their precondition tests ran (passed).`
- **Setup rows in the case count (decision needed):** `newman_results.py` lists the setup tests as a case with the ID `FR-15`, which inflates the counts in `results.md`. This closes the Not-verified item of §10.8 with an answer the design did not expect. It needs either a later `--id-pattern` fix or a note in every pool C summary.
- **`no internal detail` pattern list:** the list I wrote follows decision 9 but is my own judgement, because I was not allowed to read pool A's folder. It covers: stack-frame lines, `node_modules`, absolute POSIX paths with a known root or a `.js/.ts/.sqlite/.db` file, Windows paths, `SQLITE`, and `Error:` followed by a stack (raw or JSON-escaped). I only checked it against invented sample texts, not real responses. It may differ from pool A's wording, so the review step should compare the two.
- **Extra precondition test:** I added `FR-15 setup precondition: admin token payload holds id and role`, which the design does not list. It guards the expired-token builder.
- **Nothing committed:** the collection change is not committed and nothing is staged. `collection_pool.py stage c` is for the orchestrator.
