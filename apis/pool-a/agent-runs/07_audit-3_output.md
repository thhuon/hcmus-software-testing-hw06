# Sub-agent run – pool A, Audit, batch 3 (A-047..A-069)

Brief: [07_audit-3_brief.md](07_audit-3_brief.md). Model: claude-opus-5-5. Started 10:38 08/12/2026, finished 10:42 08/12/2026 (from the sub-agent transcript).
Written by `extract_subagent_run.py`: the commands and the report are copied from the transcript, not retyped.

## Tool calls of the sub-agent

1. `Bash: grep -n "^#" skills/shared-rules.md skills/api-test-design/SKILL.md skills/api-test-design/review-rubric.md skills/SOURCES.md && wc -l apis/pool-a/01_generation.md apis/pool-a/02_audit.md eshop-sut/ap`
2. `Bash: sed -n 5,32p skills/shared-rules.md && echo ------ && sed -n 96,140p skills/shared-rules.md && echo ----- && sed -n 29,80p skills/SOURCES.md`
3. `Bash: sed -n 14,57p skills/api-test-design/SKILL.md | grep -n -A40 "Core rules" | head -50; echo -----; sed -n 89,134p skills/api-test-design/SKILL.md; echo ----; sed -n 219,315p skills/api-test-design/SKIL`
4. `Bash: sed -n 68,78p skills/api-test-design/review-rubric.md; echo ----; sed -n 94,110p skills/api-test-design/review-rubric.md`
5. `Bash: cat apis/pool-a/02_audit.md`
6. `Bash: sed -n 1,200p apis/pool-a/01_generation.md`
7. `Read: /home/hg/source/software-testing/week06/apis/pool-a/01_generation.md`
8. `Bash: grep -n "^#\|^| A-04[4-9]\|^| A-0[5-6]" apis/pool-a/01_generation.md | cut -c1-80`
9. `Read: /home/hg/source/software-testing/week06/apis/pool-a/01_generation.md`
10. `Bash: cat -n eshop-sut/api_specification.md | sed -n 1,60p; echo ----; cat -n eshop-sut/README.md | sed -n 18,62p; echo; cat -n eshop-sut/README.md | sed -n 274,288p`
11. `Bash: sed -n '378,381p;405,419p;448,451p' apis/pool-a/01_generation.md | awk -F' \\| ' '{print $1, "SOURCE:", $11}' | grep -in "assumption\|spec gap" ; echo exit $?`
12. `Bash: python3 - <<'EOF'`
13. `Bash: mkdir -p /tmp/claude-1000/s/511220597062/scratchpad && cat > /tmp/claude-1000/s/511220597062/scratchpad/append_rows.py <<'PYEOF'`
14. `Bash: python3 - <<'EOF'`
15. `Bash: python3 skills/api-test-design/scripts/check_cases.py apis/pool-a --spec eshop-sut/api_specification.md --ids A-047..A-069 --out apis/pool-a/checks/07_audit-3_20261208-1041.md; echo "EXIT check_cases:`
16. `Bash: python3 - <<'EOF'`
17. `Bash: python3 skills/api-test-design/scripts/check_cases.py apis/pool-a --spec eshop-sut/api_specification.md --ids A-047..A-069 --out apis/pool-a/checks/07_audit-3_20261208-1042.md > /dev/null; echo "EXIT `
18. `Bash: cd /tmp/claude-1000/s/511220597062/scratchpad && python3 - <<'EOF'`

## Final report (verbatim)

---

## Audit of A-047..A-069 (pool A): 23 rows appended to `apis/pool-a/02_audit.md` › `## 1. Cases`

The rows go after A-046, in ID order. Nothing else in the file changed: the counts at the top still read 0 and `## 2` is untouched. The final check found 0 errors and 4 warnings, all on my cases and all justified below. No commit made.

### 1. Files opened
- `skills/shared-rules.md`: §1 and §3, including the loop-limit bullet.
- `skills/api-test-design/SKILL.md`: Core rules, Case format, Coverage checklist, Self-verification and Audit.
- `skills/api-test-design/review-rubric.md`: the Audit table and the Self-verification checklist.
- `skills/SOURCES.md`: "Source of truth by kind of fact".
- `apis/pool-a/01_generation.md`: lines 1–196 and 351–454, which cover §0, §1.1, §1.2, §2, §3, §4 and every case A-044..A-069. I skipped lines 197–350 (the §1.3 domain cases A-001..A-043, earlier batches) and lines 455–575 (the §5 coverage tables).
- `apis/pool-a/02_audit.md` (all).
- `eshop-sut/api_specification.md` l. 1–60.
- `eshop-sut/README.md` l. 18–62 and 274–288.
- I also read the generated workbook `/tmp/claude-1000/s/511220597062/scratchpad/audit-check-3.xlsx` to confirm the corrections were applied.

I opened no code, no `code-facts.md`, `spec/`, `bugs/` or script source, and sent no request to the system.

### 2. Counts and INCOMPLETE cases
- **VALID 19 · INVALID 0 · INCOMPLETE 4** (all "(proposed)").
- No case in this batch cites a decided row with the word "assumption" in Source, so no "Source wording only" rows were needed.

The four INCOMPLETE cases:
- **A-053:** the expected result (200, a server-generated OTP) is right under §2 row "Case review – an unknown body field". The Flag still holds the closed `[NEEDS_CONFIRMATION]`, and Preconditions refer to "option a of the Flag".
  - Corrections: Preconditions cite the decision row, Source adds the row, `Flag:` cleared.
- **A-063:** same outdated Flag and Preconditions. It also does not read back user1's new password, a state change (rubric checklist row 4).
  - Corrections: Target names read-back 1 (user2, `Init456!`) and read-back 2 (user1, `NewPass1!`), Expected assertions gets a second read-back line, Preconditions and Source cite the row, `Flag:` cleared.
- **A-067:** the expected result is right under the decision row; outdated Flag and Preconditions.
  - Corrections: Preconditions and Source cite the row, `Flag:` cleared.
- **A-068:** the expected result is right under the decision row; outdated Flag, and Target and Preconditions refer to "option a of the Flag".
  - Corrections: Target, Preconditions and Source cite the row, `Flag:` cleared.

Other points:
- The 4 cases lose their `[NEEDS_CONFIRMATION]` as required and keep no other flag (they had none). A-043 is in batch 2 and already carries its correction, so I did not touch it.
- The status `[ASSUMPTION]`s from `## 0` are left as they are. The Reasons of A-051, 052, 056–059, 062, 065 and 069 say "status per `## 0` [ASSUMPTION], to be confirmed with the mapping".
- A-054, 055, 064, 065 and 066 also carry `[ASSUMPTION]`s that are not about status (the OWASP-based checks and the content type). The header lists them as waiting for the audit. I kept them and labelled the cases VALID, saying in the Reason that the student decides them.

### 3. Self-verification (raw output)

**Round 1**
- Commands:
  - `python3 skills/api-test-design/scripts/check_cases.py apis/pool-a --spec eshop-sut/api_specification.md --ids A-047..A-069 --out apis/pool-a/checks/07_audit-3_20261208-1041.md`
  - `python3 skills/api-test-design/scripts/build_test_cases_xlsx.py --api "Pool A=apis/pool-a" --out /tmp/claude-1000/s/511220597062/scratchpad/audit-check-3.xlsx`
- Exit codes: 0 and 0.
- Result: 0 errors and 4 warnings. I then added a one-line justification of each warning to the Reasons of A-063, A-066, A-067 and A-068.

**Round 2 (final)**
- Same commands, with `--out apis/pool-a/checks/07_audit-3_20261208-1042.md`.
- Exit codes: check_cases 0, build 0.
- Both log files are kept.

```
Cases checked: 23 · errors: 0 · blocked errors: 0 · warnings: 4

## Errors

None.

## Blocked errors (for the human)

None.

## Warnings

| Where | Problem |
| --- | --- |
| A-063 | the body is not valid JSON |
| A-067 | body field `note` is not in the specification section of `POST /api/forgot-password` (right only for unknown-field or mass-assignment cases) |
| A-068 | body field `note` is not in the specification section of `POST /api/reset-password` (right only for unknown-field or mass-assignment cases) |
| A-054, A-066 | same endpoint, auth, request data and preconditions |
```

`build_test_cases_xlsx.py` summary:
```
| Metric | Pool A | Total |
| --- | ---: | ---: |
| Generated by AI | 69 | 69 |
| VALID | 48 | 48 |
| INVALID | 0 | 0 |
| INCOMPLETE | 21 | 21 |
| Not audited | 0 | 0 |
| Dropped | 0 | 0 |
| Added by human | 0 | 0 |
| Final cases | 69 | 69 |
| Passed | 0 | 0 |
| Failed | 0 | 0 |
| Executed | 0 | 0 |
| Not run | 69 | 69 |
| Cases linked to a bug | 0 | 0 |
| Open markers | 1 | 1 |
```

Why each warning is kept:
- **A-063:** the unquoted `<id of user2>` is a JSON-number placeholder, and its rule is in Preconditions.
- **A-067 and A-068:** `note` is an unknown field sent on purpose.
- **A-054 and A-066:** they send the same request but check different things: A-054 checks that no password is returned, A-066 checks the schema and content type.

Other results:
- This was the final run without `--partial`. It reported no coverage error and no error on earlier batches.
- In the workbook, A-053 and A-063 show the cleared Flag, the cited decision row and A-063's two read-backs.
- The rubric Audit rows 27–29 and 32 hold for my rows. I checked each case against the self-verification checklist rows 1–10 by reading; the only failure was A-063 on row 4, which is corrected.

### 4. Markers raised
I raised no new marker.

One point for the student at this checkpoint: should the OWASP- or RFC-based `[ASSUMPTION]`s of A-054, A-055, A-064, A-065 (`body.resetToken absent`) and A-066 be kept as assumptions or confirmed as sourced expected results?
- Kept as assumptions: a password returned in a response would count as a gap in the requirements, not a bug.
- Confirmed: it would count as a defect.

The "Open markers 1" in the workbook is most likely A-043's `[BLOCKED]` OTP lifetime (decision Q3), an earlier batch.

### 5. Not verified
- Not verified: how `check_cases.py` and `build_test_cases_xlsx.py` apply corrections internally – the brief forbids reading script source; I checked only the workbook output for A-053 and A-063.
- Not verified: [SLIDE] p. 24, [OWASP-API] and [RFC9110] §8.3 wording – not in my file list; I took them as cited in the generation file's `## 0` and Sources.
- Not verified: whether the execution order of cases that share user1 and user2 holds across the whole suite (for example, A-048 resets user2's password while later cases expect `Init456!`) – each case names its own preconditions; the run order belongs to the execution step.
