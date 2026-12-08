# Sub-agent run – pool C, Generate sub-step 3, batch 1.3.a

Brief: [06_batch-1.3.a_brief.md](06_batch-1.3.a_brief.md). Model: claude-opus-5-5. Started 00:09 09/12/2026, finished 00:11 09/12/2026 (from the sub-agent transcript).
Written by `extract_subagent_run.py`: the commands and the report are copied from the transcript, not retyped.

## Tool calls of the sub-agent

1. `Bash: grep -n '^#' skills/shared-rules.md && grep -n '^#\|Core rules' skills/api-test-design/SKILL.md && grep -n '^#' skills/api-test-design/review-rubric.md skills/SOURCES.md apis/pool-c/01_generation.md a`
2. `Bash: sed -n 1,32p skills/shared-rules.md && echo ---- && sed -n 96,140p skills/shared-rules.md && echo ---- && sed -n 44,57p skills/api-test-design/SKILL.md && echo ---- && sed -n 89,143p skills/api-test-d`
3. `Bash: sed -n 94,110p skills/api-test-design/review-rubric.md && echo ---- && sed -n 29,80p skills/SOURCES.md && echo ---- && grep -n "Source of truth" -A 25 CLAUDE.md | head -40`
4. `Bash: sed -n 1,272p apis/pool-c/01_generation.md`
5. `Read: /home/hg/source/software-testing/week06/apis/pool-c/01_generation.md`
6. `Read: /home/hg/source/software-testing/week06/apis/pool-c/01_generation.md`
7. `Bash: awk '/^## 2. Spec gaps/,0' apis/pool-c/02_audit.md`
8. `Bash: sed -n 78,106p eshop-sut/api_specification.md | cat -n | sed 's/^/+77 /' ; echo ----; sed -n 186,199p eshop-sut/README.md`
9. `Bash: sed -n 21,24p eshop-sut/README.md; sed -n 174,180p eshop-sut/README.md; ls apis/pool-c/checks/ 2>/dev/null`
10. `Bash: python3 - <<'EOF'`
11. `Bash: python3 skills/api-test-design/scripts/check_cases.py apis/pool-c --spec eshop-sut/api_specification.md --generated-only --partial --ids C-001..C-011 --out apis/pool-c/checks/06_1.3.a_20261209-0010.md`
12. `Bash: python3 - <<'EOF'`
13. `Bash: awk '/^#### 1.3.a/,/^## 2. State/' apis/pool-c/01_generation.md`

## Final report (verbatim)

---

I wrote batch 1.3.a: 11 cases (C-001..C-011) covering every POST `name` class in §1.2. The last check run shows 0 errors and 12 warnings, and I kept all 12 on purpose (reasons below). I committed nothing and edited only that subsection plus the log files.

## 1. Files opened
- `/home/hg/source/software-testing/week06/skills/shared-rules.md`: §1, and §3 "Loop limit" (last bullet).
- `/home/hg/source/software-testing/week06/skills/api-test-design/SKILL.md`: Core rules, Case format (fixed), Batches, Domain cases, Self-verification before review.
- `/home/hg/source/software-testing/week06/skills/api-test-design/review-rubric.md`: the self-verification checklist.
- `/home/hg/source/software-testing/week06/skills/SOURCES.md`: "Source of truth by kind of fact".
- `/home/hg/source/software-testing/week06/apis/pool-c/01_generation.md`: header, §0, §1.1, §1.2, and the 1.3.a placeholder. No earlier 1.3.x batch existed.
- `/home/hg/source/software-testing/week06/apis/pool-c/02_audit.md`: §2.
- To check citations only: `eshop-sut/api_specification.md` l. 78–106, and `eshop-sut/README.md` l. 21–24 and l. 174–199.
- `CLAUDE.md` was loaded automatically; I used only its "Source of truth" section.

## 2. Cases written
**C-001..C-011, 11 cases**, in `/home/hg/source/software-testing/week06/apis/pool-c/01_generation.md` › `#### 1.3.a POST /api/products – name`. The check table has 13 rows: the admin-token class, the "category list holds at least one category" class, and the 11 POST `name` classes.

- **Valid `name` classes (2xx):** C-001 (2–254 characters), C-007 (length 1), C-008 (length 255), C-010 (length 255 with multi-byte characters), C-011 (same name as an existing product).
- **Invalid `name` classes (400):** C-002 (missing), C-003 (null), C-004 (number), C-005 (empty string), C-006 (whitespace only), C-009 (length 256).

All classes fit within the 15-case limit, so none are left over.

## 3. Self-verification (raw output)

| Run | Command | Log file | Exit code |
| --- | --- | --- | --- |
| 1 | `python3 skills/api-test-design/scripts/check_cases.py apis/pool-c --spec eshop-sut/api_specification.md --generated-only --partial --ids C-001..C-011 --out apis/pool-c/checks/06_1.3.a_20261209-0010.md` | `/home/hg/source/software-testing/week06/apis/pool-c/checks/06_1.3.a_20261209-0010.md` | 1 (11 errors) |
| 2 (after fix round 1) | same command, `--out apis/pool-c/checks/06_1.3.a_20261209-0012.md` | `/home/hg/source/software-testing/week06/apis/pool-c/checks/06_1.3.a_20261209-0012.md` | 0 |

Last run, verbatim:

```
Cases checked: 11 · errors: 0 · blocked errors: 0 · warnings: 12

## Errors

None.

## Blocked errors (for the human)

None.

## Warnings

| Where | Problem |
| --- | --- |
| C-001 | the body is not valid JSON |
| C-002 | the body is not valid JSON |
| C-003 | the body is not valid JSON |
| C-004 | the body is not valid JSON |
| C-005 | the body is not valid JSON |
| C-006 | the body is not valid JSON |
| C-007 | the body is not valid JSON |
| C-007 | state-changing happy path without a read-back |
| C-008 | the body is not valid JSON |
| C-009 | the body is not valid JSON |
| C-010 | the body is not valid JSON |
| C-011 | the body is not valid JSON |
```

**Why each warning is kept:**
- **"Body is not valid JSON" (C-001..C-011):** this comes from the placeholders `<category id>` and `<run id>`, which the brief says to keep as written in §0. In C-008, C-009 and C-010 it also comes from the rule that builds the 255- or 256-character name. The brief asks for that rule instead of the full string.
- **C-007 "without a read-back":** this follows decision §1.2 Q4. The POST case with a 1-character name checks only the status and `no internal detail`; its read-back belongs to the PUT batch. The Source column says so.

**Fix round 1 (the only one needed):**
- **The error:** in C-001, C-008, C-010 and C-011, read-back assertions with spaces in the path, such as `GET /api/products?search=HW06-C C-001 <run id>`, were "not in a known form".
- **The fix:** I changed them to §0's own form, `?search=<name>`, and defined `<name>` in each case's Target.

**Reading check:**
- No case failed any of the 10 checklist items.
- Item 4 (no read-back after a state change) is met by every case except C-007. C-007 follows decision §1.2 Q4, as above.

## 4. Markers raised
I raised no new markers. The markers in the cases are the ones §0 prescribes, all already accepted by the student:
- **C-002..C-006 and C-009:** `[ASSUMPTION] 400 – based on [SLIDE] p. 24 "malformed / invalid input"`.
- **Every case except C-007:** the read-back flag of §1.1 Q2.

## 5. Not verified, and a point for your review
- **Not verified: C-011's assertion `body length == 2`.** It counts the two products named `HW06-C C-011 setup <run id>` that the search should return. It is not in §0's list of POST success assertions. I derived it from §1.1 Q14 (names need not be unique) and Q3 (search by name), and on the assumption that the search does not cap or filter its results. The specification says nothing about how search matches. Please confirm it, or swap in §0's standard `some …` checks.
- **Not verified: the line numbers for [SLIDE] p. 24 and [OWASP-API] API8.** I copied these citations from §0 and did not open the sources. The brief does not allow the lecture or other files.

## Orchestrator review (orchestration-rules §7)

Written by the orchestrator after the run, not by the sub-agent.

| Item | Finding | Evidence | Action |
| --- | --- | --- | --- |
| Scope | Only the 1.3.a placeholder of `apis/pool-c/01_generation.md` replaced (heading + 11 cases + 13-row check table); two log files in `checks/` | `git diff -U0`; `git status` | None |
| Access | Only permitted files opened | Tool calls | None |
| Self-check | Re-run by the orchestrator on C-001..C-011: 11 cases, 0 errors, 0 blocked, 12 warnings – same as the last log | `check_cases.py … --ids C-001..C-011` | None |
| Warnings | 11 × "body is not valid JSON" from the `<category id>` / `<run id>` placeholders and the length rules that `## 0` and the brief prescribe; C-007 has no read-back by decision §1.2 Q4 | Request data; §0 last bullets | Kept |
| C-011 | `read-back: … → body length == 2` is beyond the §0 list; it counts the two products that the case's own test data gives the same unique name (skill: no exact length "beyond what the test data itself fixes") | C-011 row | Kept; listed for the student's audit |
| Meaning | Every invalid `name` class is single-fault with `400` + marker and the description read-back; boundaries 0 / 1 / 255 / 256 and the multi-byte 255 present (checked on C-007, C-009, C-011) | §1.3.a rows | None |
