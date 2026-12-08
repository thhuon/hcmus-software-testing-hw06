# Sub-agent run – pool A, Generate sub-step 6: schema and error responses, coverage

Brief: [06_schema-coverage_brief.md](06_schema-coverage_brief.md). Model: claude-opus-5-5. Started 10:11 08/12/2026, finished 10:16 08/12/2026 (from the sub-agent transcript).
Written by `extract_subagent_run.py`: the commands and the report are copied from the transcript, not retyped.

## Tool calls of the sub-agent

1. `Bash: grep -n "^#" skills/shared-rules.md && grep -n "^#\|^\*\*Core rules" skills/api-test-design/SKILL.md && grep -n "^#" skills/api-test-design/review-rubric.md skills/SOURCES.md && wc -l apis/pool-a/01_g`
2. `Bash: sed -n 5,32p skills/shared-rules.md && echo ----- && sed -n 96,140p skills/shared-rules.md && echo ---- && sed -n 27,41p CLAUDE.md`
3. `Bash: sed -n 44,57p skills/api-test-design/SKILL.md && echo ---- && sed -n 89,143p skills/api-test-design/SKILL.md && echo ---- && sed -n 209,286p skills/api-test-design/SKILL.md`
4. `Bash: sed -n 94,110p skills/api-test-design/review-rubric.md && echo ---- && sed -n 29,80p skills/SOURCES.md && echo ---- && cat apis/pool-a/02_audit.md | sed -n 19,40p`
5. `Read: /home/hg/source/software-testing/week06/apis/pool-a/01_generation.md`
6. `Read: /home/hg/source/software-testing/week06/apis/pool-a/01_generation.md`
7. `Read: /home/hg/source/software-testing/week06/apis/pool-a/01_generation.md`
8. `Bash: sed -n 1,56p eshop-sut/api_specification.md | cat -n && echo ---- && sed -n 18,62p eshop-sut/README.md | cat -n | sed 's/^/R/' ; sed -n 274,286p eshop-sut/README.md`
9. `Edit: /home/hg/source/software-testing/week06/apis/pool-a/01_generation.md`
10. `Edit: /home/hg/source/software-testing/week06/apis/pool-a/01_generation.md`
11. `Edit: /home/hg/source/software-testing/week06/apis/pool-a/01_generation.md`
12. `Bash: ts=$(date +%Y%m%d-%H%M) && echo $ts && python3 skills/api-test-design/scripts/check_cases.py apis/pool-a --spec eshop-sut/api_specification.md --generated-only --out apis/pool-a/checks/06_final_${ts}.`
13. `Edit: /home/hg/source/software-testing/week06/apis/pool-a/01_generation.md`
14. `Bash: ts=$(date +%Y%m%d-%H%M) && f=apis/pool-a/checks/06_final_${ts}.md; [ -e $f ] && f=apis/pool-a/checks/06_final_${ts}b.md; python3 skills/api-test-design/scripts/check_cases.py apis/pool-a --spec eshop-`
15. `Bash: f=apis/pool-a/01_generation.md; echo "5.1 rows: $(sed -n '/^### 5.1/,/^### 5.2/p' $f | grep -c '^| POST')"; echo "5.2 rows: $(sed -n '/^### 5.2/,/^Total/p' $f | grep '^| ' | grep -vc '^| Input / rule\`

## Final report (verbatim)

---

I wrote 4 cases (A-066..A-069) in §4 and filled both coverage tables in §5. The final check ends with 0 errors, 0 blocked errors and 6 warnings; 2 of the warnings are on my cases and are intended. It took one fix round, and nothing in my sections is blocked.

## 1. Files opened
- `skills/shared-rules.md`: §1, and §3 "Loop limit" (which also contains the section's other subsection).
- `skills/api-test-design/SKILL.md`: Core rules, Case format, Batches, Schema and error responses, Coverage checklist per endpoint, Self-verification before review.
- `skills/api-test-design/review-rubric.md`: the self-verification checklist.
- `skills/SOURCES.md`: "Source of truth by kind of fact".
- `CLAUDE.md`: the "Source of truth" section only.
- `apis/pool-a/01_generation.md`: all of it.
- `apis/pool-a/02_audit.md`: §2.
- `eshop-sut/api_specification.md`: lines 1–56.
- `eshop-sut/README.md`: lines 18–62 and 274–286.
- I listed `apis/pool-a/checks/` but did not open any earlier log.

## 2. What was written
All changes are in `/home/hg/source/software-testing/week06/apis/pool-a/01_generation.md`.

**Cases: A-066..A-069 (4 cases)**
- **A-066** (`POST /api/forgot-password`, Happy path, Schema): checks the schema of the only response [API] documents, §1.3 l. 42.
  - Assertions: `schema:`, `body is object`, `Content-Type`, `message`, `resetToken` format, and a login read-back.
  - A-001 checks the two values but not their types or the content type. The check that no `password` field comes back stays in A-054.
- **A-067** (forgot-password, Validation & bad input, Error handling): a harmless unknown field `note`.
- **A-068** (reset-password, Validation & bad input, Error handling): a harmless unknown field `note`.
- **A-069** (reset-password, State & data errors, Error handling): resource not found. It sends `fr03.unregistered@example.com` with user1's valid OTP and expects 400 under the §0 row for a token not valid for the e-mail. The read-back logs in user1 with `Init123!`.

The responses [API] does not document get no case:
- reset success: checked as 2xx plus the login read-back (Q1);
- error bodies of both endpoints: no error schema is invented (Q4 and §0).

A short note under the §4 table says this and points to 5.2.

**Coverage tables**
- 5.1 has 42 rows (21 checklist items × 2 endpoints). I checked by hand that every case ID in the Cases column exists and has that row's endpoint and category.
- 5.2 has 64 rows:
  - inputs with their §1.2 classes;
  - the §1.1 responses;
  - rules and side effects;
  - the UI-only and not-observable rules;
  - the 15 transitions of §2;
  - SEC-01..SEC-07;
  - OWASP API1, API2, API3, API5 and API8.
- The total line now reads `Total: 69 cases, A-001..A-069 (target: ≥ 35, brief §6.1).`

**The 15 rows of 5.1 marked N/A**
- `POST /api/forgot-password` (9):
  - Below and above each stated boundary (no limit stated, Q10)
  - No token (Q11)
  - An expired token (Q11)
  - A malformed or forged token (Q11)
  - A valid token of the wrong role (no roles in the flow, SEC-03 l. 280)
  - Another user's object (no credential, any registered e-mail may ask; OTP shown in the demo, row 14)
  - Conflict or duplicate (Q5)
  - A repeated call (Q5)
  - Failure of a dependency (cannot be caused through [API]; e-mail sending not observable)
- `POST /api/reset-password` (6):
  - Each documented success response ([API] §1.4 documents none; Q1)
  - No token (Q11)
  - An expired token (Q11; the expired OTP is the state item, Q3)
  - A valid token of the wrong role (SEC-03)
  - Conflict or duplicate (§1.2 decision on a new password equal to the current one)
  - Failure of a dependency

## 3. Self-verification (raw output)

**Run 1**
- Command: `python3 skills/api-test-design/scripts/check_cases.py apis/pool-a --spec eshop-sut/api_specification.md --generated-only --out apis/pool-a/checks/06_final_20261208-1015.md`
- Log: `apis/pool-a/checks/06_final_20261208-1015.md`
- Exit code: 1
- Result: 1 error, `| SEC-07 | named in the coverage checklist but no such case |`. My 5.1 row "a repeated call" for reset-password had `[SRS] SEC-07 l. 284` in the Cases column, and the script read it as a case ID.
- Fix round 1: I moved that citation to the "Not applicable / marker" column.

**Run 2 (last)**
- Command: the same command with `--out apis/pool-a/checks/06_final_20261208-1015b.md`
- Log: `apis/pool-a/checks/06_final_20261208-1015b.md`
- Exit code: 0

Verbatim from the last log:

```
Cases checked: 69 · errors: 0 · blocked errors: 0 · warnings: 6

## Errors

None.

## Blocked errors (for the human)

None.

## Warnings

| Where | Problem |
| --- | --- |
| A-023 | the body is not valid JSON |
| A-063 | the body is not valid JSON |
| A-067 | body field `note` is not in the specification section of `POST /api/forgot-password` (right only for unknown-field or mass-assignment cases) |
| A-068 | body field `note` is not in the specification section of `POST /api/reset-password` (right only for unknown-field or mass-assignment cases) |
| A-035, A-036 | same endpoint, auth, request data and preconditions |
| A-054, A-066 | same endpoint, auth, request data and preconditions |

## Coverage matrix (case IDs)

| Endpoint | Happy path | Validation & bad input | AuthN / AuthZ | State & data errors |
| --- | --- | --- | --- | --- |
| `POST /api/forgot-password` | A-001, A-011, A-045, A-054, A-055, A-066 | A-002, A-003, A-004, A-005, A-006, A-007, A-008, A-009, A-051, A-052, A-067 | A-053 | A-010 |
| `POST /api/reset-password` | A-012, A-034, A-041, A-044, A-046, A-047, A-048, A-049, A-050, A-060, A-061, A-064 | A-013, A-014, A-015, A-016, A-017, A-018, A-019, A-021, A-022, A-023, A-024, A-025, A-026, A-027, A-029, A-030, A-031, A-032, A-033, A-035, A-036, A-037, A-038, A-039, A-056, A-057, A-058, A-059, A-068 | A-020, A-028, A-062, A-063, A-065 | A-040, A-042, A-043, A-069 |
```

**Why the warnings on my cases stay**
- **A-067 and A-068:** the unknown field is sent on purpose. That is the checklist item "an unknown or extra field" under Validation & bad input, and each Target says "unknown field on purpose".
  - A-053 and A-063 cover unknown fields too, but their category is AuthN / AuthZ, so they cannot fill a Validation row.
- **A-054 / A-066:** the request is the same but the expected result is not.
  - A-066 checks `schema:`, `body is object` and the content type, which A-001 and A-054 do not.
  - A-054 checks `body.password absent`.
  - A-054 is locked and cannot be merged, so the pair passes rubric item 7 (not a meaningless duplicate).

**Reading check (review-rubric checklist) on A-066..A-069:** every item passes, and none needed a fix.
- Preconditions name the shared data each case changes, and every state-changing case has a read-back.
- Codes and flags are exactly as §0 says, and each case has a single fault.
- Each source supports its expected value: [API] §1.3 l. 42 for the response fields, [SRS] FR-03 l. 50 and 60 for A-069.
- Decisions are cited as Q-numbers or "row 13/14", never with the forbidden words.

## 4. Markers raised
- `[NEEDS_CONFIRMATION]` in 01_generation.md › §4 › A-067: is an unknown body field of `POST /api/forgot-password` ignored or rejected? It is the same question as A-053. Options: a) ignored, so 200 with an OTP (written) / b) 400 and `resetToken` absent. Recommended: a).
- `[NEEDS_CONFIRMATION]` in 01_generation.md › §4 › A-068: is an unknown body field of `POST /api/reset-password` ignored or rejected? It is the same question as A-063. Options: a) ignored, so 2xx and the password becomes `NewPass1!` (written) / b) 400, password unchanged and OTP still valid (Q6). Recommended: a).
- `[ASSUMPTION]` in 01_generation.md › §4 › A-066: `header Content-Type == application/json`, comparing the media type only (a parameter such as charset is ignored). Based on [API] §1.3 l. 42 and [RFC9110] §8.3.
- `[ASSUMPTION]` in 01_generation.md › §4 › A-069: 400 per the §0 row for a 6-digit `resetToken` not valid for the e-mail, flag text copied verbatim; 401 is the alternative (Q11).

**Warnings that point into earlier sections** (not mine, left untouched):
- A-023 and A-063: "the body is not valid JSON". These bodies send a number placeholder without quotes on purpose (`<OTP from setup>`, `<id of user2>`).
- A-035 / A-036: "same endpoint, auth, request data and preconditions". The bodies differ (`newpass1!` and `NEWPASS1!`), so the script seems to compare them without letter case.

No errors pointed into earlier sections.

## 5. Not verified
- Not verified: whether the script checks the text after `schema:` against a response named in [API] – I was not allowed to read the script source; it raised nothing on A-066.
- Not verified: the backend's actual Content-Type and how it handles unknown fields – no run and no code reading were allowed, so both stay as markers.

Nothing was committed, and only `01_generation.md` §4–§5 and the two new logs under `apis/pool-a/checks/` were written. The header lines "Cases generated" (65) and "Open markers" are now out of date: there are 69 cases and the four new markers above. The header is the orchestrator's to update.
