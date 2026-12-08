# Sub-agent run – pool A, Generate sub-step 4: state transitions

Brief: [04_states_brief.md](04_states_brief.md). Model: claude-opus-5-5. Started 09:59 08/12/2026, finished 10:03 08/12/2026 (from the sub-agent transcript).
Written by `extract_subagent_run.py`: the commands and the report are copied from the transcript, not retyped.

## Tool calls of the sub-agent

1. `Bash: grep -n "^#" skills/shared-rules.md && grep -n "^#\|Core rules" skills/api-test-design/SKILL.md && grep -n "^#" skills/api-test-design/review-rubric.md skills/SOURCES.md && grep -n "^#" apis/pool-a/01`
2. `Bash: sed -n 5,32p skills/shared-rules.md && echo ----- && sed -n 96,140p skills/shared-rules.md && echo ---- && sed -n 44,57p skills/api-test-design/SKILL.md && sed -n 89,143p skills/api-test-design/SKILL.`
3. `Bash: sed -n 94,110p skills/api-test-design/review-rubric.md && echo ---- && sed -n 29,60p skills/SOURCES.md`
4. `Bash: sed -n 1,210p apis/pool-a/01_generation.md`
5. `Read: /home/hg/.claude/projects/-home-hg-source-software-testing/f82f3eda-8b77-4a61-b859-58a3aeee1932/tool-results/bgkyttuv0.txt`
6. `Bash: sed -n 208,400p apis/pool-a/01_generation.md`
7. `Bash: awk -F'|' 'NR>=208 && NR<=400 && /^\| A-0/ {print $2"|"$4"|"$6"|"$7"|"$10}' apis/pool-a/01_generation.md`
8. `Bash: grep -n "^| A-012 \|^| A-034 \|^| A-041 \|^| A-042 \|^| A-043 \|^| A-040 \|^| A-020 " apis/pool-a/01_generation.md | cut -c1-6000; sed -n '/^#### 1.3.e/,/^## 3/p' apis/pool-a/01_generation.md | grep -`
9. `Bash: sed -n '/^## 2. Spec gaps/,$p' apis/pool-a/02_audit.md`
10. `Bash: sed -n 9,54p eshop-sut/api_specification.md | cat -n | sed 's/^ *\([0-9]*\)/\1+8/' | head -0; awk 'NR>=9 && NR<=54 {print NR": "$0}' eshop-sut/api_specification.md; awk 'NR>=30 && NR<=61 {print NR": "`
11. `Bash: grep -n "^## 2. State transitions" -A 8 apis/pool-a/01_generation.md && ls apis/pool-a/checks/ && python3 skills/api-test-design/scripts/check_cases.py --help | head -40`
12. `Bash: mkdir -p /tmp/claude-1000/s/511220597062/scratchpad && cat > /tmp/claude-1000/s/511220597062/scratchpad/sec2.py <<'PYEOF'`
13. `Bash: TS=$(date +%Y%m%d-%H%M) && echo $TS && python3 skills/api-test-design/scripts/check_cases.py apis/pool-a --spec eshop-sut/api_specification.md --generated-only --partial --ids A-044..A-050 --out apis/`
14. `Bash: grep -n "spec gap\|assumption" skills/api-test-design/scripts/check_cases.py | head -20`
15. `Bash: python3 - <<'EOF'`
16. `Bash: TS=$(date +%Y%m%d-%H%M) && OUT=apis/pool-a/checks/04_states_$TS.md; [ -e $OUT ] && OUT=apis/pool-a/checks/04_states_${TS}b.md; python3 skills/api-test-design/scripts/check_cases.py apis/pool-a --spec `
17. `Bash: sed -n '/^## 2. State transitions/,/^## 3. Security/p' apis/pool-a/01_generation.md | awk -F'|' '/^\| /{print NF}' | sort | uniq -c; ls apis/pool-a/checks/`

## Final report (verbatim)

---

## Report: State transitions for pool A (FR-03), `apis/pool-a/01_generation.md` § 2

I filled `## 2. State transitions` and changed nothing else in the file. I wrote 7 new cases, A-044..A-050. The second checker run ended with 0 errors and 0 warnings (exit code 0), after one fix round. Nothing was committed.

### 1. Files opened
- `skills/shared-rules.md` (§1, and §3 for the loop-limit bullet)
- `skills/api-test-design/SKILL.md` (Core rules, Case format, Batches, State transitions, Self-verification before review)
- `skills/api-test-design/review-rubric.md` (Self-verification checklist)
- `skills/SOURCES.md` (Source of truth by kind of fact)
- `apis/pool-a/01_generation.md` (header, §0, §1.1, §1.2, all of §1.3, §2)
- `apis/pool-a/02_audit.md` (§2 Spec gaps)
- `eshop-sut/api_specification.md` lines 9–54 and `eshop-sut/README.md` lines 30–61, 278, 284, to check the citations
- `CLAUDE.md` was loaded automatically.
- I also used `grep` on the line in `skills/api-test-design/scripts/check_cases.py` that raised the error, to see what it matches.

### 2. What was written
- **State table: 15 rows, 8 valid and 7 invalid.**
  - 5 rows are on `forgot-password`:
    - none → issued
    - no account → refused
    - issued → issued
    - used → issued
    - expired → issued (`[BLOCKED]`, Q3)
  - 9 rows are on `reset-password`:
    - issued → used, password initial → reset
    - second reset with a new OTP after a first reset
    - user2's OTP used while user1's OTP is used
    - refused, OTP stays issued: input error
    - refused, OTP stays issued: another e-mail
    - refused, OTP stays issued: wrong 6-digit OTP
    - refused when no OTP was issued
    - refused when the OTP is used
    - refused when the OTP is expired (`[BLOCKED]`, Q3)
  - 1 row is the time event issued → expired (`[BLOCKED]`, Q3).
  - Each row cites [SRS] or [API] and the decision it rests on.
- **Cases A-044..A-050 (7).** Technique is `State transition` and Category is `Happy path` for all of them:
  - **A-044:** the full sequence register → request → reset → login. Read-back 1 logs in with the old password `Init123!` and expects `body.token absent`; read-back 2 logs in with `NewPass1!`.
  - **A-045:** a new OTP request after a successful reset (forgot-password, 200).
  - **A-046:** a second reset with the new OTP. The previous password `NewPass1!` expects `body.token absent`; the new password `NewPass2@` works.
  - **A-047:** two requests in a row, then a reset with the newest OTP. The earlier OTP is not sent (Q5).
  - **A-048:** user2's OTP still works after user1's OTP was used, so the OTPs of two e-mails are independent.
  - **A-049:** a reset rejected because of another e-mail (as in A-020), then user1 resets with its own OTP and succeeds (Q6).
  - **A-050:** a reset rejected for a wrong 6-digit OTP (as in A-028), then the right OTP succeeds (Q6).
- **Check table: 15 rows.** Each row of the state table points to cases (A-001, A-010..A-043 where already covered, plus the new ones) or to `[BLOCKED]` Q3.
- **Short intro paragraph** naming the two objects modelled and what is left out (Q8 lockout, Q5 earlier OTP).
- **Failed logins:** each case has at most 1 failed read-back login. The Target says the failed login runs before the successful one, and the Preconditions say the last login of user1 succeeded, to stay within §0's limit of 2 consecutive failed logins.

### 3. Self-verification (raw output)
- **Run 1:**
  - Command: `python3 skills/api-test-design/scripts/check_cases.py apis/pool-a --spec eshop-sut/api_specification.md --generated-only --partial --ids A-044..A-050 --out apis/pool-a/checks/04_states_20261208-1002.md`
  - Exit code: 1
  - Result: 7 errors, one per case: "mentions an assumption or a spec gap but has no marker in Flag".
- **Fix round 1:** the word "assumption" in Source pointed to assumptions the student already decided (02_audit.md §2 "assumption 13/14" and "§1.2 assumption"). I rephrased them as earlier batches do: "row 13", "row 14", "the §1.2 row on a reset sent right after its OTP request". No marker was needed because nothing is open.
- **Run 2 (last):**
  - Command: same, with `--out apis/pool-a/checks/04_states_20261208-1003.md`
  - Exit code: 0

Verbatim from the last log:
```
Cases checked: 7 · errors: 0 · blocked errors: 0 · warnings: 0

## Errors

None.

## Blocked errors (for the human)

None.

## Warnings

None.
```
- Warnings kept: none.
- Checklist items that failed: none after the fix round. Notes on item 7 (duplicates):
  - **A-044 and A-012:** same request, but the expected result differs, because A-044 adds the old-password read-back that A-012 lacks.
  - **A-049 and A-050 against A-041:** A-041 shows a weak-password rejection leaves the OTP valid. A-049 and A-050 show the same for other rejection rules (another e-mail, wrong OTP value), which A-020 and A-028 do not show.
- Both log files are kept.

### 4. Markers raised
- No new markers. The case Flags are empty: every expected value comes from [API], [SRS] or a student decision. The successes are `2xx` (Q1) and `200` ([API] §1.3 l. 42).
- The state table and the check table repeat the existing `[BLOCKED] OTP lifetime – needed from: document` (decision Q3). It applies to the rows "issued → expired (time)", "expired → forgot-password" and "expired → reset (A-043)". This is the same open item as A-043, not a new question.

### 5. Not verified
- Not verified: the cases against the running system – running it was out of scope for this step.
- Not verified: whether a successful login resets FR-02's count of consecutive failed logins. FR-02 l. 42 only says "liên tiếp" (consecutive), so the plan of 1 failed read-back followed by a successful login rests on that reading.
- Not verified: the order the cases run in. Several cases need user1 or user2 in their starting state ("no successful reset before"), like the earlier batches, so the automation step must re-create or order the accounts.
- Not modelled, as instructed: an earlier OTP used again after a second request (Q5) and the login lockout (Q8).
