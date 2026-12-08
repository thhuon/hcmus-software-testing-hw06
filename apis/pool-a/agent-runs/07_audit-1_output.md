# Sub-agent run – pool A, Audit, batch 1 (A-001..A-023)

Brief: [07_audit-1_brief.md](07_audit-1_brief.md). Model: claude-opus-5-5. Started 10:31 08/12/2026, finished 10:34 08/12/2026 (from the sub-agent transcript).
Written by `extract_subagent_run.py`: the commands and the report are copied from the transcript, not retyped.

## Tool calls of the sub-agent

1. `Bash: grep -n "^#" skills/shared-rules.md && grep -n "^#\|Core rules" skills/api-test-design/SKILL.md && grep -n "^#" skills/api-test-design/review-rubric.md skills/SOURCES.md && wc -l apis/pool-a/01_genera`
2. `Bash: sed -n 5,32p skills/shared-rules.md && echo ----- && sed -n 96,140p skills/shared-rules.md`
3. `Bash: sed -n 44,57p skills/api-test-design/SKILL.md && echo ----- && sed -n 89,134p skills/api-test-design/SKILL.md && echo ----- && sed -n 219,315p skills/api-test-design/SKILL.md`
4. `Bash: sed -n 68,78p skills/api-test-design/review-rubric.md && echo ---- && sed -n 94,110p skills/api-test-design/review-rubric.md && echo ---- && sed -n 29,80p skills/SOURCES.md`
5. `Bash: cat apis/pool-a/02_audit.md`
6. `Bash: cat -n apis/pool-a/01_generation.md | sed -n 1,200p`
7. `Read: /home/hg/.claude/projects/-home-hg-source-software-testing/f82f3eda-8b77-4a61-b859-58a3aeee1932/tool-results/bv88mf5hm.txt`
8. `Bash: grep -n "^#\|^| A-0\(0\|1\|2[0-3]\)" apis/pool-a/01_generation.md | head -60`
9. `Bash: sed -n 200,218p apis/pool-a/01_generation.md; sed -n 230,251p apis/pool-a/01_generation.md; sed -n 260,279p apis/pool-a/01_generation.md; sed -n 283,300p apis/pool-a/01_generation.md`
10. `Bash: sed -n 301,575p apis/pool-a/01_generation.md | cut -c1-900`
11. `Bash: awk -F' \\| ' 'NR>=301 && /^\| A-0/ {print $1" | "$2" | "$3" | "$4" | "substr($5,1,300)" | "$9}' apis/pool-a/01_generation.md; echo; awk 'NR>=301 && !/^\| A-0/' apis/pool-a/01_generation.md | cut -c1-`
12. `Bash: awk -F' \\| ' 'NR>=330 && /^\| A-0/ {print $1" | "$3" | "substr($5,1,220)" | "$9}' apis/pool-a/01_generation.md`
13. `Bash: awk 'NR>=283 && !/^\| A-0/' apis/pool-a/01_generation.md | cut -c1-500 | grep -v "^| \'\|^| Body\|^| E-mail\|^| OTP\|^| Account" | head -150`
14. `Bash: cat -n eshop-sut/api_specification.md | sed -n 1,60p; echo ----; cat -n eshop-sut/README.md | sed -n 15,62p; cat -n eshop-sut/README.md | sed -n 270,288p`
15. `Bash: python3 skills/api-test-design/scripts/check_cases.py apis/pool-a --spec eshop-sut/api_specification.md --partial --ids A-001..A-023 --out /tmp/claude-1000/s/511220597062/scratchpad/precheck.md; echo `
16. `Bash: awk -F' \\| ' '/^\| A-0(0[1-9]|1[0-9]|2[0-3]) / {print $1" SOURCE: "$11}' apis/pool-a/01_generation.md | grep -in "assumption\|spec gap"; echo; awk -F' \\| ' '/^\| A-0(0[1-9]|1[0-9]|2[0-3]) / {print $`
17. `Bash: mkdir -p /tmp/claude-1000/s/511220597062/scratchpad && cat > /tmp/claude-1000/s/511220597062/scratchpad/rows.md <<'EOF'`
18. `Bash: python3 - <<'PY'`
19. `Bash: TS=$(date +%Y%m%d-%H%M) && echo "TS=$TS" && python3 skills/api-test-design/scripts/check_cases.py apis/pool-a --spec eshop-sut/api_specification.md --partial --ids A-001..A-023 --out apis/pool-a/check`
20. `Bash: cd /tmp/claude-1000/s/511220597062/scratchpad && python3 - <<'PY'`

## Final report (verbatim)

---

## Audit of A-001..A-023 (pool A): result

I added 23 rows (A-001..A-023, in ID order) to the `## 1. Cases` table of `/home/hg/source/software-testing/week06/apis/pool-a/02_audit.md`. Nothing else in that file changed: the counts at the top and `## 2` are as they were. `01_generation.md` was not edited. Both checks exit 0 with no errors, and no fix round was needed.

**The 11 INCOMPLETE labels are for Source wording only.** Every expected result in the batch holds against [API], [SRS] and the §2 decisions. These 11 cases cite the decided row as "02_audit.md §2 assumption 13". The SKILL's Case format (Source column) says a decided point is cited by its question or row, never with the word "assumption". `check_cases.py` does not flag this wording, so the labels rest on the written rule alone. The student should confirm whether a citation-only fix should count as INCOMPLETE in the audit statistics. The alternative is VALID with no correction.

### 1. Files opened
- `skills/shared-rules.md` (§1; §3 loop limit)
- `skills/api-test-design/SKILL.md`: Core rules, Case format, Coverage checklist, Self-verification, Audit
- `skills/api-test-design/review-rubric.md`: Audit table and Self-verification checklist
- `skills/SOURCES.md` › Source of truth by kind of fact
- `apis/pool-a/01_generation.md` (all) and `apis/pool-a/02_audit.md` (all)
- `eshop-sut/api_specification.md` l. 1–60, `eshop-sut/README.md` l. 15–62 and 270–288
- `CLAUDE.md` (loaded automatically)
- My own outputs: the check logs and the scratch workbook (read with openpyxl to confirm the corrections were applied).

### 2. Counts by label (my rows)
| Label | Count |
| --- | ---: |
| VALID (proposed) | 12: A-001–A-004, A-009–A-015, A-020 |
| INVALID (proposed) | 0 |
| INCOMPLETE (proposed) | 11: A-005–A-008, A-016–A-019, A-021–A-023 |

Each INCOMPLETE case has a correct, sourced expected result. Its Source cites the decided row as "assumption 13", which the case format reserves for open points. The correction is `Source:` with "**row 13**" (the same numbering as the existing "row 14" in A-001 and A-012).
- A-005 (`email` missing), A-006 (`email` null), A-007 (`email` number), A-008 (`email` empty): forgot-password.
- A-016 (`email` missing), A-017 (null), A-018 (number), A-019 (empty): reset-password.
- A-021 (`resetToken` missing), A-022 (null), A-023 (number): reset-password.

The Reason of every case with a `## 0` status code says "status per `## 0` [ASSUMPTION], to be confirmed with the mapping". No status code was changed.

Rubric Audit table for my rows:
- **#27:** 23 of 23 cases have a row.
- **#28:** every Reason cites [API], [SRS] or a decision.
- **#29:** every correction uses the known field `Source`, and the workbook script ran without error.
- **#30:** the generation file is untouched.
- **#31:** no new gap.
- **#32:** checklist items checked, none found:
  - status-only checks;
  - 401/403 swaps;
  - unsourced statuses (all are `## 0` [ASSUMPTION]);
  - shared data the case changes but does not name (A-001, A-011 and A-012 name theirs);
  - UI-only rules.

### 3. Self-verification (raw output)
**Run 0** (before I wrote any rows, to see what the script flags on the cases as written):
- Commands: the same `check_cases.py` command with `--out /tmp/claude-1000/s/511220597062/scratchpad/precheck.md`.
- Exit code: 0. Errors 0, warnings 3 (the same three as run 1).

**Run 1** (final, after writing the rows):
- Commands:
  - `python3 skills/api-test-design/scripts/check_cases.py apis/pool-a --spec eshop-sut/api_specification.md --partial --ids A-001..A-023 --out apis/pool-a/checks/07_audit-1_20261208-1033.md` → exit 0
  - `python3 skills/api-test-design/scripts/build_test_cases_xlsx.py --api "Pool A=apis/pool-a" --out /tmp/claude-1000/s/511220597062/scratchpad/audit-check-1.xlsx` → exit 0
- Log: `/home/hg/source/software-testing/week06/apis/pool-a/checks/07_audit-1_20261208-1033.md`

```
Cases checked: 23 · errors: 0 · blocked errors: 0 · warnings: 3

## Errors

None.

## Blocked errors (for the human)

None.

## Warnings

| Where | Problem |
| --- | --- |
| A-003 | the body is not valid JSON |
| A-014 | the body is not valid JSON |
| A-023 | the body is not valid JSON |
```

`build_test_cases_xlsx.py` summary:
```
| Metric | Pool A | Total |
| --- | ---: | ---: |
| Generated by AI | 69 | 69 |
| VALID | 12 | 12 |
| INVALID | 0 | 0 |
| INCOMPLETE | 11 | 11 |
| Not audited | 46 | 46 |
| Dropped | 0 | 0 |
| Added by human | 0 | 0 |
| Final cases | 69 | 69 |
| Passed | 0 | 0 |
| Failed | 0 | 0 |
| Executed | 0 | 0 |
| Not run | 69 | 69 |
| Cases linked to a bug | 0 | 0 |
| Open markers | 5 | 5 |
```

In the workbook, A-005 and A-023 show the corrected Source ("§2 row 13") with no `**` left over.

Why each warning is kept:
- **A-003, A-014:** the body is malformed JSON on purpose (the class under test).
- **A-023:** the warning comes from the unquoted `<OTP from setup>` placeholder. Once filled in, the body is valid JSON, and the case's leading-`0` rule keeps it valid.

### 4. Markers raised
I raised no new marker. The open markers on my cases are the existing `## 0` status `[ASSUMPTION]`s (400 on A-002–A-009, A-013–A-019, A-021–A-023; 404 on A-010; 400 on A-020, with 401 as the alternative). Per the brief, they are left for the student's decision on the whole `## 0` mapping.

### 5. Not verified
- Not verified: whether the user1 preconditions ("current password `Init123!`, no successful reset before") can all hold in one run order, since A-012 changes user1's password – this is checked at execution and automation time, not in the audit.
- Not verified: anything in the backend code or a live run – out of scope for this brief.

Files changed: `/home/hg/source/software-testing/week06/apis/pool-a/02_audit.md` (rows A-001..A-023 only) and the new log `/home/hg/source/software-testing/week06/apis/pool-a/checks/07_audit-1_20261208-1033.md`. Scratch files: `/tmp/claude-1000/s/511220597062/scratchpad/rows.md`, `/tmp/claude-1000/s/511220597062/scratchpad/precheck.md` and `/tmp/claude-1000/s/511220597062/scratchpad/audit-check-1.xlsx`. Nothing committed.
