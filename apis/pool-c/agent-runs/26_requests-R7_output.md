# Sub-agent run – pool C, Requests, batch R7

Brief: [26_requests-R7_brief.md](26_requests-R7_brief.md). Model: claude-opus-5-5. Started 03:05 09/12/2026, finished 03:09 09/12/2026 (from the sub-agent transcript).
Written by `extract_subagent_run.py`: the commands and the report are copied from the transcript, not retyped.

## Tool calls of the sub-agent

1. `Read: /home/hg/source/software-testing/week06/apis/pool-c/agent-runs/26_requests-R7_brief.md`
2. `Bash: cd /home/hg/source/software-testing/week06; wc -l skills/shared-rules.md skills/api-test-automation/SKILL.md postman/COLLECTION_DESIGN.md code-facts.md apis/pool-c/01_generation.md apis/pool-c/02_audi`
3. `Bash: cd /home/hg/source/software-testing/week06; cat skills/shared-rules.md`
4. `Bash: cd /home/hg/source/software-testing/week06; cat skills/api-test-automation/SKILL.md`
5. `Bash: cd /home/hg/source/software-testing/week06; sed -n 1,455p postman/COLLECTION_DESIGN.md`
6. `Read: /home/hg/.claude/projects/-home-hg-source-software-testing/87a5de8a-ca6c-478c-b71d-78bfc51e9117/tool-results/b72ys1s2f.txt`
7. `Bash: cd /home/hg/source/software-testing/week06; sed -n 898,1386p postman/COLLECTION_DESIGN.md`
8. `Read: /home/hg/.claude/projects/-home-hg-source-software-testing/87a5de8a-ca6c-478c-b71d-78bfc51e9117/tool-results/b6c0qel6y.txt`
9. `Read: /home/hg/.claude/projects/-home-hg-source-software-testing/87a5de8a-ca6c-478c-b71d-78bfc51e9117/tool-results/b6c0qel6y.txt`
10. `Bash: cd /home/hg/source/software-testing/week06; cat code-facts.md; echo ----; cat postman/environments/local.postman_environment.json`
11. `Bash: cd /home/hg/source/software-testing/week06; wc -c postman/probes/pool-c_prerun.postman_collection.json postman/probes/pool-a_prerun.postman_collection.json; python3 -c "`
12. `Bash: cd /home/hg/source/software-testing/week06; python3 -c "`
13. `Bash: cd /home/hg/source/software-testing/week06; python3 -c "`
14. `Bash: cd /home/hg/source/software-testing/week06; python3 -c "`
15. `Read: /tmp/claude-1000/s/535116457231/scratchpad/dfolders.json`
16. `Bash: cd /home/hg/source/software-testing/week06; grep -n '^#' apis/pool-c/01_generation.md | head -60`
17. `Bash: cd /home/hg/source/software-testing/week06; sed -n 16,72p apis/pool-c/01_generation.md`
18. `Bash: cd /home/hg/source/software-testing/week06; sed -n 369,481p apis/pool-c/01_generation.md`
19. `Bash: cd /home/hg/source/software-testing/week06; cat > /tmp/claude-1000/s/535116457231/scratchpad/rows.py <<'EOF'`
20. `Bash: cd /home/hg/source/software-testing/week06; python3 /tmp/claude-1000/s/535116457231/scratchpad/rows.py apis/pool-c/01_generation.md C-093..C-097,C-120..C-123 "ID,Target,Preconditions,Auth,Request data`
21. `Bash: cd /home/hg/source/software-testing/week06; grep -n '^#' apis/pool-c/02_audit.md; grep -n -E 'C-0(3[7-9]|40|43|47|48|5[0-7]|60|64)|C-09[3-7]|C-12[0-3]|C-128|C-121|NEEDS_CONFIRMATION|Q16|Q21' apis/pool`
22. `Bash: cd /home/hg/source/software-testing/week06; sed -n 1,15p apis/pool-c/02_audit.md; awk 'NR>=16 && NR<145' apis/pool-c/02_audit.md | grep -E '^\| C-(0(3[7-9]|40|43|47|48|5[0-7]|60|64)|09[3-7]|12[0-3]) '`
23. `Bash: cd /home/hg/source/software-testing/week06; grep -E '^\| C-096 ' apis/pool-c/02_audit.md | sed 's/.*<br>Flag:/Flag:/'; sed -n 145,193p apis/pool-c/02_audit.md | cut -c1-900`
24. `Bash: cd /home/hg/source/software-testing/week06; python3 /tmp/claude-1000/s/535116457231/scratchpad/rows.py apis/pool-c/03_extension.md C-128 ; grep -n 'C-128' apis/pool-c/03_extension.md | cut -c1-600`
25. `Bash: cd /home/hg/source/software-testing/week06; python3 -c "`
26. `Bash: mkdir -p /tmp/claude-1000/s/535116457231/scratchpad/pool-c; cat > /tmp/claude-1000/s/535116457231/scratchpad/pool-c/build_r7.py <<'EOF'`
27. `Bash: cd /tmp/claude-1000/s/535116457231/scratchpad/pool-c; python3 -c "`
28. `Bash: cd /home/hg/source/software-testing/week06; python3 scripts/collection_pool.py put c /tmp/claude-1000/s/535116457231/scratchpad/pool-c/fragment.json; echo "exit $?"; python3 scripts/collection_pool.py`
29. `Bash: cd /home/hg/source/software-testing/week06; python3 - <<'EOF'`
30. `Bash: cd /home/hg/source/software-testing/week06; R=evidence/runs/$(date +%Y%m%d-%H%M)_dev-pool-c-R7; echo $R; scripts/with_backend.sh -- \`
31. `Bash: cd /home/hg/source/software-testing/week06; R=evidence/runs/20261209-0308_dev-pool-c-R7; python3 skills/api-test-automation/scripts/newman_results.py $R/report.json --console $R/console.log --id-from `
32. `Bash: cd /home/hg/source/software-testing/week06; R=evidence/runs/20261209-0308_dev-pool-c-R7; python3 - $R/report.json <<'EOF'`
33. `Bash: cd /home/hg/source/software-testing/week06; R=evidence/runs/20261209-0308_dev-pool-c-R7; grep -n -m6 'X-Student-Id' $R/console.log; grep -c 'X-Student-Id: 23120046' $R/console.log; python3 - $R/report`
34. `Bash: cd /home/hg/source/software-testing/week06; R=evidence/runs/20261209-0308_dev-pool-c-R7; sed -n 1,9p $R/console.log; grep -n -E '^(Iteration|→|❏|└)' $R/console.log | head -12; grep -c "'X-Student-Id:'`
35. `Bash: cd /home/hg/source/software-testing/week06; R=evidence/runs/20261209-0308_dev-pool-c-R7; grep -n -E '^\s+[0-9]+\. C-[0-9]{3} ' $R/console.log | awk -F: '{print $1": "$2}' | sed 's/  */ /g' | paste -sd`
36. `Bash: cd /home/hg/source/software-testing/week06; R=evidence/runs/20261209-0308_dev-pool-c-R7; python3 - $R/report.json <<'EOF'`
37. `Bash: cd /home/hg/source/software-testing/week06; cat evidence/runs/20261209-0308_dev-pool-c-R7/README.md`
38. `Bash: cd /home/hg/source/software-testing/week06; python3 - <<'EOF'`

## Final report (verbatim)

---

## Pool C batch R7 report (D2, `FR-15 PUT rejections (data-driven)`)

I wrote all 27 data rows of D2 and ran them once in a dev run. All 27 cases fail, and every failure is behaviour of the system: each request and assertion matches its final case, so there was no test defect and no fix round. I did not commit and did not run `git add`.

### 1. Files opened and files written

**Opened (only the files the brief allows):**
- `skills/shared-rules.md`
- `skills/api-test-automation/SKILL.md`
- `postman/COLLECTION_DESIGN.md`: the header, §1–§8, "Pre-run results (08/12/2026)", §9.11 and all of §10
- `CLAUDE.md`, which was already in context
- `code-facts.md`
- `postman/environments/local.postman_environment.json`
- `postman/probes/pool-c_prerun.postman_collection.json`: the structure, plus P2b, P3b and P7b
- `postman/probes/pool-a_prerun.postman_collection.json`: the head only
- The collection, through scripts that printed only the collection-level fields, the `c…` variables and the Pool C folder (the folder tree, the D1 and D3 folders, and C-124 and C-047)
- `apis/pool-c/01_generation.md` (`## 0` and the rows in scope), `02_audit.md` (the rows in scope and §2), `03_extension.md` (C-128)
- `eshop-sut/api_specification.md`: a heading grep only

**Written:**
- `postman/data/fr15_put_rejections.json` (new, 27 rows)
- `/tmp/claude-1000/s/535116457231/scratchpad/pool-c/fragment.json` and the builder `/tmp/claude-1000/s/535116457231/scratchpad/pool-c/build_r7.py`
- The collection, changed only through `python3 scripts/collection_pool.py put c …`
- The evidence folder `evidence/runs/20261209-0308_dev-pool-c-R7/`, where I added `results.md` and the `## Results` section of `README.md`

### 2. Requests and data rows added

The folder `FR-15 PUT rejections (data-driven)` sits at order 11, between the POST and DELETE data folders. `FR-15 Setup` is still the first sub-folder. It has four requests:

1. **`FR-15 PUT rejections setup create`**: a copy of the D3 setup request. It unsets the stale values, then creates the product with the admin token and the default body, name `HW06-C {{caseId}} setup {{cRunId}}`.
   - Test: `<ID> precondition: setup create status 2xx`.
2. **`FR-15 PUT rejections setup find id`**: a copy of D3. It checks `body length == 1` and stores `cSetupId`.
3. **`FR-15 PUT rejections case request`**: `PUT {{baseUrl}}/api/products/{{cSetupId}}`, explicit `Content-Type: application/json`, raw body `{{cBody}}`. Its scripts are D1's, with the pool A pattern list copied unchanged.
   - Pre-request: builds the body from the markers `<RUN_ID>`, `<CATEGORY_ID>`, `<CATEGORY_NOT_IN_LIST>` and `<NAME_256>`, and runs a precondition that every marker was resolved. It also sets `Authorization` from the `auth` column.
   - Tests:
     - `<ID> precondition: Authorization sent as the auth column says`;
     - `<ID> status <code> (assumption)`;
     - `<ID> no internal detail`.
   - The only change from D1: the case request no longer unsets `cSetupId`, because the setup requests set it just before.
4. **`FR-15 PUT rejections read-back`**: `GET /api/products/{{cSetupId}}` with no token.
   - Test: `<ID> read-back: GET /api/products/:id → body.name == "HW06-C <ID> setup <run id>" (assumption)`.

**Data rows** (columns `caseId`, `title`, `auth`, `body`, `expectedStatus`, `statusAssumption`, which is `true` on every row):
- C-037, C-038, C-039, C-040, C-043 (through `<NAME_256>`), C-047, C-048, C-050, C-051, C-052, C-053, C-054 (`<CATEGORY_NOT_IN_LIST>`), C-055, C-056, C-057 (`"<CATEGORY_ID>"` quoted), C-060, C-064: status 400, admin token.
- C-093 `none`, C-094 `malformed`, C-095 `forged`, C-096 `expired`: status 401. C-097 `user`: status 403.
- C-120: the closing brace left out. C-121: the body wrapped in `[ ]`. C-122: the body double-encoded as one JSON string. C-123: empty body. C-128: `category_id` `true`. All status 400, admin token.

**Static check:**
- The collection parses after `put`, and `collection_pool.py show c` lists the 5 sub-folders with `FR-15 Setup` first.
- Compared with HEAD, these are unchanged: `FR-15 Setup`, `FR-15 Main`, D1, D3, the 13 `c…` variables, the collection-level scripts and pool A's folder.
- No test is always true, and no check sits inside an `if`. The only `if` sets the `Authorization` header, and a precondition test then checks the header that was sent.

### 3. Run evidence (raw output)

Folder `evidence/runs/20261209-0308_dev-pool-c-R7/`, exit code `1` (`exit_code.txt`).

Run line, from `results.md`:
`Run of `HW06 EShop API` started 2026-12-09T03:08:03+07:00: 27 iteration(s), 189 request(s), 351 assertion(s), 52 failed.`

Failed rows, from `results.md`:
```
| C-037 | … | 200 | 2 / 7 | Fail | C-037 status 400 (assumption): expected response to have status code 400 but got 200 | 50 |
| C-038 | … | 200 | 2 / 7 | Fail | C-038 status 400 (assumption): expected response to have status code 400 but got 200 | 131 |
| C-039 | … | 200 | 2 / 7 | Fail | C-039 status 400 (assumption): expected response to have status code 400 but got 200 | 213 |
| C-040 | … | 200 | 2 / 7 | Fail | C-040 status 400 (assumption): expected response to have status code 400 but got 200 | 295 |
| C-043 | … | 200 | 2 / 7 | Fail | C-043 status 400 (assumption): expected response to have status code 400 but got 200 | 377 |
| C-047 | … | 200 | 2 / 7 | Fail | C-047 status 400 (assumption): expected response to have status code 400 but got 200 | 463 |
| C-048 | … | 200 | 2 / 7 | Fail | C-048 status 400 (assumption): expected response to have status code 400 but got 200 | 545 |
| C-050 | … | 200 | 2 / 7 | Fail | C-050 status 400 (assumption): expected response to have status code 400 but got 200 | 627 |
| C-051 | … | 200 | 2 / 7 | Fail | C-051 status 400 (assumption): expected response to have status code 400 but got 200 | 709 |
| C-052 | … | 200 | 2 / 7 | Fail | C-052 status 400 (assumption): expected response to have status code 400 but got 200 | 791 |
| C-053 | … | 200 | 2 / 7 | Fail | C-053 status 400 (assumption): expected response to have status code 400 but got 200 | 873 |
| C-054 | … | 200 | 2 / 7 | Fail | C-054 status 400 (assumption): expected response to have status code 400 but got 200 | 955 |
| C-055 | … | 200 | 2 / 7 | Fail | C-055 status 400 (assumption): expected response to have status code 400 but got 200 | 1037 |
| C-056 | … | 200 | 2 / 7 | Fail | C-056 status 400 (assumption): expected response to have status code 400 but got 200 | 1119 |
| C-057 | … | 200 | 2 / 7 | Fail | C-057 status 400 (assumption): expected response to have status code 400 but got 200 | 1201 |
| C-060 | … | 200 | 2 / 7 | Fail | C-060 status 400 (assumption): expected response to have status code 400 but got 200 | 1283 |
| C-064 | … | 200 | 2 / 7 | Fail | C-064 status 400 (assumption): expected response to have status code 400 but got 200 | 1365 |
| C-093 | … | 200 | 2 / 7 | Fail | C-093 status 401 (assumption): expected response to have status code 401 but got 200 | 1447 |
| C-094 | … | 200 | 2 / 7 | Fail | C-094 status 401 (assumption): expected response to have status code 401 but got 200 | 1529 |
| C-095 | … | 200 | 2 / 7 | Fail | C-095 status 401 (assumption): expected response to have status code 401 but got 200 | 1611 |
| C-096 | … | 200 | 2 / 7 | Fail | C-096 status 401 (assumption): expected response to have status code 401 but got 200 | 1693 |
| C-097 | … | 200 | 2 / 7 | Fail | C-097 status 403 (assumption): expected response to have status code 403 but got 200 | 1775 |
| C-120 | … | 200, 400 | 1 / 7 | Fail | C-120 no internal detail: internal detail patterns found: expected [ 'stack-frame line', …(3) ] to deeply equal [] | 1857 |
| C-121 | … | 200 | 2 / 7 | Fail | C-121 status 400 (assumption): expected response to have status code 400 but got 200 | 1939 |
| C-122 | … | 200, 400 | 1 / 7 | Fail | C-122 no internal detail: internal detail patterns found: expected [ 'stack-frame line', …(3) ] to deeply equal [] | 2021 |
| C-123 | … | 200 | 2 / 7 | Fail | C-123 status 400 (assumption): expected response to have status code 400 but got 200 | 2104 |
| C-128 | … | 200 | 2 / 7 | Fail | C-128 status 400 (assumption): expected response to have status code 400 but got 200 | 2183 |
```
(The Requests column, the same 4 D2 request names in every row, is shortened to `…`.)

Counts lines:
```
Cases: 27 executed, 0 passed, 27 failed, 0 without assertions.
Requests without a case ID (setup, helpers): 81, 0 failed.
```

**Console checks:**
- `console.log` has 189 `'X-Student-Id:', '23120046'` lines for 189 requests.
- `FR-15 Setup` ran first in every iteration (l. 7, 88, 170 …), so the folder order also holds when both selected folders are nested in the Pool C folder.
- The bodies sent were checked in `report.json`:
  - C-043: a 256-character name;
  - C-120: 167 bytes, with no closing brace;
  - C-121: an array;
  - C-122: a JSON string;
  - C-123: 0 bytes, still with `Content-Type: application/json`.

### 4. Triage (proposed; the student decides)

No test defect was found, so nothing was fixed and no second run was made.

- **C-037..C-040, C-043, C-047, C-048, C-050..C-057, C-060, C-064, C-128 (18 body rows): candidate product defect.**
  - The PUT gets 200 `{"message":"Product updated"}` and the invalid value is stored. Examples from the read-backs: C-037 `name: null`, C-047 `price: 0`, C-052 `price: "abc"`, C-054 a category id not in the list, C-128 `category_id: true`.
  - Rules broken: [SRS] FR-15 l. 195–197 and decision §1.1 Q21. This is the same pattern as the POST rows of R6.
  - The status test alone (200 against the assumed 400) would only be a specification-gap point.
  - Evidence: `console.log` status / read-back failures at l. 75/84 for C-037, then every 82 lines or so, up to l. 2209/2218 for C-128. The full list is in the evidence `README.md`.
- **C-093..C-097 (auth matrix on PUT): candidate product defect (access control).**
  - With no token, the malformed, the forged, the expired or the user token, the PUT gets 200 and the setup product is renamed.
  - Rules broken: [SRS] FR-12 l. 177–179, SEC-02 and SEC-03. This is the same pattern as the POST and DELETE matrices of R6 and R5.
  - Evidence: l. 1473/1482, 1555/1564, 1637/1646, 1719/1728, 1801/1810.
- **C-120, C-122: candidate product defect (internal detail, [OWASP-API] API8).**
  - The response is 400 with an HTML `SyntaxError` page that holds a stack and absolute paths into `node_modules/body-parser`. The status test and the read-back pass.
  - Evidence: l. 1884, 2049, 2462–2465 and 2477; the response bodies are in `report.json`.
- **C-121, C-123: candidate product defect.**
  - A JSON array or an empty body gets 200 `Product updated`, and the read-back shows every field of the setup product as `null` (ids 29 and 31). The product is wiped, against decision §4 C-121..C-123.
  - Evidence: l. 1965/1974 and 2127/2136.

### 5. Not verified

- `Not verified: the HTML report – the dev-run command of the brief writes cli and json only.`
- `Not verified: the setup product's values other than name after a rejected PUT – the final cases read back only body.name.`
- `Not verified: newman_results.py internals – not opened (outside the brief); the 81 setup requests are listed as "without a case ID", as in earlier batches.`
