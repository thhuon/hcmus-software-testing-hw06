# Sub-agent run – pool C, Audit, batch 4 (C-076..C-100)

Brief: [20_audit-4_brief.md](20_audit-4_brief.md). Model: claude-opus-5-5. Started 01:12 09/12/2026, finished 01:16 09/12/2026 (from the sub-agent transcript).
Written by `extract_subagent_run.py`: the commands and the report are copied from the transcript, not retyped.

## Tool calls of the sub-agent

1. `Bash: grep -n "^#" skills/shared-rules.md | head -30 && wc -l skills/shared-rules.md skills/api-test-design/SKILL.md skills/api-test-design/review-rubric.md skills/SOURCES.md apis/pool-c/01_generation.md ap`
2. `Bash: sed -n 1,32p skills/shared-rules.md && echo ---- && sed -n 96,119p skills/shared-rules.md`
3. `Bash: grep -n "^#\|Core rules" skills/api-test-design/SKILL.md`
4. `Bash: cat skills/api-test-design/review-rubric.md && echo ---- && cat skills/SOURCES.md`
5. `Bash: sed -n 40,57p skills/api-test-design/SKILL.md && echo ---- && sed -n 89,137p skills/api-test-design/SKILL.md && echo ---- && sed -n 222,318p skills/api-test-design/SKILL.md`
6. `Bash: cat apis/pool-c/02_audit.md`
7. `Read: /home/hg/.claude/projects/-home-hg-source-software-testing/87a5de8a-ca6c-478c-b71d-78bfc51e9117/tool-results/bm0zbuiqz.txt`
8. `Read: /home/hg/source/software-testing/week06/apis/pool-c/01_generation.md`
9. `Bash: grep -n "^#\|^| C-07[5-9]\|^| C-0[89][0-9]\|^| C-10[01]" apis/pool-c/01_generation.md | head -80`
10. `Bash: grep -n "^#" apis/pool-c/01_generation.md; grep -n "^| C-0[789][0-9]\|^| C-10[01]" apis/pool-c/01_generation.md | cut -c1-20`
11. `Read: /home/hg/source/software-testing/week06/apis/pool-c/01_generation.md`
12. `Read: /home/hg/source/software-testing/week06/apis/pool-c/01_generation.md`
13. `Bash: sed -n '482,485p;491,517p' apis/pool-c/01_generation.md`
14. `Bash: sed -n '518,543p' apis/pool-c/01_generation.md`
15. `Bash: sed -n '544,569p' apis/pool-c/01_generation.md`
16. `Bash: sed -n '570,585p' apis/pool-c/01_generation.md`
17. `Bash: sed -n '586,614p' apis/pool-c/01_generation.md`
18. `Bash: sed -n '615,622p;640,671p' apis/pool-c/01_generation.md | cut -c1-600`
19. `Bash: sed -n '671,817p' apis/pool-c/01_generation.md | cut -c1-400`
20. `Bash: sed -n '15,35p;75,106p' eshop-sut/api_specification.md && echo ---- && sed -n '20,26p;40,44p;174,200p;276,285p' eshop-sut/README.md`
21. `Bash: grep -n "GET /api/products\|DELETE /api/products\|PUT /api/products\|POST /api/products\|Body khi" eshop-sut/api_specification.md; grep -n "Admin: \|User test\|Token JWT hợp lệ\|role = 'admin'\|Thêm /`
22. `Bash: mkdir -p /tmp/claude-1000/s/535116457231/scratchpad/pool-c && cat > /tmp/claude-1000/s/535116457231/scratchpad/pool-c/rows.md <<'EOF'`
23. `Bash: TS=$(date +%Y%m%d-%H%M) && python3 skills/api-test-design/scripts/check_cases.py apis/pool-c --spec eshop-sut/api_specification.md --partial --ids C-076..C-100 --out apis/pool-c/checks/20_audit-4_$TS.`
24. `Bash: git diff --stat -- apis/pool-c/02_audit.md 2>&1 | tail -3; git diff -U0 -- apis/pool-c/02_audit.md 2>/dev/null | grep '^[-+]' | grep -v '^+| C-0[789][0-9] \|^+| C-100 ' | head; git status --short apis`

## Final report (verbatim)

---

## Pool C audit labels for C-076..C-100

I added 25 rows to `## 1. Cases` of `/home/hg/source/software-testing/week06/apis/pool-c/02_audit.md`, right after the C-075 row. Nothing else in the file changed: `git diff --stat` shows "1 file changed, 25 insertions(+)". `01_generation.md` was not edited and nothing was committed. One self-check run gave 0 errors, so no fix round was needed.

### 1. Files opened
- `skills/shared-rules.md`: §1, and §3 including the loop-limit bullet.
- `skills/api-test-design/SKILL.md`: Core rules, Case format (fixed), Coverage checklist per endpoint, Self-verification before review, Audit.
- `skills/api-test-design/review-rubric.md`: the whole file, which is short. I used its Audit table and its Self-verification checklist.
- `skills/SOURCES.md`: the whole file, which is short. I used "Source of truth by kind of fact".
- `apis/pool-c/01_generation.md`: all of it. I read the long table rows in parts, and only skimmed §3.b, §4 and §5 because they are outside the batch.
- `apis/pool-c/02_audit.md`: all of it.
- `eshop-sut/api_specification.md`: lines 15–35 and 75–106, plus a grep to confirm line numbers.
- `eshop-sut/README.md`: lines 20–26, 40–44, 174–200 and 276–285, plus a grep to confirm line numbers.
- `CLAUDE.md` was loaded automatically. Nothing else was opened: no code, no `code-facts.md`, no script source, no earlier check logs, no other pools.

### 2. Rows by label
- **VALID (proposed): 20.** C-076 to C-083, C-085, C-088 to C-090, C-092 to C-095 and C-097 to C-100.
- **INCOMPLETE (proposed): 5.**
  - **C-084:** the read-back only checks that the updated name is gone. If the setup PUT returned 2xx without renaming and the DELETE removed nothing, the case would still pass.
    - Correction: a new Target placeholder `<name3>` = the setup name, and a new check `read-back: GET /api/products?search=<name3> → none body[*].name == "HW06-C C-084 setup <run id>"`.
    - Basis: [API] §3.1 l. 82; decision §1.1 Q3.
  - **C-086:** applies the decision "§2 C-086, C-087". The `[NEEDS_CONFIRMATION]` on id reuse is removed from Flag, Source now cites the decision, and `404` stays.
  - **C-087:** the same correction as C-086.
  - **C-091:** applies the decision "§3 C-091, C-096, C-101".
    - Preconditions now say how to get the expired token: payload `{ id, role, exp: <a time in the past> }` with admin's id and role, signed with the backend key (`code-facts.md`, JWT row).
    - The `[NEEDS_CONFIRMATION]` is removed from Flag, Source cites the decision, and `401` stays.
  - **C-096:** the same correction as C-091.
- **INVALID: 0.**
- **Weak check kept as VALID: C-077 to C-079** (DELETE with path id `0`, `1.5`, `abc`). The read-back only shows that a setup product the call does not name is still listed. I kept them VALID because the test basis documents no other product id to check (§1.1 Q22), and the Reason says so. This is a judgement call you may want to look at.
- The Reason of every case whose only open point is a `## 0` status or the §1.1 Q2 field names says "status per `## 0` [ASSUMPTION], to be confirmed with the mapping".
- The 401 vs 403 choices were checked against [RFC9110] §15.5.2 and §15.5.4 and are not swapped.

### 3. Self-verification (raw output)
**Run 1 (the only run):**
- `python3 skills/api-test-design/scripts/check_cases.py apis/pool-c --spec eshop-sut/api_specification.md --partial --ids C-076..C-100 --out apis/pool-c/checks/20_audit-4_20261209-0115.md` exited with 0.
  - Log: `/home/hg/source/software-testing/week06/apis/pool-c/checks/20_audit-4_20261209-0115.md`
- `python3 skills/api-test-design/scripts/build_test_cases_xlsx.py --api "Pool C=apis/pool-c" --out /tmp/claude-1000/s/535116457231/scratchpad/pool-c/audit-check-4.xlsx` exited with 0.

Verbatim from the log:

Cases checked: 25 · errors: 0 · blocked errors: 0 · warnings: 14

## Errors

None.

## Blocked errors (for the human)

None.

## Warnings

| Where | Problem |
| --- | --- |
| C-082 | the body is not valid JSON |
| C-083 | the body is not valid JSON |
| C-085 | the body is not valid JSON |
| C-086 | the body is not valid JSON |
| C-088 | the body is not valid JSON |
| C-089 | the body is not valid JSON |
| C-090 | the body is not valid JSON |
| C-091 | the body is not valid JSON |
| C-092 | the body is not valid JSON |
| C-093 | the body is not valid JSON |
| C-094 | the body is not valid JSON |
| C-095 | the body is not valid JSON |
| C-096 | the body is not valid JSON |
| C-097 | the body is not valid JSON |

Summary printed by `build_test_cases_xlsx.py`:

| Metric | Pool C | Total |
| --- | ---: | ---: |
| Generated by AI | 124 | 124 |
| VALID | 88 | 88 |
| INVALID | 0 | 0 |
| INCOMPLETE | 12 | 12 |
| Not audited | 24 | 24 |
| Dropped | 0 | 0 |
| Added by human | 0 | 0 |
| Final cases | 124 | 124 |
| Passed | 0 | 0 |
| Failed | 0 | 0 |
| Executed | 0 | 0 |
| Not run | 124 | 124 |
| Cases linked to a bug | 0 | 0 |
| Open markers | 13 | 13 |

**Why the 14 warnings are kept:** each comes from the setup placeholder `<category id>`, which is written unquoted in the body as `"category_id": <category id>`. That placeholder is defined in Preconditions and in `## 0` Test data, and the body is valid JSON once it is filled in. None of my corrections changes Request data.

**Reading check:** I went through all 10 checklist items for all 25 cases. Only the C-084 read-back failed, and the correction above fixes it. The script's "Open markers" table confirms the id-reuse and expired-token markers are gone from C-086, C-087, C-091 and C-096 after the corrections are applied.

**Rubric Audit table (27–32):** every case in the batch has exactly one row, every reason cites a source, every INCOMPLETE row has a correction with known field names, and the workbook script ran without error.

### 4. Markers raised
None. Every remaining marker in the batch is a `## 0` status `[ASSUMPTION]` or the §1.1 Q2 read-back field-name `[ASSUMPTION]`, and both are left for your decision on the mapping.

### 5. Not verified
- Not verified: the `code-facts.md` JWT row cited in the C-091 and C-096 Preconditions (its payload fields and signing key). The brief said not to open that file.
- Not verified: whether `?search=` matches exactly or by substring. [API] §3.1 l. 82 does not say. The C-084 correction does not depend on it, because its `none … ==` check compares exact names.
- Not verified: the C-084 placeholder `<name3>`. The script raised no warning on it, but I have not seen how the Postman step will fill it in.

## Orchestrator review (orchestration-rules §7)

Written by the orchestrator after the run, not by the sub-agent.

| Item | Finding | Evidence | Action |
| --- | --- | --- | --- |
| Scope | 25 rows appended after C-075; generation file, counts and `## 2` unchanged; one log file | `git diff --stat apis/pool-c` | None |
| Access | Only permitted files opened | Tool calls | None |
| Self-check | Re-run by the orchestrator: 25 cases, 0 errors, 0 blocked, 14 warnings (unquoted `<category id>`) – same as the log | `check_cases.py apis/pool-c … --partial --ids C-076..C-100` | None |
| Meaning | 20 VALID, 5 INCOMPLETE: C-084 (read-back could not fail; adds the setup-name check), C-086, C-087, C-091, C-096 (decisions of 09/12/2026) | Audit rows | None |
| Consistency across batches | C-077..C-079 (DELETE, malformed path id) are VALID with a read-back of the setup product only, while batch 3 made C-071..C-073 (PUT, malformed path id) INCOMPLETE for a weak read-back; the sub-agent's reason: DELETE sends no value to search for | C-071..C-073, C-077..C-079 rows | Raised with the student |
