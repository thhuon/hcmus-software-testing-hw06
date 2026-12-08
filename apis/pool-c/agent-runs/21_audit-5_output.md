# Sub-agent run – pool C, Audit, batch 5 (C-101..C-124)

Brief: [21_audit-5_brief.md](21_audit-5_brief.md). Model: claude-opus-5-5. Started 01:16 09/12/2026, finished 01:21 09/12/2026 (from the sub-agent transcript).
Written by `extract_subagent_run.py`: the commands and the report are copied from the transcript, not retyped.

## Tool calls of the sub-agent

1. `Bash: grep -n "^#" skills/shared-rules.md | head -40 && wc -l skills/shared-rules.md skills/api-test-design/SKILL.md skills/api-test-design/review-rubric.md skills/SOURCES.md apis/pool-c/01_generation.md ap`
2. `Bash: sed -n 1,32p skills/shared-rules.md && echo ---- && sed -n 114,119p skills/shared-rules.md && echo ---- && grep -n "^#\|Core rules\|Case format\|Coverage checklist\|Self-verification\|^## Audit\|Audit`
3. `Bash: sed -n 44,57p skills/api-test-design/SKILL.md && echo ---- && sed -n 89,137p skills/api-test-design/SKILL.md && echo ---- && sed -n 222,318p skills/api-test-design/SKILL.md`
4. `Bash: cat skills/api-test-design/review-rubric.md && echo ---- && awk '/Source of truth by kind of fact/,0' skills/SOURCES.md`
5. `Bash: cat apis/pool-c/02_audit.md`
6. `Bash: grep -n "" apis/pool-c/02_audit.md | awk -F: '$1<16 || $1>=0' | cut -c1-400 | head -200`
7. `Read: /home/hg/source/software-testing/week06/apis/pool-c/02_audit.md`
8. `Read: /home/hg/source/software-testing/week06/apis/pool-c/01_generation.md`
9. `Bash: grep -n "^#\|^| C-1[0-2][0-9] " apis/pool-c/01_generation.md | cut -c1-120`
10. `Read: /home/hg/source/software-testing/week06/apis/pool-c/01_generation.md`
11. `Read: /home/hg/source/software-testing/week06/apis/pool-c/01_generation.md`
12. `Read: /home/hg/source/software-testing/week06/apis/pool-c/01_generation.md`
13. `Bash: sed -n 570,589p apis/pool-c/01_generation.md | cut -c1-600; echo; sed -n 591,592p apis/pool-c/01_generation.md`
14. `Bash: sed -n 593,620p apis/pool-c/01_generation.md`
15. `Bash: sed -n 621,626p apis/pool-c/01_generation.md`
16. `Bash: sed -n 627,651p apis/pool-c/01_generation.md`
17. `Bash: sed -n 652,672p apis/pool-c/01_generation.md`
18. `Bash: grep -n "^| C-0\(35\|65\|66\|36\|76\|81\) " apis/pool-c/02_audit.md | cut -c1-900; grep -c "INCOMPLETE (proposed)" apis/pool-c/02_audit.md; grep -c "INVALID (proposed)" apis/pool-c/02_audit.md; grep -`
19. `Bash: grep -n "| Preconditions:\|<br>Preconditions:" apis/pool-c/02_audit.md | cut -c1-500`
20. `Bash: grep "^| C-036 \|^| C-076 " apis/pool-c/01_generation.md | awk -F' \\| ' '{print $1" || "$6}'`
21. `Bash: sed -n 14,32p eshop-sut/api_specification.md; echo ----; sed -n 78,106p eshop-sut/api_specification.md; echo ----; sed -n 20,25p eshop-sut/README.md; sed -n 174,200p eshop-sut/README.md; sed -n 276,28`
22. `Bash: for n in 18 32 81 82 85 87 88 89 90 91 94 95 96 97 98 103; do printf "API %s: " $n; sed -n ${n}p eshop-sut/api_specification.md; done; for n in 23 24 176 177 178 179 193 195 196 197 198 279 280 281 28`
23. `Bash: grep -o "Expected status: [^<|]*" apis/pool-c/02_audit.md apis/pool-*/02_audit.md | sort | uniq -c | head; ls apis/pool-c/checks/`
24. `Bash: grep -o "Expected status: [^<|]*" apis/pool-c/02_audit.md | sort | uniq -c`
25. `Bash: mkdir -p /tmp/claude-1000/s/535116457231/scratchpad/pool-c && cat > /tmp/claude-1000/s/535116457231/scratchpad/pool-c/rows.md <<'EOF'`
26. `Bash: TS=$(date +%Y%m%d-%H%M); python3 skills/api-test-design/scripts/check_cases.py apis/pool-c --spec eshop-sut/api_specification.md --partial --ids C-101..C-124 --out apis/pool-c/checks/21_audit-5_$TS.md`
27. `Bash: cd /tmp/claude-1000/s/535116457231/scratchpad/pool-c && python3 -I - <<'PY'`
28. `Bash: cd /tmp/claude-1000/s/535116457231/scratchpad/pool-c && python3 - <<'PY'`
29. `Bash: git status --short 2>&1 | head; git diff --stat 2>&1 | tail -3; ls apis/pool-c/checks/21_audit-5_*`

## Final report (verbatim)

---

## Audit of pool C, cases C-101..C-124 (proposed labels)

The final check run shows 0 errors and exit code 0, so no fix round was needed. I wrote 24 rows into `/home/hg/source/software-testing/week06/apis/pool-c/02_audit.md` › `## 1. Cases`, inserted right after the C-100 row. That is the only change to the file (`git diff --stat`: 24 insertions). The counts at the top and `## 2` are untouched. Nothing is committed. The untracked `agent-runs/21_audit-5_brief.md` was not written by me.

### 1. Files opened
- `skills/shared-rules.md` §1 and §3 (loop limit)
- `skills/api-test-design/SKILL.md`: Core rules, Case format, Coverage checklist, Self-verification, Audit
- `skills/api-test-design/review-rubric.md`, all of it (it includes the Audit table and the self-verification checklist)
- `skills/SOURCES.md` › "Source of truth by kind of fact"
- `apis/pool-c/02_audit.md`, all of it
- `apis/pool-c/01_generation.md`: §0, §1.1, §1.2, batch 1.3.a, batches 1.3.f–1.3.g (lines 440–489), §3 and §4. I did not read lines 300–439 and 490–569 (batches 1.3.b–1.3.e, the rest of 1.3.g and §2) or §5. Only C-036's and C-076's preconditions were looked up by grep, to compare.
- `eshop-sut/api_specification.md` and `eshop-sut/README.md`, to check every cited line: [API] l. 18, 32, 81–98, 103; [SRS] l. 23–24, 176–179, 193–198, 279–282.
- I also ran a grep across `apis/pool-*/02_audit.md`, which reaches the other pools' audit files. The permission classifier refused it and it returned nothing.

### 2. Counts of my rows
- **VALID (proposed): 16** – C-102, C-103, C-104, C-105, C-106, C-109, C-110, C-111, C-112, C-113, C-114, C-115, C-116, C-117, C-118, C-120
- **INCOMPLETE (proposed): 8**
- **INVALID: 0**

The INCOMPLETE cases:
- **C-101**: applies decision §3 C-091, C-096, C-101. Preconditions now say how to get the expired token (payload `{ id, role, exp: <a time in the past> }` signed with the backend key, cited as `code-facts.md`, JWT row). The `[NEEDS_CONFIRMATION]` leaves the Flag, `401` stays, and Source cites the decision.
- **C-107**: applies decision §3 C-107, C-108. The `[NEEDS_CONFIRMATION]` leaves the Flag. Target no longer calls the point open (it now says "the API accepts it and stores it as sent"). Source cites the decision. `2xx` and "stored as sent" stay.
- **C-108**: same as C-107, for the PUT `description`.
- **C-119**: applies decision §4 C-119, C-124. Expected status goes from `4xx` to `400`, and the Flag becomes `[ASSUMPTION] 400 – based on [SLIDE] p. 24 "malformed / invalid input"`. In Source, the decision replaces the 415 alternative ([RFC9110] §15.5.16); §8.3 stays.
- **C-121**: applies decision §4 C-121..C-123. The `[NEEDS_CONFIRMATION]` leaves the Flag and only the `## 0` `[ASSUMPTION] 400` stays. Source cites the decision. Status `400` is unchanged.
- **C-122**: same as C-121.
- **C-123**: same as C-121.
- **C-124**: same as C-119, for PUT.

Points from the "what the AI usually gets wrong" checklist and the reading check:
- 401 and 403 are not swapped: C-101 gets 401 and C-102 gets 403, with [RFC9110] §15.5.4.
- Every security case names a requirement ID (SEC-02 to SEC-05, FR-12).
- No schema case for an undocumented response.
- C-109 to C-111 keep their own `[ASSUMPTION]` (no `password` or `token` field, based on [OWASP-API] API3). I labelled them VALID; their Reason says this point stays for the student.
- C-118 has no read-back because no value is sent that a read-back could find. `no internal detail` is its body check, so it is not status-only.
- C-105 lists its two setup products in Preconditions the same way as C-036, which is VALID.
- None of the five binding decisions outside my batch (C-035, C-065, C-066, C-086, C-087) apply to my rows. Those rows already exist.
- Coverage hint, not a correction: no PUT case changes `category_id` (`## 0` has one category id). It is already noted in C-036's Reason, so I did not repeat it.

### 3. Self-verification (raw output)
There was one run and no fix rounds, because there were 0 errors.

```bash
python3 skills/api-test-design/scripts/check_cases.py apis/pool-c --spec eshop-sut/api_specification.md --partial --ids C-101..C-124 --out apis/pool-c/checks/21_audit-5_20261209-0120.md
python3 skills/api-test-design/scripts/build_test_cases_xlsx.py --api "Pool C=apis/pool-c" --out /tmp/claude-1000/s/535116457231/scratchpad/pool-c/audit-check-5.xlsx
```

Log: `/home/hg/source/software-testing/week06/apis/pool-c/checks/21_audit-5_20261209-0120.md`. Exit codes: `check_cases.py` 0, `build_test_cases_xlsx.py` 0.

```
Cases checked: 24 · errors: 0 · blocked errors: 0 · warnings: 16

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
| C-115 | the body is not valid JSON |
| C-116 | the body is not valid JSON |
| C-119 | the body is not valid JSON |
| C-120 | the body is not valid JSON |
| C-121 | the body is not valid JSON |
| C-124 | the body is not valid JSON |
```

Summary printed by `build_test_cases_xlsx.py`:
```
| Metric | Pool C | Total |
| --- | ---: | ---: |
| Generated by AI | 124 | 124 |
| VALID | 104 | 104 |
| INVALID | 0 | 0 |
| INCOMPLETE | 20 | 20 |
| Not audited | 0 | 0 |
| Dropped | 0 | 0 |
| Added by human | 0 | 0 |
| Final cases | 124 | 124 |
| Passed | 0 | 0 |
| Failed | 0 | 0 |
| Executed | 0 | 0 |
| Not run | 124 | 124 |
| Cases linked to a bug | 0 | 0 |
| Open markers | 5 | 5 |
```

Why the warnings are kept:
- **14 cases (C-103 to C-110, C-112, C-113, C-116, C-119, C-121, C-124):** the body holds the unquoted placeholder `<category id>`. That value is filled in setup from `GET /api/categories`, as `## 0` › Test data says. After filling, the body is valid JSON.
- **C-115 and C-120:** the body is not valid JSON on purpose. The closing `}` is left out, and that is what these cases test.

Checks against the rubric's Audit table:
- #27: all 24 cases have exactly one row; the workbook shows "Not audited 0" and no duplicates.
- #28: every Reason cites [API], [SRS], SEC-xx, a decision, [OWASP-API] or [RFC9110].
- #29: the corrections use only known fields and the workbook script ran without error. In the scratch workbook, C-119 and C-124 show Expected status `400` with the bold removed, and the Flag, Target and Preconditions corrections of C-101 and C-107 are applied.
- #31: the decisions used are §3 C-091, C-096, C-101; §3 C-107, C-108; §4 C-119, C-124; §4 C-121..C-123.

The "Open markers 5" in the workbook count all 124 pool C cases. They are probably C-066..C-070, which keep §1.1 Q6 on purpose; none of my 24 rows has an open `[NEEDS_CONFIRMATION]`.

### 4. Markers raised
None. After the corrections, my cases still carry only these `[ASSUMPTION]`s, which were already there:
- the `## 0` status codes (401 on C-101; 403 on C-102; 400 on C-113 to C-124, with 404 as the alternative on C-113 and C-114);
- the §1.1 Q2 read-back field names;
- the [OWASP-API] API3 field names on C-109, C-110 and C-111.

### 5. Not verified
- Not verified: the JWT row of `code-facts.md` cited in C-101's Preconditions – the brief forbids opening that file, so it is cited as instructed.
- Not verified: lines 300–439 and 490–569 of `01_generation.md` (batches 1.3.b–1.3.e, the rest of 1.3.g and §2) and §5 (coverage) – none of my 24 cases is in those parts, and reading the whole file in one go was over the tool's size limit. Only C-036's and C-076's preconditions were grepped, to compare. The comparisons to earlier cases (C-036, C-007) rest on that grep and on the earlier audit rows.
- Not verified: [SLIDE] p. 24 and [RFC9110] §8.3, §15.5.4, §15.5.16 – they were not to be opened. The [SLIDE] wording is quoted from `## 0` of the generation file.

## Orchestrator review (orchestration-rules §7)

Written by the orchestrator after the run, not by the sub-agent.

| Item | Finding | Evidence | Action |
| --- | --- | --- | --- |
| Scope | 24 rows appended after C-100; generation file, counts and `## 2` unchanged by the sub-agent; one log file | `git diff --stat apis/pool-c` | None |
| Access | One grep across `apis/pool-*/02_audit.md` would have reached the other pools' audit files; the permission system refused it and nothing was read (sub-agent's report). Parts of the generation file outside the batch were not read (size limit) | Report §1, §5 | Noted |
| Self-check | Re-run by the orchestrator: C-101..C-124 0 errors; the whole pool with every correction applied (no `--partial`): 124 cases, 0 errors, 0 blocked, 98 warnings; 124 audit rows, in order, no duplicate | `check_cases.py apis/pool-c …`; row count | None |
| Meaning | 16 VALID, 8 INCOMPLETE, all from the decisions of 09/12/2026 (C-101, C-107, C-108, C-119, C-121..C-124) | Audit rows | None |
| Counts | Top of the audit file updated by the orchestrator: 104 VALID, 0 INVALID, 20 INCOMPLETE (proposed) | `02_audit.md` header table | Updated |
