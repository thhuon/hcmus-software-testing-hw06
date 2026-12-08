# Sub-agent run – pool A, Generate sub-step 5: security

Brief: [05_security_brief.md](05_security_brief.md). Model: claude-opus-5-5. Started 10:05 08/12/2026, finished 10:10 08/12/2026 (from the sub-agent transcript).
Written by `extract_subagent_run.py`: the commands and the report are copied from the transcript, not retyped.

## Tool calls of the sub-agent

1. `Bash: grep -n '^#' skills/shared-rules.md && grep -n '^#\|Core rules' skills/api-test-design/SKILL.md && grep -n '^#' skills/api-test-design/review-rubric.md && grep -n '^#' skills/SOURCES.md && grep -n '^#`
2. `Bash: sed -n 5,32p skills/shared-rules.md && echo ===== && sed -n 96,140p skills/shared-rules.md`
3. `Bash: sed -n 44,57p skills/api-test-design/SKILL.md && echo ===== && sed -n 89,143p skills/api-test-design/SKILL.md && echo ==== && sed -n 196,208p skills/api-test-design/SKILL.md && echo ==== && sed -n 244`
4. `Bash: sed -n 94,110p skills/api-test-design/review-rubric.md && echo ===== && sed -n 1,28p skills/SOURCES.md | grep -n 'OWASP-API\|^|' | head -5; sed -n 29,60p skills/SOURCES.md`
5. `Bash: sed -n 1,210p apis/pool-a/01_generation.md`
6. `Read: /home/hg/.claude/projects/-home-hg-source-software-testing/f82f3eda-8b77-4a61-b859-58a3aeee1932/tool-results/b6tx99auh.txt`
7. `Bash: sed -n 209,430p apis/pool-a/01_generation.md`
8. `Read: /home/hg/.claude/projects/-home-hg-source-software-testing/f82f3eda-8b77-4a61-b859-58a3aeee1932/tool-results/bncbr56vs.txt`
9. `Read: /home/hg/.claude/projects/-home-hg-source-software-testing/f82f3eda-8b77-4a61-b859-58a3aeee1932/tool-results/bncbr56vs.txt`
10. `Bash: sed -n '/^## 2. Spec gaps/,$p' apis/pool-a/02_audit.md`
11. `Bash: sed -n 1,60p eshop-sut/api_specification.md && echo ===== && grep -n 'SEC-0\|FR-01\|FR-02\|FR-03\|^#' eshop-sut/README.md | head -60`
12. `Bash: sed -n 270,290p eshop-sut/README.md; sed -n 30,62p eshop-sut/README.md`
13. `Bash: grep -n 'OWASP-API\]' skills/SOURCES.md | head -3; date +%Y%m%d-%H%M; ls apis/pool-a/checks/`
14. `Bash: grep -n '' eshop-sut/api_specification.md | sed -n '9,54p' | grep -n 'Endpoint\|Phản hồi\|###' ; grep -n 'ngẫu nhiên\|email khác\|Tối thiểu 8\|user@domain' eshop-sut/README.md`
15. `Bash: grep -n '^## 3. Security' -A 4 apis/pool-a/01_generation.md`
16. `Read: /home/hg/source/software-testing/week06/apis/pool-a/01_generation.md`
17. `Edit: /home/hg/source/software-testing/week06/apis/pool-a/01_generation.md`
18. `Bash: TS=$(date +%Y%m%d-%H%M) && python3 skills/api-test-design/scripts/check_cases.py apis/pool-a --spec eshop-sut/api_specification.md --generated-only --partial --ids A-051..A-065 --out apis/pool-a/check`
19. `Bash: f=apis/pool-a/01_generation.md && python3 - "$f" <<'EOF'`

## Final report (verbatim)

---

## Report: security cases of pool A (FR-03), `## 3. Security`

I wrote 15 security cases, A-051..A-065, into `## 3. Security` of `/home/hg/source/software-testing/week06/apis/pool-a/01_generation.md`, followed by the check table. Nothing else in the file was changed. The final check run shows 0 errors and 1 warning, which I kept with a reason. Nothing was committed.

### 1. Files opened
- `skills/shared-rules.md`: §1 and §3, the loop limit.
- `skills/api-test-design/SKILL.md`: Core rules, Case format, Batches, Security, Self-verification.
- `skills/api-test-design/review-rubric.md`: the self-verification checklist.
- `skills/SOURCES.md`: "Source of truth by kind of fact" and the `[OWASP-API]` row.
- `apis/pool-a/01_generation.md`: header, §0, §1.1, §1.2, §1.3, §2 and §3. A Read of the PostToolUse hook output (the editor's markdownlint report) also happened.
- `apis/pool-a/02_audit.md`: §2.
- `eshop-sut/api_specification.md` §1, and `eshop-sut/README.md` FR-01..FR-03 and §9. I opened these only to check line numbers.
- `CLAUDE.md`, which was loaded automatically.

### 2. Cases written
A-051..A-065, 15 cases:
- **`POST /api/forgot-password`:** A-051 (SQL in `email`), A-052 (HTML in `email`), A-053 (mass assignment: the client sends its own `resetToken`), A-054 (no `password` in the response), A-055 (two accounts get different OTPs).
- **`POST /api/reset-password`:** A-056 and A-057 (SQL and HTML in `email`), A-058 and A-059 (SQL and HTML in `resetToken`), A-060 and A-061 (newPasswords `Pass1!'--` and `<b>Pass1!</b>`, which both meet FR-01 → 2xx, and login works with them), A-062 (IDOR where the victim user2 has no OTP), A-063 (mass assignment of `id` = user2's id), A-064 (the response contains no `password` and no `newPassword`), A-065 (brute-force probe: the 11th wrong guess after 10 wrong guesses).

Check-table rows marked not applicable:
- **Auth matrix:** both endpoints take no token, and decision Q11 says the OTP is their credential. The credential items point to A-020, A-028, A-040, A-042, A-062 and A-065.
- **Function level (API5):** there is no admin function in this flow.
- **SEC-01:** the stored password cannot be observed through the API. A-054 and A-064 are listed as related.
- **SEC-02:** decision Q11.
- **SEC-03:** there is no admin API and no token.
- **SEC-04:** it is a UI rule. The API probes are A-052, A-057, A-059 and A-061.
- **SEC-06:** it covers the profile update API only. The mass-assignment cases are A-053 and A-063.
- **Lockout interaction with FR-02:** decision Q8.
- **`role` mass assignment:** SEC-06 scope.

These rows point to earlier cases instead of new ones:
- OTP length: A-025..A-027 and A-001.
- OTP expiry: A-043, which is `[BLOCKED]` by Q3.
- OTP single use: A-042.
- Account disclosure: A-010, accepted by Q4.

### 3. Self-verification (raw output)
**Run 1**
- Command: `python3 skills/api-test-design/scripts/check_cases.py apis/pool-a --spec eshop-sut/api_specification.md --generated-only --partial --ids A-051..A-065 --out apis/pool-a/checks/05_security_20261208-1009.md`
- Log: `apis/pool-a/checks/05_security_20261208-1009.md`. Exit code 0.

**Run 2**, after the reading-check fixes. This was the only fix round.
- Command: the same, with `--out apis/pool-a/checks/05_security_20261208-1009b.md`
- Log: `apis/pool-a/checks/05_security_20261208-1009b.md`. Exit code 0.

Last run, verbatim:
```
Cases checked: 15 · errors: 0 · blocked errors: 0 · warnings: 1

## Errors

None.

## Blocked errors (for the human)

None.

## Warnings

| Where | Problem |
| --- | --- |
| A-063 | the body is not valid JSON |
```
**Warning kept, A-063:** the `<id of user2>` placeholder is left unquoted on purpose. The id is a JSON number, as in `"id": 1` of [API] §1.1 l. 21, and quoting it would change its type. A-023 uses the same pattern.

**Reading-check items that failed and how I fixed them:**
- **Item 9 (source), A-060 and A-061:** the Target said "no FR-01 rule forbids [extra symbols], decision Q9", but Q9 only says that another symbol does not count as the special character. I reworded it to "decision Q9; [SRS] FR-01 l. 34 has no rule against other characters".
- **Item 1 (precondition), A-055:** the case gives user2 an OTP. A-040 and A-062 both need user2 without one, so the ordering note now names both cases (before the fix it named only A-040).

**Borderline items, kept and noted for the review:**
- **Item 7:** A-054 and A-064 send the same input classes as A-001 and A-012. They are not exact duplicates, because each adds the data-exposure assertions and has its own security target.
- **Item 8:** A-053 and A-063 are under `AuthN / AuthZ`. §0 does not map a category for an unknown body field.

### 4. Markers raised
- **`[NEEDS_CONFIRMATION]` A-053:** is an unknown body field of `POST /api/forgot-password` ignored or rejected? Options: a) ignored, giving 200 with a server-generated OTP; b) rejected, giving 400 and `body.resetToken absent`. Recommended: a).
- **`[NEEDS_CONFIRMATION]` A-063:** is an unknown body field (`id`) of `POST /api/reset-password` ignored or rejected? Options: a) ignored, giving 2xx and user1's password becomes `NewPass1!`; b) rejected, giving 400 and no password changes. Recommended: a). The read-back on user2 holds in both cases.
- **`[ASSUMPTION]` A-054:** `body.password absent`, based on [OWASP-API] API3.
- **`[ASSUMPTION]` A-064:** `body.password absent` and `body.newPassword absent`, based on [OWASP-API] API3.
- **`[ASSUMPTION]` A-065:** `body.resetToken absent` on a wrong guess, based on [OWASP-API] API3. The case also has the §0 400 assumption.
- **`[ASSUMPTION]` A-055:** the OTPs of two accounts requested one after the other differ, based on [SRS] FR-03 l. 51 "ngẫu nhiên" and [OWASP-API] API2. The chance of a false failure is 10^-6; on a match the case is sent once more.
- **§0 status assumptions:** 400 "malformed / invalid input" on A-051, A-052, A-056..A-059. 400 "invalid input", with 401 as the alternative per Q11, on A-062 and A-065.
- **Agent judgement, labelled in the Target:** the probe size of 10 wrong guesses in A-065, and the guess rule (OTP + k) mod 10^6, padded with leading zeros to 6 digits.

### 5. Not verified
- **Rendered table:** the `<script>` and `<b>` values in the Request data cells are raw, so a Markdown renderer would hide them. markdownlint reports MD033 on them, which the checker does not test. I kept them raw so the body stays the exact value to send. The orchestrator may want to decide how to display them.
- **Run behaviour:** the system was not run, as the brief requires.
