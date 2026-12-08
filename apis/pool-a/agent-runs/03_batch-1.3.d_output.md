# Sub-agent run – pool A, Generate sub-step 3, batch 1.3.d

Brief: [03_batch-1.3.d_brief.md](03_batch-1.3.d_brief.md). Model: claude-opus-5-5. Started 09:54 08/12/2026, finished 09:56 08/12/2026 (from the sub-agent transcript).
Written by `extract_subagent_run.py`: the commands and the report are copied from the transcript, not retyped.

## Tool calls of the sub-agent

1. `Bash: grep -n "^#" skills/shared-rules.md skills/api-test-design/SKILL.md skills/api-test-design/review-rubric.md skills/SOURCES.md apis/pool-a/01_generation.md apis/pool-a/02_audit.md`
2. `Bash: sed -n 1,32p skills/shared-rules.md && echo ---- && sed -n 96,140p skills/shared-rules.md && echo ---- && sed -n 14,57p skills/api-test-design/SKILL.md`
3. `Bash: sed -n 89,143p skills/api-test-design/SKILL.md && echo ---- && sed -n 174,181p skills/api-test-design/SKILL.md && echo ---- && sed -n 244,286p skills/api-test-design/SKILL.md && echo ---- && sed -n 94`
4. `Bash: sed -n 1,300p apis/pool-a/01_generation.md`
5. `Read: /home/hg/source/software-testing/week06/apis/pool-a/01_generation.md`
6. `Read: /home/hg/source/software-testing/week06/apis/pool-a/01_generation.md`
7. `Bash: sed -n 19,200p apis/pool-a/02_audit.md; echo ----; sed -n 9,54p eshop-sut/api_specification.md | cat -n | sed 's/^/L+8 /' | head -60`
8. `Bash: sed -n '33,34p;40,43p;55,60p' eshop-sut/README.md | cat -A | cut -c1-300 | sed 's/\$$//'`
9. `Bash: cat > /tmp/claude-1000/s/511220597062/scratchpad/gen_batch.py <<'EOF'`
10. `Bash: grep -n "^| A-034\|^| A-029\|^| A-039" apis/pool-a/01_generation.md`
11. `Bash: sed -i '307s/request |  |$/request | |/' apis/pool-a/01_generation.md && sed -n 307p apis/pool-a/01_generation.md | tail -c 40 && TS=$(date +%Y%m%d-%H%M) && python3 skills/api-test-design/scripts/chec`
12. `Bash: python3 - <<'EOF'`

## Final report (verbatim)

---

## Report: batch 1.3.d, `POST /api/reset-password` – `newPassword`

I wrote 11 cases, **A-029..A-039**, in `/home/hg/source/software-testing/week06/apis/pool-a/01_generation.md`. They sit in a new subsection `#### 1.3.d POST /api/reset-password – newPassword`, after §1.3.c and before `## 2. State transitions`. I changed nothing else in the file and committed nothing. The final check run shows 0 errors and 1 warning, which I kept with a reason.

### 1. Files opened
- `skills/shared-rules.md`: §1 and §3, loop limit.
- `skills/api-test-design/SKILL.md`: Overview with the Core rules, Case format, Batches, Domain cases, Self-verification before review.
- `skills/api-test-design/review-rubric.md`: Self-verification checklist.
- `skills/SOURCES.md`: Source of truth by kind of fact.
- `apis/pool-a/01_generation.md`: header, §0, §1.1, §1.2, §1.3.a–c.
- `apis/pool-a/02_audit.md`: §2.
- `eshop-sut/api_specification.md` l. 9–54 and `eshop-sut/README.md` l. 33–34, 40–43, 55–60, only to check citations.
- `CLAUDE.md`, loaded automatically.

### 2. Cases written
- **11 cases, A-029..A-039.**
  - A-029: `newPassword` missing.
  - A-030: `null`.
  - A-031: number `12345678`.
  - A-032: empty string.
  - A-033: 7 characters `NewPa1!` (Boundary value).
  - A-034: 8 characters `NewPas1!`. Happy path, Boundary value, `2xx`, read-back login with `NewPas1!`.
  - A-035: no uppercase `newpass1!`.
  - A-036: no lowercase `NEWPASS1!`.
  - A-037: no digit `NewPassw!`.
  - A-038: no symbol `NewPass12`.
  - A-039: only symbol outside the FR-01 list, `NewPass1#` (decision Q9).
- **Class count:** the brief says 11 classes, but §1.2 has 12 `newPassword` rows. The extra one is the valid class "Meets every FR-01 rule" (`NewPass1!`). Its check-table row points to A-012 from batch 1.3.b, so I wrote no duplicate case. All 12 classes have a row, and no class is left over.
- **Negative cases:**
  - Status: 400 with the §0 flag `[ASSUMPTION] 400 – based on [SLIDE] p. 24 "malformed / invalid input"`.
  - Assertions: `no internal detail` and a read-back login with the unchanged `Init123!`.
  - Preconditions note that the OTP stays valid after a rejected call (Q6).
- **A-034 changes shared data:** user1's password becomes `NewPas1!` and the OTP becomes used. Its Preconditions say so. The other cases need `Init123!`, so a run has to put them before A-034, or register user1 fresh.

### 3. Self-verification (raw output)

**Run 1**
- Command: `python3 skills/api-test-design/scripts/check_cases.py apis/pool-a --spec eshop-sut/api_specification.md --generated-only --partial --ids A-029..A-039 --out apis/pool-a/checks/03_1.3.d_20261208-0955.md`
- Log: `/home/hg/source/software-testing/week06/apis/pool-a/checks/03_1.3.d_20261208-0955.md`
- Exit code: 1
- 1 error: "A-034 | mentions an assumption or a spec gap but has no marker in Flag".

**Fix round 1:** A-034's Source used the word "assumption" for decisions the student had already accepted (§1.1 assumption 14 and the §1.2 reset-timing assumption). I reworded it the way A-012 does: "row 14 (demo environment: OTP read from `resetToken`) and the §1.2 row on a reset sent right after its OTP request (both decided by the student on 08/12/2026)".

**Run 2 (final)**
- Command: `python3 skills/api-test-design/scripts/check_cases.py apis/pool-a --spec eshop-sut/api_specification.md --generated-only --partial --ids A-029..A-039 --out apis/pool-a/checks/03_1.3.d_20261208-0956.md`
- Log: `/home/hg/source/software-testing/week06/apis/pool-a/checks/03_1.3.d_20261208-0956.md`
- Exit code: 0

```
Cases checked: 11 · errors: 0 · blocked errors: 0 · warnings: 1

## Errors

None.

## Blocked errors (for the human)

None.

## Warnings

| Where | Problem |
| --- | --- |
| A-035, A-036 | same endpoint, auth, request data and preconditions |
```

**Warning kept, A-035 / A-036:** the two bodies differ only in letter case, `"newpass1!"` and `"NEWPASS1!"`. That difference is exactly what separates the two invalid classes (no uppercase, no lowercase). The script seems to compare the bodies without regard to case. Both values are the §1.2 representatives, so the cases are not duplicates.

**Reading check:** I went through all 10 checklist items for every case. Nothing failed.
- No case has more than one invalid input. A-031 `12345678` is in the wrong-type class only.
- A-034 (8 characters) and A-012 (9 characters) are different classes.
- Every citation matches the cited line: [API] §1.4 l. 44–53 and l. 51; [SRS] FR-01 l. 34; FR-03 l. 58 and 60; [API] §1.2 l. 25–32.

### 4. Markers raised
- No new `[NEEDS_CONFIRMATION]` or `[BLOCKED]`.
- The only flags are the §0 status-code flag `[ASSUMPTION] 400 – based on [SLIDE] p. 24 "malformed / invalid input"` on 10 cases: A-029..A-033 and A-035..A-039. The open question for the student's audit is whether 400 is the right code for each of these `newPassword` rejections.
- A-034 has no flag: its `2xx` comes from decision Q1.

### 5. Not verified
- Not verified: the expected results against the running system – I was told not to run the system or send any request to it.
