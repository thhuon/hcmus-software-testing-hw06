# Sub-agent run – pool A, Generate sub-step 3, batch 1.3.e

Brief: [03_batch-1.3.e_brief.md](03_batch-1.3.e_brief.md). Model: claude-opus-5-5. Started 09:57 08/12/2026, finished 09:58 08/12/2026 (from the sub-agent transcript).
Written by `extract_subagent_run.py`: the commands and the report are copied from the transcript, not retyped.

## Tool calls of the sub-agent

1. `Bash: grep -n "^#" skills/shared-rules.md && grep -n "^#\|Core rules" skills/api-test-design/SKILL.md && grep -n "^#" skills/api-test-design/review-rubric.md skills/SOURCES.md && grep -n "^#" apis/pool-a/01`
2. `Bash: sed -n 1,32p skills/shared-rules.md && echo ---- && sed -n 96,140p skills/shared-rules.md && echo ---- && sed -n 44,57p skills/api-test-design/SKILL.md && sed -n 89,143p skills/api-test-design/SKILL.m`
3. `Bash: sed -n 94,110p skills/api-test-design/review-rubric.md && echo ---- && sed -n '29,$p' skills/SOURCES.md | sed -n '1,/^## /{p}' && echo ---- && sed -n 27,41p CLAUDE.md && echo ---- && sed -n '19,$p' ap`
4. `Bash: sed -n 1,330p apis/pool-a/01_generation.md`
5. `Read: /home/hg/source/software-testing/week06/apis/pool-a/01_generation.md`
6. `Read: /home/hg/source/software-testing/week06/apis/pool-a/01_generation.md`
7. `Bash: sed -n 23,53p eshop-sut/api_specification.md | cat -n | sed 's/^/ /' | awk '{ $1=$1+22; print }' ; sed -n 48,60p eshop-sut/README.md | awk '{print NR+47": "$0}'; sed -n 284p eshop-sut/README.md`
8. `Edit: /home/hg/source/software-testing/week06/apis/pool-a/01_generation.md`
9. `Bash: TS=$(date +%Y%m%d-%H%M) && echo $TS && python3 skills/api-test-design/scripts/check_cases.py apis/pool-a --spec eshop-sut/api_specification.md --generated-only --partial --ids A-040..A-043 --out apis/`

## Final report (verbatim)

---

## Batch 1.3.e (A-040..A-043): written, check passed with 0 errors and 0 warnings on the first run

### 1. Files I opened
- `skills/shared-rules.md`: §1 and the "Loop limit" bullets of §3
- `skills/api-test-design/SKILL.md`: "Core rules", "Case format (fixed)", "Batches", "Domain cases", "Self-verification before review"
- `skills/api-test-design/review-rubric.md`: "Self-verification checklist"
- `skills/SOURCES.md`: "Source of truth by kind of fact"
- `apis/pool-a/01_generation.md`: header, §0, §1.1, §1.2, §1.3.a–§1.3.d
- `apis/pool-a/02_audit.md`: §2
- `eshop-sut/api_specification.md`, l. 23–53, and `eshop-sut/README.md`, l. 48–60 and l. 284, to check citations only
- `CLAUDE.md` was loaded automatically; I used only its "Source of truth" section.

The new subsection `#### 1.3.e POST /api/reset-password – OTP issued, OTP used, OTP age` is in `/home/hg/source/software-testing/week06/apis/pool-a/01_generation.md`. No placeholder 1.3.a was left, so I added it after §1.3.d and before `## 2. State transitions`. Nothing else in the file changed, and nothing is committed.

### 2. Cases written: A-040..A-043, 4 cases
- **A-040** – No OTP was ever issued for the e-mail. user2 sends `resetToken` "123456" (the example value of [API] §1.4 l. 50). Category: State & data errors. Expected: 400 `[ASSUMPTION]`, then a read-back login with `Init456!`. The precondition says it must run before any case that asks for an OTP for user2, such as A-020.
- **A-041** – Valid class: the OTP was sent before only in a rejected reset (`NewPa1!`, as in A-033). It is then sent with `NewPass1!`. Category: Happy path. Expected: 2xx, then a read-back login with `NewPass1!`. This rests on decision Q6.
- **A-042** – The OTP was already used in a successful reset with `NewPass1!` and is sent again with `NewPass2@`. Category: State & data errors. Expected: 400 `[ASSUMPTION]`, then a read-back login with the unchanged `NewPass1!`.
- **A-043** – OTP past its lifetime. Category: State & data errors. Expected: `4xx` with `[BLOCKED]`; no wait time is written.

In the batch check table, the three valid classes I did not give a new case point to A-012: "An OTP was issued", "Not used yet" and "Within the lifetime". All 7 classes have a row.

### 3. Self-verification (raw output)
There was one run and no fix round was needed.

Command: `python3 skills/api-test-design/scripts/check_cases.py apis/pool-a --spec eshop-sut/api_specification.md --generated-only --partial --ids A-040..A-043 --out apis/pool-a/checks/03_1.3.e_20261208-0958.md`
Log: `/home/hg/source/software-testing/week06/apis/pool-a/checks/03_1.3.e_20261208-0958.md`
Exit code: 0

```
Cases checked: 4 · errors: 0 · blocked errors: 0 · warnings: 0

## Errors

None.

## Blocked errors (for the human)

None.

## Warnings

None.
```

- **Warnings kept:** none.
- **Reading checklist, items 1–10:** every case passes.
  - A-043 has no wait time in its input. It is covered by the `[BLOCKED]` marker rather than a guessed duration.
  - A-040's one fault is "no OTP issued". Its `resetToken` is a well-formed 6-digit string.
  - A-041 is not a duplicate of A-012 because it covers a different §1.2 class (the OTP was first sent in a rejected call).
  - I checked these citations against the source: [API] §1.4 l. 50, [SRS] FR-03 l. 48–60 and SEC-07 l. 284.

### 4. Markers raised
- **`[BLOCKED]` A-043** – `01_generation.md` › 1.3.e › A-043: the OTP lifetime is needed from a document (decision Q3).
- **`[NEEDS_CONFIRMATION]` A-043** – §0 maps no exact status code for an expired OTP. Options: a) 400, like the other OTPs not valid for the e-mail ([SLIDE] p. 24 "invalid input"), or b) 401 ("invalid auth"). Recommended: a). For now the case says `4xx`.
- **`[ASSUMPTION]` A-040 and A-042** – 400, based on [SLIDE] p. 24 "invalid input", with 401 as the alternative (decision Q11). These are the standard §0 flags, left for the audit.

### 5. Not verified
- Not verified: whether the cases can run in their stated order. A-012, A-041 and A-034 all need user1's password to be `Init123!` first, and A-040 needs user2 to have no OTP yet. The order of execution belongs to the automation step and is not part of this batch.
