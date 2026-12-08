# Sub-agent run – pool B, Requests, batch R1

Brief: [15_requests-R1_brief.md](15_requests-R1_brief.md). Model: claude-opus-5-5. Started 02:32 09/12/2026, finished 02:38 09/12/2026 (from the sub-agent transcript).
Written by `extract_subagent_run.py`: the commands and the report are copied from the transcript, not retyped.

## Tool calls of the sub-agent

1. `Read: /home/hg/source/software-testing/week06/apis/pool-b/agent-runs/15_requests-R1_brief.md`
2. `Bash: grep -n '^#' skills/shared-rules.md && wc -l skills/shared-rules.md skills/api-test-automation/SKILL.md postman/COLLECTION_DESIGN.md code-facts.md`
3. `Bash: sed -n 1,95p skills/shared-rules.md && sed -n 114,119p skills/shared-rules.md`
4. `Bash: cat skills/api-test-automation/SKILL.md`
5. `Bash: grep -n '^#' postman/COLLECTION_DESIGN.md`
6. `Read: /home/hg/source/software-testing/week06/postman/COLLECTION_DESIGN.md`
7. `Read: /home/hg/source/software-testing/week06/postman/COLLECTION_DESIGN.md`
8. `Read: /home/hg/source/software-testing/week06/postman/COLLECTION_DESIGN.md`
9. `Bash: cat code-facts.md && cat postman/environments/local.postman_environment.json`
10. `Bash: for s in "System under test" "Source of truth" "Postman / Newman" "Parallel sessions"; do :; done; echo "(CLAUDE.md already loaded in context)"; cat postman/probes/pool-b_prerun.postman_collection.jso`
11. `Bash: python3 -c "`
12. `Bash: cat postman/probes/pool-a_prerun.postman_collection.json; echo; python3 -c "`
13. `Bash: cd /home/hg/source/software-testing/week06/apis/pool-b && wc -l 01_generation.md 02_audit.md 03_extension.md && grep -n '^#' 01_generation.md 02_audit.md 03_extension.md`
14. `Bash: cd /home/hg/source/software-testing/week06/apis/pool-b && sed -n 1,61p 01_generation.md && sed -n 249,276p 01_generation.md`
15. `Bash: cd /home/hg/source/software-testing/week06/apis/pool-b && cat 02_audit.md`
16. `Bash: cd /home/hg/source/software-testing/week06/apis/pool-b && grep -nE '^\| B-01[5-9] |^\| B-020 ' 02_audit.md; sed -n 62,101p 02_audit.md`
17. `Bash: head -c 1500 apis/pool-b/03_extension.md; echo; sed -n 1,140p eshop-sut/api_specification.md`
18. `Bash: python3 scripts/collection_pool.py --help 2>&1 | head -30; python3 scripts/collection_pool.py show b 2>&1 | head -20; ls postman/data/ evidence/runs | tail -5; git status --short | head`
19. `Bash: mkdir -p /tmp/claude-1000/s/535116457231/scratchpad/pool-b && cd /home/hg/source/software-testing/week06 && grep -o 'Pool B – FR-08 Checkout\|FR-08 Domain – cart, owner, default address' postman/COLLE`
20. `Write: /tmp/claude-1000/s/535116457231/scratchpad/pool-b/build_fragment.py`
21. `Bash: cd /tmp/claude-1000/s/535116457231/scratchpad/pool-b && python3 build_fragment.py fragment.json && python3 - <<'EOF'`
22. `Bash: cd /tmp/claude-1000/s/535116457231/scratchpad/pool-b && python3 - <<'EOF'`
23. `Bash: python3 scripts/collection_pool.py put b /tmp/claude-1000/s/535116457231/scratchpad/pool-b/fragment.json && python3 scripts/collection_pool.py show b && python3 -c "`
24. `Bash: TS=$(date +%Y%m%d-%H%M) && RUN=evidence/runs/${TS}_dev-pool-b-R1 && echo $RUN && scripts/with_backend.sh -- \`
25. `Bash: RUN=evidence/runs/20261209-0235_dev-pool-b-R1 && python3 skills/api-test-automation/scripts/newman_results.py $RUN/report.json --console $RUN/console.log > $RUN/results.md; echo "exit $?"; cat $RUN/re`
26. `Bash: RUN=evidence/runs/20261209-0235_dev-pool-b-R1 && head -60 $RUN/console.log`
27. `Bash: RUN=evidence/runs/20261209-0235_dev-pool-b-R1 && grep -nE '↳|POST http|GET http|PUT http|✓|[0-9]+\. |cart total|cart body' $RUN/console.log | sed -n 20,400p | grep -v X-Student | head -200`
28. `Bash: RUN=evidence/runs/20261209-0235_dev-pool-b-R1 && sed -n 476,540p $RUN/console.log; cat $RUN/README.md`
29. `Bash: python3 - <<'EOF'`
30. `Edit: /home/hg/source/software-testing/week06/evidence/runs/20261209-0235_dev-pool-b-R1/README.md`
31. `Bash: cd /home/hg/source/software-testing/week06/evidence/runs/20261209-0235_dev-pool-b-R1 && python3 - <<'EOF'`
32. `Bash: sed -i 's/\*\*Not run:\*\* none of the 6 cases of the batch./**Not run:** nothing; all 6 cases of the batch ran./' evidence/runs/20261209-0235_dev-pool-b-R1/README.md && cd /tmp/claude-1000/s/53511645`
33. `Bash: cd /tmp/claude-1000/s/535116457231/scratchpad/pool-b && sed -i "238s/FR-08 Setup {p} catalogue price/Pool B setup {p} catalogue price/" build_fragment.py && python3 build_fragment.py fragment.json && `
34. `Bash: TS=$(date +%Y%m%d-%H%M) && RUN=evidence/runs/${TS}_dev-pool-b-R1 && [ ! -e $RUN ] || RUN=${RUN}-2; echo $RUN && scripts/with_backend.sh -- \`
35. `Bash: RUN=evidence/runs/20261209-0237_dev-pool-b-R1 && sed -n 1,12p $RUN/console.log; grep -c "'X-Student-Id:', '23120046'" $RUN/console.log; grep -nE '^ +[0-9]+\. |^ ?[0-9]+\.  AssertionError|❏' $RUN/conso`
36. `Bash: python3 - <<'EOF'`
37. `Bash: cd /home/hg/source/software-testing/week06/evidence/runs/20261209-0237_dev-pool-b-R1 && python3 - <<'EOF'`
38. `Bash: git status --short && python3 -c "`

## Final report (verbatim)

---

## Pool B batch R1 (B-015..B-020): requests written and dev-run twice

All 6 cases fail in both dev runs. Triage found no wrong request or assertion. The 8 failed tests are candidate product defects, listed in section 4. The only test defect was a naming problem in the results count; it was fixed in round 1 and the second run gave the same 8 failures.

### 1. Files opened and written
**Opened (only what the brief allows):**
- `skills/shared-rules.md`: §1, §2 and the last bullet of §3.
- `skills/api-test-automation/SKILL.md`.
- `postman/COLLECTION_DESIGN.md`: header, §1–§8, the pool A "Decisions needed / Not verified / Orchestrator review" between §8 and the pre-run (cited by §9 as pool A decisions 4, 5, 9, 10), "Pre-run results", all of §9. §10 was not read.
- `CLAUDE.md` (already in context), `code-facts.md`, `postman/environments/local.postman_environment.json`.
- Both probe collections: `postman/probes/pool-b_prerun.postman_collection.json` and `postman/probes/pool-a_prerun.postman_collection.json`.
- `postman/HW06_EShop_API.postman_collection.json`: printed by script, only info, collection-level event, variable keys and the pool B part (empty at the start).
- `apis/pool-b/01_generation.md` (`## 0` and §1.3.b), `apis/pool-b/02_audit.md` (§1 and §2), the first 1.5 KB of `apis/pool-b/03_extension.md`.
- `eshop-sut/api_specification.md` §1–§4.4.
- `scripts/collection_pool.py --help` (its usage text only, not the source).

**Written:**
- Builder script: `/tmp/claude-1000/s/535116457231/scratchpad/pool-b/build_fragment.py`.
- Fragment: `/tmp/claude-1000/s/535116457231/scratchpad/pool-b/fragment.json`, plus `fragment_run1.json`, `run1.out` and `run2.out` in the same folder.
- The collection, changed only through `python3 scripts/collection_pool.py put b …` (twice).
- Evidence: `/home/hg/source/software-testing/week06/evidence/runs/20261209-0235_dev-pool-b-R1/` and `/home/hg/source/software-testing/week06/evidence/runs/20261209-0237_dev-pool-b-R1/`. The wrapper wrote these folders; I added `results.md` and the `## Results` section of each `README.md`.
- No data file: this batch has no data-driven folder.
- Nothing committed, no `git add`.

### 2. Requests added
**Top folder `Pool B – FR-08 Checkout`:**
- Sub-folder order: `FR-08 Setup` first, then `FR-08 Domain – cart, owner, default address`.
- 32 `b…` variables from §9.2:
  - Run-level, with initial values: `bBuyerPassword`, `bOtherPassword`, `bAdminEmail`, `bAdminPassword`, `bAddress`, `bMalformedToken`, and `bJwtKey` (decision 5a, with a note on where the key comes from).
  - Run-level, set by script and empty in the file: `bP1Id`, `bP1Name`, `bP1Price`, `bP2Id`, `bP2Name`, `bP2Price`, `bAdminToken`.
  - Case-level: 18 variables, empty in the file and unset by each case's first request.
- Every request is `noauth` and sends an explicit `Authorization: Bearer …` header. Requests with a body send an explicit `Content-Type: application/json`.

**FR-08 Setup** (3 requests):
- `Pool B setup read products`: precondition "at least 2 products"; stores P1/P2 id and name.
- `Pool B setup read P1 price` and `Pool B setup read P2 price`: precondition that the price is a number; stored with `Number()`.

**Cases** (each case's first request has `<ID> precondition: P1 and P2 read by FR-08 Setup`; every setup request has its own precondition tests):

| Case | Requests | Case tests |
| --- | --- | --- |
| B-015 | 5: register buyer, login buyer (sets `bCartTotal` = 0), `B-015 checkout with an empty cart`, read-back orders, read-back cart | `status 400 (assumption)`, `no internal detail`, orders length == 0, cart length == 0 |
| B-016 | 7: buyer; cart 1 x P1; cart 3 x P2 (total = P1 + 3 × P2); `B-016 checkout with two different products`; read-backs | status 2xx; orders length == 1, every total_amount == `<cart total>`, every status == "pending"; cart length == 0 |
| B-017 | 7: buyer; cart 1 x P1; cart 1 x P1 again (total = 2 × P1); `B-017 checkout with the same product added twice`; read-backs | same as B-016 |
| B-018 | 6: buyer (extra test: catalogue price of P1 is not 1); cart "P1 with price 1, quantity 2" (total = 2 × P1); `B-018 checkout after a cart price of 1`; read-backs | same as B-016 |
| B-019 | 10: buyer; other user; buyer cart 1 x P1; other user's cart 3 x P2 (total = P1); `B-019 checkout while another user has a cart`; read-backs; `B-019 read-back cart (other user's token)` | same as B-016, plus `read-back (other user's token): GET /api/cart → body length == 1` (audit correction) |
| B-020 | 7: buyer; `B-020 setup profile address` (PUT /api/users/me, body from the Preconditions); cart 2 x P1; `B-020 checkout without shipping_address, profile address set` (body `{"total_amount": {{bCartTotal}}}`); read-backs | `status 400 (assumption)`, `no internal detail`, orders length == 0, cart length == 1 |

**Static check:**
- The collection parses after `put`, and every case has its requests.
- All 61 scripts pass `node --check`.
- No `pm.test` sits inside an `if`, and no test is always true.
- The setup folder is the first sub-folder.

### 3. Run evidence (raw output)
**Run 1:** `evidence/runs/20261209-0235_dev-pool-b-R1/`, exit code 1.
- Run line: `Run of HW06 EShop API started 2026-12-09T02:35:45+07:00: 1 iteration(s), 45 request(s), 79 assertion(s), 8 failed.`
- Counts lines:
  ```
  Cases: 7 executed, 1 passed, 6 failed, 0 without assertions.
  Requests without a case ID (setup, helpers): 0, 0 failed.
  ```
  The 7th "case" is a row `FR-08` made of the setup requests (0 / 6 failed, Pass). That is the test defect fixed below.
- The failed rows are the same as in run 2.

**Run 2 (after fix round 1):** `evidence/runs/20261209-0237_dev-pool-b-R1/`, exit code 1.
```
Run of `HW06 EShop API` started 2026-12-09T02:37:08+07:00: 1 iteration(s), 45 request(s), 79 assertion(s), 8 failed.
| B-015 | B-015 setup register buyer<br>B-015 setup login buyer<br>B-015 checkout with an empty cart<br>B-015 read-back orders<br>B-015 read-back cart | 200 | 2 / 9 | Fail | B-015 status 400 (assumption): expected response to have status code 400 but got 200 | 44 |
| B-016 | B-016 setup register buyer<br>B-016 setup login buyer<br>B-016 setup cart 1 x P1<br>B-016 setup cart 3 x P2<br>B-016 checkout with two different products<br>B-016 read-back orders<br>B-016 read-back cart | 200 | 1 / 12 | Fail | B-016 read-back: GET /api/cart → body length == 0: expected [ { id: 1, …(3) }, { id: 2, …(3) } ] to have a length of +0 but got 2 | 93 |
| B-017 | B-017 setup register buyer<br>B-017 setup login buyer<br>B-017 setup cart 1 x P1<br>B-017 setup cart 1 x P1 again<br>B-017 checkout with the same product added twice<br>B-017 read-back orders<br>B-017 read-back cart | 200 | 1 / 12 | Fail | B-017 read-back: GET /api/cart → body length == 0: expected [ { id: 1, …(3) }, { id: 1, …(3) } ] to have a length of +0 but got 2 | 167 |
| B-018 | B-018 setup register buyer<br>B-018 setup login buyer<br>B-018 setup cart P1 with price 1, quantity 2<br>B-018 checkout after a cart price of 1<br>B-018 read-back orders<br>B-018 read-back cart | 200 | 1 / 12 | Fail | B-018 read-back: GET /api/cart → body length == 0: expected [ { id: 1, …(3) } ] to have a length of +0 but got 1 | 241 |
| B-019 | B-019 setup register buyer<br>B-019 setup login buyer<br>B-019 setup register other<br>B-019 setup login other<br>B-019 setup cart 1 x P1<br>B-019 setup cart other user 3 x P2<br>B-019 checkout while another user has a cart<br>B-019 read-back orders<br>B-019 read-back cart<br>B-019 read-back cart (other user's token) | 200 | 1 / 17 | Fail | B-019 read-back: GET /api/cart → body length == 0: expected [ { id: 1, …(3) } ] to have a length of +0 but got 1 | 306 |
| B-020 | B-020 setup register buyer<br>B-020 setup login buyer<br>B-020 setup profile address<br>B-020 setup cart 2 x P1<br>B-020 checkout without shipping_address, profile address set<br>B-020 read-back orders<br>B-020 read-back cart | 200 | 2 / 11 | Fail | B-020 status 400 (assumption): expected response to have status code 400 but got 200 | 408 |

Cases: 6 executed, 0 passed, 6 failed, 0 without assertions.
Requests without a case ID (setup, helpers): 3, 0 failed.
```
`console.log` checks:
- `FR-08 Setup` ran first (l. 5), then the domain folder (l. 43).
- The `'X-Student-Id:', '23120046', '->', <method>, http://localhost:3000/...` line appears 45 times, once per request.
- All setup preconditions passed (P1 = id 1, price 30000000; P2 = id 2, price 28000000).

### 4. Triage (proposed verdicts; the student decides)
Line numbers are from run 2's `console.log`; run 1 has the same lines. Response bodies were read from `report.json` for triage only, never as expected values.

**Test defect, fixed in round 1:**
- **Problem:** the setup requests were named `FR-08 Setup …`, and `newman_results.py` took `FR-08` as a case ID, so the counts showed a 7th "case" that passed.
- **Fix:** renamed the setup requests and their tests to `Pool B setup …`, ran `put` again and reran into a new folder. No request, body or assertion changed.

**Candidate product defects (8 tests):**
- **B-015, status:** `B-015 status 400 (assumption)` got 200 `{"message":"Checkout successful","orderId":1}` (l. 73–74). This is a product defect rather than a spec gap: the decided rule (§1.1 Q3) is any `4xx`, and 200 is not one, so the failure goes beyond the assumed exact code.
- **B-015, read-back:** orders length == 0 failed; there is 1 order with `total_amount` 0 (l. 82–83). An order was created from an empty cart ([SRS] FR-08 l. 105–106; Q3, Q16).
- **B-016..B-019, cart not emptied:** `read-back: GET /api/cart → body length == 0` failed after a successful checkout ([SRS] FR-08 l. 108). Remaining rows: B-016 2 (l. 164–165), B-017 2 (l. 238–239), B-018 1 (l. 303–304), B-019 1 (l. 397–398).
  - In the same cases the order checks pass: the stored total is the catalogue-price total, including B-018 where the cart price was 1, and the status is `pending`.
  - B-019's other user's cart is unchanged (passed).
- **B-020, status:** `B-020 status 400 (assumption)` got 200 (l. 455–456). A body without `shipping_address` is accepted with 2xx, not any 4xx (decision §1.1 Q7).
- **B-020, read-back:** orders length == 0 failed; 1 order with `shipping_address: null` (l. 464–465). That shows no fallback to the profile address, but the order still should not exist (Q7, Q16).

**Observation, not asserted by any case:** in B-017 the cart read-back shows 2 rows of P1 with quantity 1, not 1 row with quantity 2 as the case's precondition says ([SRS] FR-07 l. 96). No test checks the cart shape before checkout (the design has no such precondition), so this affects FR-07, not this batch's result.

### 5. Not verified, and points for the orchestrator
- Not verified: whether my `no internal detail` regex list matches pool A's – I wrote it from the words of pool A §6 / decision 9 and did not look at pool A's folder, which the brief excluded. The list: stack-frame line, `node_modules`, an absolute Unix path ending in .js/.ts/.json/.sqlite/.db, a Windows drive path, `SQLITE`, `Error:` followed by a stack. Please compare it with pool A's in the review.
- Not verified: the CI group skip for these requests – no CI run was made. The names start with `B-0NN `, so the collection-level regex `^([A-Z]-\d{3})\b` matches them, and the `Pool B setup …` requests are never skipped.
- No change is needed in the collection-level scripts, the environment or `COLLECTION_DESIGN.md`. One wording point for §9: it names the setup *folder* `FR-08 Setup`, while the setup *requests* inside it are now `Pool B setup …`. Their names cannot start with `FR-08`, because the results script would count them as a case.
- An unrelated folder `evidence/runs/20261209-0236_dev-pool-c-R1/` from the pool C session is in the working tree; I did not touch it.
