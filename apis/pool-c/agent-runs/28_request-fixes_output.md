# Sub-agent run – pool C, Apply the request review decisions and run the whole pool

Brief: [28_request-fixes_brief.md](28_request-fixes_brief.md). Model: claude-opus-5-5. Started 03:25 09/12/2026, finished 03:29 09/12/2026 (from the sub-agent transcript).
Written by `extract_subagent_run.py`: the commands and the report are copied from the transcript, not retyped.

## Tool calls of the sub-agent

1. `Read: /home/hg/source/software-testing/week06/apis/pool-c/agent-runs/28_request-fixes_brief.md`
2. `Bash: cd /home/hg/source/software-testing/week06; awk '/^## /{n++} {print}' skills/shared-rules.md | head -150; wc -l skills/shared-rules.md`
3. `Bash: cd /home/hg/source/software-testing/week06; grep -n "Core rules\|^## \|^### \|Requests of one API\|From the case format\|Run and triage" skills/api-test-automation/SKILL.md`
4. `Bash: cd /home/hg/source/software-testing/week06; sed -n 36,43p skills/api-test-automation/SKILL.md; echo ----; sed -n 83,112p skills/api-test-automation/SKILL.md; echo ----; sed -n 128,169p skills/api-test`
5. `Bash: cd /home/hg/source/software-testing/week06; grep -n "^#" postman/COLLECTION_DESIGN.md`
6. `Bash: cd /home/hg/source/software-testing/week06; sed -n 1,323p postman/COLLECTION_DESIGN.md`
7. `Read: /home/hg/.claude/projects/-home-hg-source-software-testing/87a5de8a-ca6c-478c-b71d-78bfc51e9117/tool-results/b9d8ze3ud.txt`
8. `Bash: cd /home/hg/source/software-testing/week06; sed -n 442,455p postman/COLLECTION_DESIGN.md; echo -----; sed -n 898,914p postman/COLLECTION_DESIGN.md`
9. `Bash: cd /home/hg/source/software-testing/week06; sed -n 915,1200p postman/COLLECTION_DESIGN.md`
10. `Bash: cd /home/hg/source/software-testing/week06; sed -n 1200,1500p postman/COLLECTION_DESIGN.md`
11. `Read: /home/hg/.claude/projects/-home-hg-source-software-testing/87a5de8a-ca6c-478c-b71d-78bfc51e9117/tool-results/bfyyhfqg8.txt`
12. `Read: /home/hg/.claude/projects/-home-hg-source-software-testing/87a5de8a-ca6c-478c-b71d-78bfc51e9117/tool-results/bfvjsmsa3.txt`
13. `Bash: cd /home/hg/source/software-testing/week06; awk '/^## Pool C – FR-15/{f=1;print;next} /^## /{f=0} f' postman/REQUEST_REVIEW.md`
14. `Bash: cd /home/hg/source/software-testing/week06; cat code-facts.md; echo ----; cat postman/environments/local.postman_environment.json`
15. `Bash: cd /home/hg/source/software-testing/week06; grep -n "^#" apis/pool-c/01_generation.md | head -40; awk '/^## 0/{f=1} /^## 1/{if(f)exit} f' apis/pool-c/01_generation.md | head -80`
16. `Bash: cd /home/hg/source/software-testing/week06; grep -n "^| C-07[1-4] " apis/pool-c/01_generation.md; grep -n "^#\|C-07[1-4]" apis/pool-c/02_audit.md | head -60`
17. `Bash: cd /home/hg/source/software-testing/week06; sed -n 145,200p apis/pool-c/02_audit.md | cut -c1-400; wc -l apis/pool-c/03_extension.md; grep -n "^| C-1" apis/pool-c/03_extension.md | cut -c1-200`
18. `Bash: mkdir -p /tmp/claude-1000/s/535116457231/scratchpad/pool-c; cd /tmp/claude-1000/s/535116457231/scratchpad/pool-c; cat > dump.py <<'EOF'`
19. `Bash: cd /tmp/claude-1000/s/535116457231/scratchpad/pool-c; cat > bodies.py <<'EOF'`
20. `Bash: cd /tmp/claude-1000/s/535116457231/scratchpad/pool-c; cat > make_fragment.py <<'EOF'`
21. `Bash: cd /tmp/claude-1000/s/535116457231/scratchpad/pool-c; sed -i "s/assert x\['request'\]\['url'\]\['raw'\]=='{{baseUrl}}\/api\/products', x\['request'\]\['url'\]\['raw'\]/u=x['request']['url']; u=u['raw'`
22. `Bash: cd /home/hg/source/software-testing/week06; cp postman/HW06_EShop_API.postman_collection.json /tmp/claude-1000/s/535116457231/scratchpad/pool-c/before.json; python3 scripts/collection_pool.py put c /t`
23. `Bash: cd /home/hg/source/software-testing/week06; diff /tmp/claude-1000/s/535116457231/scratchpad/pool-c/before.json postman/HW06_EShop_API.postman_collection.json; cat > /tmp/claude-1000/s/535116457231/scr`
24. `Bash: cd /home/hg/source/software-testing/week06; R=evidence/runs/$(date +%Y%m%d-%H%M)_dev-pool-c-full-main; echo $R; scripts/with_backend.sh -- \`
25. `Bash: cd /home/hg/source/software-testing/week06; cat evidence/runs/20261209-0326_dev-pool-c-full-main/results.md`
26. `Bash: cd /home/hg/source/software-testing/week06; for k in post put delete; do`
27. `Bash: cd /home/hg/source/software-testing/week06; for k in 0326_dev-pool-c-full-post 0326_dev-pool-c-full-put 0327_dev-pool-c-full-delete; do echo "=== $k"; cat evidence/runs/20261209-$k/results.md; done`
28. `Bash: cd /tmp/claude-1000/s/535116457231/scratchpad/pool-c; cat > detail.py <<'EOF'`
29. `Bash: cd /tmp/claude-1000/s/535116457231/scratchpad/pool-c; cat > parity.py <<'EOF'`
30. `Bash: cd /tmp/claude-1000/s/535116457231/scratchpad/pool-c; python3 detail.py /home/hg/source/software-testing/week06/evidence/runs/20261209-0326_dev-pool-c-full-main/report.json C-083 | grep -v "^    body"`
31. `Bash: cd /home/hg/source/software-testing/week06/evidence/runs/20261209-0326_dev-pool-c-full-main; grep -n "none body\[\*\].name == \"HW06-C C-07[1-4]" console.log; grep -n "C-083 read-back\|C-105 read-back`
32. `Bash: cd /tmp/claude-1000/s/535116457231/scratchpad/pool-c; cat > readme.py <<'EOF'`
33. `Bash: cd /home/hg/source/software-testing/week06/evidence/runs; python3 - <<'EOF'`

## Final report (verbatim)

---

I applied the review decision to C-071..C-074 and ran all of pool C four times on fresh backends. Every case and row has the same pass/fail result as in its batch dev run, so I found no test defects and did no fix rounds.

## 1. Files opened and written

**Opened** (only the parts the brief allows):
- `skills/shared-rules.md` §1–3
- `skills/api-test-automation/SKILL.md`: Core rules, Requests of one API, From the case format to a request, Run and triage
- `postman/COLLECTION_DESIGN.md`: header, §1–§8, Pre-run results, §9.11, §10
- `postman/REQUEST_REVIEW.md` › Pool C – FR-15
- `code-facts.md`
- `postman/environments/local.postman_environment.json`
- `apis/pool-c/01_generation.md`: `## 0` and rows C-071..C-074
- `apis/pool-c/02_audit.md`: §1 rows C-071..C-074 and §2
- `apis/pool-c/03_extension.md`: case lines skimmed
- From the collection, printed by my scratch scripts: the collection-level script, the `c…` variables, and the C-071..C-074 requests

I did not open the data files `postman/data/fr15_*.json`; the runs only used them through `-d`.

**Written:**
- `postman/HW06_EShop_API.postman_collection.json`, through `python3 scripts/collection_pool.py put c /tmp/claude-1000/s/535116457231/scratchpad/pool-c/fragment.json` (exit 0)
- `## Results` section of each README:
  - `/home/hg/source/software-testing/week06/evidence/runs/20261209-0326_dev-pool-c-full-main/README.md`
  - `/home/hg/source/software-testing/week06/evidence/runs/20261209-0326_dev-pool-c-full-post/README.md`
  - `/home/hg/source/software-testing/week06/evidence/runs/20261209-0326_dev-pool-c-full-put/README.md`
  - `/home/hg/source/software-testing/week06/evidence/runs/20261209-0327_dev-pool-c-full-delete/README.md`
- The four evidence folders (written by the wrapper) and their `results.md`
- Scratch files in `/tmp/claude-1000/s/535116457231/scratchpad/pool-c/` (`fragment.json`, `before.json`, scripts)

Nothing was committed or staged.

## 2. Requests changed

Only the test script of `C-07x read-back 2` (`GET /api/products`) changed, for C-071, C-072, C-073 and C-074. Request names are unchanged. A whole-file `diff` against the copy taken before `put` shows exactly 8 changed lines, 2 per case (the test name and the expect line). Everything else is byte-equal: the other requests, the other pools' folders, the variables and the collection script.

| Case | Test name before | Test name after |
| --- | --- | --- |
| C-071 | `C-071 read-back: GET /api/products → none body[*].description == "HW06-C C-071 desc <run id>" (assumption)` | `C-071 read-back: GET /api/products → none body[*].name == "HW06-C C-071 <run id>" (assumption)` |
| C-072 | `… none body[*].description == "HW06-C C-072 desc <run id>" (assumption)` | `C-072 read-back: GET /api/products → none body[*].name == "HW06-C C-072 <run id>" (assumption)` |
| C-073 | `… none body[*].description == "HW06-C C-073 desc <run id>" (assumption)` | `C-073 read-back: GET /api/products → none body[*].name == "HW06-C C-073 <run id>" (assumption)` |
| C-074 | `… none body[*].description == "HW06-C C-074 desc <run id>" (assumption)` | `C-074 read-back: GET /api/products → none body[*].name == "HW06-C C-074 <run id>" (assumption)` |

The new test checks `pm.expect(body).to.be.an('array')`, then that `body.some(p => … p["name"] === 'HW06-C C-07x ' + runId)` is `false`. It has no `if`, and it is not always true: a non-array body fails it. In the run, each list held 38–41 items, including the case's setup product. C-105 is unchanged, as decided.

## 3. Run evidence (raw lines from `results.md`)

**Main:** `evidence/runs/20261209-0326_dev-pool-c-full-main/`, exit code 1
- `Run of \`HW06 EShop API\` started 2026-12-09T03:26:26+07:00: 1 iteration(s), 239 request(s), 387 assertion(s), 31 failed.`
- Failed rows (first failure):
  - C-029: `status 400 (assumption)`, got 200
  - C-042, C-045, C-058, C-061, C-063: `body.price == 100000 (assumption): expected '100000' to deeply equal 100000`
  - C-046: `body.price == 1 (assumption): expected '1' to deeply equal 1`
  - C-071, C-072, C-073: `status 400 (assumption)`, got 200 (1 / 6 failed)
  - C-074: `status 404 (assumption)`, got 200 (1 / 6 failed)
  - C-075, C-081, C-086, C-087: `status 404 (assumption)`, got 200
  - C-083: `status 400 (assumption)`, got 200 (4 / 8 failed)
  - C-118: `status 400`, got 200
  - C-119, C-124: `status 400 (assumption)`, got 500
  - C-129: `status 400`, got 200
  - C-133: `status 404`, got 200
  - C-105: `body.price == 100000 (assumption): expected '100000' to deeply equal 100000`
  - C-113, C-114: `status 400 (assumption)`, got 200
- `Cases: 63 executed, 39 passed, 24 failed, 0 without assertions.`
- `Requests without a case ID (setup, helpers): 3, 0 failed.`

**POST rejections (D1):** `evidence/runs/20261209-0326_dev-pool-c-full-post/`, exit code 1
- `Run of \`HW06 EShop API\` started 2026-12-09T03:26:49+07:00: 29 iteration(s), 145 request(s), 319 assertion(s), 55 failed.`
- All 29 rows fail:
  - C-002..C-006, C-009, C-013, C-014, C-016..C-025, C-034, C-116, C-127, C-130: `status 400`, got 200
  - C-088..C-091: `status 401`, got 200
  - C-092: `status 403`, got 200
  - C-115, C-117: `no internal detail: internal detail patterns found`
- `Cases: 29 executed, 0 passed, 29 failed, 0 without assertions.`
- `Requests without a case ID (setup, helpers): 87, 0 failed.`

**PUT rejections (D2):** `evidence/runs/20261209-0326_dev-pool-c-full-put/`, exit code 1
- `Run of \`HW06 EShop API\` started 2026-12-09T03:26:58+07:00: 27 iteration(s), 189 request(s), 351 assertion(s), 52 failed.`
- All 27 rows fail:
  - C-037..C-040, C-043, C-047, C-048, C-050..C-057, C-060, C-064, C-121, C-123, C-128: `status 400`, got 200
  - C-093..C-096: `status 401`, got 200
  - C-097: `status 403`, got 200
  - C-120, C-122: `no internal detail`
- `Cases: 27 executed, 0 passed, 27 failed, 0 without assertions.`
- `Requests without a case ID (setup, helpers): 81, 0 failed.`

**DELETE rejections (D3):** `evidence/runs/20261209-0327_dev-pool-c-full-delete/`, exit code 1
- `Run of \`HW06 EShop API\` started 2026-12-09T03:27:18+07:00: 9 iteration(s), 63 request(s), 108 assertion(s), 14 failed.`
- All 9 rows fail:
  - C-077..C-079: `status 400`, got 200
  - C-080: `status 404`, got 200
  - C-098..C-101: `status 401`, got 200
  - C-102: `status 403`, got 200
- `Cases: 9 executed, 0 passed, 9 failed, 0 without assertions.`
- `Requests without a case ID (setup, helpers): 27, 0 failed.`

In every run the `X-Student-Id` line count equals the request count (239, 145, 189, 63), and `FR-15 Setup` ran first. The batch runs had the same request counts for D1–D3.

## 4. Comparison with the batch dev runs (§10.11)

**No case changed result.** In folders 2–9 the passing and failing cases are the same as in R2, R3, R4 and R5-injection. All D1, D2 and D3 rows fail, as in R6, R7 and R5-delete.

**C-071..C-074 still fail, but only on the assumed status.** They now fail 1 of 6 assertions instead of also failing the full-list read-back. This comes from this task's change: the new `read-back 2` test passes at `console.log` l. 923, 965, 1007 and 1049. The status failures stay specification-gap findings.

**Id parity is unchanged.** The price-by-id cases split the same way as in the batches (from `report.json`):
- Fail, even setup id: C-042 (26), C-045 (28), C-046 (30), C-058 (32), C-061 (34), C-063 (36), C-083 (48), and C-105 read-back 1 (74).
- Pass, odd id: C-036, C-041, C-044, C-049, C-059, C-062, C-065, C-082 (47), and C-105 read-back 2 (75).

**Candidate product defects and specification-gap findings** are the same as §10.11 already records, so there is nothing new to add. The per-case proposed triage is in each README's Results section.

## 5. Not verified

- `Not verified: whether PUT on /api/products/0 or /1.5 (C-071, C-072) changed a product other than the case's setup product – in the full list I checked only seed id 1's price (30000000, unchanged); I did not compare the other columns or rows.`
- `Not verified: whether DELETE on 0, 1.5 or abc (C-077..C-079) removed another product – the D3 rows have no full-list read-back (REQUEST_REVIEW Pool C finding 5).`
- `Not verified: the stored values of each D1 / D2 row – I counted only the kinds of failed assertions in report.json (D1: 27 status, 26 read-back, 2 internal detail; D2: 25 status, 25 read-back, 2 internal detail; D3: 9 status, 5 read-back).`
