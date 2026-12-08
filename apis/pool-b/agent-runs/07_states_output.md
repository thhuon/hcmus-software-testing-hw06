# Sub-agent run – pool B, Generate sub-step 4: state transitions

Brief: [07_states_brief.md](07_states_brief.md). Model: claude-opus-5-5. Started 00:15 09/12/2026, finished 00:18 09/12/2026 (from the sub-agent transcript).
Written by `extract_subagent_run.py`: the commands and the report are copied from the transcript, not retyped.

## Tool calls of the sub-agent

1. `Bash: grep -n "^#" skills/shared-rules.md | head -40; grep -n "^#\|Core rules" skills/api-test-design/SKILL.md | head -60; grep -n "^#" skills/api-test-design/review-rubric.md skills/SOURCES.md apis/pool-b/`
2. `Bash: sed -n 1,32p skills/shared-rules.md; echo ----; sed -n 96,140p skills/shared-rules.md`
3. `Bash: sed -n 44,57p skills/api-test-design/SKILL.md; echo ----; sed -n 89,134p skills/api-test-design/SKILL.md; echo ----; sed -n 182,195p skills/api-test-design/SKILL.md; echo ----; sed -n 244,286p skills/`
4. `Bash: sed -n 94,110p skills/api-test-design/review-rubric.md; echo ----; sed -n 29,80p skills/SOURCES.md`
5. `Bash: cat apis/pool-b/01_generation.md`
6. `Bash: sed -n '/^## 2. Spec gaps/,$p' apis/pool-b/02_audit.md`
7. `Bash: sed -n 16,145p apis/pool-b/01_generation.md`
8. `Bash: sed -n 146,320p apis/pool-b/01_generation.md`
9. `Read: /home/hg/.claude/projects/-home-hg-source-software-testing/87a5de8a-ca6c-478c-b71d-78bfc51e9117/tool-results/bgmzz3bl5.txt`
10. `Bash: sed -n 90,160p eshop-sut/README.md | cat -n | sed 's/^ *\([0-9]*\)/\1+89/' ; echo ----; sed -n 108,150p eshop-sut/api_specification.md; echo ----; sed -n 175,185p eshop-sut/api_specification.md`
11. `Bash: grep -n "4.6\|cancel\|admin/orders\|Hủy\|4.4\|my-orders" eshop-sut/api_specification.md; grep -n "FR-10\|FR-11\|delivered\' và" eshop-sut/README.md; sed -n 160,170p eshop-sut/README.md`
12. `Edit: /home/hg/source/software-testing/week06/apis/pool-b/01_generation.md`
13. `Bash: grep -c "FR-10 l. 145–147\|FR-10 l. 149–155" apis/pool-b/01_generation.md && sed -i 's/FR-10 l\. 145–147/FR-10 l. 146–149/g; s/FR-10 l\. 149–155/FR-10 l. 150–155/g' apis/pool-b/01_generation.md && sed`
14. `Bash: python3 - <<'EOF'`
15. `Bash: sed -n '/^## 2. State transitions/,/^## 3. Security/p' apis/pool-b/01_generation.md | cut -c1-200 | head -60; ls apis/pool-b/checks/`

## Final report (verbatim)

---

## Section 2 (State transitions) of pool B: done, 4 cases (B-021..B-024), check passes with 0 errors

I filled `## 2. State transitions` of `/home/hg/source/software-testing/week06/apis/pool-b/01_generation.md` and changed nothing else in that file. I wrote two check logs. Nothing is committed.

### 1. Files opened
- `skills/shared-rules.md` §1 and §3
- `skills/api-test-design/SKILL.md`: Core rules, Case format, State transitions, Self-verification
- `skills/api-test-design/review-rubric.md`: Self-verification checklist
- `skills/SOURCES.md`: Source of truth table
- `apis/pool-b/01_generation.md`: §0, §1.1, §1.2, §1.3 and the empty §2
- `apis/pool-b/02_audit.md` §2
- `eshop-sut/README.md` l. 90–170, to check the FR-07, FR-08, FR-10 and FR-11 lines
- `eshop-sut/api_specification.md` l. 108–150 and 175–185, plus a grep for line numbers

### 2. State table and cases
A state is "cart …; orders …" of the token user (§1.1 Q15).

| From | Event | Guard | To | Cases |
| --- | --- | --- | --- | --- |
| Cart empty; no order | `POST /api/cart` (setup) | valid item | Cart has items | B-001, B-023 (setup) |
| Cart has items | `POST /api/cart`, same product (setup) | product already in cart | Same row, quantity increased | B-017 |
| Cart has items; no order | checkout | valid token, JSON body, non-empty `shipping_address` | Cart empty; 1 order `pending`, total = cart total | B-001, B-016, B-022, B-024 |
| No order | checkout with `"status":"delivered"` | as above | `pending`, not `delivered` | B-014 |
| Cart re-filled; 1 order `pending` | checkout | as above | Cart empty; 2 orders `pending`; first order unchanged | B-023 |
| Cart empty; no order | checkout, refused | cart empty | Unchanged | B-015 |
| Cart emptied by checkout; 1 order `pending` | checkout again, refused | cart empty | Unchanged (1 order `pending`) | B-021 |
| Cart has items; no order | checkout, refused | invalid body | Unchanged | B-008..B-013, B-020; sequence B-022 |
| Cart has items; no order | checkout, refused | no `Authorization` header | Unchanged | B-024 (sequence) |
| `pending` → `confirmed`; `confirmed` → `shipping`; `shipping` → `delivered` | Admin actions | – | – | not exercised by this API – `PUT /api/admin/orders/:id/status` |
| `pending`, `confirmed` → `canceled` | User or admin cancels | – | – | not exercised by this API – `PUT /api/orders/:id/cancel`, `PUT /api/admin/orders/:id/status` |
| `shipping`: user cancels (refused) | – | – | – | not exercised by this API – `PUT /api/orders/:id/cancel` |
| `delivered`, `canceled` (final): any change (refused) | – | – | – | not exercised by this API – same two endpoints |

Every Source cell cites [SRS] FR-07/08/10, [API] §4.2/§4.3/§4.6/§6.2, SEC-02 and the `02_audit.md` §2 questions. The six "not exercised" rows also cite the §1.1 side-effect table, row "Out of scope".

**Cases written: B-021..B-024 (4).** All are Technique `State transition`, Category `State & data errors` (§0: "a second checkout, cart state after a rejection").
- **B-021:** a checkout succeeds, then the same checkout is sent again with the cart now empty. Expected 400; `my-orders` length 1, every status `pending`, every total = `<cart total>`; cart length 0.
- **B-022:** a checkout without `shipping_address` is refused, then a valid checkout is sent. Expected 2xx; `my-orders` length 1, total = `<cart total>`, `pending`; cart length 0.
- **B-023:** checkout of 2 × P1, then 1 × P1 is added, then checkout again. Expected 2xx; `my-orders` length 2; one order has total `<cart total 1>` and one has `<cart total 2>`; every status `pending`; cart length 0. Reusing P1 means a cart that was not emptied would show up as total 3 × P1.
- **B-024:** the same checkout is first sent with no `Authorization` header (refused), then with the buyer token. Expected 2xx; `my-orders` length 1, the totals and `pending` as above; cart length 0.

The first call of each sequence is only a precondition. The refused first calls of B-022 and B-024 have their status "not asserted here".

### 3. Self-verification (raw output)
- **Run 1:** `python3 skills/api-test-design/scripts/check_cases.py apis/pool-b --spec eshop-sut/api_specification.md --generated-only --partial --ids B-021..B-024 --out apis/pool-b/checks/07_states_20261209-0017.md` → exit code 0.
- **Run 2 (after fix round 1):** the same command with `--out apis/pool-b/checks/07_states_20261209-0018.md` → exit code 0.

Last run, verbatim:

Cases checked: 4 · errors: 0 · blocked errors: 0 · warnings: 4

## Errors

None.

## Blocked errors (for the human)

None.

## Warnings

| Where | Problem |
| --- | --- |
| B-021 | the body is not valid JSON |
| B-022 | the body is not valid JSON |
| B-023 | the body is not valid JSON |
| B-024 | the body is not valid JSON |

**Why I kept the 4 warnings:** each body holds the placeholder `<cart total>` (or `<cart total 1>` / `<cart total 2>`). This is the §0 default-body convention, also used by B-001..B-020. The value is computed in setup, and the Preconditions give the rule.

**Fixes I made:**
- Before run 1, I corrected the FR-10 line ranges against README: the top row of the diagram is l. 146–149 (I first wrote 145–147) and the cancel branch is l. 150–155 (I first wrote 149–155).
- Fix round 1 (checklist item 9, Source): the six "not exercised" rows cited no decision, so I added `§1.1 side-effect table, row "Out of scope"` to them. Run 2 followed.

No other checklist item failed. For item 7 (duplicates): B-021 shares B-015's empty-cart class, but its state is different (one existing `pending` order) and so is its read-back (length 1). B-022 and B-024 differ from B-001 by the refused call before them.

### 4. Markers raised
- `[ASSUMPTION] 400 – based on [SLIDE] p. 24 "invalid input"; the request itself is well-formed, so another 4xx is the alternative`, on B-021. This is the empty-cart code from §0, already accepted in §1.1 Q3. Question for the student: is 400 the code for an empty-cart checkout?

I raised no new `[NEEDS_CONFIRMATION]` or `[BLOCKED]`.

### 5. Not verified
- Not verified: that the catalogue prices are positive (B-023 needs P1's price ≠ 0). I did not open [SRS] FR-15 or the product data, so I wrote it as a setup condition ("the catalogue price of P1 is not 0").
- Not verified: the line number of SEC-02 (l. 279). I took it from §1.1 and did not open that part of README.
- Not verified: no case was run against the system, as the brief says.

The header counts of the generation file are untouched; the orchestrator updates them.

## Orchestrator review (orchestration-rules §7)

Written by the orchestrator after the run, not by the sub-agent.

| Item | Finding | Evidence | Action |
| --- | --- | --- | --- |
| Scope | Only `## 2. State transitions` filled (state table, 4 cases, check table); two log files | `git diff -U0` (3 hunks inside §2); `git status` | None |
| Access | Only permitted files opened (call 9 reads the sub-agent's own saved output; call 11 greps [API]) | Tool calls | None |
| Self-check | Re-run by the orchestrator on B-021..B-024: 4 cases, 0 errors, 0 blocked, 4 warnings (`<cart total>` placeholders) – same as the last log | `check_cases.py … --ids B-021..B-024` | None |
| Citations | FR-10 diagram l. 146–155 re-opened (the sub-agent corrected its own ranges); FR-07 l. 96, FR-08 l. 105–108 | README | None |
| Meaning | Valid and invalid transitions of the cart and the new order are in the table; the later FR-10 transitions are listed as not exercised by this API, with their endpoints, as the brief asked; no duplicate of §1.3 (B-021 differs from B-015 by the existing order) | §2 tables | None |
