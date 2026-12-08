# Sub-agent run – pool C, Generate sub-step 3, batch 1.3.c

Brief: [08_batch-1.3.c_brief.md](08_batch-1.3.c_brief.md). Model: claude-opus-5-5. Started 00:15 09/12/2026, finished 00:17 09/12/2026 (from the sub-agent transcript).
Written by `extract_subagent_run.py`: the commands and the report are copied from the transcript, not retyped.

## Tool calls of the sub-agent

1. `Bash: grep -n '^#' skills/shared-rules.md | head -50; grep -n '^#\|Core rules' skills/api-test-design/SKILL.md | head -60; grep -n '^#' skills/api-test-design/review-rubric.md; grep -n '^#' skills/SOURCES.m`
2. `Bash: sed -n 5,32p skills/shared-rules.md; echo ----; sed -n 96,130p skills/shared-rules.md`
3. `Bash: sed -n 44,57p skills/api-test-design/SKILL.md; echo ----; sed -n 89,143p skills/api-test-design/SKILL.md; echo ----; sed -n 174,181p skills/api-test-design/SKILL.md; echo -----; sed -n 244,286p skills`
4. `Bash: sed -n 94,110p skills/api-test-design/review-rubric.md; echo ----; sed -n 29,80p skills/SOURCES.md`
5. `Bash: sed -n 1,340p apis/pool-c/01_generation.md`
6. `Bash: sed -n '/^## 2. Spec gaps/,$p' apis/pool-c/02_audit.md`
7. `Read: /home/hg/.claude/projects/-home-hg-source-software-testing/87a5de8a-ca6c-478c-b71d-78bfc51e9117/tool-results/b55b3s6vh.txt`
8. `Read: /home/hg/.claude/projects/-home-hg-source-software-testing/87a5de8a-ca6c-478c-b71d-78bfc51e9117/tool-results/b55b3s6vh.txt`
9. `Bash: sed -n 78,106p eshop-sut/api_specification.md | cat -n | sed 's/^/+77 /'; echo ----; sed -n 186,198p eshop-sut/README.md`
10. `Read: /home/hg/source/software-testing/week06/apis/pool-c/01_generation.md`
11. `Edit: /home/hg/source/software-testing/week06/apis/pool-c/01_generation.md`
12. `Bash: TS=$(date +%Y%m%d-%H%M) && python3 skills/api-test-design/scripts/check_cases.py apis/pool-c --spec eshop-sut/api_specification.md --generated-only --partial --ids C-026..C-035 --out apis/pool-c/check`

## Final report (verbatim)

---

## Report: batch 1.3.c (pool C), POST /api/products: description, imageUrl, extra field

I wrote 10 cases, C-026..C-035, into `#### 1.3.c` of `/home/hg/source/software-testing/week06/apis/pool-c/01_generation.md`. The check script exited 0 with 0 errors on the first run. One new `[NEEDS_CONFIRMATION]` is open on C-035 (section 4). I did not commit anything.

### 1. Files opened
- `/home/hg/source/software-testing/week06/skills/shared-rules.md`: §1 and §3, the loop-limit bullet
- `/home/hg/source/software-testing/week06/skills/api-test-design/SKILL.md`: Core rules, Case format (fixed), Batches, Domain cases, Self-verification before review
- `/home/hg/source/software-testing/week06/skills/api-test-design/review-rubric.md`: Self-verification checklist
- `/home/hg/source/software-testing/week06/skills/SOURCES.md`: Source of truth by kind of fact
- `/home/hg/source/software-testing/week06/apis/pool-c/01_generation.md`: header, `## 0`, §1.1, §1.2, §1.3.a, §1.3.b. I edited only the new subsection, inserted after the §1.3.b check table and before `## 2. State transitions`.
- `/home/hg/source/software-testing/week06/apis/pool-c/02_audit.md`: `## 2. Spec gaps`
- `/home/hg/source/software-testing/week06/eshop-sut/api_specification.md`: l. 78–106, to check citations
- `/home/hg/source/software-testing/week06/eshop-sut/README.md`: l. 186–198, to check citations
- `CLAUDE.md` was loaded automatically; I used only its "Source of truth" section.

### 2. Cases written
There are 10 cases, C-026..C-035, under the 15-case limit, so no class is left over.

| Case | Class | Expected status |
| --- | --- | --- |
| C-026 | `description` missing | 2xx |
| C-027 | `description` empty | 2xx; also reads back `description == ""` |
| C-028 | `description` null | 2xx |
| C-029 | `description` is a number | 400; read back by `?search=<name>` with `none body[*].name`, because the description sent is not unique |
| C-030 | `imageUrl` missing | 2xx |
| C-031 | `imageUrl` empty | 2xx; also reads back `imageUrl == ""` |
| C-032 | `imageUrl` is not a URL | 2xx; also reads back `imageUrl == "not a url"` |
| C-033 | `imageUrl` null | 2xx |
| C-034 | `imageUrl` is a number | 400; keeps the description read-back of `## 0`, because its description is the unique one |
| C-035 | extra field `"id": 999999` on POST (Q15) | 2xx; also reads back `none body[*].id == 999999` |

- **One class per case.** Sharing was allowed, but I gave each valid class its own case so that a failure points at one class. Even so, the batch stays within 15 cases.
- **Classes covered by C-001.** "description non-empty" and "imageUrl URL string" point to C-001 and to the cases of this batch that send the default value.
- **Every case** has the category-list state and the admin-token class.
- **The extra-field class** row covers the POST side only. The PUT side is left to the PUT batch.
- **No read-back value for null or missing.** Nothing in §0, §1.1, §1.2 or the decisions says what is stored then, so C-026, C-028, C-030 and C-033 assert no value for the description or imageUrl they did not send.

### 3. Self-verification (raw output)
There was one run and no fix rounds.

- Command: `python3 skills/api-test-design/scripts/check_cases.py apis/pool-c --spec eshop-sut/api_specification.md --generated-only --partial --ids C-026..C-035 --out apis/pool-c/checks/08_1.3.c_20261209-0017.md`
- Log: `/home/hg/source/software-testing/week06/apis/pool-c/checks/08_1.3.c_20261209-0017.md`
- Exit code: 0

Verbatim from the log:

```
Cases checked: 10 · errors: 0 · blocked errors: 0 · warnings: 10

## Errors

None.

## Blocked errors (for the human)

None.

## Warnings

| Where | Problem |
| --- | --- |
| C-026 | the body is not valid JSON |
| C-027 | the body is not valid JSON |
| C-028 | the body is not valid JSON |
| C-029 | the body is not valid JSON |
| C-030 | the body is not valid JSON |
| C-031 | the body is not valid JSON |
| C-032 | the body is not valid JSON |
| C-033 | the body is not valid JSON |
| C-034 | the body is not valid JSON |
| C-035 | the body is not valid JSON |
```

**Why all 10 warnings are kept:** each body contains the unquoted `<category id>` placeholder. `## 0` requires it in the default valid body, and §1.3.a and §1.3.b use it the same way. It is replaced by a JSON number from `GET /api/categories` at run time. Quoting it would turn it into the numeric-string class (C-025), which is a different class.

C-035 also sends `id`, a field that is not in [API] §3.3, on purpose. Its Target says so ("unknown field on purpose, mass assignment"), and the script raised no warning for it.

**Reading checklist (10 items, every case):** no item failed, so nothing needed fixing.
- **Citations:** I opened the cited lines. [API] l. 82, 88, 93–99, 96 (description is a string), 97 (imageUrl is a string) and 103 match, and so do [SRS] FR-15 l. 193–198.
- **C-035 source:** I cited [OWASP-API] API3, the same property-level reference as the reason for decision Q15.

### 4. Markers raised
- `[NEEDS_CONFIRMATION]` on C-035: the product's `id` field is not specified in the read-back, and it is not one of the field names of §1.1 Q2.
  - Options: keep the check `none body[*].id == 999999`, or drop it and assert only the stored values.
  - Recommended: keep it, because it is the only check that the extra field is not stored.
- Not new: every case carries the read-back field-name `[ASSUMPTION]` of §1.1 Q2, and C-029 and C-034 carry the `[ASSUMPTION] 400` status flag. Both come from `## 0`.

### 5. Not verified
- Not verified: the expected results against the running system – the brief forbids running the system or sending it any request.
- Not verified: how `check_cases.py` would treat a different placeholder spelling – I was told not to read the script, so I kept the `## 0` convention.

## Orchestrator review (orchestration-rules §7)

Written by the orchestrator after the run, not by the sub-agent.

| Item | Finding | Evidence | Action |
| --- | --- | --- | --- |
| Scope | Only the new subsection 1.3.c added (one hunk of 32 lines after 1.3.b); one log file in `checks/` | `git diff -U0`; `git status` | None |
| Access | Only permitted files opened (calls 7–8 read the sub-agent's own saved tool output) | Tool calls | None |
| Self-check | Re-run by the orchestrator on C-026..C-035: 10 cases, 0 errors, 0 blocked, 10 warnings (unquoted `<category id>`) – same as the log | `check_cases.py … --ids C-026..C-035` | None |
| Meaning | Each `description` / `imageUrl` class has its own case; valid "null / missing / empty / not a URL" are `2xx` and numbers `400`, as §1.2 Q3 and `## 0` say; no stored value is asserted where no source gives one | §1.3.c rows | None |
| C-035 | New `[NEEDS_CONFIRMATION]`: the read-back `none body[*].id == 999999` uses an `id` field that §1.1 Q2 does not name | C-035 Flag | Raised with the student at the end of the case sub-steps |
