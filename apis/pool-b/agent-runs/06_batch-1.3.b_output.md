# Sub-agent run – pool B, Generate sub-step 3, batch 1.3.b

Brief: [06_batch-1.3.b_brief.md](06_batch-1.3.b_brief.md). Model: claude-opus-5-5. Started 00:11 09/12/2026, finished 00:14 09/12/2026 (from the sub-agent transcript).
Written by `extract_subagent_run.py`: the commands and the report are copied from the transcript, not retyped.

## Tool calls of the sub-agent

1. `Bash: grep -n "^#" skills/shared-rules.md && grep -n "^#\|^\*\*Core rules" skills/api-test-design/SKILL.md && grep -n "^#" skills/api-test-design/review-rubric.md skills/SOURCES.md && grep -n "^#" apis/pool`
2. `Bash: sed -n 1,32p skills/shared-rules.md && echo ----- && sed -n 96,140p skills/shared-rules.md`
3. `Bash: sed -n 44,57p skills/api-test-design/SKILL.md && echo ----- && sed -n 89,143p skills/api-test-design/SKILL.md && echo ---- && sed -n 174,181p skills/api-test-design/SKILL.md && echo ---- && sed -n 244`
4. `Bash: sed -n 94,110p skills/api-test-design/review-rubric.md && echo ---- && sed -n 29,80p skills/SOURCES.md`
5. `Bash: sed -n 1,256p apis/pool-b/01_generation.md`
6. `Bash: sed -n '/^## 2. Spec gaps/,$p' apis/pool-b/02_audit.md`
7. `Read: /home/hg/.claude/projects/-home-hg-source-software-testing/87a5de8a-ca6c-478c-b71d-78bfc51e9117/tool-results/bvi0hudfb.txt`
8. `Bash: sed -n 60,76p eshop-sut/api_specification.md | cat -n | sed 's/^/API+59 /' ; echo ----; awk 'NR>=110 && NR<=137{print NR": "$0}' eshop-sut/api_specification.md; echo ----; awk 'NR>=62 && NR<=66 || NR>`
9. `Bash: cat > /tmp/claude-1000/s/535116457231/scratchpad/b13b.md <<'EOF'`
10. `Bash: TS=$(date +%Y%m%d-%H%M) && python3 skills/api-test-design/scripts/check_cases.py apis/pool-b --spec eshop-sut/api_specification.md --generated-only --partial --ids B-014..B-020 --out apis/pool-b/check`
11. `Bash: python3 - <<'PY'`

## Final report (verbatim)

---

I wrote batch 1.3.b: 7 cases, B-014 to B-020, covering every class in scope. The last checker run has 0 errors and exit code 0. It took one fix round. I raised no new markers and did not commit.

**1. Files opened**
- `skills/shared-rules.md`: §1 and §3, including the "Loop limit" bullet.
- `skills/api-test-design/SKILL.md`: the sections you listed.
- `skills/api-test-design/review-rubric.md`: the self-verification checklist.
- `skills/SOURCES.md`: "Source of truth by kind of fact".
- `apis/pool-b/01_generation.md`: header, §0, §1.1, §1.2, batch 1.3.a, and the start of §2.
- `apis/pool-b/02_audit.md`: §2.
- `eshop-sut/api_specification.md` lines 60–76 and 110–137, and `eshop-sut/README.md` lines 62–66, 93–108 and 164–167, only to check citations.
- `CLAUDE.md` was loaded automatically.

**2. Cases written**
B-014..B-020, 7 cases, in `/home/hg/source/software-testing/week06/apis/pool-b/01_generation.md` under `#### 1.3.b POST /api/checkout – extra field, cart, cart owner, default address`. They sit after batch 1.3.a and before `## 2. State transitions`; nothing else in the file changed.

| Case | Class | Category | Expected status |
| --- | --- | --- | --- |
| B-014 | Extra field `"status": "delivered"`, sent on purpose (mass assignment) | Happy path | 2xx |
| B-015 | Empty cart | State & data errors | 400 |
| B-016 | Several items (1 × P1 + 3 × P2) | Happy path | 2xx |
| B-017 | The same product added twice (1 row, quantity 2) | Happy path | 2xx |
| B-018 | Client `price` 1 sent to the cart; the total uses the catalogue price | Happy path | 2xx |
| B-019 | Another user also has a non-empty cart | AuthN / AuthZ | 2xx |
| B-020 | Profile address set and body without `shipping_address` (the planned exception to single fault) | Validation & bad input | 400 |

These classes already had a case, so their check-table rows point to B-001:
- Other body fields › None
- Cart › Not empty
- Cart items › One item
- Cart owner › Only the token user
- Default address › Not set

No class is left over.

**3. Self-verification (raw output)**

Run 1:
- Command: `python3 skills/api-test-design/scripts/check_cases.py apis/pool-b --spec eshop-sut/api_specification.md --generated-only --partial --ids B-014..B-020 --out apis/pool-b/checks/06_1.3.b_20261209-0013.md`
- Log: `/home/hg/source/software-testing/week06/apis/pool-b/checks/06_1.3.b_20261209-0013.md`
- Exit code: 1
- Result: 1 error and 7 warnings. The error was in B-019: "assertion not in a known form: `read-back: GET /api/cart (other user's token) → body length == 1`".

Run 2, after fix round 1:
- Command: the same, with `--out apis/pool-b/checks/06_1.3.b_20261209-0013b.md`.
- Log: `/home/hg/source/software-testing/week06/apis/pool-b/checks/06_1.3.b_20261209-0013b.md`
- Exit code: 0

Verbatim from the last log:

```
Cases checked: 7 · errors: 0 · blocked errors: 0 · warnings: 7

## Errors

None.

## Blocked errors (for the human)

None.

## Warnings

| Where | Problem |
| --- | --- |
| B-014 | the body is not valid JSON |
| B-015 | the body is not valid JSON |
| B-016 | the body is not valid JSON |
| B-017 | the body is not valid JSON |
| B-018 | the body is not valid JSON |
| B-019 | the body is not valid JSON |
| B-020 | the body is not valid JSON |
```

**Warnings kept:** all 7 come from the `<cart total>` placeholder in the body. §0 and your brief require that placeholder for a value that comes from setup, and batch 1.3.a uses it the same way. Each body is valid JSON once the value is filled in.

**Fix round 1:** the qualifier "(other user's token)" inside the read-back line is not an allowed assertion form. I changed the last assertion line of B-019 to `read-back: GET /api/cart → body length == 1`. B-019's Preconditions now say that read-backs use the buyer token, except that last `GET /api/cart` line, which uses the other user's token (the other user's cart, 1 row, unchanged).

**Reading check:** all 10 items pass for all 7 cases.
- B-020 has two inputs on purpose. Its Target names the planned exception, and its Source cites the §2 row of §1.2 "Default shipping address (profile) › Set" and §1.1 Q7.
- B-014's Target states that the extra field is sent on purpose.

**4. Markers**
No new markers. The two that the checker lists as open are the §0 conventions, copied as written:
- B-015: `[ASSUMPTION] 400 – based on [SLIDE] p. 24 "invalid input"; the request itself is well-formed, so another 4xx is the alternative`
- B-020: `[ASSUMPTION] 400 – based on [SLIDE] p. 24 "malformed / invalid input"`

Two test-data choices are agent judgement, not expected results:
- **B-018:** I added the precondition "the catalogue price of P1 is not 1". Without it the case cannot tell the catalogue price from the client price.
- **B-020:** the `PUT /api/users/me` body is the §1.2 representative copied verbatim, including `"name": "Buyer One"`.

**5. Not verified**
- Not verified: B-019's assertion that the other user's cart is unchanged – the case format has no way to name a different token inside a read-back line, so which token that line uses is stated in Preconditions and depends on the order of the assertion lines. The automation step needs to handle it.
- Not verified: the `[SLIDE]` and `[OWASP-API]` citations – those documents were outside the files I was allowed to open; I copied them from §0.

## Orchestrator review (orchestration-rules §7)

Written by the orchestrator after the run, not by the sub-agent.

| Item | Finding | Evidence | Action |
| --- | --- | --- | --- |
| Scope | Only the new subsection 1.3.b added (one hunk after batch 1.3.a); two log files in `checks/` | `git diff -U0`; `git status` | None |
| Access | Only permitted files opened | Tool calls | None |
| Self-check | Re-run by the orchestrator on B-014..B-020: 7 cases, 0 errors, 0 blocked, 7 warnings (the `<cart total>` placeholder) – same as the last log | `check_cases.py … --ids B-014..B-020` | None |
| Meaning | Every class in scope has a case or points to B-001; B-018 adds the precondition "catalogue price of P1 is not 1", needed to tell the two prices apart; B-020 is the planned two-input exception, named in Target | §1.3.b rows | None |
| B-019 | The last read-back (`GET /api/cart`, other user's cart unchanged) uses the other user's token, which the assertion form cannot name; Preconditions say so | B-019 Preconditions | Carried to the automation step (the request must send the other user's token for that read-back) |
