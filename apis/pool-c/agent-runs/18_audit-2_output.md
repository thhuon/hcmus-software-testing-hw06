# Sub-agent run – pool C, Audit, batch 2 (C-026..C-050)

Brief: [18_audit-2_brief.md](18_audit-2_brief.md). Model: claude-opus-5-5. Started 01:04 09/12/2026, finished 01:07 09/12/2026 (from the sub-agent transcript).
Written by `extract_subagent_run.py`: the commands and the report are copied from the transcript, not retyped.

## Tool calls of the sub-agent

1. `Bash: grep -n "^#" skills/shared-rules.md && wc -l skills/shared-rules.md skills/api-test-design/SKILL.md skills/api-test-design/review-rubric.md skills/SOURCES.md apis/pool-c/01_generation.md apis/pool-c/0`
2. `Bash: sed -n 1,32p skills/shared-rules.md && sed -n 96,119p skills/shared-rules.md`
3. `Bash: grep -n "^#\|Core rules" skills/api-test-design/SKILL.md`
4. `Bash: sed -n 44,57p skills/api-test-design/SKILL.md && echo ------ && sed -n 89,137p skills/api-test-design/SKILL.md && echo ----- && sed -n 222,318p skills/api-test-design/SKILL.md`
5. `Bash: cat skills/api-test-design/review-rubric.md && echo ------ && grep -n "^#" skills/SOURCES.md`
6. `Bash: sed -n 29,57p skills/SOURCES.md && echo ------ && cat apis/pool-c/02_audit.md`
7. `Read: /home/hg/source/software-testing/week06/apis/pool-c/01_generation.md`
8. `Read: /home/hg/source/software-testing/week06/apis/pool-c/01_generation.md`
9. `Read: /home/hg/source/software-testing/week06/apis/pool-c/01_generation.md`
10. `Bash: sed -n 450,817p apis/pool-c/01_generation.md | cut -c1-600`
11. `Bash: sed -n 450,817p apis/pool-c/01_generation.md | grep -v "^| C-" | cut -c1-400`
12. `Bash: sed -n 450,817p apis/pool-c/01_generation.md | grep -v "^| C-" | grep -v "^| Credential\|^| POST, PUT category\|^| PUT, DELETE path\|^| PUT, DELETE product" | cut -c1-300 | head -150`
13. `Bash: sed -n 75,106p eshop-sut/api_specification.md | cat -n | sed 's/^ *\([0-9]*\)/L\1+74/' ; echo -----; awk 'NR>=185 && NR<=200 {print NR": "$0}' eshop-sut/README.md; awk 'NR>=275 && NR<=285 {print NR": `
14. `Bash: awk '(NR>=19 && NR<=26)||(NR>=172 && NR<=180)||(NR>=73 && NR<=77) {print NR": "$0}' eshop-sut/README.md`
15. `Bash: mkdir -p /tmp/claude-1000/s/535116457231/scratchpad/pool-c && cat > /tmp/claude-1000/s/535116457231/scratchpad/pool-c/rows_026_050.md <<'EOF'`
16. `Bash: grep -o "^| C-[0-9]* | [A-Z]*" apis/pool-c/02_audit.md | tail -3 && TS=$(date +%Y%m%d-%H%M) && echo $TS && python3 skills/api-test-design/scripts/check_cases.py apis/pool-c --spec eshop-sut/api_specif`
17. `Bash: python3 - <<'PY'`
18. `Bash: git diff --stat -- apis/pool-c/ 2>&1 | tail -3; git diff -- apis/pool-c/02_audit.md | grep '^[-+]' | grep -v '^+++\|^---' | cut -c1-20; git status --short apis/pool-c/`

## Final report (verbatim)

---

## Pool C audit labels for C-026..C-050

I proposed labels for all 25 cases: **24 VALID and 1 INCOMPLETE (C-035)**. The check ran once with 0 errors and the workbook built without error, so no fix round was needed. The only change to `apis/pool-c/02_audit.md` is 25 new rows after C-025 in `## 1. Cases`. The counts at the top and `## 2` are unchanged (`git diff --stat` shows 25 insertions only). `01_generation.md` was not edited. Nothing was committed.

### 1. Files I opened
- `skills/shared-rules.md`: §1 (lines 1–32) and §3 (lines 96–119).
- `skills/api-test-design/SKILL.md`: Core rules, Case format, Coverage checklist, Self-verification, Audit.
- `skills/api-test-design/review-rubric.md` (whole file; I used the Audit table and the Self-verification checklist).
- `skills/SOURCES.md`, section "Source of truth by kind of fact".
- `apis/pool-c/01_generation.md`: header, `## 0`, §1.1 and §1.2 in full, and the C-001..C-063 rows in full. For lines 450–817 I read only the non-case lines (the class and transition tables, §2–§5 text) and the first 600 characters of each case row.
- `apis/pool-c/02_audit.md`, whole file.
- `eshop-sut/api_specification.md`, lines 75–106 (§3.1–3.4).
- `eshop-sut/README.md`, lines 19–26, 73–77, 172–180, 185–200 and 275–285.
- I did not open any code, `code-facts.md`, `spec/`, `bugs/`, script sources, earlier check logs or other `apis/` folders.

### 2. Counts and non-VALID cases
| Label | Count |
| --- | ---: |
| VALID (proposed) | 24 (C-026..C-034, C-036..C-050) |
| INVALID (proposed) | 0 |
| INCOMPLETE (proposed) | 1 |

- **C-035, INCOMPLETE:** the student decided the open `[NEEDS_CONFIRMATION]` on the `id` read-back on 09/12 (decision §1.3 C-035, C-065: keep `none body[*].id == 999999`).
  - Correction to Flag: remove that marker and keep the §1.1 Q2 `[ASSUMPTION]`.
  - Correction to Source: add `**§1.3 C-035, C-065**`.
  - The check itself stays.
- **Coverage hint for the Extend step (written in C-036's Reason, not a correction):** in C-036 only `name` differs from the setup values, and no PUT case changes `category_id`.
- **C-026, C-028, C-030, C-033** do not read back one of the optional values they send. I labelled them VALID because C-001's correction (proposed) adds the read-back of a stored non-empty `description` and `imageUrl`. This is consistent with how C-012 and C-015 were labelled.
- **Status codes and read-back field names:** every VALID Reason says "status per `## 0` [ASSUMPTION], to be confirmed with the mapping" or "read-back field names per §1.1 Q2 [ASSUMPTION]" where it applies.

### 3. Self-verification (raw output)
Run 1 (the only run):

```
python3 skills/api-test-design/scripts/check_cases.py apis/pool-c --spec eshop-sut/api_specification.md --partial --ids C-026..C-050 --out apis/pool-c/checks/18_audit-2_20261209-0107.md
```
Log: `/home/hg/source/software-testing/week06/apis/pool-c/checks/18_audit-2_20261209-0107.md`. Exit code 0.

```
python3 skills/api-test-design/scripts/build_test_cases_xlsx.py --api "Pool C=apis/pool-c" --out /tmp/claude-1000/s/535116457231/scratchpad/pool-c/audit-check-2.xlsx
```
Exit code 0. Workbook: `/tmp/claude-1000/s/535116457231/scratchpad/pool-c/audit-check-2.xlsx`.

Verbatim from check_cases.py:
```
Cases checked: 25 · errors: 0 · blocked errors: 0 · warnings: 25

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
| C-046 | the body is not valid JSON |
| C-047 | the body is not valid JSON |
| C-048 | the body is not valid JSON |
| C-049 | the body is not valid JSON |
| C-050 | the body is not valid JSON |
```

Summary table printed by build_test_cases_xlsx.py:
```
| Metric | Pool C | Total |
| --- | ---: | ---: |
| Generated by AI | 124 | 124 |
| VALID | 48 | 48 |
| INVALID | 0 | 0 |
| INCOMPLETE | 2 | 2 |
| Not audited | 74 | 74 |
| Dropped | 0 | 0 |
| Added by human | 0 | 0 |
| Final cases | 124 | 124 |
| Passed | 0 | 0 |
| Failed | 0 | 0 |
| Executed | 0 | 0 |
| Not run | 124 | 124 |
| Cases linked to a bug | 0 | 0 |
| Open markers | 18 | 18 |
```

- **Warnings kept (all 25, one reason):** every body holds the unquoted setup placeholder `"category_id": <category id>`, which the `## 0` default valid body fills at run time. I parsed each of the 25 bodies with `<category id>` replaced by `1`, and all 25 are valid JSON. None of these bodies has a real JSON fault.
- **Correction applied:** in the "Open markers" table of the log, C-035 now shows only the `[ASSUMPTION]` read-back marker, so the Flag correction is picked up.
- **Workbook counts:** VALID 48 = C-001..C-025 (24) + this batch (24). INCOMPLETE 2 = C-001 + C-035.
- **Reading check:** I went through rows 1–10 of the self-verification checklist for every case and found no failures beyond C-035's decided marker. Audit rubric rows 27–29 and 32 hold for my rows. For row 30, I did not edit `01_generation.md`, but I did not run `git log -p` on it. Row 31 does not apply: there are no new spec gaps.

### 4. Markers raised
None new.
- The batch's only 09/12 decision applies to C-035 and is done through its correction.
- The §1.1 Q6 rule is not hit: no case in C-026..C-050 leaves a field out (C-050 sends `price: null`, which is a sent field).
- The `## 0` status `[ASSUMPTION]`s and the §1.1 Q2 read-back field-name `[ASSUMPTION]`s stay open for the student's mapping decision.

### 5. Not verified
- Not verified: the line numbers of `CLAUDE.md`, `## 0` and the §1.x decision rows that the Reasons cite – I cited those by section or question, as instructed, not by line.
- Not verified: whether the cases pass against the running system – running the system was out of scope.
- Not verified: case rows C-064..C-124 in full – I read only their first 600 characters. They were not in my batch, but the full read the brief asked for was not done.

Skill update proposals: none.

## Orchestrator review (orchestration-rules §7)

Written by the orchestrator after the run, not by the sub-agent.

| Item | Finding | Evidence | Action |
| --- | --- | --- | --- |
| Scope | 25 rows appended after C-025; generation file, counts and `## 2` unchanged; one log file | `git diff --stat apis/pool-c` | None |
| Access | Only permitted files opened; rows C-064..C-124 read only in part (outside the batch) | Tool calls; report §5 | None |
| Self-check | Re-run by the orchestrator: 25 cases, 0 errors, 0 blocked, 25 warnings (unquoted `<category id>`) – same as the log | `check_cases.py apis/pool-c … --partial --ids C-026..C-050` | None |
| Meaning | 24 VALID, 1 INCOMPLETE (C-035: the decided `id` read-back marker removed, 09/12/2026); C-026, C-028, C-030, C-033 VALID because C-001's correction reads back a stored `description` / `imageUrl`; coverage hint (no PUT changes the category) noted in C-036's Reason | Audit rows | None |
