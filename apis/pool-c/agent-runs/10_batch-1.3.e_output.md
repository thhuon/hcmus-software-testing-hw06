# Sub-agent run – pool C, Generate sub-step 3, batch 1.3.e

Brief: [10_batch-1.3.e_brief.md](10_batch-1.3.e_brief.md). Model: claude-opus-5-5. Started 00:21 09/12/2026, finished 00:23 09/12/2026 (from the sub-agent transcript).
Written by `extract_subagent_run.py`: the commands and the report are copied from the transcript, not retyped.

## Tool calls of the sub-agent

1. `Bash: grep -n "^#" skills/shared-rules.md && grep -n "^#\|Core rules" skills/api-test-design/SKILL.md && grep -n "^#" skills/api-test-design/review-rubric.md skills/SOURCES.md && grep -n "^#" apis/pool-c/01`
2. `Bash: sed -n 1,32p skills/shared-rules.md && echo ---- && sed -n 96,140p skills/shared-rules.md`
3. `Bash: sed -n 44,57p skills/api-test-design/SKILL.md && echo ---- && sed -n 89,143p skills/api-test-design/SKILL.md && echo ---- && sed -n 174,181p skills/api-test-design/SKILL.md && echo ---- && sed -n 244,`
4. `Bash: sed -n 94,110p skills/api-test-design/review-rubric.md && echo ---- && sed -n 29,80p skills/SOURCES.md`
5. `Bash: sed -n 1,260p apis/pool-c/01_generation.md`
6. `Read: /home/hg/.claude/projects/-home-hg-source-software-testing/87a5de8a-ca6c-478c-b71d-78bfc51e9117/tool-results/bz117z6jb.txt`
7. `Bash: sed -n 260,440p apis/pool-c/01_generation.md`
8. `Bash: sed -n '/^## 2. Spec gaps/,$p' apis/pool-c/02_audit.md`
9. `Read: /home/hg/.claude/projects/-home-hg-source-software-testing/87a5de8a-ca6c-478c-b71d-78bfc51e9117/tool-results/bt2kc2ymh.txt`
10. `Bash: sed -n '82p;85p;87,99p;103p' eshop-sut/api_specification.md | cat -A | cut -c1-160 | sed 's/\$$//' ; echo ----; sed -n '76p;177,179p;193,198p' eshop-sut/README.md`
11. `Bash: mkdir -p /tmp/claude-1000/s/535116457231/scratchpad && cat > /tmp/claude-1000/s/535116457231/scratchpad/gen_1_3_e.py <<'EOF'`
12. `Bash: sed -i 's/^| PUT body – POST 'price' – Positive whole number | C-036, C-041, C-054, C-055, C-056, C-057 |$/| PUT body – POST 'price' – Positive whole number | C-036, C-041 |/' apis/pool-c/01_generatio`
13. `Bash: TS=$(date +%Y%m%d-%H%M) && python3 skills/api-test-design/scripts/check_cases.py apis/pool-c --spec eshop-sut/api_specification.md --generated-only --partial --ids C-046..C-057 --out apis/pool-c/check`
14. `Bash: grep -E "^\| C-04[67] |^\| C-054 " apis/pool-c/01_generation.md`

## Final report (verbatim)

---

I wrote batch 1.3.e: 12 cases, C-046..C-057. The first check run had 0 errors, so no fix round was needed. That run left 9 warnings, all from the same body placeholder, and I kept them with the reason below. Nothing was committed.

## 1. Files opened
- `skills/shared-rules.md` (§1 and §3)
- `skills/api-test-design/SKILL.md` (Core rules, Case format (fixed), Batches, Domain cases, Self-verification before review)
- `skills/api-test-design/review-rubric.md` (Self-verification checklist)
- `skills/SOURCES.md` (Source of truth by kind of fact)
- `apis/pool-c/01_generation.md` (header, `## 0`, §1.1, §1.2, batches 1.3.a–1.3.d)
- `apis/pool-c/02_audit.md` (§2 Spec gaps)
- `eshop-sut/api_specification.md` (lines 82, 85, 87–99, 103) and `eshop-sut/README.md` (lines 76, 177–179, 193–198), opened only to check citations. All cited lines match.
- `CLAUDE.md`, loaded automatically. I used only its "Source of truth" section.

Files written:
- The new subsection `#### 1.3.e PUT /api/products/:id – price, category_id` in `/home/hg/source/software-testing/week06/apis/pool-c/01_generation.md`. It sits at lines 401–438, after 1.3.d and before `## 2. State transitions`. No other part of the file changed.
- The log `/home/hg/source/software-testing/week06/apis/pool-c/checks/10_1.3.e_20261209-0022.md`.
- A helper script in the scratchpad that built the rows: `/tmp/claude-1000/s/535116457231/scratchpad/gen_1_3_e.py`. It is not a project file.

## 2. Cases written
**C-046..C-057, 12 cases** (the batch limit is 15). Every in-scope class is covered, so no classes are left over.
- **`price` cases:**
  - C-046: `price` = 1, Happy path, Boundary value.
  - C-047: `price` = 0, rejected, Boundary value.
  - C-048: negative.
  - C-049: 0.5, Happy path.
  - C-050: `null`.
  - C-051: `""`.
  - C-052: `"abc"`.
  - C-053: `"100000"`.
- **`category_id` cases:**
  - C-054: not in the list.
  - C-055: `null`.
  - C-056: `""`.
  - C-057: the numeric string `"<category id>"`.
- **Valid classes without a new case:**
  - "Positive whole number" points to C-036 and C-041. Those are earlier PUT success cases that send 100000 and read it back, the same way 1.3.b pointed to C-001. I did this so there are no duplicates.
  - "Id in the category list" points to C-036, C-046 and C-049.
- **Read-back:** success cases read back all five fields with `GET /api/products/:id`. Rejection cases assert `no internal detail` and that the setup product keeps its name, as in 1.3.d.

## 3. Self-verification (raw output)
Only one run was made, so it is also the last run:

```bash
python3 skills/api-test-design/scripts/check_cases.py apis/pool-c --spec eshop-sut/api_specification.md --generated-only --partial --ids C-046..C-057 --out apis/pool-c/checks/10_1.3.e_20261209-0022.md
```
- Log: `apis/pool-c/checks/10_1.3.e_20261209-0022.md`
- Exit code: 0

Cases checked: 12 · errors: 0 · blocked errors: 0 · warnings: 9

## Errors

None.

## Blocked errors (for the human)

None.

## Warnings

| Where | Problem |
| --- | --- |
| C-046 | the body is not valid JSON |
| C-047 | the body is not valid JSON |
| C-048 | the body is not valid JSON |
| C-049 | the body is not valid JSON |
| C-050 | the body is not valid JSON |
| C-051 | the body is not valid JSON |
| C-052 | the body is not valid JSON |
| C-053 | the body is not valid JSON |
| C-054 | the body is not valid JSON |

**Why all 9 warnings were kept:**
- The warnings come from the unquoted placeholders `"category_id": <category id>` (C-046..C-053) and `"category_id": <largest category id + 1000>` (C-054).
- `## 0` makes the default valid body use `<category id>` as a JSON number, and the brief says to keep it as written.
- Putting quotes around it would turn the value into a different class: the numeric string, which is what C-057 tests.
- The number is filled in at run time from `GET /api/categories`, so the body becomes valid JSON then.
- C-055..C-057 have no warning because their `category_id` is `null`, `""` or a quoted string.

**Reading checklist (rubric rows 1–10) for every case:** no item failed, so nothing was fixed.

One weakness to report:
- In C-046, C-049 and the earlier C-036, the PUT sends the same `<category id>` the setup product already has, because `## 0` defines only the first category id. The `category_id` read-back in those cases therefore cannot show whether the category was actually updated.
- The `price`, `name` and `description` read-backs do differ from the setup values, so they do show the update.
- I did not invent a second category id to fix this. The orchestrator or the audit may want to add a "second category" placeholder to `## 0`.

## 4. Markers raised
I raised no new markers. Every case carries only the standing `## 0` flags, which rest on decisions already accepted:
- **C-046 and C-049:** `[ASSUMPTION] read-back field names … (§1.1 Q2)`.
- **C-047, C-048 and C-050..C-053, C-055..C-057:** `[ASSUMPTION] 400 – based on [SLIDE] p. 24 "malformed / invalid input"`, plus the read-back flag.
- **C-054:** `[ASSUMPTION] 400 – based on [SLIDE] p. 24 "invalid input"`, plus the read-back flag.

## 5. Not verified
- Not verified: that the cases run against the system – a design step only; I sent no request.
- Not verified: whether batches 1.3.b and 1.3.d got the same "body is not valid JSON" warning in their own logs – I was told not to open other check logs. Their bodies use the same `<category id>` placeholder.

## Orchestrator review (orchestration-rules §7)

Written by the orchestrator after the run, not by the sub-agent.

| Item | Finding | Evidence | Action |
| --- | --- | --- | --- |
| Scope | Only the new subsection 1.3.e added after 1.3.d; one log file | `git diff -U0`; `git status` | None |
| Access | Only permitted files opened | Tool calls | None |
| Self-check | Re-run by the orchestrator on C-046..C-057: 12 cases, 0 errors, 0 blocked, 9 warnings (unquoted `<category id>`) – same as the log | `check_cases.py … --ids C-046..C-057` | None |
| Meaning | Every POST `price` / `category_id` class except "Missing" is on PUT, with the 0 / 1 boundary; rejections keep the setup name | §1.3.e rows | None |
| Coverage hole (reported by the sub-agent) | No PUT case changes the category: every PUT sends the same `<category id>` the setup product has, because `## 0` defines one category id only; the `category_id` read-back cannot show an update | C-036, C-046, C-049 | Listed for the student as a coverage hint (audit correction or an added case); `## 0` is not changed after its cases are committed |
