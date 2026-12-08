# Sub-agent run – pool C, Requests, batch R5

Brief: [26_requests-R5_brief.md](26_requests-R5_brief.md). Model: claude-opus-5-5. Started 02:55 09/12/2026, finished 03:00 09/12/2026 (from the sub-agent transcript).
Written by `extract_subagent_run.py`: the commands and the report are copied from the transcript, not retyped.

## Tool calls of the sub-agent

1. `Read: /home/hg/source/software-testing/week06/apis/pool-c/agent-runs/26_requests-R5_brief.md`
2. `Bash: cd /home/hg/source/software-testing/week06; wc -l skills/shared-rules.md skills/api-test-automation/SKILL.md postman/COLLECTION_DESIGN.md code-facts.md apis/pool-c/01_generation.md apis/pool-c/02_audi`
3. `Bash: cd /home/hg/source/software-testing/week06; grep -n -E '^(#|\*\*Core rules)' skills/api-test-automation/SKILL.md`
4. `Bash: cd /home/hg/source/software-testing/week06; sed -n 5,95p skills/shared-rules.md; sed -n 114,119p skills/shared-rules.md; echo =====; sed -n 36,43p skills/api-test-automation/SKILL.md; sed -n 58,169p s`
5. `Bash: cd /home/hg/source/software-testing/week06; sed -n 1,323p postman/COLLECTION_DESIGN.md`
6. `Read: /home/hg/.claude/projects/-home-hg-source-software-testing/87a5de8a-ca6c-478c-b71d-78bfc51e9117/tool-results/b9bdzdo1k.txt`
7. `Bash: cd /home/hg/source/software-testing/week06; sed -n 442,455p postman/COLLECTION_DESIGN.md; echo ====; sed -n 898,1381p postman/COLLECTION_DESIGN.md`
8. `Read: /home/hg/.claude/projects/-home-hg-source-software-testing/87a5de8a-ca6c-478c-b71d-78bfc51e9117/tool-results/bfhpq2ipc.txt`
9. `Read: /home/hg/.claude/projects/-home-hg-source-software-testing/87a5de8a-ca6c-478c-b71d-78bfc51e9117/tool-results/bfhpq2ipc.txt`
10. `Bash: cd /home/hg/source/software-testing/week06; cat code-facts.md; cat postman/environments/local.postman_environment.json; ls postman/data postman/probes scripts`
11. `Bash: cd /home/hg/source/software-testing/week06; grep -n '^#' apis/pool-c/01_generation.md`
12. `Bash: cd /home/hg/source/software-testing/week06; sed -n 16,72p apis/pool-c/01_generation.md`
13. `Bash: cd /home/hg/source/software-testing/week06; sed -n 482,517p apis/pool-c/01_generation.md; sed -n 570,651p apis/pool-c/01_generation.md`
14. `Bash: cd /home/hg/source/software-testing/week06; grep -n -E '^\| C-(077|078|079|080|098|099|100|101|102|103|104|105|106|112|113|114) ' apis/pool-c/01_generation.md | cut -c1-12; grep -n -E '^\| (ID|---)' a`
15. `Bash: cd /home/hg/source/software-testing/week06; sed -n '492,495p;588,592p' apis/pool-c/01_generation.md`
16. `Bash: cd /home/hg/source/software-testing/week06; sed -n '615,620p;621,624p;630,632p' apis/pool-c/01_generation.md`
17. `Bash: cd /home/hg/source/software-testing/week06; grep -n '^#' apis/pool-c/02_audit.md; grep -n -E 'C-(077|078|079|080|098|099|100|101|102|103|104|105|106|112|113|114)\b' apis/pool-c/02_audit.md | cut -c1-3`
18. `Bash: cd /home/hg/source/software-testing/week06; sed -n 120p apis/pool-c/02_audit.md; sed -n 1,15p apis/pool-c/02_audit.md; sed -n 145,193p apis/pool-c/02_audit.md | cut -c1-600`
19. `Bash: cd /home/hg/source/software-testing/week06; grep -n -E 'C-(077|078|079|080|098|099|100|101|102|103|104|105|106|112|113|114)\b' apis/pool-c/03_extension.md | cut -c1-300; sed -n 85,100p eshop-sut/api_s`
20. `Bash: cd /home/hg/source/software-testing/week06; python3 scripts/collection_pool.py 2>&1 | head -20; python3 - <<'EOF'`
21. `Bash: mkdir -p /tmp/claude-1000/s/535116457231/scratchpad/pool-c; cd /home/hg/source/software-testing/week06; python3 - <<'EOF'`
22. `Bash: cd /home/hg/source/software-testing/week06; python3 - <<'EOF'`
23. `Bash: cd /home/hg/source/software-testing/week06; python3 - <<'EOF'`
24. `Bash: cd /home/hg/source/software-testing/week06; python3 - <<'EOF'`
25. `Bash: cd /home/hg/source/software-testing/week06; python3 -c "`
26. `Bash: mkdir -p /tmp/claude-1000/s/535116457231/scratchpad/pool-c/tools; cat > /tmp/claude-1000/s/535116457231/scratchpad/pool-c/tools/build_r5.py <<'PYEOF'`
27. `Bash: cd /tmp/claude-1000/s/535116457231/scratchpad/pool-c/tools; python3 - <<'EOF'`
28. `Bash: cd /tmp/claude-1000/s/535116457231/scratchpad/pool-c; python3 - <<'EOF'`
29. `Bash: cd /home/hg/source/software-testing/week06; python3 - <<'EOF'`
30. `Bash: cd /home/hg/source/software-testing/week06; python3 -c "`
31. `Bash: cd /home/hg/source/software-testing/week06; TS=$(date +%Y%m%d-%H%M); E=evidence/runs/${TS}_dev-pool-c-R5-injection; echo $E; scripts/with_backend.sh -- \`
32. `Bash: cd /home/hg/source/software-testing/week06; E=evidence/runs/20261209-0258_dev-pool-c-R5-injection; ls $E; python3 skills/api-test-automation/scripts/newman_results.py $E/report.json --console $E/conso`
33. `Bash: cd /home/hg/source/software-testing/week06; E=evidence/runs/20261209-0258_dev-pool-c-R5-injection; sed -n 1,20p $E/console.log | cut -c1-200; echo ...; sed -n 112,172p $E/console.log | cut -c1-220`
34. `Bash: cd /home/hg/source/software-testing/week06; E=evidence/runs/20261209-0258_dev-pool-c-R5-injection; sed -n 236,330p $E/console.log | grep -v -E '^\s*$|┌|└' | cut -c1-200; python3 - <<'EOF'`
35. `Bash: cd /home/hg/source/software-testing/week06; TS=$(date +%Y%m%d-%H%M); E=evidence/runs/${TS}_dev-pool-c-R5-delete; echo $E; scripts/with_backend.sh -- \`
36. `Bash: cd /home/hg/source/software-testing/week06; python3 - <<'EOF'`
37. `Bash: cd /home/hg/source/software-testing/week06; python3 - <<'EOF'`
38. `Bash: cd /home/hg/source/software-testing/week06; cat evidence/runs/20261209-0258_dev-pool-c-R5-injection/README.md; grep -n -E 'C-0(77|98)|C-1(02|13|14)' evidence/runs/20261209-0259_dev-pool-c-R5-delete/co`
39. `Bash: cd /home/hg/source/software-testing/week06; E=evidence/runs/20261209-0259_dev-pool-c-R5-delete/console.log; for id in 077 078 079 080 098 099 100 101 102; do echo "C-$id: $(grep -n -E "^  (DELETE http`
40. `Bash: cd /home/hg/source/software-testing/week06; E=evidence/runs/20261209-0259_dev-pool-c-R5-delete/console.log; grep -n -E '^  [0-9]+\. ' $E | sed -n 10,20p | cut -c1-80; grep -n '❏' $E | sed -n 1,6p`
41. `Bash: cd /home/hg/source/software-testing/week06; E=evidence/runs/20261209-0259_dev-pool-c-R5-delete/console.log; grep -n -E '(C-10[012]) (status|read-back)' $E | grep -v '✓' | cut -c1-90 | head`
42. `Bash: cd /home/hg/source/software-testing/week06; python3 - <<'EOF'`
43. `Bash: cd /home/hg/source/software-testing/week06; E=evidence/runs/20261209-0258_dev-pool-c-R5-injection/console.log; grep -n -E 'C-11[34] (read-back|no internal|status)|^↳ C-11[34] (read|PUT|DEL)|C-105 read`
44. `Bash: cd /home/hg/source/software-testing/week06; p=evidence/runs/20261209-0258_dev-pool-c-R5-injection/README.md; sed -i -e 's/'console.log' l. 154–160 (read-back 1, 'GET \/api\/products\/10')/'console.log`
45. `Bash: cd /home/hg/source/software-testing/week06; git status --short | head -20; ls evidence/runs | grep R5`

## Final report (verbatim)

---

## Pool C batch R5: report

I wrote and dev-ran both parts of R5: the injection folder (7 cases) and the DELETE data folder D3 (9 rows). Both runs used the briefed commands and exited 1 on failed assertions. Nothing was committed or staged.

**Main finding.** `DELETE /api/products/:id` deleted the setup product for all 5 auth rows: no token (C-098), `not-a-jwt` (C-099), forged token (C-100), expired admin token (C-101) and the non-admin user token (C-102). Each got `200 {"message":"Product deleted"}`, and the read-back then found nothing (`[]`). In every row the new precondition test passed, so the credential sent was the one the row asks for. I checked the sent tokens in `report.json`: C-100 has payload `{"id":2,"role":"admin"}` with the user's signature, C-101 has the admin payload with a past `exp`, C-102 has `role` `user`, and none of them is the admin token. These are strong candidate product defects. This was not checked against `server.js`, because the brief excluded the code.

### 1. Files
**Opened:**
- `skills/shared-rules.md` §1, §2, §3 (last bullet)
- `skills/api-test-automation/SKILL.md` (the sections named in the brief)
- `postman/COLLECTION_DESIGN.md`: header, §1–§8, "Pre-run results (08/12/2026)", §9.11 and all of §10. Printing to §9.11 also showed its table rows for pool B's R1–R4.
- `CLAUDE.md` (loaded)
- `code-facts.md`
- `postman/environments/local.postman_environment.json`
- `postman/probes/pool-c_prerun.postman_collection.json` (P2b and P6 printed in full, the rest by name)
- `postman/probes/pool-a_prerun.postman_collection.json` (request names only)
- The collection: collection-level script and the pool C folder and `c…` variables only. Other pools' folders were not printed.
- `apis/pool-c/01_generation.md` (`## 0`, and the rows C-077..C-080, C-098..C-106, C-112..C-114)
- `apis/pool-c/02_audit.md` (§1 header and rows, §2)
- `apis/pool-c/03_extension.md` (grep only: it has none of these case IDs)
- `eshop-sut/api_specification.md` §3.3
- `newman_results.py` and `with_backend.sh`: run only, not read. `collection_pool.py`: its usage text only.

**Written:**
- `/home/hg/source/software-testing/week06/postman/data/fr15_delete_rejections.json`
- the collection, only through `collection_pool.py put c`
- `/tmp/claude-1000/s/535116457231/scratchpad/pool-c/fragment.json` and `current.json`, plus the builder `/tmp/claude-1000/s/535116457231/scratchpad/pool-c/tools/build_r5.py`
- the two evidence folders, with their `results.md` and README `## Results` sections

The earlier sub-folders, requests and variables are byte-identical (checked by script before `put`). No `FR-15 Setup` change was needed.

### 2. Requests and data rows added
**`FR-15 Main › FR-15 Security – injection (last)`** is the last sub-folder of Main (order 9). Cases that only insert run first, as §10.1 says:
- **C-103:** POST, then `read-back` on the full list (some name with `' OR '1'='1' --`, some description).
- **C-112:** POST, then `read-back` by search (some name, some imageUrl `…?q=' OR 1=1 --`).
- **C-104:** `setup create`, POST, `read-back 1` by search on `<name>` (name, description with `'; DROP TABLE products; --`), `read-back 2` by search on the setup name.
- **C-105:** `setup create`, `find id`, `create 2`, `find id 2`, PUT, `read-back 1` and `read-back 2` by id (name and price on each).
- **C-106:** `setup create`, `find id`, PUT, `read-back` by id (description, name).
- **C-113:** two setup products with both ids, PUT on `{{cSetupId}}%20OR%201=1` (status 400 (assumption), no internal detail), `read-back 1`, `read-back 2` by id, `read-back 3` on the full list (none with the name sent).
- **C-114:** `setup create`, `find id`, `create 2`, DELETE on `{{cSetupId}}%20OR%201=1` (400 (assumption), no internal detail), `read-back 1` and `read-back 2` by search.

How these requests are written:
- The first request of each case unsets the stale variables.
- Precondition tests are `<ID> precondition: …`.
- Every read-back test ends with `(assumption)`. Success statuses are `2xx` with no suffix.
- The `no internal detail` pattern list is copied verbatim from the C-071 request.

**`FR-15 DELETE rejections (data-driven)`** sits directly after `FR-15 Main` (order 12; D1 and D2 will go before it). It has four requests: `setup create`, `setup find id`, `case request` and `read-back`. All test names start with the row's `caseId`.
- The case request sends `DELETE /api/products/{{cPathId}}`, with `<SETUP_ID>` replaced by the setup id.
- It sets `Authorization` from the `auth` column, with none for `none`, and throws on an unknown value.
- Its tests are a precondition that the `Authorization` sent matches the `auth` column (written without an `if`), the status `(assumption)`, and `no internal detail`.
- The read-back checks `some body[*].name == "HW06-C <ID> setup <run id>" (assumption)`.

Data rows (all with `statusAssumption` true):

| Row | auth | path id | Expected status |
| --- | --- | --- | --- |
| C-077 | admin | `0` | 400 |
| C-078 | admin | `1.5` | 400 |
| C-079 | admin | `abc` | 400 |
| C-080 | admin | `999999999` | 404 |
| C-098 | none | `<SETUP_ID>` | 401 |
| C-099 | malformed | `<SETUP_ID>` | 401 |
| C-100 | forged | `<SETUP_ID>` | 401 |
| C-101 | expired | `<SETUP_ID>` | 401 |
| C-102 | user | `<SETUP_ID>` | 403 |

I added one precondition test that the design did not list: `<ID> precondition: Authorization sent as the auth column says`. It keeps an empty token variable from testing the malformed class by mistake.

**Static check:** the collection parses after `put`, and the pool C folder equals the fragment. `node --check` passes on all 41 scripts. Every case ID in scope has its requests or data row. `FR-15 Setup` is the first sub-folder. No check sits inside an `if`, and no test is always true.

### 3. Run evidence (raw output)
**`evidence/runs/20261209-0258_dev-pool-c-R5-injection/`**, exit code 1. 36 requests and 36 `X-Student-Id:` lines; `FR-15 Setup` ran first (console.log l. 5–43).
```
Run of `HW06 EShop API` started 2026-12-09T02:58:53+07:00: 1 iteration(s), 36 request(s), 47 assertion(s), 3 failed.
| C-105 | C-105 setup create<br>C-105 setup find id<br>C-105 setup create 2<br>C-105 setup find id 2<br>C-105 PUT SQL metacharacters in name, other product unchanged<br>C-105 read-back 1<br>C-105 read-back 2 | 200 | 1 / 9 | Fail | C-105 read-back: GET /api/products/:id → body.price == 100000 (assumption): expected '100000' to deeply equal 100000 | 112 |
| C-113 | C-113 setup create<br>C-113 setup find id<br>C-113 setup create 2<br>C-113 setup find id 2<br>C-113 PUT path id <setup id> OR 1=1<br>C-113 read-back 1<br>C-113 read-back 2<br>C-113 read-back 3 | 200 | 1 / 9 | Fail | C-113 status 400 (assumption): expected response to have status code 400 but got 200 | 206 |
| C-114 | C-114 setup create<br>C-114 setup find id<br>C-114 setup create 2<br>C-114 DELETE path id <setup id> OR 1=1<br>C-114 read-back 1<br>C-114 read-back 2 | 200 | 1 / 7 | Fail | C-114 status 400 (assumption): expected response to have status code 400 but got 200 | 273 |
Cases: 7 executed, 4 passed, 3 failed, 0 without assertions.
Requests without a case ID (setup, helpers): 3, 0 failed.
```

**`evidence/runs/20261209-0259_dev-pool-c-R5-delete/`**, exit code 1. 9 iterations, 63 requests and 63 `X-Student-Id:` lines; `FR-15 Setup` ran first in every iteration (console.log l. 7, 84, 161, …).
```
Run of `HW06 EShop API` started 2026-12-09T02:59:15+07:00: 9 iteration(s), 63 request(s), 108 assertion(s), 14 failed.
| C-077 | … | 200 | 1 / 6 | Fail | C-077 status 400 (assumption): expected response to have status code 400 but got 200 | 50 |
| C-078 | … | 200 | 1 / 6 | Fail | C-078 status 400 (assumption): expected response to have status code 400 but got 200 | 127 |
| C-079 | … | 200 | 1 / 6 | Fail | C-079 status 400 (assumption): expected response to have status code 400 but got 200 | 204 |
| C-080 | … | 200 | 1 / 6 | Fail | C-080 status 404 (assumption): expected response to have status code 404 but got 200 | 281 |
| C-098 | … | 200 | 2 / 6 | Fail | C-098 status 401 (assumption): expected response to have status code 401 but got 200 | 358 |
| C-099 | … | 200 | 2 / 6 | Fail | C-099 status 401 (assumption): expected response to have status code 401 but got 200 | 435 |
| C-100 | … | 200 | 2 / 6 | Fail | C-100 status 401 (assumption): expected response to have status code 401 but got 200 | 512 |
| C-101 | … | 200 | 2 / 6 | Fail | C-101 status 401 (assumption): expected response to have status code 401 but got 200 | 589 |
| C-102 | … | 200 | 2 / 6 | Fail | C-102 status 403 (assumption): expected response to have status code 403 but got 200 | 666 |
Cases: 9 executed, 0 passed, 9 failed, 0 without assertions.
Requests without a case ID (setup, helpers): 27, 0 failed.
```
The "…" stands for the same four request names in every row: `FR-15 DELETE rejections setup create`, `setup find id`, `case request` and `read-back`.

### 4. Triage (proposed; the verdicts are the student's)
- **C-098, C-099, C-100, C-101, C-102: candidate product defects.** The DELETE went through without a valid admin token: no token, malformed, forged, expired, and non-admin. Each got `200 {"message":"Product deleted"}`, and the read-back then returned `[]` (console.log l. 373–388, 450–465, 527–542, 604–619, 681–696). This goes against [SRS] FR-12 l. 177–179, SEC-02 and SEC-03. The read-back failure does not depend on the assumed status code. The requests match the final cases.
- **C-077, C-078, C-079, C-080: specification-gap findings.** Each got `200 {"message":"Product deleted"}` where 400 or 404 is assumed. `no internal detail` and the read-back pass, so the setup product was not deleted (l. 65–80, 142–147, 219–224, 296–301).
- **C-113, C-114: specification-gap findings.** Path `<id>%20OR%201=1` got 200 ("Product updated" / "Product deleted"), but every read-back passes, so no product was changed or deleted (injection console.log l. 240–271, 298–323). The student may want to judge the success message on a call that did nothing.
- **C-105: candidate product defect.** The even-id price comes back as a string: `'100000'` for id 10 in read-back 1 (l. 154–161). This is the same issue as batch R2 (`code-facts.md`, `server.js` l. 163). Read-back 2 (id 11) passes name and price, so the injection did not reprice the other product.
- **Test defects:** none, so no fix rounds and no reruns. **Environment:** none.

### 5. Not verified
- Not verified: why the backend accepts DELETE without a token, or with a bad or non-admin one – the code is outside this brief. The evidence is each row's read-back plus the tokens in `report.json`.
- Not verified: why the path `<id> OR 1=1` gets 200 – the code was not opened.
- Not verified: how `newman_results.py` handles the setup tests in a `--id-from assertion` run – it listed them as "Requests without a case ID: 27, 0 failed", but its source was not opened.
- Not verified: the CI group skip on D3 rows – left for the CI step.
- Not verified: the official runs – these were agent dev runs only.

### For the orchestrator
- The 5 auth-matrix DELETE results are the most serious finding of pool C so far: a missing access-control check on DELETE, which the code could confirm in the triage step.
- C-113 and C-114 show the same "200 with a success message but no change" pattern as the R3 spec-gap rows.
- Nothing needs to change in the collection-level scripts, the environment or `COLLECTION_DESIGN.md`.
