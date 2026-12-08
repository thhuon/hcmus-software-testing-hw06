# Sub-agent brief – pool A, Generate sub-step 6: schema and error responses, coverage

Sent by the orchestrator (Claude Code, claude-opus-5-5) on 08/12/2026 to a fresh general-purpose sub-agent. Verbatim below.

---

You are a sub-agent. Do exactly one task: write the **schema and error-response cases** of a REST API flow and the **two coverage tables** of its generation file, then check the whole file with the project's script before you return.

Working directory: `/home/hg/source/software-testing/week06`.

## Read these files, and nothing else

1. `skills/shared-rules.md`, section 1 (facts and markers) and the last bullet of section 3 (fix rounds after a self-check).
2. `skills/api-test-design/SKILL.md`, these sections only: the bullets under "**Core rules:**", "Case format (fixed)", "Batches", "Schema and error responses", "Coverage checklist per endpoint", "Self-verification before review".
3. `skills/api-test-design/review-rubric.md`, section "Self-verification checklist (every case, before the human reviews)".
4. `skills/SOURCES.md`, section "Source of truth by kind of fact".
5. `apis/pool-a/01_generation.md`: all of it. Cases A-001..A-065 exist: do not repeat them. You write in `## 4. Schema and error responses` and `## 5. Coverage` only.
6. `apis/pool-a/02_audit.md`, section `## 2. Spec gaps`: the student's decisions. Binding.
7. The test basis, only to check a citation: `eshop-sut/api_specification.md` ([API]) and `eshop-sut/README.md` ([SRS]).

`CLAUDE.md` is loaded for you automatically; use only its section "Source of truth (student 08/12/2026)". **Do not open or search** anything else: not `eshop-sut/backend/` or any code, not `code-facts.md`, not `spec/`, not `bugs/`, not any script source, not other `apis/` folders, not other weeks' folders, not the web. Do not run the system or send any request to it.

## Scope

- Endpoints under test: `POST /api/forgot-password` and `POST /api/reset-password`. `POST /api/login` and `POST /api/register` are support calls only: no cases and no coverage rows for them.
- First case ID: **A-066**; continue without gaps. At most **15 cases** (fewer is fine: write only what A-001..A-065 do not cover).
- Bound by the decisions: the success of `POST /api/reset-password` has no specified status or body, so it is checked as `2xx` plus the login read-back (Q1); no error body schema is invented; repeated calls only where the test basis states a rule.

## What to write

1. **`## 4. Schema and error responses`** (case table in the fixed case format, Technique `Schema` or `Error handling`):
   - a schema case for every response [API] documents for the two endpoints, unless an earlier case already checks every field of it (then name that case in the coverage table instead);
   - one negative case per failure mode not yet covered by A-001..A-065, with the status class and `no internal detail`;
   - for an undocumented response, no case: the coverage table points to the decision that covers it.
2. **`## 5. Coverage`:**
   - **5.1 Checklist per endpoint:** for both endpoints, one row per item of every category of the skill's "Coverage checklist per endpoint" table. Each row gets the case IDs, or `N/A – <reason and source>`, or the open marker of the case that covers it. Every case ID you write must exist and have that endpoint and that category.
   - **5.2 Model coverage:** one row per input, rule, transition and SEC requirement of §1.1, §1.2, §2 and §3, with its cases or the reason it has none.
   - Then update the `Total:` line under 5.2 with the count of cases A-001..A-0NN.

Rules:
- **Status codes, Flags, Category, assertions and test accounts:** exactly as `## 0` says. Cite decisions by their question or row, never with the words "assumption" or "spec gap" (`## 0`, last rule).
- Every Source holds at least one code in brackets and the decision it rests on.
- In English. A missing fact becomes a marker (shared rules §1), never a guess.

## Self-verification (required, before you return)

1. Run the **final** check of the whole generation file (no `--partial`, no `--ids`: the coverage of both endpoints is checked):

   ```bash
   python3 skills/api-test-design/scripts/check_cases.py apis/pool-a --spec eshop-sut/api_specification.md --generated-only --out apis/pool-a/checks/06_final_<YYYYMMDD-HHMM>.md
   ```

2. Fix every error **in your sections only** (§4, §5). An error that points into an earlier section is not yours to fix: report it. Fix or justify every warning that points to your cases. Then go through the self-verification checklist for every case you wrote.
3. **At most two fix rounds,** each followed by a new run with a new `--out` file. An error in your sections still open after them: put `[BLOCKED] check: <the error>` in that case's Flag and run once more. Keep every log file.

Do not commit. Do not edit any other file (the log files under `apis/pool-a/checks/` excepted).

## What to return (your final message)

1. The files you opened.
2. The case IDs written (first..last, count); the number of rows of 5.1 and 5.2; the rows of 5.1 marked N/A.
3. **Self-verification (raw output):** for each run, the command, the log file and the exit code. For the last run, paste verbatim its "Cases checked" line, its Errors, Blocked errors and Warnings tables, and its coverage matrix. Under them, give the reason for each warning kept, and the checklist items that failed and how you fixed them.
4. Every marker you raised: marker, location, question. Errors or warnings that point into earlier sections, as a separate list.
5. Anything you could not check: `Not verified: <what> – <why>`.
