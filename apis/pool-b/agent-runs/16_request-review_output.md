# Sub-agent run – pool B, Review the requests

Brief: [16_request-review_brief.md](16_request-review_brief.md). Model: claude-opus-5-5. Started 02:58 09/12/2026, finished 03:06 09/12/2026 (from the sub-agent transcript).
Written by `extract_subagent_run.py`: the commands and the report are copied from the transcript, not retyped.

## Tool calls of the sub-agent

1. `Read: /home/hg/source/software-testing/week06/apis/pool-b/agent-runs/16_request-review_brief.md`
2. `Bash: cd /home/hg/source/software-testing/week06; sed -n '1,80p' skills/shared-rules.md | head -120; echo ----; grep -n '^#' skills/api-test-automation/SKILL.md`
3. `Bash: cd /home/hg/source/software-testing/week06; sed -n '16,43p;83,127p' skills/api-test-automation/SKILL.md; echo -----; grep -n '^#' skills/api-test-automation/review-rubric.md`
4. `Bash: cd /home/hg/source/software-testing/week06; wc -l postman/COLLECTION_DESIGN.md; grep -n '^#' postman/COLLECTION_DESIGN.md`
5. `Bash: cd /home/hg/source/software-testing/week06; sed -n '26,32p;16,25p' skills/api-test-automation/review-rubric.md; echo ----; sed -n '1,330p' postman/COLLECTION_DESIGN.md`
6. `Read: /home/hg/.claude/projects/-home-hg-source-software-testing/87a5de8a-ca6c-478c-b71d-78bfc51e9117/tool-results/bo8icaug6.txt`
7. `Bash: cd /home/hg/source/software-testing/week06; sed -n '442,640p' postman/COLLECTION_DESIGN.md`
8. `Bash: cd /home/hg/source/software-testing/week06; sed -n '641,914p' postman/COLLECTION_DESIGN.md`
9. `Read: /home/hg/.claude/projects/-home-hg-source-software-testing/87a5de8a-ca6c-478c-b71d-78bfc51e9117/tool-results/bp1fmsg5s.txt`
10. `Bash: mkdir -p /tmp/claude-1000/s/535116457231/scratchpad/pool-b-review; cd /tmp/claude-1000/s/535116457231/scratchpad/pool-b-review; cat > dump.py <<'EOF'`
11. `Bash: cd /home/hg/source/software-testing/week06/apis/pool-b; wc -l 01_generation.md 02_audit.md 03_extension.md; grep -n '^#' 01_generation.md 02_audit.md 03_extension.md`
12. `Bash: cd /home/hg/source/software-testing/week06/apis/pool-b; sed -n '16,61p' 01_generation.md; grep -n '^| B-0' 01_generation.md | cut -c1-12`
13. `Bash: cd /home/hg/source/software-testing/week06/apis/pool-b; sed -n '215,216p' 01_generation.md; python3 - <<'EOF'`
14. `Read: /home/hg/.claude/projects/-home-hg-source-software-testing/87a5de8a-ca6c-478c-b71d-78bfc51e9117/tool-results/b4m8w231v.txt`
15. `Bash: cd /home/hg/source/software-testing/week06/apis/pool-b; cat 02_audit.md`
16. `Read: /home/hg/.claude/projects/-home-hg-source-software-testing/87a5de8a-ca6c-478c-b71d-78bfc51e9117/tool-results/bpynoehrb.txt`
17. `Bash: cd /home/hg/source/software-testing/week06/apis/pool-b; cat 03_extension.md`
18. `Bash: cd /tmp/claude-1000/s/535116457231/scratchpad/pool-b-review; grep -nE '### FOLDER|>>> REQUEST|pm\.test\(' dump.txt | sed -E "s/pm\.test\(('[^']*'|\"[^\"]*\"|\'[^\']*\').*/TEST \1/" | sed 's/^\([0-9]*:`
19. `Bash: cd /tmp/claude-1000/s/535116457231/scratchpad/pool-b-review; sed -n '80,260p' dump.txt`
20. `Bash: cd /tmp/claude-1000/s/535116457231/scratchpad/pool-b-review; cat > uniform.py <<'EOF'`
21. `Bash: cd /tmp/claude-1000/s/535116457231/scratchpad/pool-b-review; sed -n '284,320p;336,420p;438,620p' dump.txt`
22. `Bash: cd /tmp/claude-1000/s/535116457231/scratchpad/pool-b-review; sed -n '626,700p;717,760p;796,870p' dump.txt | grep -v "patterns\[name\]\|'stack-frame\|'node_modules'\|'absolute file\|'SQLite name\|'SQL `
23. `Bash: cd /tmp/claude-1000/s/535116457231/scratchpad/pool-b-review; F="patterns\[name\]\|'stack-frame\|'node_modules'\|'absolute file\|'SQLite name\|'SQL statement\|'Error: followed\|const patterns\|^ *| };$`
24. `Bash: cd /tmp/claude-1000/s/535116457231/scratchpad/pool-b-review; F="patterns\[name\]\|'stack-frame\|'node_modules'\|'absolute file\|'SQLite name\|'SQL statement\|'Error: followed\|const patterns\|^ *| };$`
25. `Bash: cd /tmp/claude-1000/s/535116457231/scratchpad/pool-b-review; F="patterns\[name\]\|'stack-frame\|'node_modules'\|'absolute file\|'SQLite name\|'SQL statement\|'Error: followed\|const patterns\|^ *| };$`
26. `Bash: cd /tmp/claude-1000/s/535116457231/scratchpad/pool-b-review; F="patterns\[name\]\|'stack-frame\|'node_modules'\|'absolute file\|'SQLite name\|'SQL statement\|'Error: followed\|const patterns\|^ *| };$`
27. `Bash: cd /tmp/claude-1000/s/535116457231/scratchpad/pool-b-review; grep -nE '>>> REQUEST|### FOLDER' dump.txt | awk -F: '$1>1766'`
28. `Bash: cd /tmp/claude-1000/s/535116457231/scratchpad/pool-b-review; F="patterns\[name\]\|'stack-frame\|'node_modules'\|'absolute file\|'SQLite name\|'SQL statement\|'Error: followed\|const patterns\|^ *| };$`
29. `Bash: cd /tmp/claude-1000/s/535116457231/scratchpad/pool-b-review; F="patterns\[name\]\|'stack-frame\|'node_modules'\|'absolute file\|'SQLite name\|'SQL statement\|'Error: followed\|const patterns\|^ *| };$`
30. `Bash: cd /tmp/claude-1000/s/535116457231/scratchpad/pool-b-review; F="patterns\[name\]\|'stack-frame\|'node_modules'\|'absolute file\|'SQLite name\|'SQL statement\|'Error: followed\|const patterns\|^ *| };$`
31. `Bash: cd /tmp/claude-1000/s/535116457231/scratchpad/pool-b-review; sed -n '2658,2841p' dump.txt`
32. `Bash: cd /home/hg/source/software-testing/week06/postman/data; cat fr08_accepted_bodies.json; echo; cat fr08_rejected_bodies.json; echo; python3 -I -c "`
33. `Bash: cd /tmp/claude-1000/s/535116457231/scratchpad/pool-b-review; cat > check.py <<'EOF'`
34. `Bash: cd /tmp/claude-1000/s/535116457231/scratchpad/pool-b-review; cat > bodies.py <<'EOF'`
35. `Bash: cd /tmp/claude-1000/s/535116457231/scratchpad/pool-b-review; cat > databodies.py <<'EOF'`
36. `Bash: cd /tmp/claude-1000/s/535116457231/scratchpad/pool-b-review; cat > struct.py <<'EOF'`
37. `Bash: cd /home/hg/source/software-testing/week06/evidence/runs; ls 20261209-0244_dev-pool-b-R2/ 20261209-0248_dev-pool-b-R3/ 20261209-0253_dev-pool-b-R4/ 20261209-0256_dev-pool-b-R5/; wc -l 2026120{9-0244,9`
38. `Bash: cd /home/hg/source/software-testing/week06/evidence/runs; cat 20261209-0244_dev-pool-b-R2/results.md 20261209-0244_dev-pool-b-R2/README.md`
39. `Bash: cd /home/hg/source/software-testing/week06/evidence/runs; cut -c1-700 20261209-0248_dev-pool-b-R3/results.md | sed 's/<br>[^|]*//g'; sed -n '12,60p' 20261209-0248_dev-pool-b-R3/README.md`
40. `Bash: cd /home/hg/source/software-testing/week06/evidence/runs; for r in 20261209-0253_dev-pool-b-R4 20261209-0256_dev-pool-b-R5; do cut -c1-600 $r/results.md | sed 's/<br>[^|]*//g'; sed -n '12,60p' $r/READ`
41. `Bash: cd /tmp/claude-1000/s/535116457231/scratchpad/pool-b-review; python3 -I - <<'EOF'`
42. `Bash: cd /tmp/claude-1000/s/535116457231/scratchpad/pool-b-review; python3 -I -c "`
43. `Bash: cd /home/hg/source/software-testing/week06/apis/pool-b; grep -n '^| B-0' 03_extension.md | cut -c1-12; grep -n '^| B-0\(19\|28\|31\)' 02_audit.md | cut -c1-12`
44. `Write: /tmp/claude-1000/s/535116457231/scratchpad/pool-b-review/review.md`
45. `Bash: cd /home/hg/source/software-testing/week06/apis/pool-b; grep -n 'Checkout rejection\|Checkout success' 01_generation.md | head`
46. `Bash: cd /tmp/claude-1000/s/535116457231/scratchpad/pool-b-review; sed -i 's/'## 0' "Checkout rejection" ('01_generation.md' l. 52–55)/'## 0' "Checkout rejection" ('01_generation.md' l. 55)/' review.md; gre`

## Final report (verbatim)

---

I wrote the pool B request review to `/tmp/claude-1000/s/535116457231/scratchpad/pool-b-review/review.md`, under the heading `## Pool B – FR-08`. It found no request defect. All 50 final cases have their requests or data rows, and every test checks what its case says. There is one note about a precondition test that is always true (#1), two design points for the student (#2, #3), and nine notes on cases whose class the dev runs could not test (#4–#12). I changed no repository file, committed nothing and ran nothing against the system.

## 1. Files opened and scripts run

**Files opened:**
- `skills/shared-rules.md` §1.
- `skills/api-test-automation/SKILL.md`: Overview with the Core rules, "Requests of one API", "From the case format to a request", "Review the requests".
- `skills/api-test-automation/review-rubric.md`: the tables "Requests of one API" and "Review the requests".
- `postman/COLLECTION_DESIGN.md`: the header, §1–§8, "Pre-run results (08/12/2026)" and all of §9. I did not read §10. Because I printed in large chunks, my output also showed part of pool A's "Decisions needed" section, which sits between §8 and the pre-run results. I used nothing from it.
- `apis/pool-b/01_generation.md` (`## 0` and the case tables), `02_audit.md`, `03_extension.md`.
- `postman/data/fr08_accepted_bodies.json`, `postman/data/fr08_rejected_bodies.json`.
- `results.md` and `README.md` of the R2, R3, R4 and R5 dev runs.
- **Outside the brief:** I ran one `grep -c "X-Student-Id"` on `evidence/runs/20261209-0244_dev-pool-b-R2/console.log`. It returned 118, the same count the R2 README states. I used nothing else from that file.

**Scripts run**, all in `/tmp/claude-1000/s/535116457231/scratchpad/pool-b-review/`, all read-only, run with `python3 -I`:
- `dump.py`: wrote `dump.txt` with the collection-level scripts, the `b…` variables and the whole pool B folder. It touches no other pool's folder.
- `uniform.py`: compared the register and login setup requests across cases.
- `check.py`: built the 50 final cases (generation row plus the audit corrections plus the added cases), counted case IDs, and compared the expected test names with the actual ones, including the `(assumption)` suffix.
- `bodies.py`: compared each case request's method, path, `Authorization` header and body with the case's Request data.
- `databodies.py`: compared each data row's body, status and flag with its case.
- `struct.py`: checked auth, headers, `pm.test` inside an `if`, the unset of case-level variables in each case's first request, and that the `no internal detail` pattern lists are identical.

## 2. Summary table and findings table

### Summary of the eight checks

| # | Check | Result | How it was checked |
| --- | --- | --- | --- |
| 1 | Count | pass | `check.py`: case IDs from the request names (29 single cases: B-015..B-036, B-041, B-043, B-046..B-050) plus the `caseId` of both data files (12 accepted + 9 rejected rows) against the 50 final IDs: none missing, none extra, none in two places |
| 2 | Names | pass | `check.py` / `struct.py`: all 220 request names start with `B-NNN `, `Pool B setup` (3 requests) or the §9.4 data-folder names (`FR-08 accepted bodies …`, `FR-08 rejected bodies …`); every `pm.test` name starts with its request's case ID, with `Pool B setup precondition:`, or with the row's `caseId` (`id + …`) |
| 3 | Assertions against the final case | pass (no request defect); see the notes of "Classes the dev runs could not test" | `check.py` builds each final case (generation row + audit correction fields + added cases) and compares the expected test names (`<ID> status <code>[ (assumption)]` + one per Expected-assertion line) with the non-precondition test names: exact match for all 29 single cases, nothing missing, nothing extra; `databodies.py`: the 21 data rows' `body`, `expectedStatus`, `statusAssumption` equal the case's Request data, status and flag, and the data-folder test names give each row exactly its case's lines; `bodies.py`: every case request's method, path, `Authorization` and body against Request data; values read by eye in `dump.txt` (`<cart total>` variable used, `"pending"`, list lengths, `===` without conversion) |
| 4 | `(assumption)` | pass | `check.py`: the suffix is on the status test of the 21 status-flagged cases (B-008..B-013, B-015, B-020, B-021, B-025..B-030, B-032, B-038..B-041, B-046) and on `B-035 body.password absent`, `B-035 body.token absent`, on no other test; the data rows' `statusAssumption` equals the case flag (true for the 9 rejected rows, false for the 12 accepted rows, B-037 included after its audit correction); no test joins checks with different sources |
| 5 | No test always true; no `pm.test` inside an `if` | finding #1 | `struct.py` parses every `if (…)` statement of every script: none contains a `pm.test`; every test script read by eye in `dump.txt` (`every` is always paired with a `body length` line; a non-array body makes `list.every` throw, so the test fails) |
| 6 | State | pass, with design points #2 and #3 | `struct.py`: the first request of each of the 29 cases and of both data folders unsets all 18 case-level variables of §9.2; read by eye: every state-changing case has its read-backs (B-032 and B-047 change nothing and have none, as the cases say); each case registers its own buyer (and other user) and builds its own cart; B-031 uses the seed admin with the audit-corrected loop |
| 7 | Header | pass | `dump.py` prints the collection-level pre-request script: `pm.request.headers.upsert({ key: 'X-Student-Id', value: pm.variables.get('studentId') })` and `console.log` with `pm.variables.replaceIn(pm.request.url.toString())`; `struct.py`: no pool B request has an `X-Student-Id` header, no request has a duplicate or disabled header |
| 8 | Design rules of §9 | pass | `struct.py`: `FR-08 Setup` is the first sub-folder; all 220 requests `noauth`, no folder-level auth or script; `bodies.py`: B-025 no `Authorization`, B-026 `Bearer {{bMalformedToken}}`, B-027 `Bearer {{bForgedToken}}` built in the case pre-request (first signature character → `A`, or `B` if already `A`), B-028 `Bearer {{bExpiredToken}}` plus `B-028 setup control token`, B-029 `Bearer ` literal, B-030 `{{bBuyerToken}}` with no scheme and plain-form read-backs; B-041 `protocolProfileBehavior.disabledSystemHeaders {"content-type": true}`, explicit `Content-Type: text/plain`, raw body with no language option; B-048 raw body holds `\` `n`; data file: B-045 `1e20` literal, B-042 UTF-8 text, the marker replaced as text (no `JSON.stringify`); `<cart total>` per §9.5.3 in every cart request (B-015 0, B-016 P1 + 3 × P2, B-017 / B-018 2 × P1, B-019 1 × P1, B-023 / B-046 totals 1 and 2, B-034 `<other total>`, B-031 Σ over the admin cart); B-031 loop at most 3 extra P1 with `setNextRequest`; the 16 `no internal detail` tests (15 single cases + the rejected data folder) use one identical six-pattern list |

### Findings

| # | Case | Check | Finding | Evidence (request or test name, line of the case table) | Proposed fix | Kind |
| --- | --- | --- | --- | --- | --- | --- |
| 1 | B-028 | 5 | The test `B-028 precondition: expired token exp is in the past` compares `b028ExpiredExp` (= `now − 3600`) with `b028BuiltAt` (= `now`), both computed from the same `now` in the same pre-request script, so it is true by construction: it cannot fail unless a variable is missing. It does not look at the token that is sent. (Agent judgement; the case's own tests are not affected, and §9.5.1 lists only the `payload id` and control-token preconditions.) | Request `B-028 setup control token`, pre-request (`pm.variables.set('b028ExpiredExp', String(now - 3600))`, `…'b028BuiltAt', String(now)`) and test `B-028 precondition: expired token exp is in the past`; case `01_generation.md` l. 331 with the correction of `02_audit.md` l. 47 ("payload `{ id, role, exp: <a time in the past> }`") | Decode the middle part of `{{bExpiredToken}}` in the test script and check its `exp` < `Math.floor(Date.now() / 1000)` at test time (and its `id` == `bBuyerId`), or drop this test and keep the payload-id and control-token preconditions | note |
| 2 | B-021, B-023, B-046 | 6 | The Preconditions state the result of the first checkout: "returned 2xx (1 order `pending`, cart emptied)". The setup request checks only the `2xx` status; nothing checks that the cart was emptied (or that one order exists). On a system that keeps the cart, these cases then run on another state, and their failures read as failures of their own class (dev runs, notes below) | Tests `B-021 precondition: first checkout status 2xx`, `B-023 precondition: first checkout status 2xx`, `B-046 precondition: first checkout status 2xx`; cases `01_generation.md` l. 301 (B-021), l. 303 (B-023), `03_extension.md` l. 13 (B-046); rule "a setup checkout that 'returned 2xx' → `2xx`" in `COLLECTION_DESIGN.md` §9.5.4, accepted with §9.7 item 7 | Option (a): add a setup read `<ID> setup cart after first checkout` (`GET /api/cart`, buyer token) with `<ID> precondition: cart emptied by the first checkout (body length == 0)`, and for B-021 / B-023 also `my-orders length == 1`; a failure then shows as "precondition not met" (class not reached), as B-022 / B-049 do now. Option (b): keep the status-only rule and state in the triage that these cases depend on the cart-emptying behaviour. Recommended (agent judgement): (a) | design point |
| 3 | B-022, B-024, B-049 | 6 | The same for refused setup calls: the Preconditions say "refused (…; the cart is kept, no order)" (B-049: "no order"), and the setup request checks only the `4xx` class. For B-022 and B-049 the status precondition already fails on the dev runs; for B-024 the refusal was `401`, so no extra check was needed there | Tests `B-022 precondition: checkout without shipping_address refused (status 4xx)`, `B-024 precondition: checkout without Authorization refused (status 4xx)`, `B-049 precondition: checkout with an empty cart refused (status 4xx)`; cases `01_generation.md` l. 302 (B-022), l. 304 (B-024), `03_extension.md` l. 16 (B-049) | If option (a) of #2 is chosen: add `my-orders length == 0` after the refused call as a precondition, for consistency. Otherwise nothing to change (agent judgement: low value, because the status precondition already catches the observed failures) | design point |

### Classes the dev runs could not test (notes)

These come from the `results.md` and `README.md` of the R2–R5 dev runs. They are observations for the triage, not expected results.

| # | Case | Check | Finding | Evidence | Proposed fix | Kind |
| --- | --- | --- | --- | --- | --- | --- |
| 4 | B-021 | 3 | Class "second checkout on the cart the first one emptied" not reached: the first checkout did not empty the cart, so the second call found a full cart (status 200, a second order, cart 1 row) | R2 `results.md` row B-021 (3 / 13 failed); R2 `README.md` row B-021 ("the cart was not emptied, same root as B-016..B-019"); case `01_generation.md` l. 301 | Triage: one root (cart not emptied, [SRS] FR-08 l. 108), not a separate defect of B-021; see #2 | note |
| 5 | B-022 | 3 | Class "valid checkout after a refused one" not reached: the setup checkout without `shipping_address` was accepted (200), so the precondition failed and the read-backs saw 2 orders | R2 `results.md` row B-022 (first failure `B-022 precondition: … refused (status 4xx)`: got 200); R2 `README.md` row B-022; case `01_generation.md` l. 302 | Triage as "precondition not met" (same behaviour as B-020) | note |
| 6 | B-023 | 3 | Class "second order holds only the new cart's total" not reached: the first checkout left the cart, so the second cart had 2 rows. Both `some body[*].total_amount` lines passed only because the backend stores the client's `total_amount` as sent (R4), so the pass does not show a recomputed total | R2 `results.md` row B-023 (cart `length == 0`: got 2; 1 / 15 failed); R2 `README.md` row B-023 ("both `some total_amount` checks and the 2-order count passed"); R4 `README.md` rows B-002..B-007, B-044, B-045 (client total stored); case `01_generation.md` l. 303 | Triage: the two `some` passes are not evidence for the class; see #2 | note |
| 7 | B-046 | 3 | Partly reached: the refusal part of the class (status, no new order, earlier order kept) was tested and failed on its own (200, a second order with `shipping_address: null`), but the `read-back: GET /api/cart → body length == 1` line failed because the first checkout left the cart (2 rows), not because of the case's class | R3 `README.md` row B-046 ("the cart holds 2 rows (the first checkout did not empty it)"); R3 `results.md` row B-046 (4 / 15 failed); case `03_extension.md` l. 13 | Triage: the cart line belongs to the cart-not-emptied root; see #2 | note |
| 8 | B-049 | 3 | Class "valid checkout after an empty-cart refusal" not reached: the empty-cart setup checkout was accepted (200, an order of total 0), so the precondition failed and the read-backs saw 2 orders | R3 `results.md` row B-049 (first failure `B-049 precondition: checkout with an empty cart refused (status 4xx)`); R3 `README.md` row B-049 (orders `[60000000, 0]`); case `03_extension.md` l. 16 | Triage as "precondition not met" (same behaviour as B-015) | note |
| 9 | B-016, B-017, B-018 (also every accepted case that sends the correct `<cart total>`) | 3 | These cases send `total_amount` = the correct `<cart total>`. R4 shows the backend stores the client's `total_amount` as sent, so `every body[*].total_amount == <cart total>` passes whether or not the backend recomputes the total. For B-018 (cart price `1` against the catalogue price) and B-016 / B-017 (sum over two rows, the same product added twice) the class is the recomputation, so their passing total line does not show it; the recomputation is shown failing by B-002..B-007, B-044, B-045 (agent judgement) | R2 `results.md` rows B-016..B-018 (only the cart line failed); R4 `README.md` rows B-002..B-007, B-044, B-045 (stored `1`, `null`, `"abc"`, `0`, `-200000`, `1` from `true`, `1e20`); cases `01_generation.md` l. 255–257 | None in the requests (the case data are the student's); state it in the triage / execution file | note |
| 10 | Rejection cases with `read-back: GET /api/cart → body length == 1` (B-008..B-013, B-020, B-025..B-030, B-038..B-041) | 3 | On this system the "cart kept" line passes in every row, also where an order was created, because the cart is never emptied after a checkout; it does not discriminate here. The orders line (`length == 0`) still does | R5 `README.md`, observation after the failures table (7 rows created an order, cart line passed); R2 / R3 `README.md` (cart not emptied in every success case); `## 0` "Checkout rejection" (`01_generation.md` l. 55) | None; triage note | note |
| 11 | B-031 | 6 | The loop branch (`B-031 setup admin cart 1 x P1 (only when the total equals an earlier admin order total)`) did not run: the fresh admin had no earlier order | R2 `README.md` "Not run" (console.log l. 1180 `[]`); case correction `02_audit.md` l. 50 | Runs only on a used backend; leave as `Not verified` in the execution file, or run it once on purpose (two pool B main runs in one `with_backend.sh` call) | note |
| 12 | B-029 | 3 | The request sends `Authorization: Bearer ` (trailing space, pre-run P1), but a Node HTTP server receives `Bearer` without the space, so the pass (401) shows the refusal of `Bearer` with nothing after it as the server parses it | `COLLECTION_DESIGN.md` §9.10 P1; R2 `README.md` "Not verified"; R2 `results.md` row B-029 (Pass); case `01_generation.md` l. 332 | None; triage note | note |

## 3. Not verified

- `Not verified: whether pool B's six-pattern \`no internal detail\` list is identical to pool A's list as widened in 3080726 – pool A's folder and that commit are outside the brief's file list. The 16 pool B lists were compared only with each other.`
- `Not verified: how the collection-level CI group selection (\`ciGroup\` / \`knownDefectCases\`) treats pool B's data rows and the \`Pool B setup …\` requests in a data run – CI is outside the eight checks, and \`ci/\` and the CI environment were not opened.`
- `Not verified: any behaviour at run time – nothing was run in this review. Every run fact above comes from the R2–R5 results.md and README.md.`
