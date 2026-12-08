# Sub-agent brief – pool C, Generate sub-step 5: security, part 3.a (auth matrix)

Sent by the orchestrator (Claude Code, claude-opus-5-5) on 09/12/2026 to a fresh general-purpose sub-agent. Verbatim below.

---

You are a sub-agent. Do exactly one task: write the **security test cases** of a REST API, into one section of one file, and check them with the project's script before you return.

Working directory: `/home/hg/source/software-testing/week06`. Another sub-agent works on another pool at the same time: write only to the section named below and to `apis/pool-c/checks/`.

## Read these files, and nothing else

1. `skills/shared-rules.md`, section 1 (facts and markers) and the last bullet of section 3 (fix rounds after a self-check).
2. `skills/api-test-design/SKILL.md`, these sections only: the bullets under "**Core rules:**", "Case format (fixed)", "Security", "Self-verification before review".
3. `skills/api-test-design/review-rubric.md`, section "Self-verification checklist (every case, before the human reviews)".
4. `skills/SOURCES.md`, section "Source of truth by kind of fact".
5. `apis/pool-c/01_generation.md`: section `## 0` (conventions: binding), `### 1.1`, `### 1.2`, and the cases of `### 1.3`, `## 2` and any part of `## 3` already written (do not duplicate them).
6. `apis/pool-c/02_audit.md`, section `## 2. Spec gaps`: the student's decisions. Binding.
7. The test basis, only to check a rule or a citation: `eshop-sut/api_specification.md` ([API]) and `eshop-sut/README.md` ([SRS]), in particular SEC-01–SEC-07 (l. 274–284).

`CLAUDE.md` is loaded for you automatically; use only its section "Source of truth (student 08/12/2026)". **Do not open or search** anything else: not `eshop-sut/backend/` or any code, not `code-facts.md`, not `spec/`, not `bugs/`, not other `apis/` folders, not other weeks' folders, not the web, not the earlier check logs, not the source of `check_cases.py` (run it, with `--help` if needed). Do not run the system or send any request to it.

## Scope

- Endpoints under test: `POST /api/products`, `PUT /api/products/:id`, `DELETE /api/products/:id`.
- This is **part 3.a: the auth matrix only** ([SRS] FR-12 l. 177–179, SEC-02 l. 279, SEC-03 l. 280). For **each** of the three endpoints, one case per credential class of §1.2 that is not valid: no token, malformed token, forged token (the non-admin token with `role` changed to `"admin"`, §1.1 Q23), expired token, valid non-admin token. Status per `## 0` (`401`, or `403` for the non-admin token); every other input valid (default valid body; for PUT and DELETE the id of a setup product); the rejection read-back of `## 0` shows that nothing was created, changed or deleted. The valid admin token is already covered by every success case: point to C-001, C-036, C-076.
- The expired token: written with Auth `expired token`, Flag `[NEEDS_CONFIRMATION] how to obtain an expired token – settled at the audit (§1.1 Q16)`.
- Write a sub-heading `### 3.a Auth matrix` at the top of `## 3. Security`, the case table under it, and its check table `Endpoint × credential class | Case ID`. Do not write the security check table of part 3.b.
- First case ID: **C-088**; continue without gaps. At most **15 cases**.

## What to write

Fill part 3.a of `## 3. Security` of `apis/pool-c/01_generation.md` (see Scope), and nothing else in the file. The case table is in the fixed case format, Technique `Security`, with Category from `## 0`.

Rules:
- **An expected result needs a source** in [API], [SRS] (FR or SEC) or a student decision. An expected result that rests only on [OWASP-API] (for example "no password hash in a response") gets the Flag `[ASSUMPTION] <value> – based on [OWASP-API] <code>`. A behaviour no source decides gets `[NEEDS_CONFIRMATION] <question> – options … – recommended …`, never a guess.
- **Accounts, test data, default body, status codes, Flags, Category, assertions:** exactly as `## 0` says, including the read-back Flag of §1.1 Q2. Cite decisions by their question, never with the words "assumption" or "spec gap" outside the Flag.
- **Read-back paths:** keep the placeholder (`?search=<name>`, `?search=<name2>`, `/api/products/:id`) with no space in the path (`## 0`, last bullets), and say in Target what it stands for.
- **No duplicate** of the earlier cases.
- **Preconditions** name every setup call and the shared data a case changes.
- In English. A missing fact becomes a marker (shared rules §1), never a guess.

## Self-verification (required, before you return)

1. Run:

   ```bash
   python3 skills/api-test-design/scripts/check_cases.py apis/pool-c --spec eshop-sut/api_specification.md --generated-only --partial --ids <first ID>..<last ID> --out apis/pool-c/checks/14_security-3a_<YYYYMMDD-HHMM>.md
   ```

2. Fix every error in your section. Fix or justify every warning. Then go through the self-verification checklist for every case.
3. **At most two fix rounds,** each followed by a new run with a new `--out` file. An error still open after them: put `[BLOCKED] check: <the error>` in that case's Flag and run once more. Keep every log file.

Do not commit. Do not edit any other file (the log files under `apis/pool-c/checks/` excepted).

## What to return (your final message)

1. The files you opened.
2. The case IDs written (first..last), the number of cases, and the check table.
3. **Self-verification (raw output):** for each run, the command, the log file and the exit code. For the last run, paste verbatim its "Cases checked" line and its Errors, Blocked errors and Warnings tables. Under them, give the reason for each warning kept, and the checklist items that failed and how you fixed them.
4. Every marker you raised: marker, case ID, question.
5. Anything you could not check: `Not verified: <what> – <why>`.
