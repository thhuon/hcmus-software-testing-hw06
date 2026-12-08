# Sub-agent run – pool C, Audit, batch 3 (C-051..C-075)

Brief: [19_audit-3_brief.md](19_audit-3_brief.md). Model: claude-opus-5-5. Started 01:08 09/12/2026, finished 01:11 09/12/2026 (from the sub-agent transcript).
Written by `extract_subagent_run.py`: the commands and the report are copied from the transcript, not retyped.

## Tool calls of the sub-agent

1. `Bash: grep -n "^#" skills/shared-rules.md | head -30 && grep -n "^#\|Core rules" skills/api-test-design/SKILL.md && grep -n "^#" skills/api-test-design/review-rubric.md skills/SOURCES.md && wc -l apis/pool-`
2. `Bash: sed -n 1,32p skills/shared-rules.md && echo ---- && sed -n 96,140p skills/shared-rules.md`
3. `Bash: sed -n 44,57p skills/api-test-design/SKILL.md && echo ---- && sed -n 89,137p skills/api-test-design/SKILL.md && echo ---- && sed -n 222,318p skills/api-test-design/SKILL.md`
4. `Bash: sed -n 68,78p skills/api-test-design/review-rubric.md && echo ---- && sed -n 94,110p skills/api-test-design/review-rubric.md && echo ---- && awk '/^## Source of truth by kind of fact/{f=1;print;next} `
5. `Bash: cat apis/pool-c/02_audit.md`
6. `Read: /home/hg/.claude/projects/-home-hg-source-software-testing/87a5de8a-ca6c-478c-b71d-78bfc51e9117/tool-results/bh06tncmc.txt`
7. `Read: /home/hg/source/software-testing/week06/apis/pool-c/01_generation.md`
8. `Bash: grep -n "^| C-0[4-7][0-9]\|^## \|^### " apis/pool-c/01_generation.md | head -60`
9. `Bash: sed -n 261,275p apis/pool-c/01_generation.md; grep -n "^## \|^### \|^#### \|^<!--" apis/pool-c/01_generation.md`
10. `Bash: awk 'NR>=402 && NR<=517 && !/^\| C-0(3[0-9]|4[0-9]|50) /' apis/pool-c/01_generation.md | grep -v "^| C-0[0-4]"`
11. `Bash: python3 - <<'EOF'`
12. `Bash: python3 - <<'EOF'`
13. `Bash: awk 'NR>=402 && !/^\| C-[0-9]/' apis/pool-c/01_generation.md | cut -c1-900`
14. `Read: /home/hg/.claude/projects/-home-hg-source-software-testing/87a5de8a-ca6c-478c-b71d-78bfc51e9117/tool-results/b6rk35qxt.txt`
15. `Read: /home/hg/.claude/projects/-home-hg-source-software-testing/87a5de8a-ca6c-478c-b71d-78bfc51e9117/tool-results/b6rk35qxt.txt`
16. `Bash: sed -n 76,106p eshop-sut/api_specification.md | cat -n | sed 's/^ *\([0-9]*\)/L\1/' | awk '{sub(/^L[0-9]+/, "L" (substr($1,2)+75)); print}'; echo ----; sed -n 174,200p eshop-sut/README.md | awk '{prin`
17. `Bash: mkdir -p /tmp/claude-1000/s/535116457231/scratchpad/pool-c && cat > /tmp/claude-1000/s/535116457231/scratchpad/pool-c/rows3.md <<'EOF'`
18. `Bash: TS=$(date +%Y%m%d-%H%M) && echo $TS && python3 skills/api-test-design/scripts/check_cases.py apis/pool-c --spec eshop-sut/api_specification.md --partial --ids C-051..C-075 --out apis/pool-c/checks/19_`
19. `Bash: python3 - <<'EOF'`
20. `Bash: wc -l apis/pool-c/02_audit.md && sed -n 8,17p apis/pool-c/02_audit.md && grep -n "^| C-050\|^| C-051\|^| C-075\|^## 2" apis/pool-c/02_audit.md | cut -c1-40 && ls apis/pool-c/checks/ | grep 19_`

## Final report (verbatim)

---

## Pool C audit, batch C-051..C-075: labels proposed (not committed)

I added 25 rows (C-051..C-075, in ID order) after the C-050 row of `## 1. Cases` in `/home/hg/source/software-testing/week06/apis/pool-c/02_audit.md`. Nothing else in the file changed: the counts at the top, `## 2` and the earlier rows are as they were. The checker shows 0 errors on the first run, so no fix round was needed.

### 1. Files opened
- `skills/shared-rules.md` §1 and §3 (the last bullet is the fix-round rule)
- `skills/api-test-design/SKILL.md`: Core rules, Case format (fixed), Coverage checklist per endpoint, Self-verification before review, Audit
- `skills/api-test-design/review-rubric.md`: the Audit table and the Self-verification checklist
- `skills/SOURCES.md`: "Source of truth by kind of fact"
- `apis/pool-c/01_generation.md`, all of it (read only)
- `apis/pool-c/02_audit.md`, all of it
- `eshop-sut/api_specification.md` §3 (l. 76–106), and `eshop-sut/README.md` §1 (l. 21–25) and FR-12 to FR-15 (l. 174–199)
- `CLAUDE.md` was loaded automatically; I used only its "Source of truth" section.

I opened no code, no `code-facts.md`, no `spec/`, no script source and no other folder, and sent no request to the system.

### 2. Counts of my rows
- **VALID: 18** (C-051–C-064, C-067–C-070, C-074, C-075)
- **INVALID: 0**
- **INCOMPLETE: 7**

The INCOMPLETE cases:
- **C-065:** the student kept the `none body[*].id == 999999` check (decision §1.3 C-035, C-065). The correction takes the `[NEEDS_CONFIRMATION]` off the Flag (the Q2 `[ASSUMPTION]` stays) and adds `§1.3 C-035, C-065` to Source.
- **C-066:** the four values sent equal the setup product's, so the read-back cannot show that the PUT was applied. Per decision §1.3 C-066, the correction:
  - sends and reads back `"description": "HW06-C C-066 desc2 <run id>"`, and updates Target, Request data, Expected assertions and Source;
  - takes the second `[NEEDS_CONFIRMATION]` off the Flag; the §1.1 Q6 marker stays.
- **C-071, C-072, C-073 (path id `0`, `1.5`, `abc`):** the only read-back is the setup product, which the call does not name. It cannot show that the values sent were stored nowhere, as §1.1 Q21 requires; for example, a server that read `1.5` as `1` would change another product unseen.
  - The correction adds `read-back: GET /api/products → none body[*].description == "HW06-C C-07x desc <run id>"`, the same check C-074 already has.
  - Source becomes `[API] §3.1 l. 81–82`.
  - Status and Flag are unchanged.

Other points in the rows:
- C-067..C-070 say "Q6 kept open by the student" in Reason. Each was labelled on its other merits: the new name shows the PUT was applied.
- Every VALID row whose only open point is a `## 0` status code or the §1.1 Q2 field names says "Status per `## 0` [ASSUMPTION], to be confirmed with the mapping" and/or "read-back field names per §1.1 Q2 [ASSUMPTION]".
- I put the coverage hint (no PUT case moves a product to another category; `## 0` has one category id) in the Reason of C-054, as in C-036. It is not a correction.
- No other decision of 09/12/2026 falls in this batch; C-035 is in an earlier batch.
- Checklist items found:
  - an incomplete read-back after a rejected state change (C-071–C-073);
  - a read-back that cannot fail because the values sent equal the setup values (C-066).
  - Not found in this batch: no 401/403 swap, no status code missing from `## 0`, no off-by-one boundary, no undeclared shared data, no UI-only rule.

### 3. Self-verification (raw output)

There was one run only, with 0 errors, so there were no fix rounds.

Commands:
```
python3 skills/api-test-design/scripts/check_cases.py apis/pool-c --spec eshop-sut/api_specification.md --partial --ids C-051..C-075 --out apis/pool-c/checks/19_audit-3_20261209-0110.md
python3 skills/api-test-design/scripts/build_test_cases_xlsx.py --api "Pool C=apis/pool-c" --out /tmp/claude-1000/s/535116457231/scratchpad/pool-c/audit-check-3.xlsx
```
- Log: `/home/hg/source/software-testing/week06/apis/pool-c/checks/19_audit-3_20261209-0110.md`. Exit code of `check_cases.py`: **0**.
- Workbook: `/tmp/claude-1000/s/535116457231/scratchpad/pool-c/audit-check-3.xlsx`. Exit code of `build_test_cases_xlsx.py`: **0**.

Verbatim from `check_cases.py`:
```
Cases checked: 25 · errors: 0 · blocked errors: 0 · warnings: 21

## Errors

None.

## Blocked errors (for the human)

None.

## Warnings

| Where | Problem |
| --- | --- |
| C-051 | the body is not valid JSON |
| C-052 | the body is not valid JSON |
| C-053 | the body is not valid JSON |
| C-054 | the body is not valid JSON |
| C-058 | the body is not valid JSON |
| C-059 | the body is not valid JSON |
| C-060 | the body is not valid JSON |
| C-061 | the body is not valid JSON |
| C-062 | the body is not valid JSON |
| C-063 | the body is not valid JSON |
| C-064 | the body is not valid JSON |
| C-065 | the body is not valid JSON |
| C-066 | the body is not valid JSON |
| C-067 | the body is not valid JSON |
| C-068 | the body is not valid JSON |
| C-069 | the body is not valid JSON |
| C-071 | the body is not valid JSON |
| C-072 | the body is not valid JSON |
| C-073 | the body is not valid JSON |
| C-074 | the body is not valid JSON |
| C-075 | the body is not valid JSON |
```

Summary printed by `build_test_cases_xlsx.py`:
```
| Metric | Pool C | Total |
| --- | ---: | ---: |
| Generated by AI | 124 | 124 |
| VALID | 68 | 68 |
| INVALID | 0 | 0 |
| INCOMPLETE | 7 | 7 |
| Not audited | 49 | 49 |
| Dropped | 0 | 0 |
| Added by human | 0 | 0 |
| Final cases | 124 | 124 |
| Passed | 0 | 0 |
| Failed | 0 | 0 |
| Executed | 0 | 0 |
| Not run | 124 | 124 |
| Cases linked to a bug | 0 | 0 |
| Open markers | 17 | 17 |
```

**All 21 warnings are kept on purpose.** Each body holds an unquoted setup placeholder for a number: `<category id>`, or `<largest category id + 1000>` in C-054. It is filled from `GET /api/categories` at run time (`## 0` Test data). The cases without a bare placeholder (C-055 `null`, C-056 `""`, C-057 the quoted `"<category id>"`, C-070 with `category_id` left out) raise no warning, which confirms the cause.

**Reading check:** I went through the rubric's self-verification checklist (rows 1–10) and Audit table (rows 27–32) for all 25 rows. The only failures are the ones corrected above: row 4 for C-066 and C-071–C-073. I also checked in the scratch workbook that the corrections of C-065, C-066 and C-071 were applied as intended: the bold marks are stripped, the Flag lost only the decided marker, and the added assertion is present.

### 4. Markers raised
None new. These open markers stay in my batch:
- `[NEEDS_CONFIRMATION]` full or partial PUT (§1.1 Q6), on C-066..C-070, kept open by the student.
- The `## 0` status `[ASSUMPTION]`s (400 / 404) and the §1.1 Q2 read-back field-name `[ASSUMPTION]`, left for the student's decision on the `## 0` mapping.

### 5. Not verified
- Not verified: whether the system reads a path id like `1.5` as `1`. I raised it only as a reason why C-072 needs the full-list check, because the brief bars reading the code or running the system. The label rests on §1.1 Q21 alone.
- Not verified: `git diff` of the audit file, because no git command was run (no commit was asked for). Instead I checked that the header counts are still 0 / 0 / 0 and that `## 2` starts right after the C-075 row, with 75 case rows in all.

## Orchestrator review (orchestration-rules §7)

Written by the orchestrator after the run, not by the sub-agent.

| Item | Finding | Evidence | Action |
| --- | --- | --- | --- |
| Scope | 25 rows appended after C-050; generation file, counts and `## 2` unchanged; one log file | `git diff --stat apis/pool-c` | None |
| Access | Only permitted files opened | Tool calls | None |
| Self-check | Re-run by the orchestrator: 25 cases, 0 errors, 0 blocked, 21 warnings (unquoted placeholders) – same as the log | `check_cases.py apis/pool-c … --partial --ids C-051..C-075` | None |
| Meaning | 18 VALID, 7 INCOMPLETE: C-065 and C-066 per the decisions of 09/12/2026; C-071..C-073 (malformed path id on PUT) get a full-list read-back of the description sent, as C-074 has (§1.1 Q21); C-067..C-070 keep the Q6 marker | Audit rows | None |
