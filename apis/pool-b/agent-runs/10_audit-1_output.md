# Sub-agent run – pool B, Audit, batch 1 (B-001..B-020)

Brief: [10_audit-1_brief.md](10_audit-1_brief.md). Model: claude-opus-5-5. Started 01:01 09/12/2026, finished 01:04 09/12/2026 (from the sub-agent transcript).
Written by `extract_subagent_run.py`: the commands and the report are copied from the transcript, not retyped.

## Tool calls of the sub-agent

1. `Bash: wc -l skills/shared-rules.md skills/api-test-design/SKILL.md skills/api-test-design/review-rubric.md skills/SOURCES.md apis/pool-b/01_generation.md apis/pool-b/02_audit.md eshop-sut/api_specification.`
2. `Bash: sed -n 1,32p skills/shared-rules.md && echo ---- && sed -n 96,119p skills/shared-rules.md`
3. `Bash: sed -n 14,57p skills/api-test-design/SKILL.md | grep -n -A40 'Core rules' | head -60; echo ----; sed -n 89,137p skills/api-test-design/SKILL.md; echo ----; sed -n 222,318p skills/api-test-design/SKILL`
4. `Bash: sed -n 68,78p skills/api-test-design/review-rubric.md; echo ----; sed -n 94,116p skills/api-test-design/review-rubric.md; echo ----; sed -n 29,57p skills/SOURCES.md`
5. `Bash: cat apis/pool-b/02_audit.md`
6. `Bash: cat apis/pool-b/01_generation.md`
7. `Read: /home/hg/source/software-testing/week06/apis/pool-b/01_generation.md`
8. `Read: /home/hg/source/software-testing/week06/apis/pool-b/01_generation.md`
9. `Bash: sed -n 328,482p apis/pool-b/01_generation.md | cut -c1-900`
10. `Bash: sed -n 328,482p apis/pool-b/01_generation.md | grep -v '^| B-0' | cut -c1-400`
11. `Bash: cat -n eshop-sut/api_specification.md | sed -n 1,40p; echo ...; cat -n eshop-sut/api_specification.md | sed -n 60,150p`
12. `Bash: cat -n eshop-sut/README.md | sed -n 15,45p; echo ...; cat -n eshop-sut/README.md | sed -n 58,70p; echo ...; cat -n eshop-sut/README.md | sed -n 90,170p; echo ...; cat -n eshop-sut/README.md | sed -n 2`
13. `Bash: cat -n eshop-sut/api_specification.md | sed -n 50,60p`
14. `Bash: mkdir -p /tmp/claude-1000/s/535116457231/scratchpad/pool-b && cat > /tmp/claude-1000/s/535116457231/scratchpad/pool-b/rows.md <<'EOF'`
15. `Bash: TS=$(date +%Y%m%d-%H%M) && echo $TS && python3 skills/api-test-design/scripts/check_cases.py apis/pool-b --spec eshop-sut/api_specification.md --partial --ids B-001..B-020 --out apis/pool-b/checks/10_`
16. `Bash: cd /tmp/claude-1000/s/535116457231/scratchpad/pool-b && python3 -I - <<'EOF'`
17. `Bash: cd /tmp/claude-1000/s/535116457231/scratchpad/pool-b && python3 - <<'EOF'`
18. `Bash: git status --short apis/pool-b/ 2>&1 | head; git diff --stat apis/pool-b/02_audit.md 2>&1; git diff apis/pool-b/02_audit.md | grep '^[-+]' | grep -v '^+| B-0' ; ls apis/pool-b/checks/ | tail -3`

## Final report (verbatim)

---

## Pool B audit labels, B-001..B-020

I added 20 rows to `## 1. Cases` of `/home/hg/source/software-testing/week06/apis/pool-b/02_audit.md`: 19 VALID (proposed) and 1 INCOMPLETE (proposed). One check run, which ended with 0 errors and exit code 0. No fix round was needed. Nothing is committed. `git diff` shows only my 20 added lines in that file, so the counts at the top and `## 2` are unchanged.

### 1. Files opened
- `skills/shared-rules.md`: §1 and §3, including the loop-limit bullet.
- `skills/api-test-design/SKILL.md`: Core rules, Case format (fixed), Coverage checklist, Self-verification before review, Audit.
- `skills/api-test-design/review-rubric.md`: the Audit table and the Self-verification checklist.
- `skills/SOURCES.md`: "Source of truth by kind of fact".
- `apis/pool-b/01_generation.md`: read in full. B-021..B-041 and the coverage tables were only skimmed. I did not edit this file.
- `apis/pool-b/02_audit.md`: read in full, then my rows were appended.
- `eshop-sut/api_specification.md`: l. 1–60 and l. 60–150.
- `eshop-sut/README.md`: l. 15–45, 58–70, 90–170 and 274–288.
- `CLAUDE.md` was auto-loaded. I used only its "Source of truth" section.
- I also read the scratch workbook's XML, only to confirm that the B-019 correction was applied.

### 2. Rows by label
- **VALID (proposed), 19 cases:** B-001..B-018 and B-020.
  - B-008..B-013, B-015 and B-020: the Reason says "Status per `## 0` [ASSUMPTION], to be confirmed with the mapping; `no internal detail` per `## 0` ([OWASP-API] API8)".
- **INVALID (proposed): 0.**
- **INCOMPLETE (proposed), 1 case:**
  - **B-019:** the read-back of the other user's cart is written in the buyer-token form. As written, it contradicts the line before it (`GET /api/cart` length 0, then 1).
  - The correction rewrites it as `read-back (other user's token): GET /api/cart → body length == 1`, following the skill's Case format and the §2 row "§1.3–§3 B-019, B-033".
  - The other four assertion lines are restated unchanged. Preconditions are left as they are: their clause naming the other user's token is still accurate.
  - The workbook XML shows the corrected line with the bold removed.

The binding decisions for B-028, B-037 and B-041 fall outside this batch. B-033 is also outside it.

Rubric "Audit" table, for my rows:
- **#27:** every case B-001..B-020 has exactly one row.
- **#28:** every Reason cites [API], [SRS], [OWASP-API] or a §2 question or row.
- **#29:** the B-019 correction uses a known field, and the workbook script ran without error.
- **#32:** I applied the checklist of what the AI usually gets wrong:
  - no 401/403 swap and no invented status: all statuses come from `## 0` or §1.1 Q8;
  - no boundary cases, no schema cases and no UI-only rules;
  - shared data changes are named in every case.
  - The only finding was B-019's read-back credential.

Two reading-check points I kept as VALID, with the reason given in the row:
- B-003..B-007 are not duplicates: each is its own class of the reviewed §1.2 table.
- B-014's category is Happy path because the request is accepted (`## 0`).

### 3. Self-verification (raw output)

**Run 1**, the only run:

```
python3 skills/api-test-design/scripts/check_cases.py apis/pool-b --spec eshop-sut/api_specification.md --partial --ids B-001..B-020 --out apis/pool-b/checks/10_audit-1_20261209-0104.md
```
- Log: `/home/hg/source/software-testing/week06/apis/pool-b/checks/10_audit-1_20261209-0104.md`
- Exit code: 0

```
python3 skills/api-test-design/scripts/build_test_cases_xlsx.py --api "Pool B=apis/pool-b" --out /tmp/claude-1000/s/535116457231/scratchpad/pool-b/audit-check-1.xlsx
```
- Exit code: 0

Output of `check_cases.py`:

Cases checked: 20 · errors: 0 · blocked errors: 0 · warnings: 15

## Errors

None.

## Blocked errors (for the human)

None.

## Warnings

| Where | Problem |
| --- | --- |
| B-001 | the body is not valid JSON |
| B-008 | the body is not valid JSON |
| B-009 | the body is not valid JSON |
| B-010 | the body is not valid JSON |
| B-011 | the body is not valid JSON |
| B-012 | the body is not valid JSON |
| B-013 | the body is not valid JSON |
| B-014 | the body is not valid JSON |
| B-015 | the body is not valid JSON |
| B-016 | the body is not valid JSON |
| B-017 | the body is not valid JSON |
| B-018 | the body is not valid JSON |
| B-019 | the body is not valid JSON |
| B-020 | the body is not valid JSON |
| B-001, B-035 | same endpoint, auth, request data and preconditions |

Summary table printed by `build_test_cases_xlsx.py`:

| Metric | Pool B | Total |
| --- | ---: | ---: |
| Generated by AI | 41 | 41 |
| VALID | 19 | 19 |
| INVALID | 0 | 0 |
| INCOMPLETE | 1 | 1 |
| Not audited | 21 | 21 |
| Dropped | 0 | 0 |
| Added by human | 0 | 0 |
| Final cases | 41 | 41 |
| Passed | 0 | 0 |
| Failed | 0 | 0 |
| Executed | 0 | 0 |
| Not run | 41 | 41 |
| Cases linked to a bug | 0 | 0 |
| Open markers | 3 | 3 |

Why each warning is kept:
- **B-008:** the body is invalid JSON on purpose. That is the class under test.
- **B-001, B-009..B-020:** the body holds the setup placeholder `<cart total>`, whose rule is given in Preconditions. The skill's Case format allows a setup placeholder.
- **B-001 and B-035:** not a duplicate. B-035 has a different target (no `password` or `token` in the response, [OWASP-API] API3) and different assertions.

### 4. Markers raised
None.

### 5. Not verified
- Not verified: whether the bodies of `GET /api/cart` and `GET /api/orders/my-orders` are arrays, which every `body length ==` read-back in B-001..B-020 relies on – §2 (§1.1 Q9, Q10) and `## 0` leave the list shape and the order id field to be named at the audit from the code, and this brief excludes the code and `code-facts.md`. The orchestrator should name them before the labels are confirmed.
- Not verified: the content of `## 0` rows cited by the decisions (the `code-facts.md` JWT row, [SLIDE] p. 24) – those files are outside this brief, and no case in this batch needs them.

## Orchestrator review (orchestration-rules §7)

Written by the orchestrator after the run, not by the sub-agent.

| Item | Finding | Evidence | Action |
| --- | --- | --- | --- |
| Scope | 20 rows appended to `## 1. Cases` of `apis/pool-b/02_audit.md`; generation file, counts and `## 2` unchanged; one log file | `git diff --stat apis/pool-b` | None |
| Access | Only permitted files opened (no code, no `code-facts.md`); the scratch workbook read to confirm the correction | Tool calls | None |
| Self-check | Re-run by the orchestrator: 20 cases, 0 errors, 0 blocked, 15 warnings (placeholders, B-008 on purpose, B-001 / B-035 different assertions) – same as the log | `check_cases.py apis/pool-b … --partial --ids B-001..B-020` | None |
| Meaning | 19 VALID, 1 INCOMPLETE (B-019 read-back rewritten with `read-back (other user's token): …`, the decision of 09/12/2026) | B-019 row | None |
| Open point raised by the sub-agent | The list shape and the order id field were left by §1.1 Q9, Q10 to the audit, from the code, which the audit sub-agents may not read | Report §5 | Done by the orchestrator: read from the code, recorded in `code-facts.md` and as a §2 row of the pool B audit (next commits) |
