# Sub-agent run – pool A, Generate sub-step 3, batch 1.3.a

Brief: [03_batch-1.3.a_brief.md](03_batch-1.3.a_brief.md). Model: claude-opus-5-5. Started 09:47 08/12/2026, finished 09:48 08/12/2026 (from the sub-agent transcript).
Written by `extract_subagent_run.py`: the commands and the report are copied from the transcript, not retyped.

## Tool calls of the sub-agent

1. `Bash: grep -n '^#' skills/shared-rules.md && grep -n '^#\|Core rules' skills/api-test-design/SKILL.md && grep -n '^#' skills/api-test-design/review-rubric.md skills/SOURCES.md && grep -n '^#' apis/pool-a/01`
2. `Bash: sed -n 5,32p skills/shared-rules.md && echo ---- && sed -n 114,140p skills/shared-rules.md && echo ---- && sed -n 44,57p skills/api-test-design/SKILL.md && echo ---- && sed -n 89,143p skills/api-test-`
3. `Bash: sed -n 94,110p skills/api-test-design/review-rubric.md && echo ---- && sed -n 29,80p skills/SOURCES.md && echo ---- && grep -n 'Source of truth' CLAUDE.md`
4. `Bash: sed -n 1,260p apis/pool-a/01_generation.md`
5. `Bash: sed -n 19,200p apis/pool-a/02_audit.md`
6. `Bash: sed -n 17,135p apis/pool-a/01_generation.md`
7. `Bash: sed -n 133,260p apis/pool-a/01_generation.md`
8. `Bash: sed -n 9,54p eshop-sut/api_specification.md | cat -n | sed 's/^ *\([0-9]*\)/\1+8/' | head -50; echo ----; sed -n 30,60p eshop-sut/README.md | nl -v30 -ba`
9. `Bash: cat > /tmp/claude-1000/s/511220597062/scratchpad/batch.md <<'EOF'`
10. `Bash: TS=$(date +%Y%m%d-%H%M) && python3 skills/api-test-design/scripts/check_cases.py apis/pool-a --spec eshop-sut/api_specification.md --generated-only --partial --ids A-001..A-011 --out apis/pool-a/check`
11. `Bash: python3 - <<'PY'`
12. `Bash: grep -n '^#### 1.3\|^## 2\|^### 1.3' apis/pool-a/01_generation.md && grep -c '<endpoint>' apis/pool-a/01_generation.md; ls apis/pool-a/checks/`

## Final report (verbatim)

---

## Report: batch 1.3.a (POST /api/forgot-password)

### 1. Files I opened
- `skills/shared-rules.md`: section 1 and the "Loop limit" section of section 3
- `skills/api-test-design/SKILL.md`: Core rules, Case format (fixed), Batches, Domain cases, Self-verification before review
- `skills/api-test-design/review-rubric.md`: Self-verification checklist
- `skills/SOURCES.md`: Source of truth by kind of fact
- `apis/pool-a/01_generation.md`: header, §0, §1.1, §1.2 and the §1.3 placeholder. No earlier 1.3.x batch existed.
- `apis/pool-a/02_audit.md`: §2 Spec gaps
- `eshop-sut/api_specification.md` l. 9–54 and `eshop-sut/README.md` l. 30–60, only to check citations
- `CLAUDE.md` was loaded automatically. I used only its "Source of truth" section.

I did not open the backend code, `code-facts.md`, `spec/`, `bugs/`, other `apis/` folders, or the checker script's source.

### 2. Cases written
- **IDs:** A-001..A-011, **11 cases**. All 14 classes are covered, so nothing is left for a later batch.
- **Where:** the placeholder `#### 1.3.a <endpoint> – <inputs of this batch>` was replaced by `#### 1.3.a POST /api/forgot-password – body encoding, email, account, earlier OTP` (line 212, just before `## 2. State transitions`). No other part of the file changed.
- **Valid cases:** A-001 is the happy path covering the 4 valid classes. A-011 is the second request while an unused OTP exists. Both expect 200, `message`, `resetToken matches ^[0-9]{6}$`, and a read-back login with `Init123!`.
- **Invalid cases (400):** A-002 no body, A-003 malformed JSON, A-004 JSON array, A-005 `email` missing, A-006 `null`, A-007 number, A-008 empty string, A-009 no `@`.
- **Unregistered e-mail:** A-010 expects 404.
- **Technique:** all cases are `Domain partition`, because §1.2 has no boundary rows for this endpoint.
- **Check table:** 14 rows, one per §1.2 class.

### 3. Self-verification (raw output)
**Run 1**
- Command: `python3 skills/api-test-design/scripts/check_cases.py apis/pool-a --spec eshop-sut/api_specification.md --generated-only --partial --ids A-001..A-011 --out apis/pool-a/checks/03_1.3.a_20261208-0948.md`
- Log: `/home/hg/source/software-testing/week06/apis/pool-a/checks/03_1.3.a_20261208-0948.md`
- Exit code: 1
- Result: 1 error. A-001 "mentions an assumption or a spec gap but has no marker in Flag". Its Source cited "02_audit.md §2 … assumption 14".
- Fix round 1: assumption 14 is already decided by the student, so it is now a sourced fact. I changed the citation to `02_audit.md §2 Q12 and row 14 (demo environment: OTP read from `resetToken`, decided by the student on 08/12/2026)`.

**Run 2 (final)**
- Same command with `--out apis/pool-a/checks/03_1.3.a_20261208-0948b.md`. The `b` suffix is there because the run fell in the same minute as run 1.
- Log: `/home/hg/source/software-testing/week06/apis/pool-a/checks/03_1.3.a_20261208-0948b.md`
- Exit code: 0

Verbatim from the final log:

```
Cases checked: 11 · errors: 0 · blocked errors: 0 · warnings: 0

## Errors

None.

## Blocked errors (for the human)

None.

## Warnings

None.
```

- **Warnings kept:** none. The script did not warn on A-003's deliberately malformed body. Its Target still says "not valid JSON on purpose".
- **Reading checklist (items 1–10), checked for every case:**
  - The only failure was the item 10 (marker) issue above, which the script also caught. It is fixed.
  - Every 400/404 case has exactly one fault and carries the §0 Flag.
  - The 200 cases rest on [API] §1.3 l. 42, so they need no marker.
  - The two state-changing cases name the shared data they change (an OTP issued for user1).
  - Every citation was checked against the cited lines.
- One fix round was used, out of the two allowed.

### 4. Markers raised
No new markers. The batch carries only the `[ASSUMPTION]` status codes that §0 sets (decision 1, for the student's audit):
- `[ASSUMPTION] 400 – based on [SLIDE] p. 24 "malformed / invalid input"`: A-002 to A-009. Question for the audit: is 400 the right code for these input errors?
- `[ASSUMPTION] 404 – based on [SLIDE] p. 24 "resource does not exist"; decision Q4`: A-010. Question for the audit: is 404 the right code for an unregistered e-mail?

### 5. Not verified
- Not verified: whether A-002 and A-003 reach the server's JSON parser – [API] names no `Content-Type` header, so the cases send none (core rule: no headers the spec does not mention). The automation step must decide how these two bodies are sent.
- Not verified: case order – A-001 must run first after user1's registration ("no OTP issued before"), and A-011 needs an earlier unused OTP for user1, for example from A-001. This is written in Preconditions; the execution order is not checked here.

Nothing was committed. The only files changed are `apis/pool-a/01_generation.md` and the two log files above.
