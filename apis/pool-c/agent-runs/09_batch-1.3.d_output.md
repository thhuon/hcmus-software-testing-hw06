# Sub-agent run – pool C, Generate sub-step 3, batch 1.3.d

Brief: [09_batch-1.3.d_brief.md](09_batch-1.3.d_brief.md). Model: claude-opus-5-5. Started 00:18 09/12/2026, finished 00:20 09/12/2026 (from the sub-agent transcript).
Written by `extract_subagent_run.py`: the commands and the report are copied from the transcript, not retyped.

## Tool calls of the sub-agent

1. `Bash: grep -n "^#" skills/shared-rules.md && grep -n "^#\|Core rules" skills/api-test-design/SKILL.md && grep -n "^#" skills/api-test-design/review-rubric.md skills/SOURCES.md && grep -n "^#" apis/pool-c/01`
2. `Bash: sed -n 5,32p skills/shared-rules.md && echo ------ && sed -n 96,130p skills/shared-rules.md`
3. `Bash: sed -n 44,57p skills/api-test-design/SKILL.md && echo ----- && sed -n 89,143p skills/api-test-design/SKILL.md && echo ---- && sed -n 174,181p skills/api-test-design/SKILL.md && echo ---- && sed -n 244`
4. `Bash: sed -n 94,110p skills/api-test-design/review-rubric.md && echo ---- && sed -n 29,80p skills/SOURCES.md`
5. `Bash: sed -n 1,370p apis/pool-c/01_generation.md`
6. `Read: /home/hg/.claude/projects/-home-hg-source-software-testing/87a5de8a-ca6c-478c-b71d-78bfc51e9117/tool-results/b615s3owm.txt`
7. `Bash: sed -n '/^## 2. Spec gaps/,$p' apis/pool-c/02_audit.md`
8. `Bash: sed -n 78,106p eshop-sut/api_specification.md | cat -n | sed 's/^ *\([0-9]*\)/L\1+77/' ; echo ----; sed -n 186,199p eshop-sut/README.md`
9. `Bash: mkdir -p /tmp/claude-1000/s/535116457231/scratchpad && cat > /tmp/claude-1000/s/535116457231/scratchpad/gen_13d.py <<'PY'`
10. `Bash: TS=$(date +%Y%m%d-%H%M) && python3 skills/api-test-design/scripts/check_cases.py apis/pool-c --spec eshop-sut/api_specification.md --generated-only --partial --ids C-036..C-045 --out apis/pool-c/check`
11. `Bash: python3 skills/api-test-design/scripts/check_cases.py apis/pool-c --spec eshop-sut/api_specification.md --generated-only --partial --ids C-001..C-011 | sed -n '1,25p'; python3 skills/api-test-design/s`
12. `Bash: sed -n '23,24p;177,179p' eshop-sut/README.md; grep -n "C-036 \|C-042 \|C-044 " apis/pool-c/01_generation.md | cut -c1-12`
13. `Bash: python3 - <<'PY'`
14. `Bash: sed -n '368,372p;390,412p' apis/pool-c/01_generation.md | cut -c1-400`

## Final report (verbatim)

---

## Batch 1.3.d (PUT /api/products/:id – name): report

**1. Files opened**
- `skills/shared-rules.md`: §1 and §3, including the loop-limit bullet.
- `skills/api-test-design/SKILL.md`: Core rules, Case format, Batches, Domain cases, Self-verification before review.
- `skills/api-test-design/review-rubric.md`: Self-verification checklist.
- `skills/SOURCES.md`: Source of truth by kind of fact.
- `apis/pool-c/01_generation.md`: header, `## 0`, §1.1, §1.2, §1.3.a–c.
- `apis/pool-c/02_audit.md`: §2 Spec gaps.
- `eshop-sut/api_specification.md` l. 78–106 and `eshop-sut/README.md` l. 23–24, 177–179, 186–198, only to check citations.
- `CLAUDE.md`, loaded automatically.
- I also ran `check_cases.py --help` and ran the script once without `--out` on C-001..C-011, to compare its warnings with mine. I did not open the script's source.
- I wrote a helper script outside the project: `/tmp/claude-1000/s/535116457231/scratchpad/gen_13d.py`. It generated the rows and inserted the subsection.

**2. Cases written:** C-036..C-045, 10 cases. They are in `#### 1.3.d PUT /api/products/:id – name` in `/home/hg/source/software-testing/week06/apis/pool-c/01_generation.md`, between §1.3.c and `## 2. State transitions`. No other part of the file was changed.

| Case | Class | Type | Expected status |
| --- | --- | --- | --- |
| C-036 | Name of 2–254 characters | Valid. Also creates a `setup2` product and checks its name is unchanged ([SRS] FR-15 l. 198) | 2xx |
| C-037 | `null` | Invalid | 400 |
| C-038 | Number | Invalid | 400 |
| C-039 | Empty, length 0 | Invalid, boundary | 400 |
| C-040 | Whitespace only | Invalid | 400 |
| C-041 | Length 1, `"X"` | Valid, boundary. Read back with `GET /api/products/:id` (§1.2 Q4) | 2xx |
| C-042 | Length 255 | Valid, boundary | 2xx |
| C-043 | Length 256 | Invalid, boundary | 400 |
| C-044 | Length 255, multi-byte `ệ` | Valid, boundary | 2xx |
| C-045 | Same name as an existing product | Valid. The setup product takes the name of a second product (§1.1 Q14) | 2xx |

- **Success cases:** each reads back all five fields sent with `GET /api/products/:id`.
- **Rejection cases:** each asserts `no internal detail` and that the setup product keeps its setup name.
- **Check table:** one row for each of the 10 `name` classes in scope. It also has rows for the valid classes the cases use: admin credential, category list, path id positive integer, product exists. The last row is the item "Other products unchanged (FR-15 l. 198)", which points to C-036.
- **Classes left out:** none. All 10 fit within the 15-case limit.

**3. Self-verification (raw output)**

Run 1:
- Command: `python3 skills/api-test-design/scripts/check_cases.py apis/pool-c --spec eshop-sut/api_specification.md --generated-only --partial --ids C-036..C-045 --out apis/pool-c/checks/09_1.3.d_20261209-0020.md`
- Log: `/home/hg/source/software-testing/week06/apis/pool-c/checks/09_1.3.d_20261209-0020.md`
- Exit code: 0. Result: 0 errors, 10 warnings.

Run 2 (after one fix round):
- Command: the same, with `--out apis/pool-c/checks/09_1.3.d_20261209-0020b.md`
- Log: `/home/hg/source/software-testing/week06/apis/pool-c/checks/09_1.3.d_20261209-0020b.md`
- Exit code: 0

Last run, verbatim:
```
Cases checked: 10 · errors: 0 · blocked errors: 0 · warnings: 10
## Errors

None.

## Blocked errors (for the human)

None.

## Warnings

| Where | Problem |
| --- | --- |
| C-036 | the body is not valid JSON |
| C-037 | the body is not valid JSON |
| C-038 | the body is not valid JSON |
| C-039 | the body is not valid JSON |
| C-040 | the body is not valid JSON |
| C-041 | the body is not valid JSON |
| C-042 | the body is not valid JSON |
| C-043 | the body is not valid JSON |
| C-044 | the body is not valid JSON |
| C-045 | the body is not valid JSON |
```

**Warnings kept (all 10):** the reason is the same for each. `## 0` requires the body placeholder `<category id>` to be written unquoted. The 255- and 256-character names are written as their building rule, as the brief asks. The committed batch 1.3.a (C-001..C-011) gets the same warning for the same reason, so these are placeholders on purpose, not malformed bodies.

**Checklist items that failed, and the fix:**
- Item 9 (Source) failed for C-036, C-042 and C-044. The text I had appended (`, 198` and `("tối đa 255 ký tự")`) ended up after `[SRS] §1 l. 23` instead of after FR-15.
- Fix: in those three Source cells I moved it to `[SRS] FR-15 l. 193, 195, 198 ("chỉ sản phẩm đó bị thay đổi")` and `[SRS] FR-15 l. 193, 195 ("tối đa 255 ký tự")`. This was fix round 1, and run 2 followed it.
- Every other item passed for all 10 cases: preconditions name the setup calls and the shared data changed, placeholders have rules, every rejection has a single fault, and read-backs are present.

**4. Markers raised:** no new ones. The only markers are the ones `## 0` requires:
- `[ASSUMPTION] 400 – based on [SLIDE] p. 24 "malformed / invalid input"` on C-037, C-038, C-039, C-040 and C-043.
- The read-back field-name `[ASSUMPTION]` of §1.1 Q2 on all 10 cases.

No `[NEEDS_CONFIRMATION]` was needed. Every case sends the full body, so the §1.1 Q6 marker does not apply.

**5. Not verified:**
- Not verified: how the orchestrator will treat the extra check-table row "PUT body – Other products unchanged (FR-15 l. 198)" – it is an item, not a §1.2 class. It was added so the second-product check is traceable. The script raised no warning on it.
- Not verified: whether reusing the label `setup2` in C-045 is acceptable – there the second product only supplies the name to reuse and is not checked for being unchanged. `## 0` allows the "unchanged" check only in the case that targets FR-15 l. 198, which is C-036.

Nothing was committed, and no other file was edited apart from the two log files.

## Orchestrator review (orchestration-rules §7)

Written by the orchestrator after the run, not by the sub-agent.

| Item | Finding | Evidence | Action |
| --- | --- | --- | --- |
| Scope | Only the new subsection 1.3.d added (one hunk of 33 lines after 1.3.c); two log files | `git diff -U0`; `git status` | None |
| Access | Only permitted files opened (call 6 reads the sub-agent's own saved output) | Tool calls | None |
| Self-check | Re-run by the orchestrator on C-036..C-045: 10 cases, 0 errors, 0 blocked, 10 warnings (placeholders and length rules) – same as the last log | `check_cases.py … --ids C-036..C-045` | None |
| Meaning | Every POST `name` class except "Missing" is on PUT, boundaries included; rejections keep the setup name (C-040, C-043 checked); C-036 checks a second product unchanged ([SRS] FR-15 l. 198); C-041 reads the 1-character name back by id (§1.2 Q4) | §1.3.d rows | None |
| Extra check-table row | "Other products unchanged (FR-15 l. 198)" is an item, not a §1.2 class; kept for traceability | 1.3.d check table | None |
