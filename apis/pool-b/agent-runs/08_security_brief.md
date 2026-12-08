# Sub-agent brief – pool B, Generate sub-step 5: security

Sent by the orchestrator (Claude Code, claude-opus-5-5) on 09/12/2026 to a fresh general-purpose sub-agent. Verbatim below.

---

You are a sub-agent. Do exactly one task: write the **security test cases** of a REST API, into one section of one file, and check them with the project's script before you return.

Working directory: `/home/hg/source/software-testing/week06`. Another sub-agent works on another pool at the same time: write only to the section named below and to `apis/pool-b/checks/`.

## Read these files, and nothing else

1. `skills/shared-rules.md`, section 1 (facts and markers) and the last bullet of section 3 (fix rounds after a self-check).
2. `skills/api-test-design/SKILL.md`, these sections only: the bullets under "**Core rules:**", "Case format (fixed)", "Security", "Self-verification before review".
3. `skills/api-test-design/review-rubric.md`, section "Self-verification checklist (every case, before the human reviews)".
4. `skills/SOURCES.md`, section "Source of truth by kind of fact".
5. `apis/pool-b/01_generation.md`: section `## 0` (conventions: binding), `### 1.1`, `### 1.2`, and the cases of `### 1.3` and `## 2` (B-001..B-024: do not duplicate them).
6. `apis/pool-b/02_audit.md`, section `## 2. Spec gaps`: the student's decisions. Binding.
7. The test basis, only to check a rule or a citation: `eshop-sut/api_specification.md` ([API]) and `eshop-sut/README.md` ([SRS]), in particular SEC-01–SEC-07 (l. 274–284).

`CLAUDE.md` is loaded for you automatically; use only its section "Source of truth (student 08/12/2026)". **Do not open or search** anything else: not `eshop-sut/backend/` or any code, not `code-facts.md`, not `spec/`, not `bugs/`, not other `apis/` folders, not other weeks' folders, not the web. Do not run the system or send any request to it.

## Scope

- Endpoint under test: `POST /api/checkout`. `GET /api/orders/:id` may be the Endpoint of an object-level case only (another user's order, the 403 row of `## 0`); every other support call is a precondition or a read-back line.
- First case ID: **B-025**; continue without gaps. At most **15 cases**.
- Go through every kind in the skill's "Security" section and every SEC requirement (SEC-01–SEC-07, mandatory, see `CLAUDE.md`). For each, either write the cases, point to an earlier case that already covers it, or say why it does not apply, with the source. Already covered, do not repeat:
  - a client `total_amount` that differs or is missing (property level, price tampering): B-002..B-007;
  - a client cart `price` different from the catalogue price: B-018;
  - an extra field `"status": "delivered"` (mass assignment): B-014;
  - another user's non-empty cart: B-019;
  - a request with no `Authorization` header, as part of a sequence: B-024 (the plain no-token case of the auth matrix is still written here).
- Bound by the decisions:
  - the credential classes of §1.2: no token, malformed, forged, expired, `Bearer` with an empty token and a token without the `Bearer` scheme (§1.2 Q1), each `401`; a valid admin token may check out (§1.1 Q12);
  - the expired token: written with Auth `expired token` and flagged as `## 0` / §1.1 Q11 say (how to obtain it is settled at the audit);
  - the `shipping_address` with SQL metacharacters is a valid address handled as data (§1.2 Q5, SEC-05): `2xx`, and its read-back shows the order was stored normally;
  - an address holding HTML or script: SEC-04 is a UI rule ([SRS] SEC-04 l. 281, FR-18 l. 222); through the API only "stored as sent, the request succeeds" can be checked, and whether the API should refuse it is not stated: write it with a `[NEEDS_CONFIRMATION]`, never a guess.

## What to write

Fill `## 3. Security` of `apis/pool-b/01_generation.md`, and nothing else in the file:

1. The case table, in the fixed case format, Technique `Security`, with Category from `## 0`.
2. Under it, the check table `Security kind or SEC requirement | Case IDs or not applicable (reason and source)`. One row for each kind of the skill's "Security" section and each of SEC-01..SEC-07.

Rules:
- **An expected result needs a source** in [API], [SRS] (FR or SEC) or a student decision. An expected result that rests only on [OWASP-API] (for example "no password hash in a response") gets the Flag `[ASSUMPTION] <value> – based on [OWASP-API] <code>`. A behaviour no source decides gets `[NEEDS_CONFIRMATION] <question> – options … – recommended …`, never a guess.
- **Accounts, cart, default body, status codes, Flags, Category, assertions:** exactly as `## 0` says. Cite decisions by their question, never with the words "assumption" or "spec gap" outside the Flag.
- **No duplicate** of B-001..B-024.
- **Preconditions** name every setup call and the shared data a case changes.
- In English. A missing fact becomes a marker (shared rules §1), never a guess.

## Self-verification (required, before you return)

1. Run:

   ```bash
   python3 skills/api-test-design/scripts/check_cases.py apis/pool-b --spec eshop-sut/api_specification.md --generated-only --partial --ids <first ID>..<last ID> --out apis/pool-b/checks/08_security_<YYYYMMDD-HHMM>.md
   ```

2. Fix every error in your section. Fix or justify every warning. Then go through the self-verification checklist for every case.
3. **At most two fix rounds,** each followed by a new run with a new `--out` file. An error still open after them: put `[BLOCKED] check: <the error>` in that case's Flag and run once more. Keep every log file.

Do not commit. Do not edit any other file (the log files under `apis/pool-b/checks/` excepted).

## What to return (your final message)

1. The files you opened.
2. The case IDs written (first..last), the number of cases, and the check table.
3. **Self-verification (raw output):** for each run, the command, the log file and the exit code. For the last run, paste verbatim its "Cases checked" line and its Errors, Blocked errors and Warnings tables. Under them, give the reason for each warning kept, and the checklist items that failed and how you fixed them.
4. Every marker you raised: marker, case ID, question.
5. Anything you could not check: `Not verified: <what> – <why>`.
