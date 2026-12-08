# Sub-agent run – pool C, Generate sub-step 3, batch 1.3.b

Brief: [07_batch-1.3.b_brief.md](07_batch-1.3.b_brief.md). Model: claude-opus-5-5. Started 00:12 09/12/2026, finished 00:14 09/12/2026 (from the sub-agent transcript).
Written by `extract_subagent_run.py`: the commands and the report are copied from the transcript, not retyped.

## Tool calls of the sub-agent

1. `Bash: grep -n "^#" skills/shared-rules.md | head -40; grep -n "^#\|Core rules" skills/api-test-design/SKILL.md; grep -n "^#" skills/api-test-design/review-rubric.md; grep -n "^#" skills/SOURCES.md; grep -n `
2. `Bash: sed -n 1,32p skills/shared-rules.md; echo ----; sed -n 96,140p skills/shared-rules.md`
3. `Bash: sed -n 44,57p skills/api-test-design/SKILL.md; echo ----; sed -n 89,143p skills/api-test-design/SKILL.md; echo ----; sed -n 174,181p skills/api-test-design/SKILL.md; echo -----; sed -n 244,286p skills`
4. `Bash: sed -n 94,110p skills/api-test-design/review-rubric.md; echo ----; sed -n 29,80p skills/SOURCES.md`
5. `Bash: sed -n 1,300p apis/pool-c/01_generation.md`
6. `Bash: sed -n '/^## 2. Spec gaps/,$p' apis/pool-c/02_audit.md`
7. `Read: /home/hg/source/software-testing/week06/apis/pool-c/01_generation.md`
8. `Read: /home/hg/source/software-testing/week06/apis/pool-c/01_generation.md`
9. `Bash: sed -n 80,106p eshop-sut/api_specification.md | cat -n | sed 's/^/+79 /'; echo ----; sed -n 74,77p eshop-sut/README.md; sed -n 186,198p eshop-sut/README.md`
10. `Bash: mkdir -p /tmp/claude-1000/s/535116457231/scratchpad && cat > /tmp/claude-1000/s/535116457231/scratchpad/gen13b.py <<'EOF'`
11. `Bash: mkdir -p apis/pool-c/checks && TS=$(date +%Y%m%d-%H%M) && python3 skills/api-test-design/scripts/check_cases.py apis/pool-c --spec eshop-sut/api_specification.md --generated-only --partial --ids C-012`
12. `Bash: python3 skills/api-test-design/scripts/check_cases.py apis/pool-c --spec eshop-sut/api_specification.md --generated-only --partial --ids C-001..C-011 2>&1 | sed -n '1,30p'; python3 skills/api-test-des`
13. `Bash: git diff --stat -- apis/pool-c/01_generation.md 2>&1; git diff -- apis/pool-c/01_generation.md | grep '^[-+]' | grep -v '^+++\|^---' | cut -c1-90`

## Final report (verbatim)

---

## Batch 1.3.b (pool C): report

I wrote subsection `#### 1.3.b POST /api/products – price, category_id` into `/home/hg/source/software-testing/week06/apis/pool-c/01_generation.md`, after 1.3.a and before `## 2. State transitions`. The checker found 0 errors and 10 warnings, and every warning is kept on purpose. No fix round was needed. Nothing was committed.

### 1. Files opened
- `skills/shared-rules.md`: §1, plus §3 including its last bullet
- `skills/api-test-design/SKILL.md`: Core rules, Case format (fixed), Batches, Domain cases, Self-verification before review
- `skills/api-test-design/review-rubric.md`: the self-verification checklist section
- `skills/SOURCES.md`: "Source of truth by kind of fact"
- `apis/pool-c/01_generation.md`: header, `## 0`, §1.1, §1.2, §1.3.a, plus the empty sections 2–4 that followed in the same read
- `apis/pool-c/02_audit.md`: §2 Spec gaps
- `eshop-sut/api_specification.md` lines 80–106, and `eshop-sut/README.md` lines 74–77 and 186–198, only to check citations
- `CLAUDE.md` (loaded automatically)
- I also ran `check_cases.py --help`. I wrote one helper script in the scratchpad (`/tmp/claude-1000/s/535116457231/scratchpad/gen13b.py`) that builds the rows and inserts the subsection.

`git diff` shows 40 added lines in the generation file and nothing else changed.

### 2. Cases written
**C-012..C-025, 14 cases.** All classes in scope are covered, so no class is left over.
- **`price` (9 cases):**
  - C-012: 1, boundary, valid
  - C-013: 0, boundary, invalid
  - C-014: -100000
  - C-015: 0.5, valid
  - C-016: missing
  - C-017: null
  - C-018: `""`
  - C-019: `"abc"`
  - C-020: `"100000"`
- **`category_id` (5 cases):**
  - C-021: not in the list. The placeholder `<largest category id + 1000>` is defined in Preconditions.
  - C-022: missing
  - C-023: null
  - C-024: `""`
  - C-025: `"<category id>"`, the same id sent as a string, as Target says
- The valid classes "price positive whole number" and "category_id in the list" point to C-001 in the check table. The second one also lists C-012 and C-015, because those cases read `category_id` back.

### 3. Self-verification (raw output)
Run 1 (the only run):
```
python3 skills/api-test-design/scripts/check_cases.py apis/pool-c --spec eshop-sut/api_specification.md --generated-only --partial --ids C-012..C-025 --out apis/pool-c/checks/07_1.3.b_20261209-0013.md
```
Log: `/home/hg/source/software-testing/week06/apis/pool-c/checks/07_1.3.b_20261209-0013.md`. Exit code: 0.

Cases checked: 14 · errors: 0 · blocked errors: 0 · warnings: 10

## Errors

None.

## Blocked errors (for the human)

None.

## Warnings

| Where | Problem |
| --- | --- |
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

**Why the warnings are kept:**
- C-012..C-020 send the placeholder `<category id>` without quotes, exactly as the default valid body in `## 0` writes it. It becomes a JSON integer at run time.
- C-021 sends `<largest category id + 1000>` the same way, with the rule written in Preconditions.
- C-022..C-025 have no warning because their `category_id` is left out, `null`, `""` or a quoted string.
- Batch 1.3.a gets the same warning on all 11 of its cases. I checked this with a stdout-only run on C-001..C-011, which wrote no log file.

**Reading check:** all 10 checklist items pass for all 14 cases.
- Each negative case has exactly one invalid field. The other fields are the default valid body.
- Expected status: `400` for every rejection, flagged as `## 0` says. C-021 uses the "invalid input" Flag. Successes are `2xx`, per decision §1.1 Q1.
- Every case has the read-back Flag of decision §1.1 Q2.
- Read-back paths have no spaces, and Target defines `<name>`.
- Technique is Boundary value only for C-012 and C-013.
- Every cited line was checked against the source:
  - [API] l. 95 is `price` and l. 98 is `category_id`.
  - [SRS] FR-15 l. 196 is price "> 0" and l. 197 is the category rule.
  - FR-05 l. 76 is the ₫ display.

### 4. Markers raised
I raised no new `[NEEDS_CONFIRMATION]` or `[BLOCKED]`. The only markers are the `[ASSUMPTION]` Flags that `## 0` requires:
- C-013, C-014, C-016..C-020, C-022..C-025: `[ASSUMPTION] 400 – based on [SLIDE] p. 24 "malformed / invalid input"`
- C-021: `[ASSUMPTION] 400 – based on [SLIDE] p. 24 "invalid input"`
- All 14 cases: `[ASSUMPTION] read-back field names … (§1.1 Q2)`

The student accepted all of these in `02_audit.md` §2; they are listed again only so the audit can check them.

### 5. Not verified
- Not verified: the `[SLIDE] p. 24` wording and the `[OWASP-API] API8` citation. They are copied from `## 0`, and the lecture PDF and OWASP were outside the allowed files.
- Not verified: whether `GET /api/categories` returns a list at run time. The system was not run, by instruction.

## Orchestrator review (orchestration-rules §7)

Written by the orchestrator after the run, not by the sub-agent.

| Item | Finding | Evidence | Action |
| --- | --- | --- | --- |
| Scope | Only the new subsection 1.3.b added (one hunk of 40 lines after 1.3.a); one log file in `checks/` | `git diff -U0`; `git status` | None |
| Access | Only permitted files opened | Tool calls | None |
| Self-check | Re-run by the orchestrator on C-012..C-025: 14 cases, 0 errors, 0 blocked, 10 warnings (unquoted `<category id>` placeholders of `## 0`) – same as the log | `check_cases.py … --ids C-012..C-025` | None |
| Meaning | Every `price` and `category_id` class of §1.2 has a case or points to C-001; boundary pair 0 / 1 per §1.2 Q1; single fault; 400 + marker and the description read-back on every rejection (checked on C-013, C-021) | §1.3.b rows | None |
