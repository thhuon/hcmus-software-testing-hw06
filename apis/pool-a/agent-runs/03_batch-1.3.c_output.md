# Sub-agent run – pool A, Generate sub-step 3, batch 1.3.c

Brief: [03_batch-1.3.c_brief.md](03_batch-1.3.c_brief.md). Model: claude-opus-5-5. Started 09:52 08/12/2026, finished 09:54 08/12/2026 (from the sub-agent transcript).
Written by `extract_subagent_run.py`: the commands and the report are copied from the transcript, not retyped.

## Tool calls of the sub-agent

1. `Bash: grep -n '^#' skills/shared-rules.md && grep -n '^#\|Core rules' skills/api-test-design/SKILL.md && grep -n '^#' skills/api-test-design/review-rubric.md skills/SOURCES.md && grep -n '^#' apis/pool-a/01`
2. `Bash: sed -n 5,32p skills/shared-rules.md && echo ---- && sed -n 114,140p skills/shared-rules.md`
3. `Bash: sed -n 44,57p skills/api-test-design/SKILL.md && echo ---- && sed -n 89,143p skills/api-test-design/SKILL.md && echo ---- && sed -n 174,181p skills/api-test-design/SKILL.md && echo ---- && sed -n 244,`
4. `Bash: sed -n 94,110p skills/api-test-design/review-rubric.md && echo ---- && sed -n 29,80p skills/SOURCES.md && echo ---- && grep -n -A30 'Source of truth (student 08/12/2026)' CLAUDE.md | head -40`
5. `Bash: sed -n 1,272p apis/pool-a/01_generation.md`
6. `Bash: sed -n '/^## 2. Spec gaps/,$p' apis/pool-a/02_audit.md`
7. `Read: /home/hg/source/software-testing/week06/apis/pool-a/01_generation.md`
8. `Read: /home/hg/source/software-testing/week06/apis/pool-a/01_generation.md`
9. `Bash: sed -n 23,54p eshop-sut/api_specification.md | cat -n | sed 's/^/+22 /' ; echo ----; sed -n '48,60p;284p' eshop-sut/README.md`
10. `Bash: cat > /tmp/claude-1000/s/511220597062/scratchpad/batch_c.md <<'EOF'`
11. `Bash: sed -n 270,299p apis/pool-a/01_generation.md | cut -c1-80; TS=$(date +%Y%m%d-%H%M); echo $TS; python3 skills/api-test-design/scripts/check_cases.py apis/pool-a --spec eshop-sut/api_specification.md --`

## Final report (verbatim)

---

I wrote batch 1.3.c: 8 cases, A-021..A-028. The check script passed on the first run: 0 errors, 1 warning, exit code 0. No fix round was needed and nothing was committed.

**1. Files opened**
- `skills/shared-rules.md`: §1, and the "Loop limit" part of §3.
- `skills/api-test-design/SKILL.md`: Core rules, Case format (fixed), Batches, Domain cases, Self-verification before review.
- `skills/api-test-design/review-rubric.md`: the self-verification checklist.
- `skills/SOURCES.md`: "Source of truth by kind of fact".
- `CLAUDE.md`, loaded automatically. I used only "Source of truth (student 08/12/2026)".
- `apis/pool-a/01_generation.md`: header, §0, §1.1, §1.2, §1.3.a, §1.3.b.
- `apis/pool-a/02_audit.md`: §2.
- `eshop-sut/api_specification.md` lines 23–54 and `eshop-sut/README.md` lines 48–60 and 284, only to check the citations.
- Written: `/home/hg/source/software-testing/week06/apis/pool-a/01_generation.md` (new subsection `#### 1.3.c POST /api/reset-password – resetToken` at lines 273–297, before `## 2. State transitions`; nothing else changed). Also the log `/home/hg/source/software-testing/week06/apis/pool-a/checks/03_1.3.c_20261208-0953.md`, and the draft in my scratchpad, `/tmp/claude-1000/s/511220597062/scratchpad/batch_c.md`.

**2. Cases written:** A-021..A-028, 8 cases. All 9 `resetToken` classes of §1.2 are covered:
- **Valid class** (6 digits, boundary value 6): points to the earlier case A-012. A valid case of its own would have repeated A-012.
- **Missing, `null`, wrong type (number), empty string:** A-021..A-024, Domain partition.
- **5 digits and 7 digits:** A-025 and A-026, Boundary value.
- **6 characters with one non-digit:** A-027, Domain partition.
- **6 digits that are not the issued OTP:** A-028, category `AuthN / AuthZ`. It uses user1's own OTP, issued and not used.

Every case is single-fault and asserts `no internal detail`, plus a read-back login with user1's unchanged password `Init123!`. No classes are left over.

**3. Self-verification (raw output)**

Run 1 (the only run):
- Command: `python3 skills/api-test-design/scripts/check_cases.py apis/pool-a --spec eshop-sut/api_specification.md --generated-only --partial --ids A-021..A-028 --out apis/pool-a/checks/03_1.3.c_20261208-0953.md`
- Log: `apis/pool-a/checks/03_1.3.c_20261208-0953.md`
- Exit code: 0

```
Cases checked: 8 · errors: 0 · blocked errors: 0 · warnings: 1

## Errors

None.

## Blocked errors (for the human)

None.

## Warnings

| Where | Problem |
| --- | --- |
| A-023 | the body is not valid JSON |
```

- **Warning kept (A-023):** I left the placeholder `<OTP from setup>` without quotes on purpose, so the OTP is sent as a JSON number (the wrong-type class). Once the real OTP is filled in, the body is valid JSON; the Target says this.
- **Reading checklist (items 1–10):** no item failed for any case, so nothing needed fixing.
- **Request values worked out from the OTP:** each comes from a stated rule.
  - A-025, A-026 and A-027 follow the §1.2 rule for their class.
  - A-023 and A-028 follow the "if it starts with 0" rule and the example in §1.2.
  - A-028's rule "last digit d → (d + 1) mod 10" is my own choice, generalised from the §1.2 example `482915 → 482916`. It picks the test value only and is not an expected result.

**4. Markers raised:** no new markers. Each case carries the status-code `[ASSUMPTION]` that §0 prescribes:
- **A-021..A-027:** `[ASSUMPTION] 400 – based on [SLIDE] p. 24 "malformed / invalid input"`. The student's audit must confirm that 400 is the right code for a `resetToken` that is missing, null, the wrong type, empty, or not 6 digits.
- **A-028:** `[ASSUMPTION] 400 – based on [SLIDE] p. 24 "invalid input"; 401 ("invalid auth") is the alternative, since the OTP is the credential (decision Q11)`. The audit must choose 400 or 401 for a well-formed but wrong OTP.

**5. Not verified**
- Not verified: the expected results against the running system – generation is black-box and the brief forbids sending requests.
- Not verified: how `check_cases.py` tells a planned invalid body from a mistake – I was not allowed to open the script, so I took the warning at face value.

The header counts of `01_generation.md` (20 cases) are not updated; that is left to you as orchestrator.
