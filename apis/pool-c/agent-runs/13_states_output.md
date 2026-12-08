# Sub-agent run – pool C, Generate sub-step 4: state transitions

Brief: [13_states_brief.md](13_states_brief.md). Model: claude-opus-5-5. Started 00:30 09/12/2026, finished 00:34 09/12/2026 (from the sub-agent transcript).
Written by `extract_subagent_run.py`: the commands and the report are copied from the transcript, not retyped.

## Tool calls of the sub-agent

1. `Bash: grep -n '^#' skills/shared-rules.md | head -40; grep -n '^#\|Core rules' skills/api-test-design/SKILL.md | head -60; grep -n '^#' skills/api-test-design/review-rubric.md; grep -n '^#' skills/SOURCES.m`
2. `Bash: sed -n 1,32p skills/shared-rules.md; echo ----; sed -n 96,130p skills/shared-rules.md`
3. `Bash: sed -n 44,57p skills/api-test-design/SKILL.md; echo ----; sed -n 89,134p skills/api-test-design/SKILL.md; echo ----; sed -n 182,195p skills/api-test-design/SKILL.md; echo ----; sed -n 244,286p skills/`
4. `Bash: sed -n 94,110p skills/api-test-design/review-rubric.md; echo ----; sed -n 29,80p skills/SOURCES.md`
5. `Bash: sed -n 1,262p apis/pool-c/01_generation.md`
6. `Read: /home/hg/source/software-testing/week06/apis/pool-c/01_generation.md`
7. `Read: /home/hg/source/software-testing/week06/apis/pool-c/01_generation.md`
8. `Bash: awk -F' \\| ' 'NR>=275 && NR<=480 && /^\| C-/ {print $1" | "$2" | "$3" | "$5}' apis/pool-c/01_generation.md; grep -n '^####\|^##' apis/pool-c/01_generation.md | sed -n '1,40p'`
9. `Read: /home/hg/source/software-testing/week06/apis/pool-c/01_generation.md`
10. `Bash: grep -n '^| C-011 \|^| C-036 \|^| C-046 ' apis/pool-c/01_generation.md`
11. `Bash: sed -n '19,200p' apis/pool-c/02_audit.md`
12. `Bash: sed -n 186,200p eshop-sut/README.md; echo ----; sed -n 78,106p eshop-sut/api_specification.md`
13. `Bash: cat > /tmp/claude-1000/s/535116457231/scratchpad/sec2.py <<'PYEOF'`
14. `Bash: mkdir -p apis/pool-c/checks && TS=$(date +%Y%m%d-%H%M) && python3 skills/api-test-design/scripts/check_cases.py apis/pool-c --spec eshop-sut/api_specification.md --generated-only --partial --ids C-082`
15. `Bash: python3 skills/api-test-design/scripts/check_cases.py apis/pool-c --spec eshop-sut/api_specification.md --generated-only --partial --ids C-036..C-036 --out /tmp/claude-1000/s/535116457231/scratchpad/c`
16. `Bash: python3 - <<'EOF'`

## Final report (verbatim)

---

## Report: state transitions of pool C (FR-15), §2 of apis/pool-c/01_generation.md

I wrote **6 cases, C-082..C-087**, plus the state table and the check table in §2. The checker passes with 0 errors and 4 kept warnings. One new `[NEEDS_CONFIRMATION]` is open (deleted-id reuse, on C-086 and C-087). I did not commit, and I edited nothing else in the file.

### 1. Files opened
- `skills/shared-rules.md`: §1 and §3, the loop-limit bullets.
- `skills/api-test-design/SKILL.md`: Core rules, Case format, State transitions, Self-verification before review.
- `skills/api-test-design/review-rubric.md`: the self-verification checklist.
- `skills/SOURCES.md`: "Source of truth by kind of fact".
- `apis/pool-c/01_generation.md`: §0, §1.1, §1.2 and the cases of §1.3. I read C-001..C-006, C-011, C-036, C-046 and all of 1.3.g in full, and only the IDs and Targets of the others.
- `apis/pool-c/02_audit.md`: §2.
- `eshop-sut/README.md` l. 186–200 (FR-14 and FR-15) and `eshop-sut/api_specification.md` l. 78–106 (§3).
- Outside the list, to judge the JSON warning: a grep for "not valid JSON" over `apis/pool-c/checks/` (one hit file, `06_1.3.a_20261209-0012.md`), a grep for "JSON" in `skills/api-test-design/scripts/check_cases.py`, and a scratch run of the checker on C-036 written to `/tmp/claude-1000/s/535116457231/scratchpad/c036.md`.
- I opened no code, `code-facts.md`, `spec/`, `bugs/` or other pools, and sent no request to the system.

### 2. State table and cases
The states follow [SRS] FR-15 l. 193: `Not created` → `Exists (as created)` → `Exists (updated)` → `Deleted`. `Deleted` is final for its id. Every row has the guard "admin token"; calls without it are left to the security sub-step, as a note under the table says.

| From | Event | Guard | To | Cases |
| --- | --- | --- | --- | --- |
| Not created | POST | valid body | Exists (as created) | C-001, C-085 |
| Not created | POST | body breaks a rule | Not created (400) | C-002, C-005, C-013, C-021 |
| Exists (as created) | PUT | valid body | Exists (updated) | C-036, C-046 |
| Exists (as created) | PUT | body breaks a rule | unchanged (400) | C-037, C-047 |
| Exists (updated) | PUT | valid body | Exists (updated), last values | **C-082** |
| Exists (updated) | PUT | body breaks a rule | keeps the last accepted values (400) | **C-083** |
| Exists (as created) | DELETE | this id | Deleted | C-076 |
| Exists (updated) | DELETE | this id | Deleted (create → update → delete → read) | **C-084** |
| Not created (999999999) | PUT / DELETE | – | refused (404) | C-074 / C-080 |
| Deleted | PUT / second DELETE | – | refused (404) | C-075 / C-081 |
| Deleted (name N) | POST with name N | valid body | new product Exists, old id stays Deleted (create → delete → create again) | **C-085** |
| Deleted, name now used by a new product | PUT / DELETE on the deleted id | – | refused (404), new product untouched | **C-086 / C-087** |

The check table also has a row "Other products unchanged" → C-036, C-076, C-081, C-084. Every state-table row points to at least one case.

### 3. Self-verification (raw output)
- **Run 1:** `python3 skills/api-test-design/scripts/check_cases.py apis/pool-c --spec eshop-sut/api_specification.md --generated-only --partial --ids C-082..C-087 --out apis/pool-c/checks/13_states_20261209-0034.md`. Log `apis/pool-c/checks/13_states_20261209-0034.md`, exit code 0.
- **Run 2, after fix round 1:** same command with `--out apis/pool-c/checks/13_states_20261209-0034b.md`. Log `apis/pool-c/checks/13_states_20261209-0034b.md`, exit code 0. The "b" suffix is there because both runs fell in the same minute.

Last run, verbatim:

Cases checked: 6 · errors: 0 · blocked errors: 0 · warnings: 4

## Errors

None.

## Blocked errors (for the human)

None.

## Warnings

| Where | Problem |
| --- | --- |
| C-082 | the body is not valid JSON |
| C-083 | the body is not valid JSON |
| C-085 | the body is not valid JSON |
| C-086 | the body is not valid JSON |

**Warnings kept:** all 4 come from the unquoted placeholder `"category_id": <category id>` in the default valid body that `## 0` prescribes. Every earlier body case gets the same warning (for example C-001..C-005 in `06_1.3.a_20261209-0012.md`, and C-036 in my scratch run). C-084 and C-087 send no body, so they have no warning.

**Checklist items that failed and the fix:**
- Item 9 (Source), C-085: its Source cited `§1.2 Q1`, which does not support the price 200000 it uses. I removed it in fix round 1.
- All other items pass for C-082..C-087.
- The duplicate check (item 7) needed thought for three pairs. Each differs from the earlier case by its starting state and expected read-back, so none is a duplicate:
  - C-083 against C-047: C-083 starts from the updated state and expects the last accepted values to be kept.
  - C-084 against C-076: C-084 deletes a product that was updated first.
  - C-087 against C-081: C-087 runs after a product with the same name was created again.

### 4. Markers raised
- `[NEEDS_CONFIRMATION]` on C-086 and C-087 (`01_generation.md` › §2): may the id of a deleted product be given to a new product?
  - Options: never reused (a call on the deleted id is refused with 404 and the new product is untouched) / may be reused (the call acts on the new product).
  - Recommended: never reused. This is agent judgement: §1.1 Q4 treats a deleted id as not found.
  - The 404 expected in both cases depends on this answer.
- I raised no new `[ASSUMPTION]`. The ones in the Flags are the `## 0` conventions: 400 or 404 from [SLIDE] p. 24, and the read-back field names of §1.1 Q2.
- No `[BLOCKED]`.

### 5. Not verified
- Not verified: whether `[ISTQB-FL] §4.2.4` in the Sources is a code the project accepts – SOURCES.md lists it as a source for technique, but I did not open the codes list of SOURCES.md, and the script raised nothing.
- Not verified: how `?search=` matches (substring or exact) – [API] §3.1 l. 82 says only "tìm kiếm theo tên". The read-back names are chosen so that neither is a substring of the other (`HW06-C C-0NN <run id>` against `… setup <run id>` / `… setup2 <run id>`), but `body length == 1` in C-085..C-087 relies on the run prefix being unique.

## Orchestrator review (orchestration-rules §7)

Written by the orchestrator after the run, not by the sub-agent.

| Item | Finding | Evidence | Action |
| --- | --- | --- | --- |
| Scope | Only `## 2. State transitions` filled (state table, 6 cases, check table); two log files and a scratch file outside the repository | `git diff -U0`; `git status` | None |
| Access | Outside the brief's file list: a grep for "not valid JSON" over `apis/pool-c/checks/`, a grep for "JSON" in `check_cases.py`, and a scratch run of the checker on C-036 (sub-agent's report §1). None of them is test basis, code of the system or another pool, so the black-box rule holds; it is still a deviation from the brief | Report §1; tool calls | Noted |
| Self-check | Re-run by the orchestrator on C-082..C-087: 6 cases, 0 errors, 0 blocked, 4 warnings (unquoted `<category id>`) – same as the last log | `check_cases.py … --ids C-082..C-087` | None |
| Meaning | The product life cycle (not created → exists → updated → deleted, final) with valid and refused transitions; every row points to a case; new cases cover update-after-update, rejected update after an update, create → update → delete → read, create → delete → create again, and calls on a deleted id once its name is reused | §2 tables | None |
| New marker | C-086, C-087: may the id of a deleted product be given to a new product (the 404 depends on it) | Flags | Raised with the student at the end of the case sub-steps |
