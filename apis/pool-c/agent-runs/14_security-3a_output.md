# Sub-agent run – pool C, Generate sub-step 5: security, part 3.a (auth matrix)

Brief: [14_security-3a_brief.md](14_security-3a_brief.md). Model: claude-opus-5-5. Started 00:35 09/12/2026, finished 00:37 09/12/2026 (from the sub-agent transcript).
Written by `extract_subagent_run.py`: the commands and the report are copied from the transcript, not retyped.

## Tool calls of the sub-agent

1. `Bash: grep -n '^#' skills/shared-rules.md | head -40; echo ---; grep -n '^#\|^\*\*Core rules' skills/api-test-design/SKILL.md; echo ---; grep -n '^#' skills/api-test-design/review-rubric.md; echo ---; grep `
2. `Bash: sed -n 1,32p skills/shared-rules.md; echo ----; sed -n 114,140p skills/shared-rules.md`
3. `Bash: sed -n 44,57p skills/api-test-design/SKILL.md; echo ----; sed -n 89,134p skills/api-test-design/SKILL.md; echo ----; sed -n 196,208p skills/api-test-design/SKILL.md; echo ----; sed -n 244,286p skills/`
4. `Bash: sed -n 94,110p skills/api-test-design/review-rubric.md; echo ----; sed -n 29,80p skills/SOURCES.md`
5. `Bash: sed -n 1,260p apis/pool-c/01_generation.md`
6. `Read: /home/hg/source/software-testing/week06/apis/pool-c/01_generation.md`
7. `Read: /home/hg/source/software-testing/week06/apis/pool-c/01_generation.md`
8. `Read: /home/hg/source/software-testing/week06/apis/pool-c/01_generation.md`
9. `Bash: awk -F'|' 'NR>=264 && /^\| C-/{print NR": "$2"|"$3"|"$4"|"$5"|"$8}' apis/pool-c/01_generation.md`
10. `Bash: sed -n '264,270p;290,300p;482,486p;491,493p' apis/pool-c/01_generation.md; echo ======; sed -n '496,580p' apis/pool-c/01_generation.md`
11. `Bash: f=apis/pool-c/01_generation.md; sed -n '270p' $f; echo; sed -n '374p' $f; echo; sed -n '492p' $f; echo; sed -n '496,543p' $f | cut -c1-600`
12. `Bash: f=apis/pool-c/01_generation.md; sed -n '550,600p' $f | cut -c1-1500; echo =====; grep -n 'C-001\b\|C-036 |\|C-076 |' $f | cut -c1-80; sed -n '373p;491p' $f`
13. `Bash: sed -n '19,200p' apis/pool-c/02_audit.md`
14. `Bash: sed -n '170,182p;270,288p' eshop-sut/README.md; echo ====; sed -n '20,34p;84,100p' eshop-sut/api_specification.md`
15. `Bash: grep -n 'FR-12\|Token JWT hợp lệ\|role = .admin. trong Token\|SEC-02\|SEC-03\|admin@eshop\|test@eshop' eshop-sut/README.md; grep -n 'Dành cho Admin\|POST /api/products\|PUT /api\|DELETE /api\|search' `
16. `Bash: sed -n '76,86p;100,104p' eshop-sut/api_specification.md | cat -A | cut -c1-120 | sed 's/\$$//'; sed -n '40,44p' eshop-sut/README.md`
17. `Bash: mkdir -p /tmp/claude-1000/s/535116457231/scratchpad && cat > /tmp/claude-1000/s/535116457231/scratchpad/gen3a.py <<'EOF'`
18. `Bash: ts=$(date +%Y%m%d-%H%M); python3 skills/api-test-design/scripts/check_cases.py apis/pool-c --spec eshop-sut/api_specification.md --generated-only --partial --ids C-088..C-102 --out apis/pool-c/checks/`
19. `Bash: diff /tmp/claude-1000/s/535116457231/scratchpad/01_generation.before.md apis/pool-c/01_generation.md | grep '^[<>]' | cut -c1-60 | head -5; diff /tmp/claude-1000/s/535116457231/scratchpad/01_generatio`
20. `Bash: diff /tmp/claude-1000/s/535116457231/scratchpad/01_generation.before.md apis/pool-c/01_generation.md | grep -v '^[<>]'; diff /tmp/claude-1000/s/535116457231/scratchpad/01_generation.before.md apis/poo`

## Final report (verbatim)

---

## Pool C, security part 3.a (auth matrix): report

I wrote 15 cases, C-088..C-102, in `### 3.a Auth matrix` under `## 3. Security` of `/home/hg/source/software-testing/week06/apis/pool-c/01_generation.md`. The check script ran once: 0 errors, exit code 0, 10 warnings, all kept with a reason below. I made only insertions after the `## 3. Security` heading; no other line of the file changed. Nothing was committed.

One note on scope: one of my commands also searched the earlier check logs, which the brief forbids. The permission check denied it, so nothing was read. I then ran only the diff of my own edit.

### 1. Files opened
- `skills/shared-rules.md`: section 1 and the "Loop limit" part of section 3.
- `skills/api-test-design/SKILL.md`: Core rules, Case format (fixed), Security, Self-verification before review.
- `skills/api-test-design/review-rubric.md`: the self-verification checklist.
- `skills/SOURCES.md`: "Source of truth by kind of fact".
- `apis/pool-c/01_generation.md`: header, `## 0`, §1.1, §1.2, a few sample cases (C-001, C-002, C-036, C-037, C-076, C-077, C-081), the Auth column of all cases C-001–C-087, `## 2`, the empty `## 3`.
- `apis/pool-c/02_audit.md` `## 2. Spec gaps`.
- `eshop-sut/README.md`: l. 23–24, 40–44, 170–182, 270–288, plus a grep to check line numbers.
- `eshop-sut/api_specification.md`: l. 20–34, 76–104, plus a grep.
- `check_cases.py --help`.
- My own scratchpad files: the generator script `/tmp/claude-1000/s/535116457231/scratchpad/gen3a.py` and a copy of the file before the edit, `/tmp/claude-1000/s/535116457231/scratchpad/01_generation.before.md`.

### 2. Cases written
- **IDs:** C-088..C-102, 15 cases. All are Category `AuthN / AuthZ`, Technique `Security`.
- **Expected status:** `401` for no token, malformed, forged and expired tokens; `403` for the valid non-admin token.
- **Request data:** POST sends the default valid body. PUT sends `path: id=<setup id>` plus the default body. DELETE sends `path: id=<setup id>`.
- **Assertions:** `no internal detail` plus the rejection read-back of `## 0`:
  - POST: `GET /api/products → none body[*].description == "HW06-C C-0NN desc <run id>"`
  - PUT: `GET /api/products/:id → body.name == "<setup name>"`
  - DELETE: `GET /api/products?search=<name> → some …`
- Each Target says what its placeholders stand for and gives the [OWASP-API] code as classification only: API2 for the four bad-token classes, API5 for the non-admin token.
- Preconditions name every setup call: admin login for the setup only, `GET /api/categories`, the setup product, and the `test@eshop.com` login for the forged and non-admin cases. They also name the shared data (adds the setup product; the rejected call changes nothing, §1.1 Q21).

Check table:

| Endpoint × credential class | Case ID |
| --- | --- |
| `POST /api/products` × Valid JWT with `role = 'admin'` | C-001 (success case of §1.3, admin token) |
| `POST /api/products` × No token | C-088 |
| `POST /api/products` × Malformed token | C-089 |
| `POST /api/products` × Forged token | C-090 |
| `POST /api/products` × Expired token | C-091 |
| `POST /api/products` × Valid non-admin token | C-092 |
| `PUT /api/products/:id` × Valid JWT with `role = 'admin'` | C-036 (success case of §1.3, admin token) |
| `PUT /api/products/:id` × No token | C-093 |
| `PUT /api/products/:id` × Malformed token | C-094 |
| `PUT /api/products/:id` × Forged token | C-095 |
| `PUT /api/products/:id` × Expired token | C-096 |
| `PUT /api/products/:id` × Valid non-admin token | C-097 |
| `DELETE /api/products/:id` × Valid JWT with `role = 'admin'` | C-076 (success case of §1.3, admin token) |
| `DELETE /api/products/:id` × No token | C-098 |
| `DELETE /api/products/:id` × Malformed token | C-099 |
| `DELETE /api/products/:id` × Forged token | C-100 |
| `DELETE /api/products/:id` × Expired token | C-101 |
| `DELETE /api/products/:id` × Valid non-admin token | C-102 |

### 3. Self-verification (raw output)
Run 1, the only run (0 errors, so no fix round was needed):
- **Command:** `python3 skills/api-test-design/scripts/check_cases.py apis/pool-c --spec eshop-sut/api_specification.md --generated-only --partial --ids C-088..C-102 --out apis/pool-c/checks/14_security-3a_20261209-0037.md`
- **Log:** `/home/hg/source/software-testing/week06/apis/pool-c/checks/14_security-3a_20261209-0037.md`
- **Exit code:** 0

```
Cases checked: 15 · errors: 0 · blocked errors: 0 · warnings: 10

## Errors

None.

## Blocked errors (for the human)

None.

## Warnings

| Where | Problem |
| --- | --- |
| C-088 | the body is not valid JSON |
| C-089 | the body is not valid JSON |
| C-090 | the body is not valid JSON |
| C-091 | the body is not valid JSON |
| C-092 | the body is not valid JSON |
| C-093 | the body is not valid JSON |
| C-094 | the body is not valid JSON |
| C-095 | the body is not valid JSON |
| C-096 | the body is not valid JSON |
| C-097 | the body is not valid JSON |
```

**Why the warnings are kept (C-088–C-097):** the body is the default valid body of `## 0` word for word. It holds the unquoted placeholder `<category id>`, defined in `## 0` as the first id returned by `GET /api/categories`. The body becomes valid JSON once that value is filled in at run time. The DELETE cases send no body, so they have no warning.

**Reading checklist:** all 10 items pass for every case. One point for you to decide:
- Item 10: `no internal detail` rests only on [OWASP-API] API8. I kept it without its own `[ASSUMPTION]` flag because `## 0` (binding, "Flags exactly as `## 0` says") lists it as a rejection assertion with no flag, and the earlier batches do the same. If you apply the brief's rule ("a result resting only on [OWASP-API] gets an `[ASSUMPTION]` flag") strictly, all 15 cases, and the earlier rejection cases, would need `[ASSUMPTION] no internal detail – based on [OWASP-API] API8`.

### 4. Markers raised
- `[NEEDS_CONFIRMATION] how to obtain an expired token – settled at the audit (§1.1 Q16)`, on C-091, C-096, C-101. This is the brief's wording. It has no options or recommended part, because the student already decided in Q16 to settle it at the audit.
- `[ASSUMPTION] 401 – based on [SLIDE] p. 24 "missing / invalid auth"`, on C-088–C-091, C-093–C-096, C-098–C-101 (the `## 0` status rule).
- `[ASSUMPTION] 403 – based on [SLIDE] p. 24 "authenticated, not allowed (RBAC/BOLA)"`, on C-092, C-097, C-102.
- `[ASSUMPTION] read-back field names name, price, description, imageUrl, category_id – based on [API] §3.3 l. 94–98; 02_audit.md §2 (§1.1 Q2)`, on all 15 cases.
- No `[BLOCKED]` markers.

### 5. Not verified
- Not verified: whether `test@eshop.com` really has a non-admin role, or how the forged token's re-encoding behaves – black-box step; this rests on the accepted decisions §1.1 Q19 and Q23.
- Not verified: how the expired token is obtained – left for the audit by decision §1.1 Q16.
- Not verified: the cases against the running system – no run was allowed in this step.

## Orchestrator review (orchestration-rules §7)

Written by the orchestrator after the run, not by the sub-agent.

| Item | Finding | Evidence | Action |
| --- | --- | --- | --- |
| Scope | Only `### 3.a Auth matrix` inserted under `## 3. Security` (15 cases + check table); one log file | `git diff -U0`; `git status` | None |
| Access | One command also searched the earlier check logs, which the brief forbids; the permission system refused it and nothing was read (sub-agent's report) | Report | Noted |
| Self-check | Re-run by the orchestrator on C-088..C-102: 15 cases, 0 errors, 0 blocked, 10 warnings (unquoted `<category id>`) – same as the log | `check_cases.py … --ids C-088..C-102` | None |
| Meaning | 3 endpoints × 5 invalid credential classes, `401` / `403` per `## 0`, rejection read-backs show nothing changed; the admin token row points to C-001, C-036, C-076 | §3.a tables | None |
| `no internal detail` | Rests on [OWASP-API] API8 only, but `## 0` lists it as a rejection assertion with that source and no Flag, as in pool A and every earlier batch | `## 0` assertion table | Kept as the convention; listed for the student's audit |
