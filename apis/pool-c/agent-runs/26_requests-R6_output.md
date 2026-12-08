# Sub-agent run – pool C, Requests, batch R6

Brief: [26_requests-R6_brief.md](26_requests-R6_brief.md). Model: claude-opus-5-5. Started 03:01 09/12/2026, finished 03:05 09/12/2026 (from the sub-agent transcript).
Written by `extract_subagent_run.py`: the commands and the report are copied from the transcript, not retyped.

## Tool calls of the sub-agent

1. `Read: /home/hg/source/software-testing/week06/apis/pool-c/agent-runs/26_requests-R6_brief.md`
2. `Bash: cd /home/hg/source/software-testing/week06; grep -n '^#' skills/shared-rules.md; wc -l skills/shared-rules.md skills/api-test-automation/SKILL.md postman/COLLECTION_DESIGN.md code-facts.md apis/pool-c`
3. `Bash: cd /home/hg/source/software-testing/week06; sed -n 1,95p skills/shared-rules.md; sed -n 114,119p skills/shared-rules.md`
4. `Bash: cd /home/hg/source/software-testing/week06; cat skills/api-test-automation/SKILL.md`
5. `Bash: cd /home/hg/source/software-testing/week06; grep -n '^#' postman/COLLECTION_DESIGN.md`
6. `Read: /home/hg/source/software-testing/week06/postman/COLLECTION_DESIGN.md`
7. `Bash: cd /home/hg/source/software-testing/week06; sed -n 898,1385p postman/COLLECTION_DESIGN.md`
8. `Read: /home/hg/.claude/projects/-home-hg-source-software-testing/87a5de8a-ca6c-478c-b71d-78bfc51e9117/tool-results/balrg1qnq.txt`
9. `Read: /home/hg/.claude/projects/-home-hg-source-software-testing/87a5de8a-ca6c-478c-b71d-78bfc51e9117/tool-results/balrg1qnq.txt`
10. `Bash: cd /home/hg/source/software-testing/week06; cat code-facts.md; cat postman/environments/local.postman_environment.json`
11. `Bash: cd /home/hg/source/software-testing/week06; python3 -c "`
12. `Bash: cd /home/hg/source/software-testing/week06; python3 -c "`
13. `Bash: cd /home/hg/source/software-testing/week06; python3 -c "`
14. `Bash: cd /home/hg/source/software-testing/week06; head -c 1500 postman/data/fr15_delete_rejections.json; echo; ls postman/data/; sed -n 1,80p apis/pool-c/01_generation.md`
15. `Bash: cd /home/hg/source/software-testing/week06; for id in 002 003 004 005 006 009 013 014 016 017 018 019 020 021 022 023 024 025 034 088 089 090 091 092 115 116 117; do grep -n "^| C-$id " apis/pool-c/01`
16. `Bash: cd /home/hg/source/software-testing/week06; grep -n '^#' apis/pool-c/02_audit.md; grep -nE 'C-0(0[2-69]|1[3-9]|2[0-5]|34|8[89]|9[0-2])\b|C-11[5-7]|C-127|C-130' apis/pool-c/02_audit.md | cut -c1-600`
17. `Bash: cd /home/hg/source/software-testing/week06; sed -n 110p apis/pool-c/02_audit.md; sed -n 1,15p apis/pool-c/02_audit.md; sed -n 145,193p apis/pool-c/02_audit.md`
18. `Bash: cd /home/hg/source/software-testing/week06; cat apis/pool-c/03_extension.md`
19. `Bash: cd /home/hg/source/software-testing/week06; python3 -c "`
20. `Bash: cd /home/hg/source/software-testing/week06; python3 -c "`
21. `Bash: mkdir -p /tmp/claude-1000/s/535116457231/scratchpad/pool-c; cd /home/hg/source/software-testing/week06; python3 scripts/collection_pool.py --help 2>&1 | head -20; git status --short | head -20; git lo`
22. `Write: /tmp/claude-1000/s/535116457231/scratchpad/pool-c/build_r6.py`
23. `Bash: cd /home/hg/source/software-testing/week06; python3 /tmp/claude-1000/s/535116457231/scratchpad/pool-c/build_r6.py "$PWD" /tmp/claude-1000/s/535116457231/scratchpad/pool-c/fragment.json && cat postman/`
24. `Bash: cd /home/hg/source/software-testing/week06; python3 - <<'EOF'`
25. `Bash: cd /home/hg/source/software-testing/week06; python3 scripts/collection_pool.py put c /tmp/claude-1000/s/535116457231/scratchpad/pool-c/fragment.json && python3 scripts/collection_pool.py show c && git`
26. `Bash: cd /home/hg/source/software-testing/week06; git diff -U0 postman/HW06_EShop_API.postman_collection.json | grep '^@@'; python3 -c "`
27. `Bash: cd /home/hg/source/software-testing/week06; R=evidence/runs/20261209-0303_dev-pool-c-R6; scripts/with_backend.sh -- \`
28. `Bash: cd /home/hg/source/software-testing/week06; R=evidence/runs/20261209-0303_dev-pool-c-R6; python3 skills/api-test-automation/scripts/newman_results.py $R/report.json --console $R/console.log --id-from `
29. `Bash: cd /home/hg/source/software-testing/week06; R=evidence/runs/20261209-0303_dev-pool-c-R6; python3 - <<EOF`
30. `Bash: cd /home/hg/source/software-testing/week06; R=evidence/runs/20261209-0303_dev-pool-c-R6; grep -c 'X-Student-Id:' $R/console.log; grep -n 'X-Student-Id:' $R/console.log | head -6; grep -n 'C-088\|C-116`
31. `Bash: cd /home/hg/source/software-testing/week06; R=evidence/runs/20261209-0303_dev-pool-c-R6; sed -n 1,9p $R/console.log; grep -nE '^ *[0-9]+\. C-' $R/console.log | head -60; grep -n -A3 '┌\|executed\|fail`
32. `Bash: cd /home/hg/source/software-testing/week06; R=evidence/runs/20261209-0303_dev-pool-c-R6; grep -c '❏ Pool C – FR-15 Product management / FR-15 Setup' $R/console.log; grep -c '❏ Pool C – FR-15 Product m`
33. `Bash: cd /home/hg/source/software-testing/week06; R=evidence/runs/20261209-0303_dev-pool-c-R6; python3 - "$R/README.md" <<'EOF'`
34. `Bash: cd /home/hg/source/software-testing/week06; git status --short`

## Final report (verbatim)

---

## Report: pool C, batch R6 (D1, `FR-15 POST rejections (data-driven)`)

I wrote all 29 D1 rows and ran one dev run. All 29 cases failed. In every row the request matches the final case and the system answers differently, so none is a test defect and no fix round was needed. Nothing was committed or staged.

### 1. Files opened and files written

**Opened (only what the brief allows):**
- `skills/shared-rules.md`: §1, §2 and the last bullet of §3.
- `skills/api-test-automation/SKILL.md`.
- `postman/COLLECTION_DESIGN.md`: header, §1–§8, "Pre-run results", §9.11 and all of §10.
- `CLAUDE.md` (it was loaded into context).
- `code-facts.md` and `postman/environments/local.postman_environment.json`.
- `postman/probes/pool-c_prerun.postman_collection.json` (printed the start and the P2b / P7 items).
- `postman/HW06_EShop_API.postman_collection.json`: printed by script, only the collection-level scripts, the pool C folder (`FR-15 Setup`, the D3 folder, C-001 / C-008 / C-029) and the `c…` variables.
- `apis/pool-c/01_generation.md` (`## 0` and the rows of the D1 IDs), `apis/pool-c/02_audit.md` (§1 header, the rows of the D1 IDs including the C-091 correction, §2) and `apis/pool-c/03_extension.md`.

I did not open `postman/probes/pool-a_prerun.postman_collection.json` or the test basis. The six `no internal detail` patterns were copied by script from the D3 request of the pool's own earlier batch (the pool A list, §9.11).

**Written:**
- `/home/hg/source/software-testing/week06/postman/data/fr15_post_rejections.json` (new, 29 rows).
- `/tmp/claude-1000/s/535116457231/scratchpad/pool-c/fragment.json` and the script that builds it, `/tmp/claude-1000/s/535116457231/scratchpad/pool-c/build_r6.py`.
- The collection, changed only through `python3 scripts/collection_pool.py put c …`. `git diff` shows one hunk of +124 lines and no deletions; the earlier sub-folders, requests and variables are unchanged.
- `/home/hg/source/software-testing/week06/evidence/runs/20261209-0303_dev-pool-c-R6/`: the wrapper's files, plus `results.md` and the `## Results` section of `README.md`.

### 2. Requests and data rows added

**New sub-folder `FR-15 POST rejections (data-driven)`:**
- It sits between `FR-15 Main` and `FR-15 DELETE rejections (data-driven)`, which is order 10 of the design. `FR-15 Setup` is still the first sub-folder.
- **`FR-15 POST rejections case request`** (`POST {{baseUrl}}/api/products`, `Content-Type: application/json`, raw body `{{cBody}}`).
  - Pre-request: clears the stale `c…` values, builds `cBody` from the row's template, and sets `Authorization` from the `auth` column (no header for `none`).
  - Tests:
    - `<ID> precondition: body markers resolved (…), <NAME_256> rule gives 256 characters`;
    - `<ID> precondition: Authorization sent as the auth column says (<auth>)`, the same check the orchestrator kept in D3;
    - `<ID> status <code> (assumption)`;
    - `<ID> no internal detail`, with the six pool A patterns copied verbatim.
- **`FR-15 POST rejections read-back`** (`GET /api/products`, no token). Its one test is `<ID> read-back: GET /api/products → none body[*].description == "HW06-C <ID> desc <run id>" (assumption)`: first it expects an array, then it checks that no item has the description sent.

**Data rows** (columns `caseId`, `title`, `auth`, `body`, `readBackDescription`, `expectedStatus`, `statusAssumption`, one row per case):
- **Body rejections, status 400, auth `admin`:** C-002, C-003, C-004, C-005, C-006, C-009 (`<NAME_256>`), C-013, C-014, C-016, C-017, C-018, C-019, C-020, C-021 (`<CATEGORY_NOT_IN_LIST>`), C-022, C-023, C-024, C-025 (`"<CATEGORY_ID>"`), C-034.
- **POST auth matrix:** C-088 `none`, C-089 `malformed`, C-090 `forged`, C-091 `expired` (all 401) and C-092 `user` (403).
- **Error-handling bodies, status 400:** C-115 (closing brace left out), C-116 (JSON array), C-117 (double-encoded string).
- **Student's cases, status 400:** C-127 and C-130.

**Static check:**
- A script compared each row with its final case and found 0 mismatches out of 29. It compared the body against the Request data, plus the status, the auth, the Expected assertions and the `[ASSUMPTION]` status flag. C-091's audit correction changes only its Preconditions and Flag.
- The collection parses after `put`, and `collection_pool.py show c` lists the folders in the right order.
- No test is always true, and no check is skipped by an `if`. The `if` that sets the header is followed by a precondition test that checks the header actually sent.

### 3. Run evidence (raw output)

The run went through `scripts/with_backend.sh` with the brief's command, into `evidence/runs/20261209-0303_dev-pool-c-R6/`. `exit_code.txt` says **1**.

- `FR-15 Setup` ran first in each of the 29 iterations (`console.log` l. 7, 43, 71, 107 …).
- There are 145 `X-Student-Id:` lines for 145 requests.

From `results.md`, verbatim. The run line:
```
Run of `HW06 EShop API` started 2026-12-09T03:03:51+07:00: 29 iteration(s), 145 request(s), 319 assertion(s), 55 failed.
```
Failed rows (all 29 failed; the Requests column is the same for every row, `FR-15 POST rejections case request<br>FR-15 POST rejections read-back`):
```
| C-002 | … | 200 | 2 / 5 | Fail | C-002 status 400 (assumption): expected response to have status code 400 but got 200 | 49 |
| C-003 | … | 200 | 2 / 5 | Fail | C-003 status 400 (assumption): expected response to have status code 400 but got 200 | 113 |
| C-004 | … | 200 | 2 / 5 | Fail | C-004 status 400 (assumption): expected response to have status code 400 but got 200 | 177 |
| C-005 | … | 200 | 2 / 5 | Fail | C-005 status 400 (assumption): expected response to have status code 400 but got 200 | 242 |
| C-006 | … | 200 | 2 / 5 | Fail | C-006 status 400 (assumption): expected response to have status code 400 but got 200 | 307 |
| C-009 | … | 200 | 2 / 5 | Fail | C-009 status 400 (assumption): expected response to have status code 400 but got 200 | 372 |
| C-013 | … | 200 | 2 / 5 | Fail | C-013 status 400 (assumption): expected response to have status code 400 but got 200 | 441 |
| C-014 | … | 200 | 2 / 5 | Fail | C-014 status 400 (assumption): expected response to have status code 400 but got 200 | 506 |
| C-016 | … | 200 | 2 / 5 | Fail | C-016 status 400 (assumption): expected response to have status code 400 but got 200 | 571 |
| C-017 | … | 200 | 2 / 5 | Fail | C-017 status 400 (assumption): expected response to have status code 400 but got 200 | 635 |
| C-018 | … | 200 | 2 / 5 | Fail | C-018 status 400 (assumption): expected response to have status code 400 but got 200 | 700 |
| C-019 | … | 200 | 2 / 5 | Fail | C-019 status 400 (assumption): expected response to have status code 400 but got 200 | 765 |
| C-020 | … | 200 | 2 / 5 | Fail | C-020 status 400 (assumption): expected response to have status code 400 but got 200 | 830 |
| C-021 | … | 200 | 2 / 5 | Fail | C-021 status 400 (assumption): expected response to have status code 400 but got 200 | 895 |
| C-022 | … | 200 | 2 / 5 | Fail | C-022 status 400 (assumption): expected response to have status code 400 but got 200 | 960 |
| C-023 | … | 200 | 2 / 5 | Fail | C-023 status 400 (assumption): expected response to have status code 400 but got 200 | 1025 |
| C-024 | … | 200 | 2 / 5 | Fail | C-024 status 400 (assumption): expected response to have status code 400 but got 200 | 1090 |
| C-025 | … | 200 | 2 / 5 | Fail | C-025 status 400 (assumption): expected response to have status code 400 but got 200 | 1155 |
| C-034 | … | 200 | 2 / 5 | Fail | C-034 status 400 (assumption): expected response to have status code 400 but got 200 | 1220 |
| C-088 | … | 200 | 2 / 5 | Fail | C-088 status 401 (assumption): expected response to have status code 401 but got 200 | 1285 |
| C-089 | … | 200 | 2 / 5 | Fail | C-089 status 401 (assumption): expected response to have status code 401 but got 200 | 1350 |
| C-090 | … | 200 | 2 / 5 | Fail | C-090 status 401 (assumption): expected response to have status code 401 but got 200 | 1415 |
| C-091 | … | 200 | 2 / 5 | Fail | C-091 status 401 (assumption): expected response to have status code 401 but got 200 | 1480 |
| C-092 | … | 200 | 2 / 5 | Fail | C-092 status 403 (assumption): expected response to have status code 403 but got 200 | 1545 |
| C-115 | … | 400, 200 | 1 / 5 | Fail | C-115 no internal detail: internal detail patterns found: expected [ 'stack-frame line', …(3) ] to deeply equal [] | 1610 |
| C-116 | … | 200 | 1 / 5 | Fail | C-116 status 400 (assumption): expected response to have status code 400 but got 200 | 1675 |
| C-117 | … | 400, 200 | 1 / 5 | Fail | C-117 no internal detail: internal detail patterns found: expected [ 'stack-frame line', …(3) ] to deeply equal [] | 1740 |
| C-127 | … | 200 | 2 / 5 | Fail | C-127 status 400 (assumption): expected response to have status code 400 but got 200 | 1806 |
| C-130 | … | 200 | 2 / 5 | Fail | C-130 status 400 (assumption): expected response to have status code 400 but got 200 | 1871 |
```
Counts lines:
```
Cases: 29 executed, 0 passed, 29 failed, 0 without assertions.
Requests without a case ID (setup, helpers): 87, 0 failed.
```

### 4. Triage (proposed; the verdicts are the student's)

Every precondition test passed. In every row the request and assertions match the final case. **No test defects and no environment failures, so no fix round.** Responses and lists are from `report.json`; line numbers are `console.log` failure lines.

- **21 body rows, candidate product defect.** C-002..C-006, C-009, C-013, C-014, C-016..C-025, C-034, C-127, C-130 (l. 58/67 … 1881/1890).
  - Each gets 200 `{"message":"Product created","id":n}`, and the read-back finds the stored product.
  - The stored values are the invalid ones sent:
    - `name` null, `"12345"`, `""`, `"   "` or 256 characters;
    - `price` 0, -100000, null, `""`, `"abc"`, or `1` from `true`;
    - `category_id` 1003 (not in the list), null or `""`;
    - `imageUrl` `"12345"`, or `"1"` from `true`.
  - This breaks [SRS] FR-15 l. 195–197 and [API] §3.3. The read-back failure does not depend on the assumed code. The 200 against the assumed 400 is also a specification-gap point.
- **C-088..C-092, candidate product defect (access control).** With no token, `Bearer not-a-jwt`, the forged, the expired or the user token, the POST answers 200 and creates the product (ids 25–29; l. 1295–1564). This breaks [SRS] FR-12 l. 177–179, SEC-02 and SEC-03, the same finding as the DELETE matrix of batch R5.
- **C-115 and C-117, candidate product defect (internal detail).** The status 400 and the read-back pass. The response is an HTML `SyntaxError` page with a body-parser stack and absolute paths under `node_modules` (l. 1621, 1752). This is the same as pool B's B-008 / B-039.
- **C-116, candidate product defect plus a specification-gap point.** It gets 200 `Product created`, id 30 (l. 1685). The read-back passes because no product has the description sent. But the list now holds a row id 30 with every field null: a product with none of the required fields was created.

### 5. Not verified

- `Not verified: the stored-row values beyond what the read-back list in report.json shows – no extra request was sent.`

### Choices made by me, outside the design

- **Body-marker precondition test** in the case request, with the same idea as the D3 auth precondition the orchestrator kept. It checks that every marker has a value and that none is left in the body. It exists so that an empty `cCategoryId` cannot turn a row into an invalid-JSON case.
- **The `<NAME_256>` length guard runs for every row**, so it is never conditional. That puts the name "…, <NAME_256> rule gives 256 characters" on all 29 rows, including the 28 that do not use the marker.
