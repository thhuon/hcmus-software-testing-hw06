# Sub-agent run – pool B, Audit, batch 2 (B-021..B-041)

Brief: [11_audit-2_brief.md](11_audit-2_brief.md). Model: claude-opus-5-5. Started 01:06 09/12/2026, finished 01:11 09/12/2026 (from the sub-agent transcript).
Written by `extract_subagent_run.py`: the commands and the report are copied from the transcript, not retyped.

## Tool calls of the sub-agent

1. `Bash: grep -n "^#" skills/shared-rules.md | head -40 && wc -l skills/shared-rules.md skills/api-test-design/SKILL.md skills/api-test-design/review-rubric.md skills/SOURCES.md apis/pool-b/01_generation.md ap`
2. `Bash: sed -n 1,32p skills/shared-rules.md && echo ---- && sed -n 96,119p skills/shared-rules.md`
3. `Bash: grep -n "^#\|Core rules" skills/api-test-design/SKILL.md`
4. `Bash: sed -n 44,57p skills/api-test-design/SKILL.md && echo ---- && sed -n 89,137p skills/api-test-design/SKILL.md && echo ---- && sed -n 222,318p skills/api-test-design/SKILL.md`
5. `Bash: cat skills/api-test-design/review-rubric.md && echo ---- && cat skills/SOURCES.md`
6. `Bash: cat apis/pool-b/02_audit.md`
7. `Bash: sed -n 1,200p apis/pool-b/01_generation.md`
8. `Read: /home/hg/source/software-testing/week06/apis/pool-b/01_generation.md`
9. `Read: /home/hg/source/software-testing/week06/apis/pool-b/01_generation.md`
10. `Read: /home/hg/source/software-testing/week06/apis/pool-b/01_generation.md`
11. `Read: /home/hg/source/software-testing/week06/apis/pool-b/01_generation.md`
12. `Bash: cat -n eshop-sut/api_specification.md | sed -n 1,214p`
13. `Bash: cat -n eshop-sut/README.md | sed -n 15,290p`
14. `Bash: grep -n "^| B-020 " apis/pool-b/02_audit.md | cut -c1-20; grep -n "^## 2" apis/pool-b/02_audit.md`
15. `Write: /tmp/claude-1000/s/535116457231/scratchpad/pool-b/rows_b021_b041.md`
16. `Bash: python3 - <<'EOF'`
17. `Bash: python3 skills/api-test-design/scripts/check_cases.py apis/pool-b --spec eshop-sut/api_specification.md --partial --ids B-021..B-041 --out apis/pool-b/checks/11_audit-2_20261209-0110.md; echo "EXIT ch`
18. `Bash: grep -c "<order count>" apis/pool-b/02_audit.md && sed -i 's/<order count>/<order_count>/g' apis/pool-b/02_audit.md && grep -c "<order_count>" apis/pool-b/02_audit.md && date +%Y%m%d-%H%M`
19. `Bash: python3 skills/api-test-design/scripts/check_cases.py apis/pool-b --spec eshop-sut/api_specification.md --partial --ids B-021..B-041 --out apis/pool-b/checks/11_audit-2_20261209-0110b.md > /dev/null; `
20. `Bash: python3 - <<'EOF'`
21. `Bash: python3 skills/api-test-design/scripts/check_cases.py apis/pool-b --spec eshop-sut/api_specification.md --partial --ids B-021..B-041 --out apis/pool-b/checks/11_audit-2_20261209-0110c.md > /dev/null; `
22. `Bash: sed -n '/^## Open markers/,/^## Coverage/p' apis/pool-b/checks/11_audit-2_20261209-0110c.md | grep -E "B-028|B-037|B-041"; git diff --stat -- apis/pool-b/02_audit.md; git diff -- apis/pool-b/02_audit.`
23. `Bash: git diff -- apis/pool-b/02_audit.md | grep -c "No newline"; tail -c 50 apis/pool-b/02_audit.md | od -c | tail -3`
24. `Bash: git status --short -- apis/pool-b/ && git diff --stat -- apis/pool-b/01_generation.md`

## Final report (verbatim)

---

## Pool B audit, B-021..B-041: proposed labels

I added 21 rows (B-021..B-041) to `## 1. Cases` of `/home/hg/source/software-testing/week06/apis/pool-b/02_audit.md`, right after B-020. Nothing else in the file changed: `git diff` shows 21 insertions only, and the counts and `## 2` are untouched. `01_generation.md` is unchanged. Nothing is committed. The final check has 0 errors and exits 0; it took two fix rounds, both on B-031.

### 1. Files I opened
- `skills/shared-rules.md` (§1 and §3)
- `skills/api-test-design/SKILL.md` (Core rules, Case format, Coverage checklist, Self-verification, Audit)
- `skills/api-test-design/review-rubric.md`
- `skills/SOURCES.md`
- `apis/pool-b/01_generation.md` (all of it)
- `apis/pool-b/02_audit.md` (all of it)
- `eshop-sut/api_specification.md`
- `eshop-sut/README.md`, lines 15–288

`CLAUDE.md` was loaded automatically. I used only its "Source of truth" section.

### 2. Counts and non-VALID cases
In my batch: **VALID 10** (B-021, 022, 023, 024, 030, 035, 036, 038, 039, 040), **INCOMPLETE 11**, **INVALID 0**.

- **B-025, B-026, B-027, B-029:** the read-backs go out with the buyer token (Preconditions say so), but Auth is none, malformed or forged. In the plain form they would take the case's credential and fail. The correction rewrites them as `read-back (buyer token): …` (skill "Case format"). §2 has no decision on these four. I applied the skill form on my own judgement, so please check this is wanted.
- **B-028:** the expired token was undefined. The B-028 decision is applied: the payload `{ id, role, exp: <a time in the past> }`, signed with the backend key (`code-facts.md`, JWT row), goes into Preconditions. The Flag keeps only the 401 `[ASSUMPTION]`. The read-backs use the `(buyer token)` form, as for B-025.
- **B-031:** the seed admin may already have orders, so `body length >= 1` and the `some` checks could not fail. The correction (Preconditions only) requires `<cart total>` to differ from every earlier admin order total, adding one more P1 if needed. That lets `some body[*].total_amount == <cart total>` fail.
- **B-032:** `<other order id>` becomes the field `id` of `my-orders` (§2 row "§1.1 Q9, Q10").
- **B-033:** the last read-back is rewritten as `read-back (other user's token): …` (§2 row "§1.3–§3 B-019, B-033").
- **B-034:** this has the same defect as B-033. Read-backs 5–7 are written in buyer form, so line 6 (`<other total>`) contradicts line 2 (`<cart total>`). They are rewritten in the `(other user's token)` form. `<other order id>` also becomes `id`. §2 does not name B-034; I applied the skill form.
- **B-037:** the B-037 decision clears the Flag and is cited in Source. `2xx` and "stored as sent" stay.
- **B-041:** the B-041 decision is applied:
  - Expected status becomes `400`.
  - Flag becomes `[ASSUMPTION] 400 – based on [SLIDE] p. 24 "malformed / invalid input"`.
  - Source drops [RFC9110] §15.5.16 (that section is about 415) and adds [SLIDE] p. 24 and the decision row.
  - In Preconditions, "recommended option" is replaced by the decision row.

The B-019 decision is outside my batch; its row was already there. All other decisions of 09/12 that fall in B-021..B-041 are applied.

### 3. Self-verification (raw output)
Every run used:
`python3 skills/api-test-design/scripts/check_cases.py apis/pool-b --spec eshop-sut/api_specification.md --partial --ids B-021..B-041 --out <log>`, then
`python3 skills/api-test-design/scripts/build_test_cases_xlsx.py --api "Pool B=apis/pool-b" --out /tmp/claude-1000/s/535116457231/scratchpad/pool-b/audit-check-2.xlsx`.

| Run | Log | check_cases exit | build exit | Result |
| --- | --- | --- | --- | --- |
| 1 | `apis/pool-b/checks/11_audit-2_20261209-0110.md` | 1 | 0 | 1 error: B-031 `body length == <order count>` is not a known form |
| 2 (fix round 1) | `apis/pool-b/checks/11_audit-2_20261209-0110b.md` | 1 | 0 | Same error with `<order_count>`: the length form takes a number only |
| 3 (fix round 2) | `apis/pool-b/checks/11_audit-2_20261209-0110c.md` | 0 | 0 | 0 errors |

Last run, verbatim:

```
Cases checked: 21 · errors: 0 · blocked errors: 0 · warnings: 19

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
| B-025 | the body is not valid JSON |
| B-026 | the body is not valid JSON |
| B-027 | the body is not valid JSON |
| B-028 | the body is not valid JSON |
| B-029 | the body is not valid JSON |
| B-030 | the body is not valid JSON |
| B-031 | the body is not valid JSON |
| B-033 | the body is not valid JSON |
| B-034 | the body is not valid JSON |
| B-035 | the body is not valid JSON |
| B-036 | the body is not valid JSON |
| B-037 | the body is not valid JSON |
| B-038 | the body is not valid JSON |
| B-041 | the body is not valid JSON |
| B-001, B-035 | same endpoint, auth, request data and preconditions |
```

```
| Metric | Pool B | Total |
| --- | ---: | ---: |
| Generated by AI | 41 | 41 |
| VALID | 29 | 29 |
| INVALID | 0 | 0 |
| INCOMPLETE | 12 | 12 |
| Not audited | 0 | 0 |
| Dropped | 0 | 0 |
| Added by human | 0 | 0 |
| Final cases | 41 | 41 |
| Passed | 0 | 0 |
| Failed | 0 | 0 |
| Executed | 0 | 0 |
| Not run | 41 | 41 |
| Cases linked to a bug | 0 | 0 |
| Open markers | 0 | 0 |
```

Why the warnings are kept:
- **"Body is not valid JSON" (18 cases):** the bodies hold setup placeholders such as `<cart total>` and `<other user id>`, which are filled at run time (`## 0`). B-038 is a JSON array with a placeholder, which is intended.
- **B-001 / B-035 look alike:** they send the same request on purpose. B-035 adds the data-exposure checks (`body.password absent`, `body.token absent`), so it is not a meaningless duplicate.

Audit rubric, rows 27–30: every case has exactly one row (the build ran without a duplicate or orphan error). Every reason cites [API], [SRS], SEC or a §2 decision. Every correction parses. The generation file is unchanged.

### 4. Markers
I raised no new marker. These stay open for the student:
- the `## 0` status `[ASSUMPTION]`s on B-021, B-025..B-030, B-032, B-038..B-041 (B-041 now 400);
- the B-035 `[ASSUMPTION]` "body.password and body.token absent – based on [OWASP-API] API3". No [SRS] requirement covers response exposure at checkout; SEC-01 l. 278 is about storage. I labelled B-035 VALID, so the student must confirm or drop this assumption.

Decisions for the student:
- The `(buyer token)` form on B-025..B-029 and the `(other user's token)` form on B-034 are applied by the skill rule, without a §2 decision row.
- The B-031 correction is my own judgement.

### 5. Not verified
- Not verified: that `code-facts.md` has a JWT row matching the B-028 payload. I was told not to open it, so I cited it as the brief gave it.
- Not verified: how the automation step reads plain `read-back:` lines (with the case's Auth or with the buyer token). That is in the script source and the automation skill, which were out of scope. The B-025..B-029 labels assume it uses the case's Auth.

The brief file `apis/pool-b/agent-runs/11_audit-2_brief.md` is untracked; I did not touch it.

## Orchestrator review (orchestration-rules §7)

Written by the orchestrator after the run, not by the sub-agent.

| Item | Finding | Evidence | Action |
| --- | --- | --- | --- |
| Scope | 21 rows appended after B-020; generation file, counts and `## 2` unchanged by the sub-agent; three log files | `git diff --stat apis/pool-b` (21 insertions) | None |
| Access | Only permitted files opened | Tool calls | None |
| Self-check | Re-run by the orchestrator: B-021..B-041 0 errors; the whole pool with every correction applied (no `--partial`): 41 cases, 0 errors, 0 blocked, 33 warnings | `check_cases.py apis/pool-b …` | None |
| Meaning | 10 VALID, 11 INCOMPLETE. The decisions of 09/12/2026 applied (B-028, B-033, B-037, B-041, and B-032 with the order id field `id`). On its own judgement the sub-agent also rewrote the read-backs of B-025..B-029 as `read-back (buyer token): …` (the case's own credential is missing or invalid) and those of B-034 as `read-back (other user's token): …`, and made B-031's admin read-back able to fail | B-025..B-029, B-031, B-034 rows | Raised with the student: these three points have no §2 decision row |
| Counts | Top of the audit file updated by the orchestrator: 29 VALID, 0 INVALID, 12 INCOMPLETE (proposed) | `02_audit.md` header table | Updated |
