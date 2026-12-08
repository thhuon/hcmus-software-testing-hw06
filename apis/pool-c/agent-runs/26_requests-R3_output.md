# Sub-agent run – pool C, Requests, batch R3

Brief: [26_requests-R3_brief.md](26_requests-R3_brief.md). Model: claude-opus-5-5. Started 02:44 09/12/2026, finished 02:49 09/12/2026 (from the sub-agent transcript).
Written by `extract_subagent_run.py`: the commands and the report are copied from the transcript, not retyped.

## Tool calls of the sub-agent

1. `Read: /home/hg/source/software-testing/week06/apis/pool-c/agent-runs/26_requests-R3_brief.md`
2. `Bash: wc -l skills/shared-rules.md skills/api-test-automation/SKILL.md postman/COLLECTION_DESIGN.md code-facts.md apis/pool-c/0*.md && grep -n '^#' skills/shared-rules.md postman/COLLECTION_DESIGN.md`
3. `Bash: sed -n 1,95p skills/shared-rules.md && sed -n 114,119p skills/shared-rules.md`
4. `Bash: grep -n '^#\|Core rules' skills/api-test-automation/SKILL.md`
5. `Bash: sed -n 36,43p skills/api-test-automation/SKILL.md && sed -n 58,169p skills/api-test-automation/SKILL.md`
6. `Bash: sed -n 1,323p postman/COLLECTION_DESIGN.md`
7. `Read: /home/hg/.claude/projects/-home-hg-source-software-testing/87a5de8a-ca6c-478c-b71d-78bfc51e9117/tool-results/bjz0z1oar.txt`
8. `Bash: sed -n 442,455p postman/COLLECTION_DESIGN.md && echo ======= && sed -n 898,908p postman/COLLECTION_DESIGN.md && echo ====== && sed -n 909,1108p postman/COLLECTION_DESIGN.md`
9. `Bash: sed -n 1108,1376p postman/COLLECTION_DESIGN.md`
10. `Read: /home/hg/.claude/projects/-home-hg-source-software-testing/87a5de8a-ca6c-478c-b71d-78bfc51e9117/tool-results/bsz1lwcyu.txt`
11. `Bash: for s in "System under test" "Source of truth" "Postman / Newman" "Parallel sessions"; do :; done; cat code-facts.md; echo =====; cat postman/environments/local.postman_environment.json`
12. `Bash: python3 -c "`
13. `Bash: python3 -c "`
14. `Bash: python3 -c "`
15. `Bash: grep -n '^#' apis/pool-c/01_generation.md | head -60`
16. `Bash: sed -n 16,72p apis/pool-c/01_generation.md; sed -n 482,569p apis/pool-c/01_generation.md`
17. `Read: /home/hg/.claude/projects/-home-hg-source-software-testing/87a5de8a-ca6c-478c-b71d-78bfc51e9117/tool-results/bmths15c7.txt`
18. `Bash: grep -n '^#' apis/pool-c/02_audit.md; grep -n 'C-07[1-6]\|C-081\|C-08[2-7]' apis/pool-c/02_audit.md | cut -c1-600`
19. `Bash: sed -n 1,20p apis/pool-c/02_audit.md; sed -n 90,92p apis/pool-c/02_audit.md; sed -n 103,106p apis/pool-c/02_audit.md; sed -n 145,193p apis/pool-c/02_audit.md`
20. `Bash: grep -n 'C-07[1-6]\|C-081\|C-08[2-7]' apis/pool-c/03_extension.md | cut -c1-400; ls postman/probes; python3 -c "`
21. `Bash: grep -n 'desc' postman/COLLECTION_DESIGN.md | sed -n 1,80p | cut -c1-300 | grep -v '^\s*$' | grep -n 'setup\|desc <run\|description' | head -40`
22. `Bash: python3 scripts/collection_pool.py 2>&1 | head -20; git status --short | head -20; git log --oneline -5`
23. `Write: /tmp/claude-1000/s/535116457231/scratchpad/pool-c/build_r3.py`
24. `Bash: python3 /tmp/claude-1000/s/535116457231/scratchpad/pool-c/build_r3.py && python3 -c "`
25. `Bash: python3 -c "`
26. `Bash: cd /tmp/claude-1000/s/535116457231/scratchpad/pool-c && python3 -c "`
27. `Bash: python3 scripts/collection_pool.py put c /tmp/claude-1000/s/535116457231/scratchpad/pool-c/fragment.json && python3 scripts/collection_pool.py show c && python3 -c "import json;json.load(open('postman`
28. `Bash: D=evidence/runs/$(date +%Y%m%d-%H%M)_dev-pool-c-R3 && echo $D && scripts/with_backend.sh -- \`
29. `Bash: D=evidence/runs/20261209-0248_dev-pool-c-R3 && ls $D && cat $D/results.md`
30. `Bash: D=evidence/runs/20261209-0248_dev-pool-c-R3 && python3 -c "`
31. `Bash: D=evidence/runs/20261209-0248_dev-pool-c-R3 && python3 -c "`
32. `Bash: D=evidence/runs/20261209-0248_dev-pool-c-R3 && grep -n '^\s*[0-9]*\. C-0\|✗\|[0-9]\+\. ' $D/console.log | grep -v '^.*inside' | cut -c1-200 | head -60; grep -n 'iterations\|requests\|assertions' $D/co`
33. `Bash: D=evidence/runs/20261209-0248_dev-pool-c-R3 && grep -n '^  \(PUT\|DELETE\|POST\|GET\) http' $D/console.log | sed -n 1,200p | grep -n '' | awk 'NR>=1' | cut -c1-140 | grep -v 'search=\|/api/login\|/api`
34. `Bash: D=evidence/runs/20261209-0248_dev-pool-c-R3 && python3 - "$D/README.md" <<'EOF'`
35. `Bash: D=evidence/runs/20261209-0248_dev-pool-c-R3 && grep -n '^❏\|^↳ Pool C' $D/console.log; grep -c 'if (' /tmp/claude-1000/s/535116457231/scratchpad/pool-c/scripts_check.js; git status --short`
36. `Bash: sed -i 's/'FR-15 Setup' ran first (l. 1–30, 'Pool C setup login admin' at l. 6)/'FR-15 Setup' ran first (l. 5–40; then 'FR-15 Domain – path id and product state' from l. 41 and 'FR-15 State transition`

## Final report (verbatim)

---

## Pool C batch R3: requests written, dev run done

All 13 cases are written and run. Result: 4 passed, 9 failed. None of the failures is a test defect, so I made no fix round and no rerun. Two things need the student. First, C-083 is a candidate product defect. Second, C-071..C-074 each have one read-back that fails whatever the system does, because the final case contradicts the `## 0` setup body (details in section 4).

### 1. Files opened and written

**Opened:**
- `skills/shared-rules.md` §1, §2 and the last bullet of §3.
- `skills/api-test-automation/SKILL.md`: the sections the brief named.
- `postman/COLLECTION_DESIGN.md`: the header, §1–§8, "Pre-run results (08/12/2026)", §9.11 and all of §10.
- `CLAUDE.md` (given in context) and `code-facts.md`.
- `postman/environments/local.postman_environment.json`.
- `postman/probes/pool-c_prerun.postman_collection.json`: I listed its request names only. I did not open `pool-a_prerun.postman_collection.json`; this batch needs no special mechanism.
- The collection, read in a script: the collection-level script, the pool C folder and the `c…` variables.
- `apis/pool-c/01_generation.md`: `## 0`, §1.3.g and §2.
- `apis/pool-c/02_audit.md`: §1 rows and §2.
- `apis/pool-c/03_extension.md`: a grep for the scope IDs only.
- `scripts/collection_pool.py`: I ran it with no arguments to see its usage text, and did not read its source.

I opened no backend code, `spec/`, `bugs/`, pool A/B files or script sources.

**Written:**
- `/tmp/claude-1000/s/535116457231/scratchpad/pool-c/build_r3.py` (generator)
- `/tmp/claude-1000/s/535116457231/scratchpad/pool-c/fragment.json`
- `/tmp/claude-1000/s/535116457231/scratchpad/pool-c/scripts_check.js` (`node --check` of all 88 scripts: OK)
- The collection, only through `python3 scripts/collection_pool.py put c …`
- `evidence/runs/20261209-0248_dev-pool-c-R3/` (the wrapper's files, plus `results.md` and the `## Results` section of its `README.md`)

There is no data file in this batch, I made no commit and no `git add`, and I changed no `FR-15 Setup` request.

### 2. Requests added per case

The two sub-folders sit under `FR-15 Main` after `FR-15 Domain – PUT`. `FR-15 Setup` is still the first sub-folder. Earlier folders and the 13 `c…` variables are byte-identical to before; I asserted this before the `put`.

Every `no internal detail` test (9 of them) is the six-pattern block copied from C-029, checked identical by a script. All list tests expect an array first. No test sits inside an `if`.

**Folder `FR-15 Domain – path id and product state`:**

| Case | Setup | Case request | Read-backs |
| --- | --- | --- | --- |
| C-071, C-072, C-073, C-074 | `setup create`, `setup find id` | PUT `/api/products/0`, `/1.5`, `/abc`, `/999999999` | `read-back 1` by id: `body.name` is the setup name. `read-back 2` full list: no item has the description that was sent |
| C-075 | create, find id, `setup delete` | `PUT …/{{cSetupId}}` | `read-back 1` full list: description absent. `read-back 2` search: setup name absent |
| C-076 | create, find id, `setup create 2` | `DELETE …/{{cSetupId}}`, expects 2xx | `read-back 1`: setup name absent. `read-back 2`: setup2 name present |
| C-081 | create, find id, `create 2`, `setup delete` | `DELETE …/{{cSetupId}}`, expects 404 | same two searches as C-076 |

For C-071..C-073 the expected status is 400 and the `read-back 2` line is the audit correction. C-074 expects 404. The read-back order "by id, then full list" follows design §10.5. For C-074 that is the reverse of the order of its case lines.

**Folder `FR-15 State transitions`:**

| Case | Setup | Case request | Read-backs |
| --- | --- | --- | --- |
| C-082 | create, find id, `setup update` (upd1 body) | PUT with the default body, expects 2xx | by id: all 5 fields |
| C-083 | same as C-082 | PUT with `price` 0, expects 400 | by id: upd1 name, price 200000, upd1 description |
| C-084 | create, find id, `create 2`, `setup update` (name `HW06-C C-084 <run id>`) | DELETE, expects 2xx | three searches: `<name>` absent, `<name3>` (setup name) absent per the audit correction, `<name2>` present |
| C-085 | create, find id, `setup delete` | POST with the setup name and price 200000, expects 2xx | `read-back`: `body length == 1`, then name, price and category |
| C-086 | create, find id, delete, `setup re-create` | PUT on the deleted id, expects 404 | `read-back 1`: the name sent is absent. `read-back 2`: `body length == 1`, setup name present |
| C-087 | same as C-086 | DELETE on the deleted id, expects 404 | `read-back`: `body length == 1`, setup name present |

Tests end with `(assumption)` on the assumed status codes and on the read-back field checks. The `body length` tests carry no suffix, as §10.5 says.

### 3. Run evidence (raw output)

Folder: `evidence/runs/20261209-0248_dev-pool-c-R3/`. Exit code 1 (`exit_code.txt`). It was the only run.

From `results.md`, verbatim:

```
Run of `HW06 EShop API` started 2026-12-09T02:48:12+07:00: 1 iteration(s), 78 request(s), 101 assertion(s), 16 failed.
| C-071 | … | 200 | 2 / 6 | Fail | C-071 status 400 (assumption): expected response to have status code 400 but got 200 | 42 |
| C-072 | … | 200 | 2 / 6 | Fail | C-072 status 400 (assumption): expected response to have status code 400 but got 200 | 84 |
| C-073 | … | 200 | 2 / 6 | Fail | C-073 status 400 (assumption): expected response to have status code 400 but got 200 | 126 |
| C-074 | … | 200 | 2 / 6 | Fail | C-074 status 404 (assumption): expected response to have status code 404 but got 200 | 168 |
| C-075 | … | 200 | 1 / 7 | Fail | C-075 status 404 (assumption): expected response to have status code 404 but got 200 | 210 |
| C-081 | … | 200 | 1 / 8 | Fail | C-081 status 404 (assumption): expected response to have status code 404 but got 200 | 312 |
| C-083 | … | 200 | 4 / 8 | Fail | C-083 status 400 (assumption): expected response to have status code 400 but got 200 | 418 |
| C-086 | … | 200 | 1 / 9 | Fail | C-086 status 404 (assumption): expected response to have status code 404 but got 200 | 575 |
| C-087 | … | 200 | 1 / 8 | Fail | C-087 status 404 (assumption): expected response to have status code 404 but got 200 | 636 |
Cases: 13 executed, 4 passed, 9 failed, 0 without assertions.
Requests without a case ID (setup, helpers): 3, 0 failed.
```

(The Requests column is shortened to "…" here.)

`console.log` shows 78 `X-Student-Id` lines for 78 requests. `FR-15 Setup` ran first (l. 5–40), then folder 4 from l. 41 and folder 5 from l. 372.

### 4. Triage (verdicts proposed, for the student)

- **C-083: candidate product defect.**
  - A PUT with `price` 0 answered 200 and was applied, against [SRS] FR-15 l. 196 ("> 0"). Evidence: `console.log` l. 448–449.
  - The read-back shows name `HW06-C C-083 <run id>` instead of the upd1 name, `price` `'0'`, and the non-upd1 description (l. 458–460).
  - The price check would also fail on its type alone: the product is id 16, and even ids come back with a string price (`code-facts.md`, the same as batch R2).

- **C-071..C-074, `read-back 2` (description absent from the full list): case design conflict, `[NEEDS_CONFIRMATION]`.**
  - The request matches the final case (audit correction for C-071..C-073; the original case for C-074).
  - But `## 0` gives the setup product the default valid body, whose description `HW06-C <ID> desc <run id>` is exactly the description the PUT sends. So the setup product itself always matches.
  - In `report.json`, the only matching item is the case's own setup product (ids 6, 7, 8, 9). Failure lines: `console.log` l. 82, 124, 166, 208.
  - Options:
    - (a) recommended: an audit correction giving those setup products a distinct description, for example `HW06-C <ID> setup desc <run id>`;
    - (b) check the name sent instead (`none body[*].name == "HW06-C <ID> <run id>"`).
  - I left the requests unchanged because they match the final case.

- **C-071..C-074, C-075, C-081, C-086, C-087, status checks: specification-gap findings.**
  - Every request answered 200 (`console.log` l. 64, 106, 148, 190, 240, 350, 613, 674), while the expected codes are `[ASSUMPTION]`s.
  - For C-075, C-081, C-086 and C-087 every read-back passed: nothing was revived or stored, and the new product was untouched.
  - The deleted id was not reused: C-086 deleted id 21 and the re-created product got another id; C-087 behaved the same way.
  - The student may weigh that 200 is outside even the `4xx` class of decision §1.1 Q4.

- **Test defects and environment failures:** none. I made no fix round.

### 5. Not verified

- `Not verified: id-parity dependence – C-082 passes body.price on id 15 (odd); another --folder selection can change the ids and the result.`
- `Not verified: whether the 200 "Product updated" on PUT /api/products/0, 1.5, abc, 999999999 changed seed rows – the seed rows were not compared; read-back 1 shows the setup product unchanged.`
- `Not verified: pool-a_prerun.postman_collection.json was not opened, and pool-c_prerun only by request names – this batch uses no special mechanism.`

The `git status` at the end shows `evidence/runs/20261209-0248_dev-pool-b-R3/` from the other session. I did not touch it.
