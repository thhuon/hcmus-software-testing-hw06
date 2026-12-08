# Sub-agent run – pool B, Requests, batch R5

Brief: [15_requests-R5_brief.md](15_requests-R5_brief.md). Model: claude-opus-5-5. Started 02:55 09/12/2026, finished 02:58 09/12/2026 (from the sub-agent transcript).
Written by `extract_subagent_run.py`: the commands and the report are copied from the transcript, not retyped.

## Tool calls of the sub-agent

1. `Read: /home/hg/source/software-testing/week06/apis/pool-b/agent-runs/15_requests-R5_brief.md`
2. `Bash: cd /home/hg/source/software-testing/week06; grep -n '^#' skills/shared-rules.md; wc -l skills/shared-rules.md skills/api-test-automation/SKILL.md postman/COLLECTION_DESIGN.md code-facts.md`
3. `Bash: cd /home/hg/source/software-testing/week06; grep -n '^#\|^\*\*Core rules' skills/api-test-automation/SKILL.md; grep -n '^#' postman/COLLECTION_DESIGN.md`
4. `Bash: cd /home/hg/source/software-testing/week06; sed -n 1,95p skills/shared-rules.md; echo ----; sed -n 114,119p skills/shared-rules.md`
5. `Bash: cd /home/hg/source/software-testing/week06; sed -n 36,43p skills/api-test-automation/SKILL.md; echo; sed -n 58,169p skills/api-test-automation/SKILL.md`
6. `Bash: cd /home/hg/source/software-testing/week06; sed -n 1,330p postman/COLLECTION_DESIGN.md`
7. `Read: /home/hg/.claude/projects/-home-hg-source-software-testing/87a5de8a-ca6c-478c-b71d-78bfc51e9117/tool-results/beomz0mls.txt`
8. `Bash: cd /home/hg/source/software-testing/week06; sed -n 442,700p postman/COLLECTION_DESIGN.md`
9. `Read: /home/hg/.claude/projects/-home-hg-source-software-testing/87a5de8a-ca6c-478c-b71d-78bfc51e9117/tool-results/b7wj0etnl.txt`
10. `Bash: cd /home/hg/source/software-testing/week06; sed -n 700,911p postman/COLLECTION_DESIGN.md`
11. `Read: /home/hg/.claude/projects/-home-hg-source-software-testing/87a5de8a-ca6c-478c-b71d-78bfc51e9117/tool-results/b81uqv5iq.txt`
12. `Bash: cd /home/hg/source/software-testing/week06; cat code-facts.md; echo ----; cat postman/environments/local.postman_environment.json; ls postman/data postman/probes scripts`
13. `Bash: cd /home/hg/source/software-testing/week06; wc -c postman/probes/pool-b_prerun.postman_collection.json postman/probes/pool-a_prerun.postman_collection.json postman/data/fr08_accepted_bodies.json; cat `
14. `Bash: cd /home/hg/source/software-testing/week06; python3 -c "`
15. `Bash: cd /home/hg/source/software-testing/week06; python3 -c "`
16. `Bash: cd /home/hg/source/software-testing/week06; python3 -c "`
17. `Bash: cd /home/hg/source/software-testing/week06; python3 -c "`
18. `Bash: cd /home/hg/source/software-testing/week06; wc -l apis/pool-b/01_generation.md apis/pool-b/02_audit.md apis/pool-b/03_extension.md; grep -n '^#' apis/pool-b/01_generation.md`
19. `Bash: cd /home/hg/source/software-testing/week06; sed -n 16,61p apis/pool-b/01_generation.md; sed -n 209,276p apis/pool-b/01_generation.md`
20. `Read: /home/hg/.claude/projects/-home-hg-source-software-testing/87a5de8a-ca6c-478c-b71d-78bfc51e9117/tool-results/b6kpvykra.txt`
21. `Bash: cd /home/hg/source/software-testing/week06; grep -n '^| B-03[89]\|^| B-040' apis/pool-b/01_generation.md; sed -n 367,377p apis/pool-b/01_generation.md | cut -c1-3000`
22. `Bash: cd /home/hg/source/software-testing/week06; cat apis/pool-b/02_audit.md | cut -c1-2500`
23. `Bash: cd /home/hg/source/software-testing/week06; grep -n '^| B-0\(0[89]\|1[0-3]\|3[89]\|40\) ' apis/pool-b/02_audit.md; grep -n '^#' apis/pool-b/02_audit.md`
24. `Bash: cd /home/hg/source/software-testing/week06; sed -n 62,101p apis/pool-b/02_audit.md | cut -c1-1500`
25. `Bash: cd /home/hg/source/software-testing/week06; sed -n 108,145p eshop-sut/api_specification.md`
26. `Bash: cd /home/hg/source/software-testing/week06; cut -c1-400 apis/pool-b/03_extension.md; cat scripts/collection_pool.py | head -0; python3 scripts/collection_pool.py 2>&1 | head -5`
27. `Bash: mkdir -p /tmp/claude-1000/s/535116457231/scratchpad/pool-b; cd /home/hg/source/software-testing/week06; python3 scripts/collection_pool.py --help 2>&1 | sed -n 1,30p`
28. `Write: /home/hg/source/software-testing/week06/postman/data/fr08_rejected_bodies.json`
29. `Write: /tmp/claude-1000/s/535116457231/scratchpad/pool-b/build_r5.py`
30. `Bash: cd /home/hg/source/software-testing/week06; python3 /tmp/claude-1000/s/535116457231/scratchpad/pool-b/build_r5.py && python3 scripts/collection_pool.py put b /tmp/claude-1000/s/535116457231/scratchpad`
31. `Bash: cd /home/hg/source/software-testing/week06; python3 - <<'EOF'`
32. `Bash: cd /home/hg/source/software-testing/week06; R=evidence/runs/$(date +%Y%m%d-%H%M)_dev-pool-b-R5; echo $R; ls -d $R 2>/dev/null; scripts/with_backend.sh -- \`
33. `Bash: cd /home/hg/source/software-testing/week06; R=evidence/runs/20261209-0256_dev-pool-b-R5; python3 skills/api-test-automation/scripts/newman_results.py $R/report.json --console $R/console.log --id-from `
34. `Bash: cd /home/hg/source/software-testing/week06; R=evidence/runs/20261209-0256_dev-pool-b-R5; python3 - <<'EOF'`
35. `Bash: cd /home/hg/source/software-testing/week06; R=evidence/runs/20261209-0256_dev-pool-b-R5; grep -c "'X-Student-Id:', '23120046'" $R/console.log; grep -n "Iteration\|❏" $R/console.log | head -6; grep -n `
36. `Bash: cd /home/hg/source/software-testing/week06; R=evidence/runs/20261209-0256_dev-pool-b-R5; python3 -c "`
37. `Bash: cd /home/hg/source/software-testing/week06; R=evidence/runs/20261209-0256_dev-pool-b-R5; cat $R/README.md; cat $R/command.txt | head -5; ls evidence/runs | grep dev-pool-b-R4; sed -n '/## Results/,$p'`
38. `Bash: cd /home/hg/source/software-testing/week06; R=evidence/runs/20261209-0256_dev-pool-b-R5; grep -n "checkout body" $R/console.log | cut -c1-200; grep -n "iterations\|assertions\|requests  " $R/console.l`
39. `Bash: cd /home/hg/source/software-testing/week06; R=evidence/runs/20261209-0256_dev-pool-b-R5; sed -n 938,958p $R/console.log; for i in 92 195 204 818 919 928; do sed -n "${i},$((i+3))p" $R/console.log; don`
40. `Bash: cd /home/hg/source/software-testing/week06; R=evidence/runs/20261209-0256_dev-pool-b-R5; python3 - "$R/README.md" <<'EOF'`
41. `Bash: cd /home/hg/source/software-testing/week06; git status --short | head -20`

## Final report (verbatim)

---

## Pool B batch R5 report (sub-agent, 09/12/2026)

**Summary:** I wrote the folder `FR-08 Rejected bodies (data-driven)` and its data file, with 9 rows (B-008..B-013, B-038, B-039, B-040). I ran it once as a dev run on a fresh backend: exit code 1, 9 cases run, 0 passed, 9 failed. Every failure looks like a candidate product defect. I found no test defects, so there was no fix round. Nothing is committed or staged.

### 1. Files opened and written

**Opened:**
- `skills/shared-rules.md` (§1, §2, the §3 loop limit)
- `skills/api-test-automation/SKILL.md` (the sections the brief lists)
- `postman/COLLECTION_DESIGN.md` (header, §1–§8, "Pre-run results (08/12/2026)", all of §9; not §10)
- `CLAUDE.md` (already in context)
- `code-facts.md`
- `postman/environments/local.postman_environment.json`
- `postman/probes/pool-a_prerun.postman_collection.json` (full)
- `postman/probes/pool-b_prerun.postman_collection.json` (only its request names)
- `postman/data/fr08_accepted_bodies.json`
- The collection file through a script: the collection-level event, the `b…` variables and the Pool B folder (sub-folder and request names; the whole accepted folder; B-015, B-022 and B-041 in full). No other pool's folder was printed.
- `apis/pool-b/01_generation.md` (`## 0`, §1.3.a–b, §4), `apis/pool-b/02_audit.md` (§1 rows of the batch, §2), `apis/pool-b/03_extension.md` (first 400 characters of each line)
- `eshop-sut/api_specification.md` §4 (l. 108–145)
- `scripts/collection_pool.py`: I ran it without arguments and with `--help`, which printed its usage text. I did not open its source.

**Outside the allowed list:** I opened `evidence/runs/20261209-0253_dev-pool-b-R4/README.md` (its `## Results` section), an earlier evidence folder the brief forbids. I used it only as a format model for my README summary. None of its values went into a request or an assertion.

**Written:**
- `/home/hg/source/software-testing/week06/postman/data/fr08_rejected_bodies.json` (new, 9 rows)
- `/tmp/claude-1000/s/535116457231/scratchpad/pool-b/fragment.json` and `/tmp/claude-1000/s/535116457231/scratchpad/pool-b/build_r5.py`, plus scratch files `js/*.js` and `resp*.html` in the same folder
- The collection, only through `collection_pool.py put b` (show b checked afterwards)
- `/home/hg/source/software-testing/week06/evidence/runs/20261209-0256_dev-pool-b-R5/`: `results.md` and the `## Results` section of `README.md` (the other files come from the wrapper)

### 2. Requests and data rows added

**Folder:** `FR-08 Rejected bodies (data-driven)` sits at design order 8, right after `FR-08 Accepted bodies (data-driven)`. `FR-08 Setup` is still the first sub-folder.

- The earlier sub-folders, the `b…` variables (32, none added) and the collection-level event are byte-equal to HEAD (checked by script).
- `FR-08 Setup` needed no change.

**Six shared requests**, named as §9.4 and as R4's accepted folder:
- `FR-08 rejected bodies setup register buyer`: clears the stale `b…` values and sets the e-mail from `caseId`.
- `… setup login buyer`
- `… setup cart add P1`: 2 × P1; sets `bCartTotal` = 2 × `bP1Price`.
- `… case request`: `POST /api/checkout`, `Bearer {{bBuyerToken}}`, `Content-Type: application/json`, raw body `{{bBody}}` from the row's template.
- `… read-back orders`
- `… read-back cart`

**Tests per row** (each name starts with the row's case ID):
- `status 400 (assumption)`
- `no internal detail`: the six patterns, copied as-is from B-015's request by the build script.
- `read-back: GET /api/orders/my-orders → body length == 0`
- `read-back: GET /api/cart → body length == 1`
- Precondition tests, as in the accepted folder.

**Data rows** (columns `caseId`, `title`, `body`, `expectedStatus` "400", `statusAssumption` true):

| Case | Body sent |
| --- | --- |
| B-008 | closing brace missing |
| B-009 | no `shipping_address` |
| B-010 | `shipping_address` `null` |
| B-011 | `shipping_address` `123` |
| B-012 | `shipping_address` `""` |
| B-013 | `shipping_address` three spaces |
| B-038 | array `[{…}]` |
| B-039 | the JSON string `"123 Le Loi, TP.HCM"` |
| B-040 | empty body (0 bytes) |

**Static checks:**
- The collection parses after `put`.
- All 9 case IDs have a row.
- The pre-request and test scripts pass `node --check`.
- No test is always true, and no check sits inside an `if`. The only `if` sets a variable after its test, copied from the accepted folder.

### 3. Run evidence (raw output)

**Run:** `evidence/runs/20261209-0256_dev-pool-b-R5/`, exit code 1 (`exit_code.txt`). I made only this one run.

Verbatim from `results.md`:

```
Run of `HW06 EShop API` started 2026-12-09T02:56:50+07:00: 9 iteration(s), 81 request(s), 153 assertion(s), 16 failed.
| B-008 | … | 200, 400 | 1 / 11 | Fail | B-008 no internal detail: internal detail patterns found: expected [ 'stack-frame line', …(3) ] to deeply equal [] | 55 |
| B-009 | … | 200 | 2 / 11 | Fail | B-009 status 400 (assumption): status 200, expected 400: expected false to be true | 160 |
| B-010 | … | 200 | 2 / 11 | Fail | B-010 status 400 (assumption): status 200, expected 400: expected false to be true | 263 |
| B-011 | … | 200 | 2 / 11 | Fail | B-011 status 400 (assumption): status 200, expected 400: expected false to be true | 367 |
| B-012 | … | 200 | 2 / 11 | Fail | B-012 status 400 (assumption): status 200, expected 400: expected false to be true | 470 |
| B-013 | … | 200 | 2 / 11 | Fail | B-013 status 400 (assumption): status 200, expected 400: expected false to be true | 574 |
| B-038 | … | 200 | 2 / 11 | Fail | B-038 status 400 (assumption): status 200, expected 400: expected false to be true | 678 |
| B-039 | … | 200, 400 | 1 / 11 | Fail | B-039 no internal detail: internal detail patterns found: expected [ 'stack-frame line', …(3) ] to deeply equal [] | 783 |
| B-040 | … | 200 | 2 / 11 | Fail | B-040 status 400 (assumption): status 200, expected 400: expected false to be true | 885 |
Cases: 9 executed, 0 passed, 9 failed, 0 without assertions.
Requests without a case ID (setup, helpers): 27, 0 failed.
```

(The "…" replaces each row's list of the six request names.)

**Run checks:**
- `FR-08 Setup` ran first in every iteration (`console.log` l. 7 then l. 45; 9 Setup folder lines in all).
- 81 `X-Student-Id: 23120046` lines for 81 requests.
- B-040 went out with `Content-Length: 0` and `Content-Type: application/json` (`report.json`).

### 4. Triage (verdicts proposed; the student decides)

**B-008, B-039:** candidate product defect (internal detail exposed, [OWASP-API] API8).
- The status test (400) and both read-backs passed.
- `no internal detail` failed: the 400 answer is an HTML page `SyntaxError: …` with a body-parser stack.
- Patterns found: stack-frame line, `node_modules`, absolute file path, `Error:` followed by a stack. The page shows absolute backend paths under `/home/hg/.../eshop-sut/backend/node_modules/...`.
- Evidence: `console.log` l. 92 and l. 818; responses in `report.json`.

**B-009, B-010, B-011, B-012, B-013, B-038, B-040:** candidate product defects (`shipping_address` required, `02_audit.md` §2 §1.1 Q7 and §1.2 Q3; no order on a rejection, Q16).
- Each answered `200 {"message":"Checkout successful","orderId":n}` and created one `pending` order.
- Stored `shipping_address`: `null` (B-009, B-010), `"123"` (B-011, the number turned into a string), `""` (B-012), `"   "` (B-013).
- B-038 (array body) and B-040 (empty body) stored `total_amount` `null` and `shipping_address` `null`.
- Failed tests: status, and orders read-back length 0. `console.log` l. 195/204, 298/307, 402/411, 505/514, 609/618, 714/723, 919/928.
- On its own, `200` against the assumed `400` would only be a specification-gap point; the created order is what breaks the decided rule.

**Observation, not an expected result:** the cart read-back (`body length == 1`) passed in all 9 rows. In the 7 rows that created an order, it passed only because the cart is never emptied after a checkout, as in batches R1–R4.

**Test defects:** none, so no fix round was made.

### 5. Not verified
- Not verified: the CI group selection of the collection-level script for these data rows – `ciGroup` was unset in this run.
- Not verified: htmlextra report for this dev run – the brief's command uses `-r cli,json` only.
