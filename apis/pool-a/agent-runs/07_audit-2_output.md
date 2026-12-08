# Sub-agent run – pool A, Audit, batch 2 (A-024..A-046)

Brief: [07_audit-2_brief.md](07_audit-2_brief.md). Model: claude-opus-5-5. Started 10:35 08/12/2026, finished 10:37 08/12/2026 (from the sub-agent transcript).
Written by `extract_subagent_run.py`: the commands and the report are copied from the transcript, not retyped.

## Tool calls of the sub-agent

1. `Bash: grep -n "^#" skills/shared-rules.md && grep -n "^#\|Core rules" skills/api-test-design/SKILL.md && grep -n "^#" skills/api-test-design/review-rubric.md skills/SOURCES.md && wc -l apis/pool-a/01_genera`
2. `Bash: sed -n 5,32p skills/shared-rules.md && echo ---- && sed -n 96,130p skills/shared-rules.md`
3. `Bash: sed -n 44,57p skills/api-test-design/SKILL.md && echo ---- && sed -n 89,134p skills/api-test-design/SKILL.md && echo ---- && sed -n 219,315p skills/api-test-design/SKILL.md`
4. `Bash: sed -n 68,78p skills/api-test-design/review-rubric.md && sed -n 94,110p skills/api-test-design/review-rubric.md && echo ---- && sed -n '/^## Source of truth by kind of fact/,/^## /p' skills/SOURCES.md`
5. `Bash: cat apis/pool-a/02_audit.md`
6. `Read: /home/hg/source/software-testing/week06/apis/pool-a/01_generation.md`
7. `Read: /home/hg/source/software-testing/week06/apis/pool-a/01_generation.md`
8. `Read: /home/hg/source/software-testing/week06/apis/pool-a/01_generation.md`
9. `Bash: sed -n 1,60p eshop-sut/api_specification.md | cat -n && echo ---- && sed -n 18,62p eshop-sut/README.md | cat -n | sed 's/^ *\([0-9]*\)/\1+17/' && echo ---- && sed -n 274,288p eshop-sut/README.md`
10. `Bash: grep -n "SEC-0[1-7]\|Tài khoản mặc định\|FR-03:" eshop-sut/README.md | head; ls apis/pool-a/checks/`
11. `Edit: /home/hg/source/software-testing/week06/apis/pool-a/02_audit.md`
12. `Bash: TS=$(date +%Y%m%d-%H%M) && echo $TS && python3 skills/api-test-design/scripts/check_cases.py apis/pool-a --spec eshop-sut/api_specification.md --partial --ids A-024..A-046 --out apis/pool-a/checks/07_`
13. `Bash: cd /tmp/claude-1000/s/511220597062/scratchpad && python3 -I -c "`
14. `Bash: cd /tmp/claude-1000/s/511220597062/scratchpad && python3 -c "`

## Final report (verbatim)

---

I appended 23 audit rows (A-024..A-046) to the table under `## 1. Cases` of `/home/hg/source/software-testing/week06/apis/pool-a/02_audit.md`, right after A-023. The first check run had 0 errors and 0 warnings, so no fix round was needed. Nothing else in the file changed: the counts at the top still read 0 and `## 2` is untouched. The generation file was not edited and nothing was committed.

## 1. Files opened
- `skills/shared-rules.md`: §1 and §3, last bullet
- `skills/api-test-design/SKILL.md`: Core rules, Case format (fixed), Coverage checklist per endpoint, Self-verification before review, Audit
- `skills/api-test-design/review-rubric.md`: the Audit table and the Self-verification checklist
- `skills/SOURCES.md`: "Source of truth by kind of fact"
- `CLAUDE.md`: only "Source of truth (student 08/12/2026)", loaded automatically
- `apis/pool-a/01_generation.md`: §0 to §2 and the first rows of §3 (lines 1–406), which hold every case of this batch; I did not read §3 to the end or §4, as no case in scope is there
- `apis/pool-a/02_audit.md`: all of it
- `eshop-sut/api_specification.md`: lines 1–60 (§1 Authentication); `eshop-sut/README.md`: lines 18–62 (§1 accounts, FR-01 to FR-03) and 274–288 (SEC-01 to SEC-07)
- My own scratch workbook `/tmp/claude-1000/s/511220597062/scratchpad/audit-check-2.xlsx`, read only to confirm the A-043 correction

## 2. Labels (proposed)
| Label | Count |
| --- | ---: |
| VALID | 17 (A-025–A-028, A-033–A-042, A-044–A-046) |
| INVALID | 0 |
| INCOMPLETE | 6 |

- **A-024, A-029, A-030, A-031, A-032 – INCOMPLETE.** Source wording only. Their Source cites decided row 13 as "assumption 13", treated the same way as batch 1. The expected results are right: `resetToken` empty, and `newPassword` missing, `null`, number or empty. The correction rewrites Source with "**row 13**".
- **A-043 – INCOMPLETE.** Its status and flag were written before the student's decision on A-043 in `## 2`. The correction is:
  - Expected status: **400**
  - Source: adds **[SLIDE] p. 24** and **row "Case review – status code for an expired OTP"**
  - Flag: `[BLOCKED] OTP lifetime – needed from: document (decision Q3); **[ASSUMPTION] 400 – based on [SLIDE] p. 24 "invalid input"**`. The `[NEEDS_CONFIRMATION]` is removed.

  The workbook shows the final case as status 400 with exactly these Source and Flag values.
- Every case whose only open point is a `## 0` status code has "status per `## 0` [ASSUMPTION], to be confirmed with the mapping" in its Reason. I did not change or relabel any `## 0` code.

Reading check against the rubric checklist: no failures.
- The `newPassword` values break one rule each. `NewPa1!` has 7 characters; `NewPas1!` has 8; `newpass1!`, `NEWPASS1!`, `NewPassw!`, `NewPass12` and `NewPass1#` each have 9 and lack one rule.
- Each placeholder has a rule for filling it.
- Each refused case reads back the unchanged password; each success case lists the data it changes; categories follow `## 0`.
- A-026 cites SEC-07, which only sets a minimum of 6 digits. The 400 still holds through FR-03 l. 51 and l. 60, as the Reason says.

## 3. Self-verification (raw output)
Run 1, the only run:
- `python3 skills/api-test-design/scripts/check_cases.py apis/pool-a --spec eshop-sut/api_specification.md --partial --ids A-024..A-046 --out apis/pool-a/checks/07_audit-2_20261208-1036.md`, exit code 0
- `python3 skills/api-test-design/scripts/build_test_cases_xlsx.py --api "Pool A=apis/pool-a" --out /tmp/claude-1000/s/511220597062/scratchpad/audit-check-2.xlsx`, exit code 0
- Log: `/home/hg/source/software-testing/week06/apis/pool-a/checks/07_audit-2_20261208-1036.md`

check_cases.py, verbatim:
```
Cases checked: 23 · errors: 0 · blocked errors: 0 · warnings: 0

## Errors

None.

## Blocked errors (for the human)

None.

## Warnings

None.
```
build_test_cases_xlsx.py, verbatim:
```
| Metric | Pool A | Total |
| --- | ---: | ---: |
| Generated by AI | 69 | 69 |
| VALID | 29 | 29 |
| INVALID | 0 | 0 |
| INCOMPLETE | 17 | 17 |
| Not audited | 23 | 23 |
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
The 29 VALID and 17 INCOMPLETE are batch 1 plus this batch (12 + 17 and 11 + 6). "Open markers 5" is A-043's `[BLOCKED]` plus the `[NEEDS_CONFIRMATION]` of A-053, A-063, A-067 and A-068, which are not audited yet. No warnings, so none needed a reason. The IDE linter flags MD033 inline HTML on the `<br>` in A-043's Correction; that is the file's own correction format and was left as is.

## 4. Markers
I raised no new markers. Still open on my cases:
- **`[BLOCKED]`, A-043:** OTP lifetime, needed from a document (decision Q3).
- **`[ASSUMPTION]` status codes from `## 0`, waiting for the student's mapping decision:**
  - 400 "malformed / invalid input": A-024–A-027, A-029–A-033, A-035–A-039
  - 400 "invalid input", with 401 as the alternative (Q11): A-028, A-040, A-042
  - 400 "invalid input": A-043, after the correction

## 5. Not verified
- Not verified: lines 407–575 of `01_generation.md` (the rest of §3 and §4) – no case of this batch is there, so I did not read them.
- Not verified: whether the "Source wording only" cases should count as INCOMPLETE – I followed batch 1 as instructed; the student decides at the checkpoint.
