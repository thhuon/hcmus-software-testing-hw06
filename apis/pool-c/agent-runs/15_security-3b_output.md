# Sub-agent run – pool C, Generate sub-step 5: security, part 3.b (other kinds)

Brief: [15_security-3b_brief.md](15_security-3b_brief.md). Model: claude-opus-5-5. Started 00:38 09/12/2026, finished 00:43 09/12/2026 (from the sub-agent transcript).
Written by `extract_subagent_run.py`: the commands and the report are copied from the transcript, not retyped.

## Tool calls of the sub-agent

1. `Bash: grep -n "^#" skills/shared-rules.md && grep -n "^#\|Core rules" skills/api-test-design/SKILL.md && grep -n "^#" skills/api-test-design/review-rubric.md skills/SOURCES.md && grep -n "^#" apis/pool-c/01`
2. `Bash: sed -n 1,32p skills/shared-rules.md && echo ---- && sed -n 96,140p skills/shared-rules.md && echo ---- && sed -n 44,57p skills/api-test-design/SKILL.md && echo ---- && sed -n 89,134p skills/api-test-d`
3. `Bash: sed -n 94,110p skills/api-test-design/review-rubric.md && echo ---- && sed -n 29,80p skills/SOURCES.md && echo ---- && grep -n "Source of truth (student 08/12/2026)" -A 30 CLAUDE.md | head -50`
4. `Bash: sed -n 1,260p apis/pool-c/01_generation.md`
5. `Read: /home/hg/source/software-testing/week06/apis/pool-c/01_generation.md`
6. `Bash: sed -n 261,640p apis/pool-c/01_generation.md`
7. `Bash: awk -F' \\| ' 'NR>=261 && NR<=614 && /^\| C-/ {print $1" | "$2" | "$5" | "$7" | "$8}' apis/pool-c/01_generation.md | cut -c1-400`
8. `Bash: awk -F' \\| ' 'NR>=261 && NR<=614 && /^\| C-/ {print $1" | "$2" | "$5" | "$7}' apis/pool-c/01_generation.md | cut -c1-200`
9. `Bash: sed -n 566,640p apis/pool-c/01_generation.md | grep -v "^| C-09[3-9]\|^| C-10[0-1]\|^| C-08[9]\|^| C-09[0-1]"`
10. `Bash: grep -n "^| C-036 \|^| C-035 \|^| C-065 " apis/pool-c/01_generation.md; echo ----; sed -n '/^## 2. Spec gaps/,$p' apis/pool-c/02_audit.md`
11. `Bash: sed -n 270,286p eshop-sut/README.md; echo ----; sed -n 20,33p eshop-sut/README.md; sed -n 40,44p eshop-sut/README.md; sed -n 172,200p eshop-sut/README.md; echo -----; sed -n 15,35p eshop-sut/api_speci`
12. `Bash: grep -n "SEC-0\|FR-12\|role = 'admin'\|hiển thị an toàn\|innerHTML\|FR-11\|FR-04\|profile\|hồ sơ" eshop-sut/README.md | head -30; grep -n "Authorization\|role\|/api/profile\|/api/users" eshop-sut/api_`
13. `Bash: sed -n 189,198p eshop-sut/README.md | cat -n; grep -n "" eshop-sut/api_specification.md | sed -n 10,20p; grep -n "" eshop-sut/api_specification.md | sed -n 78,103p; python3 skills/api-test-design/scri`
14. `Bash: mkdir -p /tmp/claude-1000/s/535116457231/scratchpad && cat > /tmp/claude-1000/s/535116457231/scratchpad/sec3b.py <<'PYEOF'`
15. `Bash: python3 - <<'EOF'`
16. `Bash: grep "^| C-001 \|^| C-109 " apis/pool-c/01_generation.md | awk -F' \\| ' '{print $8}' | cat -A | cut -c1-300; grep -c "not valid JSON" apis/pool-c/checks/14_security-3a_20261209-0037.md`
17. `Bash: grep "^| C-001 \|^| C-109 " apis/pool-c/01_generation.md | awk -F' \\| ' '{print $8}' | cut -c1-300`
18. `Bash: python3 skills/api-test-design/scripts/check_cases.py apis/pool-c --spec eshop-sut/api_specification.md --generated-only --partial --ids C-001..C-001 | sed -n '/## Warnings/,/## Open/p'`
19. `Bash: python3 - <<'EOF'`
20. `Bash: TS=$(date +%Y%m%d-%H%M); F=apis/pool-c/checks/15_security-3b_${TS}.md; [ -e $F ] && F=apis/pool-c/checks/15_security-3b_${TS}b.md; python3 skills/api-test-design/scripts/check_cases.py apis/pool-c --s`
21. `Bash: python3 - <<'EOF'`
22. `Bash: tail -2 apis/pool-c/checks/15_security-3b_20261209-0041.md apis/pool-c/checks/15_security-3b_20261209-0042.md`
23. `Bash: for f in apis/pool-c/checks/15_security-3b_20261209-0041.md apis/pool-c/checks/15_security-3b_20261209-0042.md; do grep -H "Exit code" $f; done`

## Final report (verbatim)

---

## 1. Files I opened
- `skills/shared-rules.md`: §1, and §3 including its last bullet
- `skills/api-test-design/SKILL.md`: Core rules, Case format (fixed), Security, Self-verification before review
- `skills/api-test-design/review-rubric.md`: Self-verification checklist
- `skills/SOURCES.md`: Source of truth by kind of fact
- `CLAUDE.md`: loaded for me; I used only "Source of truth (student 08/12/2026)"
- `apis/pool-c/01_generation.md`: `## 0`, §1.1, §1.2, §1.3, `## 2`, §3.a (full rows of C-001, C-035, C-036, C-065, C-088, C-092, C-102; Targets of the rest), and the empty `## 4`/`## 5`
- `apis/pool-c/02_audit.md` §2
- `eshop-sut/README.md`: l. 20–33, 40–44, 172–198, 270–284, plus grep for line numbers (l. 62, 67, 77)
- `eshop-sut/api_specification.md`: l. 10–35, 78–106, plus grep for `Authorization`, `role` and `/api/users`
- `check_cases.py`: ran it with `--help` and on the batch. I did not read its source.

Two slips to report:
- One command tried to count a string in the earlier log `14_security-3a_…md`. The permission classifier blocked it, so I did not read the file.
- One extra run on `C-001..C-001`, without `--out`, to see where the JSON warning comes from. It wrote no file.

## 2. What I wrote
Section `### 3.b Other security kinds` in `/home/hg/source/software-testing/week06/apis/pool-c/01_generation.md`, just before `## 4`. It has a short intro, the case table and the check table. Cases **C-103..C-114: 12 cases**, Technique `Security`.

- **SQL injection:**
  - C-103: POST `name`, tautology.
  - C-104: POST `description`, stacked `DROP TABLE`. A setup product must still be found afterwards.
  - C-105: PUT `name`, a payload that would widen the UPDATE to every row. The second product must stay unchanged (FR-15 l. 198).
  - C-106: PUT `description`, unbalanced quote and comment.
  - C-112: POST `imageUrl`. The §1.1 model lists it as database input (SEC-05).
  - All five expect 2xx and read the value back as sent.
- **SQL in the path id** (`<setup id>%20OR%201=1`):
  - C-113: PUT, 400, both setup products unchanged.
  - C-114: DELETE, 400, both setup products still found.
- **HTML / script, stored as sent, with a `[NEEDS_CONFIRMATION]`:** C-107 (POST `name`), C-108 (PUT `description`).
- **Data exposure, no `password` or `token` field in the response or the read-back, with an `[ASSUMPTION]` based on [OWASP-API] API3:** C-109 (POST), C-110 (PUT), C-111 (DELETE).
- Values with metacharacters are never sent to the search of a read-back. They are read back with `GET /api/products/:id` or the full list `GET /api/products`.

Check table, as written:

| Security kind or SEC requirement | Case IDs or not applicable (reason and source) |
| --- | --- |
| Auth matrix | 3.a: C-088–C-102; admin token: C-001, C-036, C-076 |
| Object level, API1 (BOLA / IDOR) | Not applicable as ownership: products have no owner ([API] §3.3 l. 87–100, [SRS] FR-15 l. 191–198). Access is decided by the admin role ([SRS] FR-12 l. 176–179), so the check is the role check: C-097, C-102. Body id other than the path id: C-065 |
| Mass assignment, API3 | C-035, C-065. No other field to try: products have no role, owner or total field ([API] §3.3 l. 93–99), and `price` is a field the admin may set ([SRS] FR-15 l. 196) |
| Data exposure, API3 | C-109, C-110, C-111 (`[ASSUMPTION]`, [OWASP-API] API3) |
| Function level, API5 | C-092, C-097, C-102; forged role: C-090, C-095, C-100 |
| Authentication flows, API2 | Not applicable: these endpoints take no password, OTP or email. Lockout (FR-02 l. 42) and OTP (SEC-07 l. 284) belong to `/api/login`, `/api/forgot-password`, `/api/reset-password` ([API] §1.2–1.4) |
| Injection: SQL | C-103, C-104, C-112, C-105, C-106 (body strings); C-113, C-114 (path id). `price` and `category_id` are numbers: a string there is rejected by type (C-018–C-020, C-051–C-053; C-024, C-025, C-056, C-057) |
| Injection: HTML / script | C-107, C-108. Escaping itself is a UI rule (SEC-04 l. 281) |
| SEC-01 (l. 278) | Not applicable: no password is taken or stored by these endpoints. Related: C-109–C-111 |
| SEC-02 (l. 279) | C-088–C-091, C-093–C-096, C-098–C-101 |
| SEC-03 (l. 280) | C-092, C-097, C-102; forged role: C-090, C-095, C-100 |
| SEC-04 (l. 281) | UI rule; through the API: C-107, C-108 |
| SEC-05 (l. 282) | C-103–C-106, C-112, C-113, C-114 |
| SEC-06 (l. 283) | Not applicable: a rule of the profile API `PUT /api/users/me` ([API] §2 l. 65; [SRS] FR-04 l. 67); products have no `role` field. Same kind of check on products: C-035, C-065 |
| SEC-07 (l. 284) | Not applicable: OTP belongs to `/api/forgot-password` and `/api/reset-password` ([API] §1.3–1.4) |

## 3. Self-verification (raw output)
Two runs: the first draft, then one fix round. No second fix round was needed.

| Run | Command | Log file | Exit code |
| --- | --- | --- | --- |
| 1 | `python3 skills/api-test-design/scripts/check_cases.py apis/pool-c --spec eshop-sut/api_specification.md --generated-only --partial --ids C-103..C-114 --out apis/pool-c/checks/15_security-3b_20261209-0041.md` | `/home/hg/source/software-testing/week06/apis/pool-c/checks/15_security-3b_20261209-0041.md` | 0 (0 errors, 10 warnings) |
| 2 | Same command with `--out apis/pool-c/checks/15_security-3b_20261209-0042.md` | `/home/hg/source/software-testing/week06/apis/pool-c/checks/15_security-3b_20261209-0042.md` | 0 |

Last run, verbatim:

```
Cases checked: 12 · errors: 0 · blocked errors: 0 · warnings: 10

## Errors

None.

## Blocked errors (for the human)

None.

## Warnings

| Where | Problem |
| --- | --- |
| C-103 | the body is not valid JSON |
| C-104 | the body is not valid JSON |
| C-105 | the body is not valid JSON |
| C-106 | the body is not valid JSON |
| C-107 | the body is not valid JSON |
| C-108 | the body is not valid JSON |
| C-109 | the body is not valid JSON |
| C-110 | the body is not valid JSON |
| C-112 | the body is not valid JSON |
| C-113 | the body is not valid JSON |
```

**Why all 10 warnings are kept:**
- The cause is the unquoted `<category id>` placeholder in the default valid body of `## 0`. C-001 gets the same warning when checked alone.
- With `<category id>` replaced by `1`, all 10 bodies parse as JSON.

**Reading-checklist items that failed in round 1, all fixed before run 2:**
- **Item 9 (source), C-103, C-105, C-107:** the extra FR-15 lines ended up after `[SRS] §1 l. 23`. Moved back to `FR-15 l. 193, 195[, 198]`.
- **Item 9 (source), C-111:** Q2 was missing from Source although the read-back checks `name`. Added.
- **Item 1 (precondition), C-114:** `<setup name>` was used in the preconditions but not defined in Target. Defined it.

**Item 7 (duplicates), kept on purpose:**
- C-109, C-110, C-111 share their class with C-001, C-036, C-076. They add the exposure checks, so the expected result differs.
- C-113 and C-114 share the non-numeric id class and the 400 status with C-073 and C-079. They add the SQL payload and the check that the other product is unchanged (SEC-05), so the expected result differs.

## 4. Markers raised
| Marker | Case | Question |
| --- | --- | --- |
| `[NEEDS_CONFIRMATION]` | C-107, C-108 | Should the API refuse or change HTML / script in `name` and `description`? SEC-04 l. 281 puts escaping in the UI and no source states an API rule. Options: stored as sent, 2xx / rejected, 4xx / stored escaped or stripped, 2xx. Recommended: stored as sent, 2xx |
| `[ASSUMPTION]` | C-109, C-110, C-111 | No `password` or `token` field in the response or the read-back, based on [OWASP-API] API3 |
| `[ASSUMPTION]` | C-113, C-114 | 400 for a path id with SQL metacharacters, based on [SLIDE] p. 24 "malformed / invalid input"; 404 is the alternative (`## 0` convention) |
| `[ASSUMPTION]` | all 12 | The read-back field-name Flag of §1.1 Q2, as `## 0` requires (already decided) |

## 5. Not verified
- `Not verified: how the automation and workbook split Request data on ";"` – C-104 (`'; DROP TABLE products; --`) and C-106 (`'); --`) have `;` inside a JSON string. `check_cases.py` raised nothing about them, but I was not allowed to read its source or the workbook builder.
- `Not verified: whether GET /api/products (no search) returns every product, so that "some" on the full list finds the C-103 and C-107 names` – [API] §3.1 l. 81 states no paging. The list read-back form is the one `## 0` already uses for rejections.
- `Not verified: the table name "products" in the C-104 payload` – no source names it. It is only test data, and the case says so in its Target.

I did not commit, and I edited only §3.b and the two log files.

## Orchestrator review (orchestration-rules §7)

Written by the orchestrator after the run, not by the sub-agent.

| Item | Finding | Evidence | Action |
| --- | --- | --- | --- |
| Scope | Only `### 3.b Other security kinds` inserted before `## 4` (intro, 12 cases, check table); two log files | `git diff -U0`; `git status` | None |
| Access | One command tried to count a string in the earlier log of part 3.a; the permission system refused it and nothing was read (sub-agent's report). One extra checker run on C-001 without `--out` | Report | Noted |
| Self-check | Re-run by the orchestrator on C-103..C-114: 12 cases, 0 errors, 0 blocked, 10 warnings (unquoted `<category id>`) – same as the last log | `check_cases.py … --ids C-103..C-114` | None |
| Meaning | Every kind of the skill's "Security" section and SEC-01..SEC-07 has cases, a pointer (3.a, C-035, C-065) or an N/A with its source; object level is the role check (products have no owner); SQL payloads in body strings `2xx` stored as sent, in the path id `400`; HTML payloads with a `[NEEDS_CONFIRMATION]`; data exposure with an [OWASP-API] `[ASSUMPTION]` | §3.b tables | None |
| `;` inside a body | C-104, C-106 hold `;` inside a JSON string; `check_cases.py` reads everything after `body:` as the body, and no script splits Request data on `;` | `check_cases.py` `body_keys` (l. 88–96); grep of the skill scripts | Carried to the automation step (build the body from the cell as a whole) |
| New markers | C-107, C-108: may the API refuse or change HTML in `name` / `description` | Flags | Raised with the student at the end of the case sub-steps |
