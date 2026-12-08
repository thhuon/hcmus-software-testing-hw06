# Sub-agent run – pool C, Requests, batch R4

Brief: [26_requests-R4_brief.md](26_requests-R4_brief.md). Model: claude-opus-5-5. Started 02:50 09/12/2026, finished 02:54 09/12/2026 (from the sub-agent transcript).
Written by `extract_subagent_run.py`: the commands and the report are copied from the transcript, not retyped.

## Tool calls of the sub-agent

1. `Read: /home/hg/source/software-testing/week06/apis/pool-c/agent-runs/26_requests-R4_brief.md`
2. `Bash: wc -l skills/shared-rules.md skills/api-test-automation/SKILL.md postman/COLLECTION_DESIGN.md code-facts.md apis/pool-c/01_generation.md apis/pool-c/02_audit.md apis/pool-c/03_extension.md && grep -n `
3. `Bash: sed -n 1,95p skills/shared-rules.md && sed -n 96,119p skills/shared-rules.md | tail -8`
4. `Bash: sed -n 30,170p skills/api-test-automation/SKILL.md`
5. `Bash: sed -n 1,455p postman/COLLECTION_DESIGN.md`
6. `Read: /home/hg/.claude/projects/-home-hg-source-software-testing/87a5de8a-ca6c-478c-b71d-78bfc51e9117/tool-results/b7a2csk9x.txt`
7. `Bash: sed -n 898,1378p postman/COLLECTION_DESIGN.md`
8. `Bash: sed -n 898,908p postman/COLLECTION_DESIGN.md | cut -c1-3000; echo ======; sed -n 910,1110p postman/COLLECTION_DESIGN.md`
9. `Bash: sed -n 1110,1378p postman/COLLECTION_DESIGN.md`
10. `Read: /home/hg/.claude/projects/-home-hg-source-software-testing/87a5de8a-ca6c-478c-b71d-78bfc51e9117/tool-results/bkkpwfvtc.txt`
11. `Bash: cat code-facts.md && echo ===== && cat postman/environments/local.postman_environment.json`
12. `Bash: python3 - <<'EOF'`
13. `Bash: python3 - <<'EOF'`
14. `Bash: python3 - <<'EOF'`
15. `Bash: python3 - <<'EOF'`
16. `Bash: python3 - <<'EOF'`
17. `Bash: python3 - <<'EOF'`
18. `Bash: grep -n '^#' apis/pool-c/01_generation.md | head -60`
19. `Bash: sed -n 16,72p apis/pool-c/01_generation.md`
20. `Bash: sed -n 615,670p apis/pool-c/01_generation.md`
21. `Bash: grep -n '^| C-1\(0[7-9]\|1[01]\|18\|19\|24\) ' apis/pool-c/01_generation.md | cut -d: -f1 | while read l; do sed -n "${l}p" apis/pool-c/01_generation.md; echo; done`
22. `Bash: grep -n '^#' apis/pool-c/02_audit.md; grep -n 'C-10[7-9]\|C-11[01]\|C-118\|C-119\|C-124' apis/pool-c/02_audit.md | cut -c1-400`
23. `Bash: sed -n 1,30p apis/pool-c/02_audit.md; for l in 126 127 128 129 130 137 138 143; do sed -n "${l}p" apis/pool-c/02_audit.md; echo; done; sed -n 145,193p apis/pool-c/02_audit.md`
24. `Bash: cat apis/pool-c/03_extension.md`
25. `Bash: sed -n 75,105p eshop-sut/api_specification.md; mkdir -p /tmp/claude-1000/s/535116457231/scratchpad/pool-c; ls /tmp/claude-1000/s/535116457231/scratchpad/pool-c; ls evidence/runs | grep pool-c`
26. `Bash: python3 scripts/collection_pool.py show c | head -30`
27. `Write: /tmp/claude-1000/s/535116457231/scratchpad/pool-c/build_r4.py`
28. `Bash: python3 /tmp/claude-1000/s/535116457231/scratchpad/pool-c/build_r4.py && python3 - <<'EOF'`
29. `Bash: python3 - <<'EOF'`
30. `Bash: python3 scripts/collection_pool.py put c /tmp/claude-1000/s/535116457231/scratchpad/pool-c/fragment.json && python3 scripts/collection_pool.py show c && python3 -c "`
31. `Bash: git show HEAD:postman/HW06_EShop_API.postman_collection.json > /tmp/claude-1000/s/535116457231/scratchpad/pool-c/head_coll.json && python3 - <<'EOF'`
32. `Bash: TS=$(date +%Y%m%d-%H%M) && D=evidence/runs/${TS}_dev-pool-c-R4 && echo $D && scripts/with_backend.sh -- \`
33. `Bash: D=evidence/runs/20261209-0253_dev-pool-c-R4 && python3 skills/api-test-automation/scripts/newman_results.py $D/report.json --console $D/console.log > $D/results.md; echo rc=$?; cat $D/results.md; grep`
34. `Bash: D=evidence/runs/20261209-0253_dev-pool-c-R4 && head -12 $D/console.log && sed -n 190,240p $D/console.log | cut -c1-400`
35. `Bash: python3 - <<'EOF'`
36. `Bash: D=evidence/runs/20261209-0253_dev-pool-c-R4 && grep -n '^  [0-9]\.\|500 Internal\|\[200 OK' $D/console.log | grep -n '' | grep -E '^[0-9]+:([0-9]+):  [0-9]\.|500' ; grep -n 'POST http://localhost:3000`
37. `Bash: D=evidence/runs/20261209-0253_dev-pool-c-R4 && sed -n '201p;209,210p;243,244p;311p;321p;390p' $D/console.log; grep -n 'iterations\|requests\|assertions' $D/console.log | head; cat $D/README.md`
38. `Bash: D=evidence/runs/20261209-0253_dev-pool-c-R4 && python3 - "$D" <<'EOF'`

## Final report (verbatim)

---

## Pool C batch R4: report

I wrote and ran all 14 cases of batch R4. The dev run finished with **9 cases passed and 5 failed**. All 5 failures are proposed as product defects or specification-gap findings. I found no test defects, so there were no fix rounds and no second run. The R4 sub-folders sit at design order 6–8, and nothing was committed or staged.

### 1. Files opened and written
**Opened:**
- `skills/shared-rules.md`, sections 1, 2 and the end of section 3.
- `skills/api-test-automation/SKILL.md`, lines 30–170.
- `postman/COLLECTION_DESIGN.md`: the header, §1–§8, "Pre-run results", §9.11 only, and all of §10.
- `CLAUDE.md`, which was already loaded.
- `code-facts.md`.
- `postman/environments/local.postman_environment.json`.
- `postman/probes/pool-c_prerun.postman_collection.json`: the structure, plus P1a and P5 in full.
- `postman/probes/pool-a_prerun.postman_collection.json`: request names only.
- `postman/HW06_EShop_API.postman_collection.json`: printed by script, only the collection-level event, the `c…` variables and the Pool C folder.
- `apis/pool-c/01_generation.md`: `## 0` and the rows of C-107..C-111, C-118, C-119, C-124.
- `apis/pool-c/02_audit.md`: the header, §1 rows C-001..C-011 and the in-scope rows, and all of §2.
- `apis/pool-c/03_extension.md`.
- `eshop-sut/api_specification.md` §3.

**Written:**
- In the scratch folder `/tmp/claude-1000/s/535116457231/scratchpad/pool-c/`: `build_r4.py`, `fragment.json`, `r4_syntax.js`, `r4_run1.out`, `head_coll.json`.
- The collection, only through `python3 scripts/collection_pool.py put c …/fragment.json`.
- The evidence folder `evidence/runs/20261209-0253_dev-pool-c-R4/`: I generated `results.md` and wrote the `## Results` section and a `results.md` row in `README.md`.
- No data file: R4 has no data-driven folder.

### 2. Requests added, per case
All three folders were added inside `FR-15 Main`, after `FR-15 State transitions`.

- **Security folder (`FR-15 Security – exposure and HTML`):**
  - C-107: POST, then read-back on the full list (`some` name, `some` description).
  - C-108: setup create, setup find id, PUT, read-back by id (description, name).
  - C-109:
    - POST, with tests `status 2xx`, `body.password absent (assumption)`, `body.token absent (assumption)`.
    - Read-back 1 searches by name (`some` name) and stores `cNewId`.
    - Read-back 2 reads by id and checks that `password` and `token` are absent.
  - C-110: setup create, setup find id, PUT (2xx, no `password` / `token`), read-back by id (name, no `password` / `token`).
  - C-111: setup create, setup find id, DELETE (2xx, no `password` / `token`), read-back search (`none` name).
- **Schema and errors folder (`FR-15 Schema and errors`):**
  - C-118: POST with an empty body and `Content-Type: application/json`; tests `status 400 (assumption)` and `no internal detail`.
  - C-119: POST with `Content-Type: text/plain`, sent as design decision 8a says: raw body with no language and `disabledSystemHeaders`. The report shows exactly one `Content-Type: text/plain` sent. Tests: 400, `no internal detail`; read-back on the full list (`none` description).
  - C-124: setup create, setup find id, PUT with `text/plain` the same way (400, `no internal detail`), read-back by id (`body.name` is still the setup name).
- **Added cases folder (`FR-15 Added cases`):**
  - C-125: `setup guard` (precondition `body length == 0`), POST, read-back search (`some` name, price, category_id).
  - C-126: POST with spaces at both ends (2xx, `no internal detail`), read-back by the trimmed name (`body length == 1`, `some` description, price, category_id).
  - C-129: POST with a boolean `description` (400, `no internal detail`), read-back search (`none` name).
  - C-131 and C-132: POST with the `\n` and `\r\n` JSON escapes (2xx, `no internal detail`), read-back on the full list comparing with the real U+000A and U+000D U+000A.
  - C-133: setup create, setup find id, setup delete, then a GET by id with no token (`status 404 (assumption)`, `no internal detail`, `body.name absent (assumption)`).

Every `no internal detail` test is a copy of the six-pattern list taken from C-029, with only the case ID changed. `(assumption)` is on the tests its flag covers (decision 5a).

**Static check:**
- The collection parses after `put`, and every script passes `node --check`.
- The earlier Pool C sub-folders, the `c…` variables and the collection-level event are byte-equal to HEAD.
- `FR-15 Setup` is still the first sub-folder.
- No check sits inside an `if`.

**One addition beyond the design (agent judgement, for review):** a precondition test `C-109 precondition: read-back 2 id found (exactly one product with the name sent)` in C-109 read-back 1. Without it, an empty `cNewId` would let read-back 2's two "absent" tests pass on the product list.

### 3. Run evidence
`evidence/runs/20261209-0253_dev-pool-c-R4/`, exit code **1**. `FR-15 Setup` ran first (`console.log` l. 5–40). There are 42 `X-Student-Id:` lines for 42 requests.

From `results.md`, verbatim:
```
Run of `HW06 EShop API` started 2026-12-09T02:53:36+07:00: 1 iteration(s), 42 request(s), 73 assertion(s), 8 failed.
| C-118 | C-118 POST no body with Content-Type application/json | 200 | 1 / 2 | Fail | C-118 status 400 (assumption): expected response to have status code 400 but got 200 | 196 |
| C-119 | C-119 POST JSON body sent as text/plain<br>C-119 read-back | 500, 200 | 2 / 3 | Fail | C-119 status 400 (assumption): expected response to have status code 400 but got 500 | 205 |
| C-124 | C-124 setup create<br>C-124 setup find id<br>C-124 PUT JSON body sent as text/plain<br>C-124 read-back | 200, 500 | 2 / 5 | Fail | C-124 status 400 (assumption): expected response to have status code 400 but got 500 | 222 |
| C-129 | C-129 POST description wrong type (boolean)<br>C-129 read-back | 200 | 2 / 3 | Fail | C-129 status 400 (assumption): expected response to have status code 400 but got 200 | 306 |
| C-133 | C-133 setup create<br>C-133 setup find id<br>C-133 setup delete<br>C-133 GET product deleted earlier | 200 | 1 / 6 | Fail | C-133 status 404 (assumption): expected response to have status code 404 but got 200 | 360 |
Cases: 14 executed, 9 passed, 5 failed, 0 without assertions.
Requests without a case ID (setup, helpers): 3, 0 failed.
```
Passed: C-107, C-108, C-109, C-110, C-111, C-125, C-126, C-131, C-132.

### 4. Triage
In every failed case the request and assertions match the final case. The verdicts are proposals for the student.

| Case | Proposed verdict | Reason | Evidence |
| --- | --- | --- | --- |
| C-118 | Candidate product defect | An empty body, with none of the required fields ([SRS] FR-15 l. 195–197), gets 200 and the response says a product was created. 200 is not even a 4xx | `console.log` l. 201–202; `report.json` response `{"message":"Product created","id":11}` |
| C-119 | Candidate product defect (internal detail, [OWASP-API] API8), plus a specification-gap finding on the status | The response is a 500 HTML page with a `TypeError`, stack frames, absolute paths (`…/eshop-sut/backend/server.js:168:11`) and `node_modules`. The read-back passed: nothing was stored | `console.log` l. 210–212; `report.json` response stream |
| C-124 | Same as C-119 | The same stack trace, at `server.js:180:11`. The read-back passed: the setup product is unchanged | `console.log` l. 244–246; `report.json` |
| C-129 | Candidate product defect | A boolean `description` is accepted and stored as `"1"`, against [API] §3.3 l. 96 (string) and decision §1.2 Q3. It is the same kind of finding as C-029 in batch R1 | `console.log` l. 311–312, 321–322; `report.json` read-back `"description":"1"` |
| C-133 | Specification-gap finding | Only the assumed 404 fails: the response is 200 with `{}`. `body.name absent` and `no internal detail` pass | `console.log` l. 390–391; `report.json` |

No environment failures. The shared `FR-15 Setup` requests all passed and were not changed.

### 5. Not verified
- `Not verified: what C-118's accepted empty POST stored (product id 11) – the case has no read-back, and I did not read it beyond the case.`
- `Not verified: the error response bodies in console.log – Newman's CLI reporter does not print bodies; I read them from report.json run.executions[].response.stream.`
