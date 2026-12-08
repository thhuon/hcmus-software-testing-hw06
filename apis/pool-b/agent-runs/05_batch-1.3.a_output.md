# Sub-agent run – pool B, Generate sub-step 3, batch 1.3.a

Brief: [05_batch-1.3.a_brief.md](05_batch-1.3.a_brief.md). Model: claude-opus-5-5. Started 00:09 09/12/2026, finished 00:10 09/12/2026 (from the sub-agent transcript).
Written by `extract_subagent_run.py`: the commands and the report are copied from the transcript, not retyped.

## Tool calls of the sub-agent

1. `Bash: grep -n '^#' skills/shared-rules.md && grep -n '^#\|Core rules' skills/api-test-design/SKILL.md && grep -n '^#' skills/api-test-design/review-rubric.md skills/SOURCES.md apis/pool-b/01_generation.md a`
2. `Bash: sed -n 1,32p skills/shared-rules.md && echo ---- && sed -n 96,140p skills/shared-rules.md`
3. `Bash: sed -n 44,57p skills/api-test-design/SKILL.md && echo ---- && sed -n 89,143p skills/api-test-design/SKILL.md && echo ---- && sed -n 174,181p skills/api-test-design/SKILL.md && echo ---- && sed -n 244,`
4. `Bash: sed -n 94,110p skills/api-test-design/review-rubric.md && echo ---- && sed -n 29,80p skills/SOURCES.md`
5. `Bash: sed -n 1,220p apis/pool-b/01_generation.md`
6. `Bash: sed -n '/^## 2. Spec gaps/,$p' apis/pool-b/02_audit.md`
7. `Read: /home/hg/.claude/projects/-home-hg-source-software-testing/87a5de8a-ca6c-478c-b71d-78bfc51e9117/tool-results/b0oc1nqtr.txt`
8. `Bash: sed -n 110,145p eshop-sut/api_specification.md && echo ---- && sed -n 100,110p eshop-sut/README.md && sed -n 143,147p eshop-sut/README.md && sed -n 95,100p eshop-sut/README.md`
9. `Bash: grep -n 'FR-08\|tự tính lại\|giỏ hàng được xóa\|đã đăng nhập\|FR-10\|pending' eshop-sut/README.md | head -20; grep -n 'checkout\|total_amount\|shipping_address\|Body (JSON)' eshop-sut/api_specificatio`
10. `Bash: cat > /tmp/claude-1000/s/535116457231/scratchpad/gen_b13a.py <<'PY'`

## Final report (verbatim)

---

## Report: batch 1.3.a, pool B (`POST /api/checkout`: body format, `total_amount`, `shipping_address`)

The batch is written as 13 cases, B-001 to B-013. The project's check script ran once and returned exit code 0 with 0 errors and 7 warnings. Each warning has a reason below, so no fix round was needed. Nothing was committed.

### 1. Files opened
- `skills/shared-rules.md`: §1 and §3 (the loop-limit section)
- `skills/api-test-design/SKILL.md`: Core rules, Case format (fixed), Batches, Domain cases, Self-verification before review
- `skills/api-test-design/review-rubric.md`: Self-verification checklist
- `skills/SOURCES.md`: Source of truth by kind of fact
- `apis/pool-b/01_generation.md`: header, `## 0`, §1.1, §1.2 and the 1.3.a placeholder. No batch had been written yet.
- `apis/pool-b/02_audit.md`: §2 Spec gaps
- `eshop-sut/api_specification.md`, lines 110–145 and a grep for line numbers; `eshop-sut/README.md`, FR-07, FR-08 and FR-10 lines and a grep. Both were opened only to check citations.
- `CLAUDE.md` was loaded automatically; only its "Source of truth" section was used.
- `check_cases.py --help` was run to see how the script is used. Its code was not opened.

### 2. Cases written
- **IDs:** B-001..B-013, 13 cases, all `Domain partition`. They are in `/home/hg/source/software-testing/week06/apis/pool-b/01_generation.md` § `#### 1.3.a POST /api/checkout – body format, total_amount, shipping_address`. The placeholder subsection was replaced; no other part of the file was changed.
- **B-001:** the shared valid case: a JSON object, `total_amount` equal to `<cart total>`, and a non-empty `shipping_address`. Expected `2xx` plus the success read-backs from §0.
- **B-002..B-007:** one case for each ignored `total_amount` class: different (`1`), missing, `null`, `"abc"`, `0` and `-200000`. Each expects `2xx`, and its read-back checks that the stored total is still `<cart total>`.
- **B-008:** the body is not valid JSON (closing brace missing).
- **B-009..B-013:** `shipping_address` missing, `null`, `123`, `""` and `"   "`.
- **B-008..B-013:** each expects `400` with the §0 rejection read-backs and the flag `[ASSUMPTION] 400 – based on [SLIDE] p. 24 "malformed / invalid input"`.
- **Shared setup in every case:** a buyer token; the default cart of 2 × P1 (one row); setup calls and changed shared data are named in Preconditions.
- **Check table:** 15 rows, one for each class in scope.
- **Not in this batch:** the `shipping_address` SQL-metacharacter class (it belongs to the security sub-step, `02_audit.md` §2 (§1.2 Q5)) and the credential classes. No class in scope is left over.

### 3. Self-verification (raw output)
- **Run 1 (the only run):** `python3 skills/api-test-design/scripts/check_cases.py apis/pool-b --spec eshop-sut/api_specification.md --generated-only --partial --ids B-001..B-013 --out apis/pool-b/checks/05_1.3.a_20261209-0010.md`
- **Log:** `/home/hg/source/software-testing/week06/apis/pool-b/checks/05_1.3.a_20261209-0010.md`
- **Exit code:** 0

Cases checked: 13 · errors: 0 · blocked errors: 0 · warnings: 7

## Errors

None.

## Blocked errors (for the human)

None.

## Warnings

| Where | Problem |
| --- | --- |
| B-001 | the body is not valid JSON |
| B-008 | the body is not valid JSON |
| B-009 | the body is not valid JSON |
| B-010 | the body is not valid JSON |
| B-011 | the body is not valid JSON |
| B-012 | the body is not valid JSON |
| B-013 | the body is not valid JSON |

**Why each warning is kept:**
- **B-008:** the body is not valid JSON on purpose. That is the case's class, and its Target says so.
- **B-001, B-009..B-013:** the body holds the setup placeholder `<cart total>` unquoted. `## 0` (default valid body) and the brief require this form. Quoting it would turn the number into a string and change the case's class. Once the placeholder is filled in, each body is valid JSON.

**Reading check:** all 10 checklist items passed for every case, so nothing needed fixing.
- One fault per case: B-009 leaves the profile address not set, so only the missing field is wrong.
- Duplicates: the six ignored-`total_amount` cases are separate because the brief asks for one case per class (Q2).
- Citations: every line cited in [API] and [SRS] was opened and checked: §4.3 l. 130–136, FR-08 l. 107–108, FR-10 from l. 141.

### 4. Markers raised
- **B-008..B-013:** `[ASSUMPTION] 400 – based on [SLIDE] p. 24 "malformed / invalid input"`. This comes from the §0 mapping table and asks whether 400 is the right code for an invalid body or `shipping_address`. The student checks it at the audit.
- No `[NEEDS_CONFIRMATION]` or `[BLOCKED]` markers.

### 5. Not verified
- Not verified: the [SLIDE] p. 24 wording – the lecture PDF is not among the files I was allowed to open; I copied it from `## 0`.
- Not verified: the [OWASP-API] API8 citation for `no internal detail` – no file for that source was in scope; I copied it from `## 0`.

## Orchestrator review (orchestration-rules §7)

Written by the orchestrator after the run, not by the sub-agent.

| Item | Finding | Evidence | Action |
| --- | --- | --- | --- |
| Scope | Only the 1.3.a placeholder of `apis/pool-b/01_generation.md` replaced (heading + 13 cases + 15-row check table); one log file in `checks/` | `git diff -U0`; `git status` | None |
| Access | Only permitted files opened; `check_cases.py --help` run, its code not opened | Tool calls | None |
| Self-check | Re-run by the orchestrator on B-001..B-013: 13 cases, 0 errors, 0 blocked, 7 warnings – same as the log | `check_cases.py … --ids B-001..B-013` | None |
| Warnings | 6 of the 7 "body is not valid JSON" come from the unquoted `<cart total>` placeholder that `## 0` prescribes; B-008 is not valid JSON on purpose | Request data of B-001, B-008..B-013 | Kept (reasons in the report) |
| Meaning | Each ignored `total_amount` value has its own `2xx` case with the recomputed-total read-back; each `shipping_address` error is single-fault with the §0 rejection read-backs and the 400 marker; statuses, assertions and Sources match `## 0` (checked on B-002, B-009) | §1.3.a rows | None |
