# Sub-agent run – pool C, Generate sub-step 3, batch 1.3.f

Brief: [11_batch-1.3.f_brief.md](11_batch-1.3.f_brief.md). Model: claude-opus-5-5. Started 00:24 09/12/2026, finished 00:26 09/12/2026 (from the sub-agent transcript).
Written by `extract_subagent_run.py`: the commands and the report are copied from the transcript, not retyped.

## Tool calls of the sub-agent

1. `Bash: grep -n "^#" skills/shared-rules.md skills/api-test-design/SKILL.md skills/api-test-design/review-rubric.md skills/SOURCES.md apis/pool-c/01_generation.md apis/pool-c/02_audit.md | head -150; ls apis/`
2. `Bash: sed -n 1,32p skills/shared-rules.md; echo ----; sed -n 96,140p skills/shared-rules.md`
3. `Bash: sed -n 14,57p skills/api-test-design/SKILL.md | grep -n -A30 "Core rules" ; echo ----; sed -n 89,143p skills/api-test-design/SKILL.md; echo ----; sed -n 174,181p skills/api-test-design/SKILL.md; echo `
4. `Bash: sed -n 94,110p skills/api-test-design/review-rubric.md; echo ----; sed -n 29,80p skills/SOURCES.md`
5. `Bash: sed -n 1,260p apis/pool-c/01_generation.md`
6. `Read: /home/hg/source/software-testing/week06/apis/pool-c/01_generation.md`
7. `Read: /home/hg/source/software-testing/week06/apis/pool-c/01_generation.md`
8. `Read: /home/hg/source/software-testing/week06/apis/pool-c/01_generation.md`
9. `Bash: sed -n 336,446p apis/pool-c/01_generation.md`
10. `Read: /home/hg/source/software-testing/week06/apis/pool-c/01_generation.md`
11. `Read: /home/hg/source/software-testing/week06/apis/pool-c/01_generation.md`
12. `Bash: sed -n '/^## 2. Spec gaps/,$p' apis/pool-c/02_audit.md`
13. `Bash: sed -n 78,106p eshop-sut/api_specification.md | cat -n | sed 's/^/+77 /'; echo ---; sed -n 191,198p eshop-sut/README.md`
14. `Bash: mkdir -p /tmp/claude-1000/s/535116457231/scratchpad && cat > /tmp/claude-1000/s/535116457231/scratchpad/gen_13f.py <<'EOF'`
15. `Bash: grep -n "^#### 1.3.f\|^## 2. State" apis/pool-c/01_generation.md && sed -n '/^#### 1.3.f/,/^## 2. State/p' apis/pool-c/01_generation.md | grep -n "C-065\|C-066" | head -2 | cut -c1-2500`
16. `Bash: TS=$(date +%Y%m%d-%H%M) && echo $TS && python3 skills/api-test-design/scripts/check_cases.py apis/pool-c --spec eshop-sut/api_specification.md --generated-only --partial --ids C-058..C-070 --out apis/`
17. `Bash: python3 - <<'EOF'`
18. `Bash: tail -c 200 apis/pool-c/01_generation.md | od -c | tail -3; grep -c "^| C-0" apis/pool-c/01_generation.md; grep -n "^#### 1.3\|^## " apis/pool-c/01_generation.md; head -14 apis/pool-c/01_generation.md`

## Final report (verbatim)

---

## Report: batch 1.3.f (pool C), `PUT /api/products/:id`: description, imageUrl, extra field, field left out

I wrote 13 cases, **C-058..C-070**, into the new subsection `#### 1.3.f` of `/home/hg/source/software-testing/week06/apis/pool-c/01_generation.md` (line 439, just before `## 2. State transitions`). The last check run has 0 errors. One new `[NEEDS_CONFIRMATION]` on C-066 needs the student's decision. Nothing else in the file changed, and there is no commit.

### 1. Files opened
- `skills/shared-rules.md` (§1, and §3 for the loop limit)
- `skills/api-test-design/SKILL.md` (Core rules, Case format, Batches, Domain cases, Self-verification before review)
- `skills/api-test-design/review-rubric.md` (Self-verification checklist)
- `skills/SOURCES.md` (Source of truth by kind of fact)
- `apis/pool-c/01_generation.md` (header, `## 0`, §1.1, §1.2, batches 1.3.a–1.3.e)
- `apis/pool-c/02_audit.md` (`## 2. Spec gaps`)
- `eshop-sut/api_specification.md` lines 78–106 and `eshop-sut/README.md` lines 191–198, only to check citations
- `CLAUDE.md`, loaded automatically; I used only "Source of truth"

I also wrote a helper script outside the project to build the rows: `/tmp/claude-1000/s/535116457231/scratchpad/gen_13f.py`.

### 2. Cases written
**C-058..C-070, 13 cases.** All classes in scope are covered, so nothing is left over.
- **C-058, C-059, C-060:** `description` empty string / `null` / number (the number is invalid, 400).
- **C-061 to C-064:** `imageUrl` empty string / not a URL / `null` / number (the number is invalid, 400).
- **C-065:** extra field `"id": 999999` on PUT, an id other than the path id (§1.1 Q15).
- **C-066 to C-070:** full valid body with `name`, `price`, `description`, `imageUrl` or `category_id` left out. Each expects 2xx, carries the §1.1 Q6 Flag, and asserts only the fields sent.
- **Shared cases:**
  - The PUT classes "`description` missing" and "`imageUrl` missing" are the same classes as "left out" with the same expected result. They share C-068 and C-069, so there is no duplicate.
  - "`description` non-empty string" and "`imageUrl` URL string" point to C-036 and to the valid cases of this batch.

### 3. Self-verification (raw output)

**Run 1**
- Command: `python3 skills/api-test-design/scripts/check_cases.py apis/pool-c --spec eshop-sut/api_specification.md --generated-only --partial --ids C-058..C-070 --out apis/pool-c/checks/11_1.3.f_20261209-0025.md`
- Log: `/home/hg/source/software-testing/week06/apis/pool-c/checks/11_1.3.f_20261209-0025.md`
- Exit code: 0 (0 errors, 12 warnings)

**Run 2, after fix round 1 (final)**
- Command: same, with `--out apis/pool-c/checks/11_1.3.f_20261209-0026b.md`
- Log: `/home/hg/source/software-testing/week06/apis/pool-c/checks/11_1.3.f_20261209-0026b.md`
- Exit code: 0

Verbatim from the last run:

```
Cases checked: 13 · errors: 0 · blocked errors: 0 · warnings: 12

## Errors

None.

## Blocked errors (for the human)

None.

## Warnings

| Where | Problem |
| --- | --- |
| C-058 | the body is not valid JSON |
| C-059 | the body is not valid JSON |
| C-060 | the body is not valid JSON |
| C-061 | the body is not valid JSON |
| C-062 | the body is not valid JSON |
| C-063 | the body is not valid JSON |
| C-064 | the body is not valid JSON |
| C-065 | the body is not valid JSON |
| C-066 | the body is not valid JSON |
| C-067 | the body is not valid JSON |
| C-068 | the body is not valid JSON |
| C-069 | the body is not valid JSON |
```

**Warnings kept (all 12, same reason):** the body holds the unquoted placeholder `"category_id": <category id>`. `## 0` requires this placeholder, and it becomes a JSON number at run time. Quoting it would turn it into the numeric-string class, which is invalid (§1.1 Q11). C-070 sends no `category_id`, so it has no warning.

**Reading-checklist item that failed:**
- **C-066, item 4 (assertions):** the case leaves `name` out, so the four values it sends equal the setup product's default values. Its read-back therefore cannot tell an applied PUT from an ignored one; only the 2xx status and "the fields sent are kept" can fail.
- **Fix (round 1):** changing the body would break the `## 0` rule "rest of the default valid body", so I did not guess. I added a note in Target and a `[NEEDS_CONFIRMATION]` in Flag (below). Fix rounds used: 1 of 2.
- All other items pass for all 13 cases.

### 4. Markers raised
- **New:** `[NEEDS_CONFIRMATION]`, C-066. Question: "the values sent equal the setup product's values, so the read-back cannot tell an applied PUT from an ignored one – options: keep the default valid body (the case checks the 2xx status and that the fields sent are kept) / send a description that differs from the setup product's, `HW06-C C-066 desc2 <run id>` – recommended: send the different description, so that the read-back shows the PUT was applied".
- **Repeated, open question from earlier:** `[NEEDS_CONFIRMATION]`, C-065. "read-back field id of a product is not specified and is outside the field names of §1.1 Q2 – options: keep the check none body[*].id == 999999 / drop it – recommended: keep it". This is the same wording as C-035 in 1.3.c and covers the check `read-back: GET /api/products?search=<name> → none body[*].id == 999999`.
- **Convention markers from `## 0`:**
  - `[NEEDS_CONFIRMATION] full replacement or partial update – kept open by the student (§1.1 Q6)` on C-066 to C-070.
  - `[ASSUMPTION] 400 – based on [SLIDE] p. 24 "malformed / invalid input"` on C-060 and C-064.
  - The §1.1 Q2 read-back `[ASSUMPTION]` on all 13 cases.

### 5. Not verified
- **Not verified:** the stored value of a `null` `description` or `imageUrl` on PUT (C-059, C-063). Why: §1.2 Q3 says only "accepted as no value", not what is stored, so those fields are not asserted. This is stated in Target and follows C-028 and C-033.
- **Not verified:** that the setup product's id is not 999999 (C-065). Why: it is a run-time fact, so it is written as a precondition.
- **Not verified:** whether any case passes against the system. Why: no system was run, as the brief required.

The file header (the "Cases generated" line still reads 0) is the orchestrator's to update; the IDs now run C-001..C-070.

## Orchestrator review (orchestration-rules §7)

Written by the orchestrator after the run, not by the sub-agent.

| Item | Finding | Evidence | Action |
| --- | --- | --- | --- |
| Scope | Only the new subsection 1.3.f added after 1.3.e; two log files | `git diff -U0`; `git status` | None |
| Access | Only permitted files opened | Tool calls | None |
| Self-check | Re-run by the orchestrator on C-058..C-070: 13 cases, 0 errors, 0 blocked, 12 warnings (unquoted `<category id>`) – same as the last log | `check_cases.py … --ids C-058..C-070` | None |
| Meaning | Every PUT `description` / `imageUrl` class, the extra field on PUT and the five "field left out" cases (each `2xx` with the §1.1 Q6 marker, asserting only the fields sent); missing `description` / `imageUrl` share C-068 / C-069 with "left out" | §1.3.f rows | None |
| C-066 (new marker) | With `name` left out, every value sent equals the setup product's value (`## 0` gives the setup product the default body), so the read-back cannot show that the PUT was applied | C-066 Flag | Raised with the student at the end of the case sub-steps |
