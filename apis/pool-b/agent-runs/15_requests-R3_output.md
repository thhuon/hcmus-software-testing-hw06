# Sub-agent run – pool B, Requests, batch R3

Brief: [15_requests-R3_brief.md](15_requests-R3_brief.md). Model: claude-opus-5-5. Started 02:45 09/12/2026, finished 02:50 09/12/2026 (from the sub-agent transcript).
Written by `extract_subagent_run.py`: the commands and the report are copied from the transcript, not retyped.

## Tool calls of the sub-agent

1. `Read: /home/hg/source/software-testing/week06/apis/pool-b/agent-runs/15_requests-R3_brief.md`
2. `Bash: cd /home/hg/source/software-testing/week06; wc -l skills/shared-rules.md skills/api-test-automation/SKILL.md postman/COLLECTION_DESIGN.md code-facts.md apis/pool-b/01_generation.md apis/pool-b/02_audi`
3. `Bash: cd /home/hg/source/software-testing/week06; sed -n 1,95p skills/shared-rules.md; sed -n 114,119p skills/shared-rules.md`
4. `Bash: cd /home/hg/source/software-testing/week06; sed -n 36,43p skills/api-test-automation/SKILL.md; sed -n 58,169p skills/api-test-automation/SKILL.md`
5. `Bash: cd /home/hg/source/software-testing/week06; grep -n '^#' postman/COLLECTION_DESIGN.md`
6. `Read: /home/hg/source/software-testing/week06/postman/COLLECTION_DESIGN.md`
7. `Read: /home/hg/source/software-testing/week06/postman/COLLECTION_DESIGN.md`
8. `Read: /home/hg/source/software-testing/week06/postman/COLLECTION_DESIGN.md`
9. `Read: /home/hg/source/software-testing/week06/postman/COLLECTION_DESIGN.md`
10. `Bash: cd /home/hg/source/software-testing/week06; cat code-facts.md; echo ----; cat postman/environments/local.postman_environment.json`
11. `Bash: cd /home/hg/source/software-testing/week06; python3 - <<'EOF'`
12. `Bash: cd /home/hg/source/software-testing/week06; python3 - <<'EOF'`
13. `Bash: cd /home/hg/source/software-testing/week06; python3 - <<'EOF'`
14. `Bash: cd /home/hg/source/software-testing/week06; python3 - <<'EOF'`
15. `Bash: cd /home/hg/source/software-testing/week06; python3 - <<'EOF'`
16. `Bash: cd /home/hg/source/software-testing/week06; grep -n '^#' apis/pool-b/01_generation.md;`
17. `Bash: cd /home/hg/source/software-testing/week06; sed -n 16,61p apis/pool-b/01_generation.md; echo; sed -n 324,377p apis/pool-b/01_generation.md`
18. `Bash: cat /home/hg/.claude/projects/-home-hg-source-software-testing/87a5de8a-ca6c-478c-b71d-78bfc51e9117/tool-results/bh06tseuz.txt | head -c 32000 | tail -c 30500`
19. `Read: /home/hg/source/software-testing/week06/apis/pool-b/01_generation.md`
20. `Read: /home/hg/source/software-testing/week06/apis/pool-b/01_generation.md`
21. `Bash: cd /home/hg/source/software-testing/week06; cat apis/pool-b/02_audit.md`
22. `Bash: cd /home/hg/source/software-testing/week06; grep -n 'B-03[2-6]\|B-041\|B-04[3-9]\|B-050' apis/pool-b/02_audit.md | cut -c1-3000`
23. `Bash: cd /home/hg/source/software-testing/week06; sed -n 62,101p apis/pool-b/02_audit.md | cut -c1-1500`
24. `Bash: cd /home/hg/source/software-testing/week06; cat apis/pool-b/03_extension.md`
25. `Bash: cd /home/hg/source/software-testing/week06; python3 - <<'EOF'`
26. `Bash: mkdir -p /tmp/claude-1000/s/535116457231/scratchpad/pool-b; cd /home/hg/source/software-testing/week06; ls scripts/ postman/data/ 2>&1; ls evidence/runs | tail -5; git status --short | head -20`
27. `Write: /tmp/claude-1000/s/535116457231/scratchpad/pool-b/build_r3.py`
28. `Bash: cd /tmp/claude-1000/s/535116457231/scratchpad/pool-b && python3 - <<'EOF'`
29. `Bash: cd /home/hg/source/software-testing/week06; S=/tmp/claude-1000/s/535116457231/scratchpad/pool-b; python3 - <<EOF`
30. `Bash: cd /home/hg/source/software-testing/week06; python3 - <<'EOF'`
31. `Bash: cd /home/hg/source/software-testing/week06; python3 scripts/collection_pool.py put b /tmp/claude-1000/s/535116457231/scratchpad/pool-b/fragment.json; echo exit=$?; python3 scripts/collection_pool.py s`
32. `Bash: cd /home/hg/source/software-testing/week06; R=evidence/runs/$(date +%Y%m%d-%H%M)_dev-pool-b-R3; echo $R; scripts/with_backend.sh -- \`
33. `Bash: cd /home/hg/source/software-testing/week06; R=evidence/runs/20261209-0248_dev-pool-b-R3; cat $R/results.md; ls $R; grep -c 'X-Student-Id:' $R/console.log; grep -n '→ GET\|→ POST\|executed\|failed' $R/`
34. `Bash: cd /home/hg/source/software-testing/week06; R=evidence/runs/20261209-0248_dev-pool-b-R3; sed -n 1,12p $R/console.log; grep -n 'AssertionError\|^ *[0-9]\+\. ' $R/console.log | sed -n 1,200p | grep -v '`
35. `Bash: cd /home/hg/source/software-testing/week06; R=evidence/runs/20261209-0248_dev-pool-b-R3; sed -n 96,124p $R/console.log; echo ...; sed -n 500,522p $R/console.log; echo ...; sed -n 640,692p $R/console.l`
36. `Bash: cd /home/hg/source/software-testing/week06; python3 - <<'EOF'`
37. `Bash: cd /home/hg/source/software-testing/week06; R=evidence/runs/20261209-0248_dev-pool-b-R3; sed -n 1005,1108p $R/console.log | grep -v '^\s*$' | grep -v 'at assertion\|inside' | sed 's/  \+/ /g'; cat $R/`
38. `Bash: cd /home/hg/source/software-testing/week06; R=evidence/runs/20261209-0248_dev-pool-b-R3; python3 - <<'EOF'`
39. `Bash: cd /home/hg/source/software-testing/week06; sed -i 's/Newman summary in 'console.log' l. 985–1000/Newman summary in 'console.log' l. 987–1000/' evidence/runs/20261209-0248_dev-pool-b-R3/README.md; gre`

## Final report (verbatim)

---

## Pool B batch R3: requests written and dev run done

I added 12 cases, B-032..B-036, B-041, B-043 and B-046..B-050, as 89 requests in three new sub-folders. They sit at design positions 4–6, after `FR-08 Security – auth matrix`. One dev run on a fresh backend gave 12 cases: 1 passed (B-047) and 11 failed. I checked every failure against its final case: none is a test defect. So I made no fix round and there is only one evidence folder. I did not commit or run `git add`.

### 1. Files

**Opened:**
- `skills/shared-rules.md` (§1, §2, §3 loop limit)
- `skills/api-test-automation/SKILL.md` (the sections the brief names)
- `postman/COLLECTION_DESIGN.md`: header, §1–§8, "Pre-run results (08/12/2026)", all of §9. I did not read §10.
- `code-facts.md`
- `postman/environments/local.postman_environment.json`
- `postman/probes/pool-b_prerun.postman_collection.json` and `pool-a_prerun.postman_collection.json` (request shapes only)
- From the collection: only the collection-level scripts, the `Pool B – FR-08 Checkout` folder and the `b…` variables, loaded by a script.
- `apis/pool-b/01_generation.md` (`## 0`, §3, §4), `02_audit.md`, `03_extension.md`
- `CLAUDE.md` came with the session context.
- I did not open the API spec or the README; the case files were enough. I did not open any backend code or the source of any script I ran.

**Written:**
- Scratch: `/tmp/claude-1000/s/535116457231/scratchpad/pool-b/build_r3.py` (the builder), `/tmp/claude-1000/s/535116457231/scratchpad/pool-b/fragment.json`, `/tmp/claude-1000/s/535116457231/scratchpad/pool-b/allscripts.js` (used for the syntax check), `/tmp/claude-1000/s/535116457231/scratchpad/pool-b/run1.out`
- The collection changed only through `python3 scripts/collection_pool.py put b …` (exit 0, "32 variables written").
- Evidence folder `evidence/runs/20261209-0248_dev-pool-b-R3/`: `results.md` and the `## Results` section of its `README.md`.
- No data file: all three folders are single-request folders.

### 2. Requests added, per case

All requests use `noauth` with an explicit `Authorization` header. The first request of each case clears the case-level variables. Every setup request has its `<ID> precondition: …` tests. Tests marked `(assumption)` are only the ones the flag covers.

**`FR-08 Security – object level, exposure, injection`**
- **B-032:** setup buyer, other user, other user's cart 1 × P1, other user's checkout with total `1` (2xx), other user's my-orders (length == 1, stores `bOtherOrderId`). Case request: `GET /api/orders/{{bOtherOrderId}}` with the buyer token. Tests: `status 403 (assumption)`, `no internal detail`, `body.total_amount absent`, `body.shipping_address absent`.
- **B-033:** setup buyer, other user, cart 2 × P1. Checkout body adds `"user_id": {{bOtherId}}`. Tests: status 2xx. Read-backs: orders (3 lines), cart (length 0), orders with the other user's token (length 0).
- **B-034:** setup buyer (precondition P1 price ≠ 0), other user, other user's cart 1 × P1 (`bOtherTotal`), other user's checkout (2xx), other user's my-orders (stores `bOtherOrderId`), buyer cart 2 × P1. Checkout body adds `"id": {{bOtherOrderId}}`. Read-backs: orders, cart, and orders with the other user's token (3 lines with `<other total>`).
- **B-035:** default checkout. Tests: status 2xx, `body.password absent (assumption)`, `body.token absent (assumption)`. Read-backs: orders and cart.
- **B-036:** address `123 Le Loi' OR '1'='1`. Tests: status 2xx, `no internal detail`. Read-backs: orders and cart.

**`FR-08 Schema and errors`**
- **B-041:** headers `Authorization` and `Content-Type: text/plain`, raw body with no language option, `protocolProfileBehavior.disabledSystemHeaders {"content-type": true}` (pre-run P4). Tests: `status 400 (assumption)`, `no internal detail`. Read-backs: orders (length 0) and cart (length 1).

**`FR-08 Added cases`**
- **B-043:** address `" 123 Le Loi, TP.HCM "`. Tests: status 2xx, `no internal detail`. Read-backs: orders and cart.
- **B-046:** setup buyer (P1 price ≠ 0), cart 2 × P1 (`bCartTotal1`), first checkout (2xx), cart 1 × P1 (`bCartTotal2`). Case request: checkout with body `{"total_amount": {{bCartTotal2}}}`. Tests: `status 400 (assumption)`, `no internal detail`. Read-backs: orders (length 1, totals == `<cart total 1>`, pending) and cart (length 1).
- **B-047:** setup buyer, cart, checkout (2xx), my-orders (stores `bOwnOrderId`). Case request: `GET /api/orders/{{bOwnOrderId}}`. Tests: status 2xx, `body.total_amount == <cart total>`, `body.status == "pending"`.
- **B-048:** the raw body has `\\n` in the collection JSON (pre-run P6). Tests: status 2xx, `no internal detail`. Read-backs: orders and cart.
- **B-049:** setup buyer, checkout on an empty cart with total 0 (precondition: refused with any 4xx), cart 2 × P1. Case request: checkout. Tests: status 2xx. Read-backs: orders and cart.
- **B-050:** setup buyer, other user, cart 2 × P1. Case request: checkout. Read-backs: orders, cart, and orders with the other user's token (length 0).

**Static check:**
- The collection parses after `put`.
- `collection_pool.py show b` shows `FR-08 Setup` as the first sub-folder and the seven sub-folders in design order.
- The four earlier sub-folders and all 32 `b…` variables are identical to what was there before (compared by script).
- `node --check` passes on every new script.
- Every request name starts with its case ID.
- `no internal detail` uses pool B's existing six-pattern list, copied as is.
- No test is always true, and no check sits inside an `if` (the `if` lines only store variables).

### 3. Run evidence (raw)

Folder `evidence/runs/20261209-0248_dev-pool-b-R3/`, exit code 1 (from `exit_code.txt`). `with_backend` printed: "command ended with exit code 1; stopping backend PID 337955".

Verbatim from `results.md`:

```
Run of `HW06 EShop API` started 2026-12-09T02:49:03+07:00: 1 iteration(s), 92 request(s), 173 assertion(s), 20 failed.
| B-032 | … | 200 | 3 / 16 | Fail | B-032 status 403 (assumption): expected response to have status code 403 but got 200 | 44 |
| B-033 | … | 200 | 1 / 16 | Fail | B-033 read-back: GET /api/cart → body length == 0: expected [ { id: 1, …(3) } ] to have a length of +0 but got 1 | 125 |
| B-034 | … | 200 | 1 / 22 | Fail | B-034 read-back: GET /api/cart → body length == 0: expected [ { id: 1, …(3) } ] to have a length of +0 but got 1 | 217 |
| B-035 | … | 200 | 1 / 13 | Fail | B-035 read-back: GET /api/cart → body length == 0: expected [ { id: 1, …(3) } ] to have a length of +0 but got 1 | 348 |
| B-036 | … | 200 | 1 / 12 | Fail | B-036 read-back: GET /api/cart → body length == 0: expected [ { id: 1, …(3) } ] to have a length of +0 but got 1 | 414 |
| B-041 | … | 200, 500 | 2 / 10 | Fail | B-041 status 400 (assumption): expected response to have status code 400 but got 500 | 480 |
| B-043 | … | 200 | 1 / 12 | Fail | B-043 read-back: GET /api/cart → body length == 0: expected [ { id: 1, …(3) } ] to have a length of +0 but got 1 | 540 |
| B-046 | … | 200 | 4 / 15 | Fail | B-046 status 400 (assumption): expected response to have status code 400 but got 200 | 605 |
| B-048 | … | 200 | 1 / 12 | Fail | B-048 read-back: GET /api/cart → body length == 0: expected [ { id: 1, …(3) } ] to have a length of +0 but got 1 | 758 |
| B-049 | … | 200 | 4 / 12 | Fail | B-049 precondition: checkout with an empty cart refused (status 4xx): expected 200 to be within 400..499 | 823 |
| B-050 | … | 200 | 1 / 16 | Fail | B-050 read-back: GET /api/cart → body length == 0: expected [ { id: 1, …(3) } ] to have a length of +0 but got 1 | 895 |
Cases: 12 executed, 1 passed, 11 failed, 0 without assertions.
Requests without a case ID (setup, helpers): 3, 0 failed.
```

The "…" stands for the request-name lists, which I shortened here; they are in full in `results.md`.

- `FR-08 Setup` ran first (`console.log` l. 5–6).
- 92 `X-Student-Id: 23120046` lines for 92 requests.
- Newman's summary table is at `console.log` l. 987–1000.

### 4. Triage (proposed; the student decides)

No test defect was found and none was fixed. For each failure I checked the request in `report.json`.

- **B-032, candidate product defect (object-level access, FR-11).**
  - `GET /api/orders/1` with the buyer token answers 200 with the other user's order: `{"id":1,"user_id":4,"total_amount":1,…,"shipping_address":"123 Le Loi, TP.HCM"}` (`console.log` l. 120, 122, 123).
  - The two `absent` tests rest on no assumption. The 403 status alone would be a specification-gap point.
- **B-041, candidate product defect: internal detail exposed (no-internal-detail convention).**
  - The request left with exactly one `Content-Type: text/plain`.
  - Response: 500 with an HTML stack trace, `TypeError: Cannot destructure property 'total_amount' of 'req.body' as it is undefined`, including absolute paths and `node_modules` (`console.log` l. 520–521).
  - 500 instead of the assumed 400 is a specification-gap finding on its own. The read-backs passed: no order, cart kept.
- **B-046, candidate product defect: checkout without `shipping_address` accepted** (decision §1.1 Q7 expects a 4xx refusal).
  - Response 200 `{"message":"Checkout successful","orderId":9}`, which stores a second order with `shipping_address: null` (`console.log` l. 667, 680, 681). R1's B-020 and R2's B-022 showed the same.
  - Cart read-back: 2 rows (l. 690), because the first checkout did not empty the cart.
- **B-049, precondition not met.**
  - The empty-cart checkout answers 200 and stores an order with total 0 (l. 850; read-back totals `[60000000, 0]` at l. 883–884), as R1's B-015.
  - Cart not emptied (l. 893). The case's own sequence was never reached. Candidate product defects: empty cart accepted (§1.1 Q3) and cart not emptied.
- **B-033, B-034, B-035, B-036, B-043, B-048, B-050, candidate product defect: cart not emptied after a successful checkout** ([SRS] FR-08 l. 108).
  - Failure lines: l. 207, 332, 412, 477, 603, 821, 977. Same finding as R1 and R2.
  - All their other tests passed: order read-backs, the B-035 `absent` tests, B-036 `no internal detail`, the other-user read-backs of B-033, B-034 and B-050.

Not caused by this batch: no `FR-08 Setup` request needed a change.

### 5. Not verified

- `Not verified: the full rows of the failed cart read-backs other than B-046 / B-049 – only the Newman messages were read.`
- `Not verified: rerun behaviour – no fix round was needed, so there is one dev run only.`

### Notes for the orchestrator

- The B-041 response in the evidence `report.json` contains the machine's absolute paths (`/home/hg/source/software-testing/week06/eshop-sut/...`). It is evidence as produced and I did not edit it.
- B-050's precondition "the other user has no order" has no request of its own. The design table lists none, and the other user is new for the case.
- `git status` also shows pool C's R3 evidence folder and brief, and the collection file as modified. I staged nothing.
