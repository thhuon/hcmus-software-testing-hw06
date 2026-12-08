# Sub-agent run – pool C, Audit, batch 1 (C-001..C-025)

Brief: [17_audit-1_brief.md](17_audit-1_brief.md). Model: claude-opus-5-5. Started 01:01 09/12/2026, finished 01:04 09/12/2026 (from the sub-agent transcript).
Written by `extract_subagent_run.py`: the commands and the report are copied from the transcript, not retyped.

## Tool calls of the sub-agent

1. `Bash: wc -l skills/shared-rules.md skills/api-test-design/SKILL.md skills/api-test-design/review-rubric.md skills/SOURCES.md apis/pool-c/01_generation.md apis/pool-c/02_audit.md eshop-sut/api_specification.`
2. `Bash: sed -n 1,32p skills/shared-rules.md && echo ---- && sed -n 96,119p skills/shared-rules.md && echo ---- && sed -n 29,57p skills/SOURCES.md`
3. `Bash: sed -n 14,57p skills/api-test-design/SKILL.md | grep -n -A40 'Core rules' | head -50; echo ----; sed -n 89,137p skills/api-test-design/SKILL.md; echo ----; sed -n 222,318p skills/api-test-design/SKILL`
4. `Bash: sed -n 68,78p skills/api-test-design/review-rubric.md; echo ----; sed -n 94,110p skills/api-test-design/review-rubric.md; echo ----; cat apis/pool-c/02_audit.md`
5. `Bash: grep -n '^#' apis/pool-c/01_generation.md`
6. `Read: /home/hg/source/software-testing/week06/apis/pool-c/01_generation.md`
7. `Read: /home/hg/source/software-testing/week06/apis/pool-c/01_generation.md`
8. `Read: /home/hg/source/software-testing/week06/apis/pool-c/01_generation.md`
9. `Bash: awk -F'|' 'NR>369 && /^\| C-[0-9]/ {print $2"|"$3"|"$4"|"$5"|"substr($6,1,140)"|"$8"|"$10}' apis/pool-c/01_generation.md`
10. `Bash: sed -n 652,817p apis/pool-c/01_generation.md | grep -v '^| C-'`
11. `Bash: cat -n eshop-sut/api_specification.md | sed -n 1,110p`
12. `Bash: cat -n eshop-sut/README.md | sed -n 15,30p; cat -n eshop-sut/README.md | sed -n 70,90p; cat -n eshop-sut/README.md | sed -n 170,220p; cat -n eshop-sut/README.md | sed -n 270,288p`
13. `Bash: cat > /tmp/claude-1000/s/535116457231/scratchpad/c_rows_1.py <<'PY'`
14. `Bash: TS=$(date +%Y%m%d-%H%M) && echo "TS=$TS" && mkdir -p /tmp/claude-1000/s/535116457231/scratchpad/pool-c && python3 skills/api-test-design/scripts/check_cases.py apis/pool-c --spec eshop-sut/api_specifi`
15. `Bash: cd /tmp/claude-1000/s/535116457231/scratchpad/pool-c && python3 -I -c "`
16. `Bash: python3 -c "`

## Final report (verbatim)

---

## Pool C audit, batch C-001..C-025: report

I appended 25 rows to `## 1. Cases` of `/home/hg/source/software-testing/week06/apis/pool-c/02_audit.md`, in ID order. The table was empty, so no earlier rows were touched. Nothing else in the file changed: not the counts at the top, not `## 2`. The generation file is unchanged. Nothing is committed. The check passed on the first round: 0 errors, exit codes 0 and 0. C-001 is the only case that needs a correction.

### 1. Files I opened
- `skills/shared-rules.md`: §1 and §3 (the fix-round rule).
- `skills/api-test-design/SKILL.md`: Core rules, Case format (fixed), Coverage checklist per endpoint, Self-verification before review, Audit.
- `skills/api-test-design/review-rubric.md`: the Audit table and the Self-verification checklist.
- `skills/SOURCES.md`: "Source of truth by kind of fact".
- `apis/pool-c/01_generation.md`: all of it. I read C-001..C-035 and all non-case text in full, and C-036..C-124 as a one-line summary each, to check for duplicates and coverage.
- `apis/pool-c/02_audit.md`: all of it.
- Test basis: `eshop-sut/api_specification.md` l. 1–110 and `eshop-sut/README.md` l. 15–30, 70–90, 170–220, 270–288.
- I also opened `/tmp/claude-1000/s/535116457231/scratchpad/pool-c/audit-check-1.xlsx` (my own output) to confirm the C-001 correction was applied with the `**` markers stripped. It was.

### 2. Counts by label (my rows)
| Label | Count |
| --- | ---: |
| VALID (proposed) | 24 |
| INVALID (proposed) | 0 |
| INCOMPLETE (proposed) | 1 |

- **C-001, INCOMPLETE:** the read-back checks only `name`, `price` and `category_id`.
  - Decision §1.1 Q2 says the read-back checks the request fields with the values sent ([API] §3.3 l. 96–97). C-001 sends a `description` and an `imageUrl` but never reads them back.
  - No other POST case checks a stored non-empty `description` or a URL `imageUrl`. C-027, C-031 and C-032 only check `""` and `"not a url"`.
  - Correction: `Expected assertions:` keeps the three existing checks and adds **`some body[*].description == "HW06-C C-001 desc <run id>"`** and **`some body[*].imageUrl == "http://example.com/hw06-c.png"`**. Both use the same `?search=<name>` read-back.

Notes on the VALID rows:
- Every 400 case says in its Reason "Status per `## 0` [ASSUMPTION], to be confirmed with the mapping".
- The 2xx cases cite §1.1 Q1 and the §1.1 Q2 field-name flag.
- C-007 asserts the status only (plus `no internal detail`). It is VALID because the student decided this in §1.2 Q4.
- None of the binding 09/12 decisions or the Q6 marker fall in C-001..C-025.

### 3. Self-verification (raw output)
There was one run. It had 0 errors, so no fix round was needed.

```
python3 skills/api-test-design/scripts/check_cases.py apis/pool-c --spec eshop-sut/api_specification.md --partial --ids C-001..C-025 --out apis/pool-c/checks/17_audit-1_20261209-0103.md
python3 skills/api-test-design/scripts/build_test_cases_xlsx.py --api "Pool C=apis/pool-c" --out /tmp/claude-1000/s/535116457231/scratchpad/pool-c/audit-check-1.xlsx
```
- Log: `/home/hg/source/software-testing/week06/apis/pool-c/checks/17_audit-1_20261209-0103.md`
- Exit codes: `check_cases.py` = 0; `build_test_cases_xlsx.py` = 0.

Verbatim from `check_cases.py`:

Cases checked: 25 · errors: 0 · blocked errors: 0 · warnings: 22

## Errors

None.

## Blocked errors (for the human)

None.

## Warnings

| Where | Problem |
| --- | --- |
| C-001 | the body is not valid JSON |
| C-002 | the body is not valid JSON |
| C-003 | the body is not valid JSON |
| C-004 | the body is not valid JSON |
| C-005 | the body is not valid JSON |
| C-006 | the body is not valid JSON |
| C-007 | the body is not valid JSON |
| C-007 | state-changing happy path without a read-back |
| C-008 | the body is not valid JSON |
| C-009 | the body is not valid JSON |
| C-010 | the body is not valid JSON |
| C-011 | the body is not valid JSON |
| C-012 | the body is not valid JSON |
| C-013 | the body is not valid JSON |
| C-014 | the body is not valid JSON |
| C-015 | the body is not valid JSON |
| C-016 | the body is not valid JSON |
| C-017 | the body is not valid JSON |
| C-018 | the body is not valid JSON |
| C-019 | the body is not valid JSON |
| C-020 | the body is not valid JSON |
| C-021 | the body is not valid JSON |

Summary table printed by `build_test_cases_xlsx.py`:

| Metric | Pool C | Total |
| --- | ---: | ---: |
| Generated by AI | 124 | 124 |
| VALID | 24 | 24 |
| INVALID | 0 | 0 |
| INCOMPLETE | 1 | 1 |
| Not audited | 99 | 99 |
| Dropped | 0 | 0 |
| Added by human | 0 | 0 |
| Final cases | 124 | 124 |
| Passed | 0 | 0 |
| Failed | 0 | 0 |
| Executed | 0 | 0 |
| Not run | 124 | 124 |
| Cases linked to a bug | 0 | 0 |
| Open markers | 19 | 19 |

Why each warning is right:
- **"Body is not valid JSON" (C-001..C-021):** these bodies hold setup values that are filled in at run time. One is the unquoted `<category id>`, which is a JSON number taken from `GET /api/categories`; it is defined in Preconditions and in `## 0` Test data. The others are the padded-name rules in C-008, C-009 and C-010. C-022..C-025 send no unquoted placeholder, which is why they do not warn.
- **C-007, "happy path without a read-back":** this follows the student's decision §1.2 Q4. The POST with a 1-character name asserts the status only, and its read-back is in the PUT case C-041.

Rubric Audit table, applied to my rows:
- #27: one row per case, C-001..C-025.
- #28: every Reason cites [API], [SRS] FR-xx with line numbers, a decision by its question, or [OWASP-API] / [ISTQB-FL].
- #29: C-001 has a `Field: value` correction, and the workbook script accepted it.
- #30: I did not edit the generation file.
- #31: `## 2` is untouched.
- #32: what the checklist found:
  - Status-only results: one, C-007, and it was decided by §1.2 Q4.
  - Boundaries checked and not off by one: name 0 / 1 / 255 / 256, price 0 / 1.
  - Shared data: every case that adds a product names it in Preconditions.
  - No 401/403 swap, no UI-only rule, no duplicate class, and every negative case has one fault.
  - Security and schema items do not apply to this batch.

### 4. Markers raised
None. The open markers listed by the script are the generation file's own:
- the `## 0` `[ASSUMPTION] 400` status codes;
- the §1.1 Q2 read-back field-name `[ASSUMPTION]`.

Both are left as they are, for the student's decision on the `## 0` mapping.

### 5. Not verified
- Not verified: whether `GET /api/products?search=` returns `description` and `imageUrl` in its items, which the C-001 correction relies on. [API] §3.1 gives no response shape, so this rests on the §1.1 Q2 [ASSUMPTION] already in C-001's Flag. No request was sent, as instructed.
- Not verified: `git log -p` on the generation file (rubric #30). I did not run git; I only know that I never wrote to that file.

## Orchestrator review (orchestration-rules §7)

Written by the orchestrator after the run, not by the sub-agent.

| Item | Finding | Evidence | Action |
| --- | --- | --- | --- |
| Scope | 25 rows appended to `## 1. Cases` of `apis/pool-c/02_audit.md`; the generation file, the counts and `## 2` unchanged; one log file | `git diff --stat apis/pool-c` (25 insertions, one hunk) | None |
| Access | Only permitted files opened (no code, no `code-facts.md`) | Tool calls | None |
| Self-check | Re-run by the orchestrator (with the corrections applied): 25 cases, 0 errors, 0 blocked, 22 warnings (placeholders; C-007 by §1.2 Q4) – same as the log | `check_cases.py apis/pool-c … --partial --ids C-001..C-025` | None |
| Meaning | 24 VALID, 1 INCOMPLETE (C-001: `description` and `imageUrl` sent but never read back, §1.1 Q2); reasons cite [API] / [SRS] lines and decisions (checked on C-001, C-013, C-021) | Audit rows | None (labels stay proposals) |
