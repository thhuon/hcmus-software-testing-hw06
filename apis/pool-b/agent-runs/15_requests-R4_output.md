# Sub-agent run – pool B, Requests, batch R4

Brief: [15_requests-R4_brief.md](15_requests-R4_brief.md). Model: claude-opus-5-5. Started 02:51 09/12/2026, finished 02:54 09/12/2026 (from the sub-agent transcript).
Written by `extract_subagent_run.py`: the commands and the report are copied from the transcript, not retyped.

## Tool calls of the sub-agent

1. `Read: /home/hg/source/software-testing/week06/apis/pool-b/agent-runs/15_requests-R4_brief.md`
2. `Bash: wc -l skills/shared-rules.md skills/api-test-automation/SKILL.md postman/COLLECTION_DESIGN.md code-facts.md apis/pool-b/01_generation.md apis/pool-b/02_audit.md apis/pool-b/03_extension.md && grep -n `
3. `Bash: grep -n '^#\|^\*\*' skills/api-test-automation/SKILL.md`
4. `Bash: sed -n 1,95p skills/shared-rules.md && sed -n 96,119p skills/shared-rules.md | tail -8 && echo ======= && sed -n 36,43p skills/api-test-automation/SKILL.md && sed -n 58,169p skills/api-test-automation`
5. `Bash: sed -n 1,455p postman/COLLECTION_DESIGN.md`
6. `Read: /home/hg/.claude/projects/-home-hg-source-software-testing/87a5de8a-ca6c-478c-b71d-78bfc51e9117/tool-results/bxz6z3faf.txt`
7. `Bash: sed -n 456,910p postman/COLLECTION_DESIGN.md`
8. `Read: /home/hg/.claude/projects/-home-hg-source-software-testing/87a5de8a-ca6c-478c-b71d-78bfc51e9117/tool-results/b8g4t6vxn.txt`
9. `Read: /home/hg/.claude/projects/-home-hg-source-software-testing/87a5de8a-ca6c-478c-b71d-78bfc51e9117/tool-results/b8g4t6vxn.txt`
10. `Bash: cat code-facts.md && cat postman/environments/local.postman_environment.json && ls postman/data/ postman/probes/`
11. `Bash: python3 -c "`
12. `Bash: python3 -c "`
13. `Bash: python3 -c "`
14. `Bash: python3 -c "`
15. `Bash: python3 -c "`
16. `Bash: grep -n '^#' apis/pool-b/01_generation.md`
17. `Bash: sed -n 16,61p apis/pool-b/01_generation.md && sed -n 209,276p apis/pool-b/01_generation.md`
18. `Read: /home/hg/.claude/projects/-home-hg-source-software-testing/87a5de8a-ca6c-478c-b71d-78bfc51e9117/tool-results/b0k76mxgv.txt`
19. `Bash: grep -n '^| B-037' apis/pool-b/01_generation.md; cat apis/pool-b/03_extension.md`
20. `Bash: cat apis/pool-b/02_audit.md | grep -n 'B-037\|^#\|B-001\|B-00[2-7]\|B-014\|B-04[245]' | head -60`
21. `Bash: sed -n 1,15p apis/pool-b/02_audit.md; sed -n 62,101p apis/pool-b/02_audit.md`
22. `Bash: python3 skills/api-test-automation/scripts/newman_results.py --help; ls scripts/ skills/scripts/; ls evidence/runs | tail -15`
23. `Bash: mkdir -p /tmp/claude-1000/s/535116457231/scratchpad/pool-b && cd /home/hg/source/software-testing/week06 && git status --short | head -20; git log --oneline -5`
24. `Bash: python3 - <<'EOF'`
25. `Write: /tmp/claude-1000/s/535116457231/scratchpad/pool-b/build_r4.py`
26. `Bash: cd /tmp/claude-1000/s/535116457231/scratchpad/pool-b && python3 - <<'EOF'`
27. `Bash: git show HEAD:postman/HW06_EShop_API.postman_collection.json > /tmp/claude-1000/s/535116457231/scratchpad/pool-b/head.json && python3 - <<'EOF'`
28. `Bash: R=evidence/runs/$(date +%Y%m%d-%H%M)_dev-pool-b-R4 && echo $R && scripts/with_backend.sh -- \`
29. `Bash: R=evidence/runs/20261209-0253_dev-pool-b-R4 && ls $R && cat $R/exit_code.txt && python3 skills/api-test-automation/scripts/newman_results.py $R/report.json --console $R/console.log --id-from assertion`
30. `Bash: R=evidence/runs/20261209-0253_dev-pool-b-R4 && grep -c "X-Student-Id: 23120046" $R/console.log; grep -n "Iteration\|^→\|^❏\|^└" $R/console.log | head -14; grep -n "checkout body" $R/console.log; grep `
31. `Bash: R=evidence/runs/20261209-0253_dev-pool-b-R4 && grep -c "X-Student-Id" $R/console.log; grep -n "X-Student-Id" $R/console.log | head -3; python3 - <<'EOF'`
32. `Bash: R=evidence/runs/20261209-0253_dev-pool-b-R4 && grep -n "^  [0-9]\+\. " $R/console.log | cut -c1-150; grep -n "read-back orders: <cart total>" $R/console.log | head -2; sed -n '/┌/,$p' $R/console.log |`
33. `Bash: R=evidence/runs/20261209-0253_dev-pool-b-R4 && grep -n "^ *[0-9]\+\. B-" $R/console.log | cut -c1-140 | sed -n '10,40p'; grep -n "│ *iterations\|│ *requests\|│ *assertions\|│ *test-scripts\|│ *prerequ`
34. `Bash: R=evidence/runs/20261209-0253_dev-pool-b-R4 && python3 - <<'EOF'`
35. `Bash: grep "^❏" evidence/runs/20261209-0253_dev-pool-b-R4/console.log | uniq -c | head -3; grep -c "^❏ Pool B – FR-08 Checkout / FR-08 Setup" evidence/runs/20261209-0253_dev-pool-b-R4/console.log; git statu`

## Final report (verbatim)

---

## Report: pool B, batch R4 (`FR-08 Accepted bodies (data-driven)`)

All 12 rows are written and ran on a fresh backend. Every row fails, and the failures look like product defects, not test defects. Each failed check is a read-back where the system's answer differs from the final case, so no fix round was made and nothing was committed.

### 1. Files

**Opened:**
- `skills/shared-rules.md` §1, §2 and the end of §3
- `skills/api-test-automation/SKILL.md` (the sections the brief lists)
- `postman/COLLECTION_DESIGN.md`: header, §1–§8, pool A "Pre-run results", all of §9 (§10 not read)
- `CLAUDE.md` (loaded with the session)
- `code-facts.md`
- `postman/environments/local.postman_environment.json`
- `postman/probes/pool-b_prerun.postman_collection.json`; `postman/probes/pool-a_prerun.postman_collection.json` (folder names only)
- From the collection: only the collection-level scripts, the `Pool B – FR-08 Checkout` folder (the full JSON of `FR-08 Setup` and the B-043 requests) and the `b…` variables, printed by a script
- `apis/pool-b/01_generation.md` (`## 0`, §1.3.a–b, the B-037 row), `02_audit.md` (counts, B-001..B-007, B-014, B-037 in §1, and §2), `03_extension.md`
- `--help` output of `scripts/collection_pool.py` and `newman_results.py` (the help text only, not their source)
- I did not open `api_specification.md` or the README: the case rows were enough.

**Written:**
- `/home/hg/source/software-testing/week06/postman/data/fr08_accepted_bodies.json` (new)
- `/tmp/claude-1000/s/535116457231/scratchpad/pool-b/fragment.json` and `build_r4.py` (scratch)
- The collection, changed only through `collection_pool.py put b`
- `/home/hg/source/software-testing/week06/evidence/runs/20261209-0253_dev-pool-b-R4/` (`results.md`, and the `## Results` section of `README.md`)

### 2. Requests and data rows added

The new sub-folder sits after `FR-08 Added cases`, at order 7. `FR-08 Setup` is still the first sub-folder. The earlier sub-folders, the 32 `b…` variables and the collection-level event are byte-identical to HEAD (checked by a script). No new variable was needed: `bBody` and `bCartBody` are local.

The six requests, named after §9.4 (`FR-08 <group> …`):
1. `FR-08 accepted bodies setup register buyer`: clears the case-level values and builds the e-mail `fr08.buyer.<id>.<run id>@example.com`. Its tests are named `<caseId> precondition: …`: data row has a case ID, P1 and P2 read by FR-08 Setup, status 200, `body.id` exists.
2. `… setup login buyer`: status 200 and `token`.
3. `… setup cart add P1`: 2 × P1, checked as `2xx`; sets `bCartTotal` = 2 × `bP1Price`.
4. `… case request`: `POST /api/checkout` with the row's body template, `<CART_TOTAL>` replaced as text. Status test `<caseId> status 2xx`; `(assumption)` is added only when the row's `statusAssumption` is true, and it is false in every row.
5. `… read-back orders`: `body length == 1`, `every body[*].total_amount == <cart total>`, `every body[*].status == "pending"`.
6. `… read-back cart`: `body length == 0`.

Every test name starts with the row's case ID.

There is one data row each for B-001, B-002, B-003, B-004, B-005, B-006, B-007, B-014, B-037, B-042, B-044 and B-045. Each body is the Request data text exactly as written. B-045 keeps the literal `1e20`, B-042 keeps its UTF-8 diacritics, and B-037 uses the audited form (`2xx`, no flag). Every row has `expectedStatus` `2xx` and `statusAssumption` false.

**Static check:**
- The collection parses after `put`.
- Every script passes `node --check`, and every row's body is valid JSON once the marker is replaced.
- No test is always true, and no check sits inside an `if`: the status check is a single `pm.expect`.

**One naming conflict, kept as written:** these shared request names start with `FR-08`, as §9.4 says, although §9.11 says a request that belongs to no case starts with `Pool B setup`. With `--id-from assertion`, `results.md` shows no `FR-08` pseudo-case, so the names cause no problem.

### 3. Run evidence (one run)

`evidence/runs/20261209-0253_dev-pool-b-R4/`, exit code 1.

From `results.md`, verbatim:
- `Run of `HW06 EShop API` started 2026-12-09T02:53:22+07:00: 12 iteration(s), 108 request(s), 216 assertion(s), 20 failed.`
- Failed rows (first failure):
  - B-001: `1 / 12 | Fail | B-001 read-back: GET /api/cart → body length == 0: expected [ { id: 1, …(3) } ] to have a length of +0 but got 1 | 55`
  - B-002: `2 / 12 | Fail | B-002 read-back: GET /api/orders/my-orders → every body[*].total_amount == <cart total>: total_amount values [1] vs <cart total> 60000000: expected false to be true | 164`
  - B-003: `2 / 12 … total_amount values [null] vs <cart total> 60000000 … | 272`
  - B-004: `2 / 12 … total_amount values [null] … | 380`
  - B-005: `2 / 12 … total_amount values ["abc"] … | 489`
  - B-006: `2 / 12 … total_amount values [0] … | 597`
  - B-007: `2 / 12 … total_amount values [-200000] … | 705`
  - B-014: `1 / 12 | Fail | B-014 read-back: GET /api/cart → body length == 0: expected [ { id: 1, …(3) } ] to have a length of +0 but got 1 | 814`
  - B-037: `1 / 12 … GET /api/cart → body length == 0 … | 924`
  - B-042: `1 / 12 … GET /api/cart → body length == 0 … | 1034`
  - B-044: `2 / 12 … total_amount values [1] vs <cart total> 60000000 … | 1144`
  - B-045: `2 / 12 … total_amount values [100000000000000000000] vs <cart total> 60000000 … | 1253`
- `Cases: 12 executed, 0 passed, 12 failed, 0 without assertions.`
- `Requests without a case ID (setup, helpers): 36, 0 failed.`

**Checks:**
- `FR-08 Setup` ran first in all 12 iterations (12 `❏ … / FR-08 Setup` headers, each before the data folder; `console.log` l. 7 then l. 45 in iteration 1).
- There are 108 `X-Student-Id: 23120046` lines for 108 requests.
- In `report.json`, every checkout answered `200 {"message":"Checkout successful","orderId":n}`, and the bodies left as the data rows (B-045 with `1e20`).

### 4. Triage (verdicts proposed; the student decides)

I found no test defect and no environment problem: requests and assertions match the final cases. In every row the status, `body length == 1` and `status == "pending"` passed. B-014's `pending` passed even though the request sent `"status": "delivered"`.

- **Candidate product defect, cart not emptied after a successful checkout** ([SRS] FR-08 l. 108). This fails in all 12 rows. Failed assertions at `console.log` l. 112, 221, 329, 437, 546, 654, 762, 872, 982, 1092, 1201, 1310. It is the same finding as in batches R1–R3.
- **Candidate product defect, the client `total_amount` is stored instead of the recomputed cart total** ([SRS] FR-08 l. 107; `02_audit.md` §2 §1.1 Q1, Q2). This fails in 8 rows. Each line below is from `console.log`:
  - B-002: stored 1 (l. 212)
  - B-003: stored null (l. 320)
  - B-004: stored null (l. 428)
  - B-005: stored "abc" (l. 537)
  - B-006: stored 0 (l. 645)
  - B-007: stored -200000 (l. 753)
  - B-044: stored 1 after sending `true` (l. 1192)
  - B-045: stored 1e20 (l. 1301)

  B-001, B-014, B-037 and B-042 send the correct total, so their total check passes.

None of these failures rests on an `[ASSUMPTION]`, so none is a specification-gap finding. No fix rounds were used, and no `FR-08 Setup` change was needed.

### 5. Not verified
- `Not verified: CI group selection (knownDefectCases / ciGroup) on these data rows – ciGroup was unset in the dev run.`
- `Not verified: the README file table lists results.md with no size – it was written after the wrapper made the index.`

Nothing is committed or staged. The pool C files in `git status` (`apis/pool-c/agent-runs/26_requests-R4_brief.md`, `evidence/runs/20261209-0253_dev-pool-c-R4/`) belong to the other session and were not touched.
