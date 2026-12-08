# Sub-agent run – pool A, Generate sub-step 3, batch 1.3.b

Brief: [03_batch-1.3.b_brief.md](03_batch-1.3.b_brief.md). Model: claude-opus-5-5. Started 09:49 08/12/2026, finished 09:51 08/12/2026 (from the sub-agent transcript).
Written by `extract_subagent_run.py`: the commands and the report are copied from the transcript, not retyped.

## Tool calls of the sub-agent

1. `Bash: grep -n "^#" skills/shared-rules.md skills/api-test-design/SKILL.md skills/api-test-design/review-rubric.md skills/SOURCES.md apis/pool-a/01_generation.md apis/pool-a/02_audit.md`
2. `Bash: sed -n 5,32p skills/shared-rules.md && echo ----- && sed -n 96,140p skills/shared-rules.md && echo ---- && sed -n 14,57p skills/api-test-design/SKILL.md | grep -n -A40 "Core rules"`
3. `Bash: sed -n 85,143p skills/api-test-design/SKILL.md && echo ---- && sed -n 174,181p skills/api-test-design/SKILL.md && echo ---- && sed -n 244,286p skills/api-test-design/SKILL.md && echo ---- && sed -n 94`
4. `Bash: sed -n 1,280p apis/pool-a/01_generation.md`
5. `Bash: sed -n 19,200p apis/pool-a/02_audit.md`
6. `Read: /home/hg/.claude/projects/-home-hg-source-software-testing/f82f3eda-8b77-4a61-b859-58a3aeee1932/tool-results/bo845pvju.txt`
7. `Bash: sed -n 23,53p eshop-sut/api_specification.md | cat -n | sed 's/^/L+22 /' ; echo ----; sed -n 11,21p eshop-sut/api_specification.md; echo ----; sed -n 46,62p eshop-sut/README.md | cat -A | cut -c1-250 `
8. `Bash: cat > /tmp/claude-1000/s/511220597062/scratchpad/batch_b.md <<'EOF'`
9. `Bash: T=$(date +%Y%m%d-%H%M); python3 skills/api-test-design/scripts/check_cases.py apis/pool-a --spec eshop-sut/api_specification.md --generated-only --partial --ids A-012..A-020 --out apis/pool-a/checks/0`
10. `Bash: python3 - <<'PY'`

## Final report (verbatim)

---

I wrote batch 1.3.b: 9 cases, A-012..A-020, covering all 11 classes in scope. The last checker run gives exit 0, with 0 errors, 0 blocked errors and 0 warnings. Nothing was committed.

The batch is in `/home/hg/source/software-testing/week06/apis/pool-a/01_generation.md` under `#### 1.3.b POST /api/reset-password – body encoding, email, e-mail that requested the OTP`. There was no 1.3.a placeholder, so I put it after §1.3.a and before `## 2. State transitions`. No other part of the file changed.

## 1. Files opened
- `skills/shared-rules.md`: §1 and §3, including the loop-limit bullet.
- `skills/api-test-design/SKILL.md`: Core rules, Case format (fixed), Batches, Domain cases, Self-verification before review.
- `skills/api-test-design/review-rubric.md`: Self-verification checklist.
- `skills/SOURCES.md`: Source of truth by kind of fact.
- `apis/pool-a/01_generation.md`: header, §0, §1.1, §1.2, §1.3.a.
- `apis/pool-a/02_audit.md`: §2 Spec gaps.
- `eshop-sut/api_specification.md`: l. 11–53, to check citations.
- `eshop-sut/README.md`: l. 46–62 (FR-03), to check line numbers.
- `CLAUDE.md` was loaded automatically; I used only its "Source of truth" section.
- I also read the grep listing of headings from these files and the existing `checks/` file names.

## 2. Cases written
A-012..A-020, 9 cases. That is under the 15-case limit, and no class in scope is left over.
- **A-012, happy path:** covers the 3 valid classes. Expected status `2xx` (decision Q1). The read-back logs in user1 with `NewPass1!`. It changes shared data: user1's password becomes `NewPass1!` and the OTP becomes used.
- **A-013, A-014, A-015, body encoding:** no body, malformed JSON (closing brace missing, on purpose), and a JSON array.
- **A-016..A-019, `email`:** missing, `null`, number `12345`, and `""`.
- **A-020, another registered e-mail (AuthN / AuthZ):** `email` is user2, who has their own OTP, and `resetToken` is user1's OTP. The read-back logs in user2 with `Init456!`.
- **Shared by every rejection case:**
  - Status 400, with the §0 `[ASSUMPTION]` flag.
  - Assertions are `no internal detail` and a read-back login with the unchanged password.
  - They need user1's password to still be `Init123!`, with no successful reset of user1 before. Because A-012 changes that password, the run order matters. That is for the automation step to handle.
- **Placeholder:** `<OTP from setup>` is defined in each case's Preconditions as the `resetToken` of the setup forgot-password call.

## 3. Self-verification (raw output)

**Run 1:**
- Command: `python3 skills/api-test-design/scripts/check_cases.py apis/pool-a --spec eshop-sut/api_specification.md --generated-only --partial --ids A-012..A-020 --out apis/pool-a/checks/03_1.3.b_20261208-0951.md`
- Log: `/home/hg/source/software-testing/week06/apis/pool-a/checks/03_1.3.b_20261208-0951.md`
- Exit code: 1
- Result: 1 error. A-012 "mentions an assumption or a spec gap but has no marker in Flag".

**Fix round 1:** A-012's Source used the word "assumption" for two decisions the student had already accepted (§2 assumption 14, and the §1.2 OTP-lifetime row). I reworded it the way A-001 does: "02_audit.md §2 Q1, Q12, row 14 (demo environment: OTP read from `resetToken`) and the §1.2 row on a reset sent right after its OTP request (both decided by the student on 08/12/2026)". No marker was added, because both are decided facts.

**Run 2 (final):**
- Command: `python3 skills/api-test-design/scripts/check_cases.py apis/pool-a --spec eshop-sut/api_specification.md --generated-only --partial --ids A-012..A-020 --out apis/pool-a/checks/03_1.3.b_20261208-0951b.md`
- Log: `/home/hg/source/software-testing/week06/apis/pool-a/checks/03_1.3.b_20261208-0951b.md`
- Exit code: 0

Verbatim from the final log:

```
Cases checked: 9 · errors: 0 · blocked errors: 0 · warnings: 0

## Errors

None.

## Blocked errors (for the human)

None.

## Warnings

None.
```

- **Warnings kept:** none.
- **Checklist (items 1–10), all 9 cases:** nothing failed after fix round 1.
  - Every case names its preconditions and the shared data it changes or doesn't change. Under Q6 a rejected reset doesn't consume the OTP.
  - Every request is concrete once the defined placeholder is filled.
  - Every code has a source and a marker.
  - Every case has a read-back, and each negative case has exactly one fault.
  - Field names match [API] §1.4.
  - There are no duplicates.
  - Category follows §0. A-020 is AuthN / AuthZ, which §0 assigns to "another e-mail's OTP".
  - Citations checked: [API] §1.4 l. 46 "Body (JSON)", l. 47–53 body, l. 49 email; [API] §1.2 l. 25–32; [SRS] FR-03 l. 55–60.

Two runs, one fix round; no `[BLOCKED] check:` marker was needed.

## 4. Markers raised
All of them are the status-code assumptions set in §0. None is new.
- **A-013 to A-019:** `[ASSUMPTION] 400 – based on [SLIDE] p. 24 "malformed / invalid input"`. Question: is 400 the right code for body-encoding errors and `email` errors on reset-password? The student decides in the audit.
- **A-020:** `[ASSUMPTION] 400 – based on [SLIDE] p. 24 "invalid input"; 401 ("invalid auth") is the alternative, since the OTP is the credential (decision Q11)`. Question: should an OTP sent with the wrong e-mail get 400 or 401?
- No `[NEEDS_CONFIRMATION]` or `[BLOCKED]` marker was raised.

## 5. Not verified
- Not verified: why the checker gave no "not valid JSON" warning for A-014, whose body is malformed on purpose. The brief told me not to open the script, so I couldn't check its logic. A-014's Target says "not valid JSON on purpose".
- Not verified: whether the [SLIDE] p. 24 wording in the flags matches the lecture. I copied it from §0 of the generation file and did not open the slide.
