# Sub-agent run – pool C, Generate sub-step 6: schema and error responses, coverage

Brief: [16_schema-coverage_brief.md](16_schema-coverage_brief.md). Model: claude-opus-5-5. Started 00:43 09/12/2026, finished 00:50 09/12/2026 (from the sub-agent transcript).
Written by `extract_subagent_run.py`: the commands and the report are copied from the transcript, not retyped.

## Tool calls of the sub-agent

1. `Bash: grep -n '^#' skills/shared-rules.md && grep -n '^#\|^\*\*Core rules' skills/api-test-design/SKILL.md && grep -n '^#' skills/api-test-design/review-rubric.md skills/SOURCES.md && wc -l apis/pool-c/01_g`
2. `Bash: sed -n 5,32p skills/shared-rules.md && echo ------ && sed -n 96,140p skills/shared-rules.md`
3. `Bash: sed -n 44,57p skills/api-test-design/SKILL.md && echo ---- && sed -n 89,134p skills/api-test-design/SKILL.md && echo ---- && sed -n 209,286p skills/api-test-design/SKILL.md`
4. `Bash: sed -n 94,110p skills/api-test-design/review-rubric.md && echo ---- && sed -n '29,$p' skills/SOURCES.md | sed '/^## [^S]/q'`
5. `Read: /home/hg/source/software-testing/week06/apis/pool-c/01_generation.md`
6. `Bash: sed -n '/^## 2. Spec gaps/,/^## 3/p' apis/pool-c/02_audit.md`
7. `Bash: grep -n '^#' apis/pool-c/01_generation.md && sed -n '140,200p' apis/pool-c/01_generation.md | cut -c1-600`
8. `Bash: sed -n '200,264p' apis/pool-c/01_generation.md | cut -c1-500`
9. `Bash: python3 - <<'EOF'`
10. `Bash: grep -n -i 'valid JSON\|Content-Type\|array\|empty body' apis/pool-c/01_generation.md | cut -c1-300; echo ----; grep -n '^| C-016\|^| C-050 ' apis/pool-c/01_generation.md`
11. `Bash: sed -n '261,268p;297,302p;518,530p;566,580p;612,620p;648,672p' apis/pool-c/01_generation.md | cut -c1-900`
12. `Bash: sed -n '518,652p' apis/pool-c/01_generation.md | grep -v '^| C-' | cut -c1-700`
13. `Bash: wc -l eshop-sut/api_specification.md && sed -n '1,20p;78,110p' eshop-sut/api_specification.md; grep -n -i 'json\|content-type\|header' eshop-sut/api_specification.md | head -30; grep -n -i 'json\|cont`
14. `Bash: python3 skills/api-test-design/scripts/check_cases.py --help; sed -n 160,200p eshop-sut/README.md | grep -n 'FR-15\|19[0-9]' | head; sed -n 186,199p eshop-sut/README.md; sed -n 184,192p eshop-sut/api_`
15. `Bash: grep -n '^| C-001 \|^| C-036 \|^| C-076 \|^| C-081 ' apis/pool-c/01_generation.md | cut -c1-1500`
16. `Bash: mkdir -p /tmp/claude-1000/s/535116457231/scratchpad && cat > /tmp/claude-1000/s/535116457231/scratchpad/sec4.py <<'PYEOF'`
17. `Bash: cat > /tmp/claude-1000/s/535116457231/scratchpad/sec4_head.md <<'EOF'`
18. `Bash: cat > /tmp/claude-1000/s/535116457231/scratchpad/sec5.md <<'EOF'`
19. `Bash: python3 - <<'EOF'`
20. `Bash: S=/tmp/claude-1000/s/535116457231/scratchpad && sed -i 's/| C-001, C-008, C-010, C-012, C-015, C-026–C-028,/| C-001, C-008, C-010, C-011, C-012, C-015, C-026–C-028,/' $S/sec5.md && cp apis/pool-c/01_g`
21. `Bash: TS=$(date +%Y%m%d-%H%M) && python3 skills/api-test-design/scripts/check_cases.py apis/pool-c --spec eshop-sut/api_specification.md --generated-only --out apis/pool-c/checks/16_final_$TS.md > /tmp/clau`
22. `Bash: sed -n 19,116p /tmp/claude-1000/s/535116457231/scratchpad/run1.txt | cut -c1-260 | sort | uniq -c | sort -rn | head -40; echo ----; sed -n 19,116p /tmp/claude-1000/s/535116457231/scratchpad/run1.txt |`
23. `Bash: sed -n 19,116p /tmp/claude-1000/s/535116457231/scratchpad/run1.txt | awk -F'|' '{print $3}' | sort | uniq -c; sed -n 118,254p /tmp/claude-1000/s/535116457231/scratchpad/run1.txt | grep -E 'C-1(1[5-9]|`
24. `Bash: grep -n 'without a read-back' apis/pool-c/checks/16_final_20261209-0049.md; tail -3 apis/pool-c/checks/16_final_20261209-0049.md; ls apis/pool-c/checks/ | tail -3`
25. `Bash: sed -n '5,116p' apis/pool-c/checks/16_final_20261209-0049.md`

## Final report (verbatim)

---

## Pool C §4 and §5 written: C-115..C-124 (10 cases), final check 0 errors, exit 0

## 1. Files opened
- `skills/shared-rules.md` (§1, and §3 from "Improving the skills" to the end)
- `skills/api-test-design/SKILL.md`: Core rules, Case format (fixed), Schema and error responses, Coverage checklist per endpoint, Self-verification before review
- `skills/api-test-design/review-rubric.md`: Self-verification checklist
- `skills/SOURCES.md`: Source of truth by kind of fact
- `apis/pool-c/01_generation.md` (whole file; for the case rows I used a compact extract of the columns, plus full rows of C-001, C-016, C-036, C-050, C-076, C-081 and the assertions of C-011, C-082, C-084, C-085, C-109–C-111)
- `apis/pool-c/02_audit.md`: § "2. Spec gaps" only
- `eshop-sut/api_specification.md`: l. 1–20, l. 78–110 and l. 184–192, plus a grep for json / content-type / header
- `eshop-sut/README.md`: l. 186–199 (FR-14, FR-15), plus a grep for json / content-type / error
- `check_cases.py --help`, run only (source not opened)

## 2. Cases written
- **IDs:** C-115..C-124, 10 cases. All are `Validation & bad input` / `Error handling`, with the admin token.
- **POST /api/products:**
  - C-115: body is not valid JSON
  - C-116: body is a JSON array
  - C-117: body is a JSON string (double-encoded)
  - C-118: no body
  - C-119: `Content-Type: text/plain`
- **PUT /api/products/:id:** C-120 to C-124, the same five failure modes.
- **No schema case.** §4 says so in one line: [API] §3.3 l. 87–100 documents no response, and decisions §1.1 Q1 and Q2 apply. No error body schema was invented. No repeated-call case: the second DELETE is C-081.
- **DELETE** gets no body-format case, because it takes no body ([API] §3.3 l. 91).
- **§5.1:** 3 endpoints × 22 checklist items.
- **§5.2:** one row per input or class group, rule, side effect, §2 transition, §3 security kind and SEC-01–07.
- **Total line:** "Total: 124 cases, C-001..C-124 (target: ≥ 35, brief §6.1)". The file now holds 124 cases.
- Earlier sections were not changed (diff checked before the run). The header line "Cases generated | 0" was left alone because it belongs to the orchestrator.

## 3. Self-verification (raw output)
**Run 1, the only run.** No fix rounds were needed: 0 errors, and every warning is justified below.
- Command: `python3 skills/api-test-design/scripts/check_cases.py apis/pool-c --spec eshop-sut/api_specification.md --generated-only --out apis/pool-c/checks/16_final_20261209-0049.md`
- Log: `apis/pool-c/checks/16_final_20261209-0049.md`
- Exit code: 0

```
Cases checked: 124 · errors: 0 · blocked errors: 0 · warnings: 98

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
| C-051 | the body is not valid JSON |
| C-052 | the body is not valid JSON |
| C-053 | the body is not valid JSON |
| C-054 | the body is not valid JSON |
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
| C-071 | the body is not valid JSON |
| C-072 | the body is not valid JSON |
| C-073 | the body is not valid JSON |
| C-074 | the body is not valid JSON |
| C-075 | the body is not valid JSON |
| C-082 | the body is not valid JSON |
| C-083 | the body is not valid JSON |
| C-085 | the body is not valid JSON |
| C-086 | the body is not valid JSON |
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

**Warnings kept on my cases:**
- **C-115, C-120:** the body is invalid JSON on purpose. The missing closing `}` is the case's target, and `## 0` maps "not valid JSON" to 400.
- **C-116, C-119, C-121, C-124:** the unquoted `<category id>` placeholder of `## 0` (Test data). It becomes a number at run time. Every earlier case with a body gets the same warning.
- **C-117, C-122** get no warning because the placeholder sits inside the JSON string.

**Warnings not on my cases (C-001–C-113):** the same placeholder warning. C-007 also has "without a read-back", which is decision §1.2 Q4 (the POST with a 1-character name checks the status only). Not mine to fix.

**Reading check (rubric 1–10):** all ten items pass for C-115..C-124. Points I weighed:
- **Assertions:** C-118 asserts only `no internal detail` and has no read-back. No value is sent, so there is nothing to search for, and a rejected call changes no state. The Target says so.
- **Duplicates:**
  - C-116 and C-117 have the same expected result. I kept both as separate representatives: an array (a list of products) and a scalar string (double-encoding). The brief names both.
  - C-115 (syntax error) and C-118 (no body) are also separate failure modes.
- **Category and technique:** every case is `Validation & bad input` / `Error handling`.
- **Sources:**
  - [API] line numbers checked against the file: l. 81, 82, 85, 88–99, 103.
  - FR-15 l. 193–198 checked.
  - [RFC9110] §8.3 (Content-Type) and §15.5.16 (415) are cited from memory, not opened.

## 4. Markers raised (file › section › case)
- `[NEEDS_CONFIRMATION]` JSON body sent without `Content-Type: application/json`
  - Location: `01_generation.md` › §4 › C-119, C-124
  - Question: is it refused (4xx: 400 per [SLIDE] p. 24, or 415 per [RFC9110] §15.5.16) or parsed as JSON and accepted (2xx)?
  - Recommended: refused, 4xx. Expected status is written as `4xx`.
- `[NEEDS_CONFIRMATION]` PUT body that is not a JSON object (a JSON array, a JSON string, or no body)
  - Location: `01_generation.md` › §4 › C-121, C-122, C-123
  - Question: PUT has no required list (§1.1 Q6 is still open), so is such a body refused with 400 or accepted as an update with no fields (2xx, product unchanged)?
  - Recommended: refused with 400. The read-back (product unchanged) holds under both options.
- The usual `[ASSUMPTION] 400 – [SLIDE] p. 24` and the read-back Flag of §1.1 Q2 are on every case as `## 0` prescribes (C-118 has only the 400 one, as it has no read-back). These are not new questions.
- The POST cases C-116, C-117 and C-118 are not marked as open. Their 400 follows from [SRS] FR-15 l. 195–197: name, price and category_id are required and absent from a non-object or empty body. [API] §3.3 l. 91–99 documents one JSON object.

## 5. Not verified
- Not verified: how `check_cases.py` reads the "Not applicable / marker" column of §5.1. I did not open the script. The run reported no error, but several N/A cells name cases of another category on purpose (for example C-035, C-065, C-103, C-011, C-085, C-021, marked "Happy path" or "Validation & bad input").
- Not verified: the [SLIDE] p. 24 wording and the [RFC9110] section numbers. Neither file was opened (out of the allowed list). The slide wording is copied from `## 0`.

## Orchestrator review (orchestration-rules §7)

Written by the orchestrator after the run, not by the sub-agent.

| Item | Finding | Evidence | Action |
| --- | --- | --- | --- |
| Scope | Only §4 (no-schema line, 10 cases) and §5 (5.1, 5.2, `Total:` line) changed; one log file | `git diff -U0` (hunks in §4 and §5 only) | None |
| Access | Only permitted files opened; the checker run, its source not opened | Tool calls | None |
| Final check | Re-run by the orchestrator without `--partial`: 124 cases, 0 errors, 0 blocked, 98 warnings – same as the log; every coverage category of the three endpoints has a case or an N/A row | `check_cases.py apis/pool-c … --generated-only` | None |
| Warnings | All "body is not valid JSON" from the unquoted `<category id>` of `## 0`, except C-115 / C-120 (not valid JSON on purpose); C-007 without read-back by §1.2 Q4 | Log | Kept |
| Meaning | No schema case: [API] §3.3 documents no response (§1.1 Q1, Q2); five body-format failure modes for POST and PUT; DELETE takes no body | §4 | None |
| New markers | C-119 / C-124 (JSON without `Content-Type`), C-121..C-123 (PUT body not an object, tied to the open §1.1 Q6) | Flags | Raised with the student |
| Header | "Cases generated" and "Open markers" updated by the orchestrator: 124 cases; 7 open `[NEEDS_CONFIRMATION]` questions plus §1.1 Q6; `[ASSUMPTION]` in 123 cases | Header rows | Updated |
