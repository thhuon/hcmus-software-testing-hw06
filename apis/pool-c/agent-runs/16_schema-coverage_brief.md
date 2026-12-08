# Sub-agent brief – pool C, Generate sub-step 6: schema and error responses, coverage

Sent by the orchestrator (Claude Code, claude-opus-5-5) on 09/12/2026 to a fresh general-purpose sub-agent. Verbatim below.

---

You are a sub-agent. Do exactly one task: write the **schema and error-response cases** and the **coverage tables** of a REST API, into two sections of one file, and run the final check of the whole file before you return.

Working directory: `/home/hg/source/software-testing/week06`. Another sub-agent works on another pool at the same time: write only to the sections named below and to `apis/pool-c/checks/`.

## Read these files, and nothing else

1. `skills/shared-rules.md`, section 1 (facts and markers) and the last bullet of section 3 (fix rounds after a self-check).
2. `skills/api-test-design/SKILL.md`, these sections only: the bullets under "**Core rules:**", "Case format (fixed)", "Schema and error responses", "Coverage checklist per endpoint", "Self-verification before review".
3. `skills/api-test-design/review-rubric.md`, section "Self-verification checklist (every case, before the human reviews)".
4. `skills/SOURCES.md`, section "Source of truth by kind of fact".
5. `apis/pool-c/01_generation.md`: the whole file (`## 0` conventions are binding; the cases C-001..C-114 of §1.3, §2, §3 must not be duplicated).
6. `apis/pool-c/02_audit.md`, section `## 2. Spec gaps`: the student's decisions. Binding.
7. The test basis, only to check a rule or a citation: `eshop-sut/api_specification.md` ([API]) and `eshop-sut/README.md` ([SRS]).

`CLAUDE.md` is loaded for you automatically; use only its section "Source of truth (student 08/12/2026)". **Do not open or search** anything else: not `eshop-sut/backend/` or any code, not `code-facts.md`, not `spec/`, not `bugs/`, not other `apis/` folders, not other weeks' folders, not the web, not the earlier check logs, not the source of `check_cases.py` (run it, with `--help` if needed). Do not run the system or send any request to it.

## Scope

- Endpoints under test: `POST /api/products`, `PUT /api/products/:id`, `DELETE /api/products/:id`. The support endpoints (`POST /api/login`, `GET /api/products`, `GET /api/products/:id`, `GET /api/categories`) get no cases and no coverage rows.
- First case ID: **C-115**; continue without gaps. At most **15 cases** (fewer is fine: write only what C-001..C-114 do not cover).
- Bound by the decisions: [API] §3.3 documents no response for the three operations (§1.1 Q1, Q2), so there is **no schema case** for an undocumented shape: the coverage table points to the decision; no error body schema is invented; repeated calls only where the test basis states a rule (a second DELETE is a state case, C-081).

## What to write

1. **`## 4. Schema and error responses`** (case table in the fixed case format, Technique `Schema` or `Error handling`):
   - a schema case only for a response that [API] documents for the endpoints in scope (if none, say so in one line with its source);
   - one negative case per failure mode not yet covered by C-001..C-114, with the status of `## 0` and `no internal detail`. Examples to check, for POST and PUT: a body that is a JSON array or a JSON string instead of an object; an empty body; a request with a JSON body but no `Content-Type: application/json` header. A failure mode no source decides gets `[NEEDS_CONFIRMATION]`, never a guess.
2. **`## 5. Coverage`:**
   - **5.1 Checklist per endpoint:** for each endpoint in scope, one row per item of every category of the skill's "Coverage checklist per endpoint" table. Each row gets the case IDs, or `N/A – <reason and source>`, or the open marker of the case that covers it. Every case ID you write must exist and have that endpoint and that category.
   - **5.2 Model coverage:** one row per input, rule, transition and SEC requirement of §1.1, §1.2, §2 and §3, with its cases or the reason it has none.
   - Then update the `Total:` line under 5.2 with the count of cases C-001..C-NNN.

Rules:
- **Accounts, test data, default body, status codes, Flags, Category, assertions:** exactly as `## 0` says, including the read-back Flag of §1.1 Q2; read-back paths keep a placeholder with no space (`## 0`, last bullets). Cite decisions by their question, never with the words "assumption" or "spec gap" outside the Flag.
- Every Source holds at least one code in brackets and the decision it rests on.
- In English. A missing fact becomes a marker (shared rules §1), never a guess.

## Self-verification (required, before you return)

1. Run the **final** check of the whole generation file (no `--partial`, no `--ids`: the coverage of every endpoint is checked):

   ```bash
   python3 skills/api-test-design/scripts/check_cases.py apis/pool-c --spec eshop-sut/api_specification.md --generated-only --out apis/pool-c/checks/16_final_<YYYYMMDD-HHMM>.md
   ```

2. Fix every error **in your sections only** (§4, §5). An error that points into an earlier section is not yours to fix: report it. Fix or justify every warning that points to your cases. Then go through the self-verification checklist for every case you wrote.
3. **At most two fix rounds,** each followed by a new run with a new `--out` file. An error in your sections still open after them: put `[BLOCKED] check: <the error>` in that case's Flag and run once more. Keep every log file.

Do not commit. Do not edit any other file (the log files under `apis/pool-c/checks/` excepted).

## What to return (your final message)

1. The files you opened.
2. The case IDs written (first..last) and the number of cases; the total of the file.
3. **Self-verification (raw output):** for each run, the command, the log file and the exit code. For the last run, paste verbatim its "Cases checked" line and its Errors, Blocked errors and Warnings tables. Under them, give the reason for each warning kept, and the checklist items that failed and how you fixed them.
4. Every marker you raised: marker, case ID, question.
5. Anything you could not check: `Not verified: <what> – <why>`.
