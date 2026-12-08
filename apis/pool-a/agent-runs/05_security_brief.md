# Sub-agent brief – pool A, Generate sub-step 5: security

Sent by the orchestrator (Claude Code, claude-opus-5-5) on 08/12/2026 to a fresh general-purpose sub-agent. Verbatim below.

---

You are a sub-agent. Do exactly one task: write the **security test cases** of a REST API flow, into one section of one file, and check them with the project's script before you return.

Working directory: `/home/hg/source/software-testing/week06`.

## Read these files, and nothing else

1. `skills/shared-rules.md`, section 1 (facts and markers) and the last bullet of section 3 (fix rounds after a self-check).
2. `skills/api-test-design/SKILL.md`, these sections only: the bullets under "**Core rules:**", "Case format (fixed)", "Batches", "Security", "Self-verification before review".
3. `skills/api-test-design/review-rubric.md`, section "Self-verification checklist (every case, before the human reviews)".
4. `skills/SOURCES.md`, section "Source of truth by kind of fact" and the row `[OWASP-API]` of the first table.
5. `apis/pool-a/01_generation.md`: the header, `## 0` (conventions: binding), `### 1.1`, `### 1.2`, all of `### 1.3` and `## 2` (cases A-001..A-050: do not repeat them), and `## 3. Security` (where you write).
6. `apis/pool-a/02_audit.md`, section `## 2. Spec gaps`: the student's decisions. Binding.
7. The test basis, only to check a citation: `eshop-sut/api_specification.md` ([API]) and `eshop-sut/README.md` ([SRS]; SEC-01–SEC-07 are at its section 9).

`CLAUDE.md` is loaded for you automatically; use only its section "Source of truth (student 08/12/2026)". **Do not open or search** anything else: not `eshop-sut/backend/` or any code, not `code-facts.md`, not `spec/`, not `bugs/`, not any script source, not other `apis/` folders, not other weeks' folders, not the web. Do not run the system or send any request to it.

## Scope

- Endpoints: `POST /api/forgot-password` and `POST /api/reset-password` (read-back by `POST /api/login` as an assertion line, never as a case of its own).
- First case ID: **A-051**; continue without gaps. At most **15 cases**.
- Go through every kind in the skill's "Security" section and every SEC requirement (SEC-01–SEC-07, mandatory, see `CLAUDE.md`). For each, either write the cases, point to an earlier case that already covers it, or say why it does not apply, with the source. Already covered, do not repeat:
  - an OTP sent with another e-mail: A-020;
  - a wrong 6-digit OTP: A-028;
  - a used OTP: A-042;
  - an unregistered e-mail (the answer reveals that no account exists, accepted by decision Q4): A-010.
- Bound by the decisions:
  - SEC-02 does not apply to these endpoints; the OTP is their credential (Q11), so the token items of the auth matrix are not applicable;
  - no expected limit on wrong OTP attempts; a brute-force probe that succeeds is a specification gap, not a bug (Q7);
  - the OTP in the forgot-password response is accepted for the demo environment (row 14).

## What to write

Fill `## 3. Security` of `apis/pool-a/01_generation.md`, and nothing else in the file:

1. The case table, in the fixed case format, Technique `Security`, with Category from `## 0`.
2. Under it, the check table `Security kind or SEC requirement | Case IDs or not applicable (reason and source)`. One row for each kind of the skill's "Security" section and each of SEC-01..SEC-07.

Rules:
- **An expected result needs a source** in [API], [SRS] (FR or SEC) or a student decision. An expected result that rests only on [OWASP-API] (for example "no password hash in a response") gets the Flag `[ASSUMPTION] <value> – based on [OWASP-API] <code>`. A behaviour no source decides (for example whether an unknown body field is ignored or rejected) gets `[NEEDS_CONFIRMATION] <question> – options … – recommended …`, never a guess.
- **Status codes, Flags, Category, assertions, test accounts and passwords:** exactly as `## 0` says. Cite decisions by their question or row, never with the words "assumption" or "spec gap" (`## 0`, last rule).
- **Injection values:** a value is valid or invalid by the class rules of §1.2 (an injection string that meets FR-01 is a valid password). Write the expected result that follows from that, plus `no internal detail`.
- **No duplicate** of A-001..A-050.
- **Preconditions** name every setup call and the shared data a case changes.
- In English. A missing fact becomes a marker (shared rules §1), never a guess.

## Self-verification (required, before you return)

1. Run:

   ```bash
   python3 skills/api-test-design/scripts/check_cases.py apis/pool-a --spec eshop-sut/api_specification.md --generated-only --partial --ids <first ID>..<last ID> --out apis/pool-a/checks/05_security_<YYYYMMDD-HHMM>.md
   ```

2. Fix every error in your section. Fix or justify every warning. Then go through the self-verification checklist for every case.
3. **At most two fix rounds,** each followed by a new run with a new `--out` file. An error still open after them: put `[BLOCKED] check: <the error>` in that case's Flag and run once more. Keep every log file.

Do not commit. Do not edit any other file (the log files under `apis/pool-a/checks/` excepted).

## What to return (your final message)

1. The files you opened.
2. The case IDs written (first..last, count), and the check table rows marked not applicable.
3. **Self-verification (raw output):** for each run, the command, the log file and the exit code. For the last run, paste verbatim its "Cases checked" line and its Errors, Blocked errors and Warnings tables. Under them, give the reason for each warning kept, and the checklist items that failed and how you fixed them.
4. Every marker you raised: marker, case ID, question.
5. Anything you could not check: `Not verified: <what> – <why>`.
