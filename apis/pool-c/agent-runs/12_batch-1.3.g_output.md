# Sub-agent run – pool C, Generate sub-step 3, batch 1.3.g

Brief: [12_batch-1.3.g_brief.md](12_batch-1.3.g_brief.md). Model: claude-opus-5-5. Started 00:27 09/12/2026, finished 00:29 09/12/2026 (from the sub-agent transcript).
Written by `extract_subagent_run.py`: the commands and the report are copied from the transcript, not retyped.

## Tool calls of the sub-agent

1. `Bash: grep -n "^#" skills/shared-rules.md | head -40; grep -n "^#\|Core rules" skills/api-test-design/SKILL.md | head -60; grep -n "^#" skills/api-test-design/review-rubric.md; grep -n "^#" skills/SOURCES.m`
2. `Bash: sed -n 5,32p skills/shared-rules.md; echo ----; sed -n 96,140p skills/shared-rules.md`
3. `Bash: sed -n 44,57p skills/api-test-design/SKILL.md; echo ----; sed -n 89,143p skills/api-test-design/SKILL.md; echo ----; sed -n 174,181p skills/api-test-design/SKILL.md; echo ----; sed -n 244,286p skills/`
4. `Bash: sed -n 94,110p skills/api-test-design/review-rubric.md; echo ----; sed -n 29,80p skills/SOURCES.md`
5. `Bash: sed -n 1,260p apis/pool-c/01_generation.md`
6. `Read: /home/hg/source/software-testing/week06/apis/pool-c/01_generation.md`
7. `Read: /home/hg/source/software-testing/week06/apis/pool-c/01_generation.md`
8. `Read: /home/hg/source/software-testing/week06/apis/pool-c/01_generation.md`
9. `Bash: sed -n 368,480p apis/pool-c/01_generation.md | grep -n "C-03[5-9]\|C-04[0-2]\|^####\|^| Class\|C-06[5-9]\|C-070" | cut -c1-200; echo; sed -n 368,480p apis/pool-c/01_generation.md | grep "^| C-036 \|^|`
10. `Bash: sed -n 19,200p apis/pool-c/02_audit.md`
11. `Bash: sed -n 78,104p eshop-sut/api_specification.md | cat -n | sed 's/^ *\([0-9]*\)/L\1+77/'; echo ---; sed -n 191,198p eshop-sut/README.md`
12. `Bash: sed -n 21,24p eshop-sut/README.md; sed -n 176,179p eshop-sut/README.md; grep -n "^## 2. State" apis/pool-c/01_generation.md; ls apis/pool-c/checks/ | tail -5`
13. `Bash: sed -n 476,482p apis/pool-c/01_generation.md | cut -c1-120`
14. `Bash: mkdir -p /tmp/claude-1000/s/535116457231/scratchpad && cat > /tmp/claude-1000/s/535116457231/scratchpad/gen_13g.py <<'PYEOF'`
15. `Bash: TS=$(date +%Y%m%d-%H%M); python3 skills/api-test-design/scripts/check_cases.py apis/pool-c --spec eshop-sut/api_specification.md --generated-only --partial --ids C-071..C-081 --out apis/pool-c/checks/`
16. `Bash: python3 - <<'EOF'`
17. `Bash: awk '/^#### 1.3.g/,/^## 2. State/' apis/pool-c/01_generation.md | grep "^| C-07[1569]\|^| C-08[01]"`
18. `Bash: python3 - <<'EOF'`
19. `Bash: git diff --stat -- apis/pool-c/01_generation.md 2>&1 | tail -2; git diff -U0 -- apis/pool-c/01_generation.md 2>/dev/null | grep '^[-+]' | grep -v '^+++\|^---' | cut -c1-60`

## Final report (verbatim)

---

## Report: batch 1.3.g (pool C)

The batch is written: **C-071..C-081, 11 cases**, all in scope (no class left over). The last checker run shows 0 errors and 5 warnings, all from the `<category id>` placeholder. Nothing is committed. The only changes are the new subsection in `/home/hg/source/software-testing/week06/apis/pool-c/01_generation.md` and three log files. `git diff` shows 36 added lines and nothing else changed.

### 1. Files opened
- `skills/shared-rules.md` (§1, §3)
- `skills/api-test-design/SKILL.md`: Core rules, Case format, Batches, Domain cases, Self-verification
- `skills/api-test-design/review-rubric.md`: self-verification checklist
- `skills/SOURCES.md`: Source of truth by kind of fact
- `apis/pool-c/01_generation.md`: header, `## 0`, §1.1, §1.2, batches 1.3.a–1.3.f. I read 1.3.a in full and C-036, C-037, C-070 and the check tables of 1.3.d–f.
- `apis/pool-c/02_audit.md` §2
- `eshop-sut/api_specification.md` l. 78–104 and `eshop-sut/README.md` l. 21–24, 176–179, 191–198, to check citations only
- My own generator script, `/tmp/claude-1000/s/535116457231/scratchpad/gen_13g.py`

### 2. Cases written: C-071..C-081 (11)
| Case | Endpoint | Class | Status |
| --- | --- | --- | --- |
| C-071 | PUT | path `id` = 0 | 400 |
| C-072 | PUT | path `id` = 1.5 | 400 |
| C-073 | PUT | path `id` = abc | 400 |
| C-074 | PUT | product never existed (id 999999999) | 404 |
| C-075 | PUT | product deleted earlier | 404 |
| C-076 | DELETE | success: product exists | 2xx |
| C-077 | DELETE | path `id` = 0 | 400 |
| C-078 | DELETE | path `id` = 1.5 | 400 |
| C-079 | DELETE | path `id` = abc | 400 |
| C-080 | DELETE | product never existed | 404 |
| C-081 | DELETE | second delete of a deleted product | 404 |

- The PUT side of "positive integer" and "exists" points to C-036.
- **Choices to review (taken from §1.1 Q20 and Q21, not named in the brief):**
  - C-074 and C-075 also check `GET /api/products → none body[*].description == "<description sent>"`. This shows the rejected PUT did not create or revive a product.
  - C-075 checks that the deleted product stays deleted, with a `none` search on `<name>`.
  - C-076 and C-081 add a second product (`setup2`) that must still be found. In the check table this is an extra row: "DELETE – other products unchanged (§1.1 Q20)".

### 3. Self-verification (raw output)
| Run | Command | Log file | Exit code |
| --- | --- | --- | --- |
| 1 | `python3 skills/api-test-design/scripts/check_cases.py apis/pool-c --spec eshop-sut/api_specification.md --generated-only --partial --ids C-071..C-081 --out apis/pool-c/checks/12_1.3.g_20261209-0029.md` | `apis/pool-c/checks/12_1.3.g_20261209-0029.md` | 1 (9 errors, 5 warnings) |
| 2 (after fix round 1) | same command, `--out apis/pool-c/checks/12_1.3.g_20261209-0029b.md` | `apis/pool-c/checks/12_1.3.g_20261209-0029b.md` | 0 |
| 3 (after fix round 2) | same command, `--out apis/pool-c/checks/12_1.3.g_20261209-0029c.md` | `apis/pool-c/checks/12_1.3.g_20261209-0029c.md` | 0 |

Last run (`12_1.3.g_20261209-0029c.md`), verbatim:

Cases checked: 11 · errors: 0 · blocked errors: 0 · warnings: 5

## Errors

None.

## Blocked errors (for the human)

None.

## Warnings

| Where | Problem |
| --- | --- |
| C-071 | the body is not valid JSON |
| C-072 | the body is not valid JSON |
| C-073 | the body is not valid JSON |
| C-074 | the body is not valid JSON |
| C-075 | the body is not valid JSON |

**Warnings kept:** all five come from the `<category id>` placeholder in the `## 0` default valid body. `## 0` says to keep it as written, and C-001 and C-036 have the same body.

**Fix round 1 (script errors):** run 1 had 9 errors, all "assertion not in a known form". The cause was `?search=<setup name>` and `?search=<setup2 name>` in the read-back paths: the space inside the placeholder breaks the parser. I replaced them with `?search=<name>` and `?search=<name2>`, and each Target now says `<name>` = `<setup name>` (`HW06-C C-0NN setup <run id>`) and `<name2>` = `<setup2 name>`. This is the same kind of fix as in batch 1.3.a. Affected cases: C-075 to C-081.

**Fix round 2 (reading check):**
- **Item 1, Precondition (C-081):** the second setup product was created after the first delete, so it could take the deleted id and the second DELETE would hit it. It is now created before the first delete, and the Preconditions say why.
- **Items 2–10:** all pass. One invalid input per case, with the admin token and the default body. Status and Flag follow `## 0`. Categories follow `## 0`. Technique is Domain partition. Every Source has a bracket code and the decision it rests on.
- **Cosmetic, not fixed:** C-071 to C-073 and C-077 to C-079 cite "(§1.1 Q4, Q5, Q3, Q21)" out of order.

### 4. Markers raised
No new markers. Each case carries the standard `## 0` flags:
- C-071 to C-073 and C-077 to C-079: `[ASSUMPTION] 400 – based on [SLIDE] p. 24 "malformed / invalid input"; 404 is the alternative`. The question is whether a malformed path id gives 400 or 404.
- C-074, C-075, C-080, C-081: `[ASSUMPTION] 404 – based on [SLIDE] p. 24 "resource does not exist"`.
- All 11 cases: `[ASSUMPTION] read-back field names name, price, description, imageUrl, category_id – … (§1.1 Q2)`.

### 5. Not verified
- `Not verified: [SLIDE] p. 24 and [OWASP-API] API8 wording – I was not allowed to open the lecture; the quotes are copied from ## 0.`
- `Not verified: whether the search ?search=<name> matches by substring or exactly – [API] §3.1 l. 82 does not say. Every check compares the name exactly, and no setup name contains another as a substring, so either behaviour works.`
- `Not verified: whether the next batch check needs the cosmetic Q-order tidy in C-071 to C-073 and C-077 to C-079 – I did not run a third fix round (two-round limit).`

## Orchestrator review (orchestration-rules §7)

Written by the orchestrator after the run, not by the sub-agent.

| Item | Finding | Evidence | Action |
| --- | --- | --- | --- |
| Scope | Only the new subsection 1.3.g added after 1.3.f; three log files | `git diff -U0`; `git status` | None |
| Access | Only permitted files opened | Tool calls | None |
| Self-check | Re-run by the orchestrator on C-071..C-081: 11 cases, 0 errors, 0 blocked, 5 warnings (unquoted `<category id>`) – same as the last log | `check_cases.py … --ids C-071..C-081` | None |
| Fix round 1 – orchestrator defect | The 9 errors of run 1 came from `?search=<setup name>`, a placeholder with a space, which the brief's read-back rule and `## 0` (DELETE success / rejection rows) themselves prescribe | Brief "Read-back paths" rule; `## 0` assertion table | `## 0` gets a dated note (placeholders in a path have no space: `<name>`, `<name2>`, defined in Target), as pool A did for its Source rule; the later briefs say the same |
| Meaning | Every path-id and product-state class of PUT and DELETE has a case (PUT "exists" points to C-036); C-081 creates `setup2` before the first delete so that a reused id cannot hide a defect; malformed ids `400` with the 404 alternative, never existed / deleted `404` | §1.3.g rows | None |
