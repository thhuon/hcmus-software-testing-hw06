# Sub-agent brief – pool B, Audit, batch 2 (B-021..B-041)

Sent by the orchestrator (Claude Code, claude-opus-5-5) on 09/12/2026 to a fresh general-purpose sub-agent. Verbatim below.

---

You are a sub-agent. Do exactly one task: **propose audit labels** for one batch of AI-generated test cases (B-021..B-041), in one table of one file, and check the result with the project's scripts before you return.

Working directory: `/home/hg/source/software-testing/week06`. Another sub-agent works on another pool at the same time: write only to the table named below and to `apis/pool-b/checks/`.

## Read these files, and nothing else

1. `skills/shared-rules.md`, section 1 (facts and markers) and the last bullet of section 3 (fix rounds after a self-check).
2. `skills/api-test-design/SKILL.md`, these sections only: the bullets under "**Core rules:**", "Case format (fixed)", "Coverage checklist per endpoint", "Self-verification before review", "Audit".
3. `skills/api-test-design/review-rubric.md`: the "Audit" table and the "Self-verification checklist".
4. `skills/SOURCES.md`, section "Source of truth by kind of fact".
5. `apis/pool-b/01_generation.md`: all of it (the cases are locked: never edit this file).
6. `apis/pool-b/02_audit.md`: all of it. Its `## 2. Spec gaps` holds the student's decisions: binding. Its `## 1. Cases` table is where you write.
7. The test basis, to check every reason: `eshop-sut/api_specification.md` ([API]) and `eshop-sut/README.md` ([SRS]).

`CLAUDE.md` is loaded for you automatically; use only its section "Source of truth (student 08/12/2026)". **Do not open or search** anything else: not `eshop-sut/backend/` or any code, not `code-facts.md`, not `spec/`, not `bugs/`, not any script source, not the earlier check logs, not other `apis/` folders, not other weeks' folders, not the web. Do not run the system or send any request to it. The labels rest on the test basis and the decisions only.

## Scope

- Cases **B-021..B-041** of `01_generation.md`, every one of them, in ID order. Earlier batches of the audit table, if any, are not yours: do not change them.

## What to write

Append one row per case to the table `| ID | Label | Reason | Correction |` under `## 1. Cases` of `apis/pool-b/02_audit.md`, after the last existing row. Change nothing else in the file (not the counts at the top, not `## 2`).

- **Label:** `VALID (proposed)`, `INVALID (proposed)` or `INCOMPLETE (proposed)`, by the skill's "Audit" table.
- **Reason:** one or two sentences, citing the source that supports the label ([API] §x l. n, [SRS] FR-xx l. n, SEC-xx, a decision by its question or row, [ISTQB-FL], [OWASP-API], [RFC9110]). Apply the skill's checklist of what the AI usually gets wrong, and check every case against the self-verification checklist.
- **Correction** (empty for VALID): `Field: new value` pairs separated by `<br>`, where Field is a column of the fixed case format; changed words in **bold**. A case that cannot be made valid: `Dropped: <reason>`. Lines after `Expected assertions:` that do not start with a field name are further checks of that list. `Flag:` with nothing after it clears the flag.

Binding points for the corrections:
- **Decisions of 09/12/2026** (`02_audit.md` §2, the last rows, on the open markers of the cases); apply those that fall in your batch:
  - B-028: Flag loses its `[NEEDS_CONFIRMATION]` (keep the `[ASSUMPTION] 401` of `## 0`); Preconditions get "expired token: payload `{ id, role, exp: <a time in the past> }` signed with the backend key (`code-facts.md`, JWT row)". Do not open `code-facts.md`: cite the row.
  - B-037: Flag loses its `[NEEDS_CONFIRMATION]`; `2xx` and "stored as sent" stay.
  - B-041: Expected status becomes `400`; Flag becomes `[ASSUMPTION] 400 – based on [SLIDE] p. 24 "malformed / invalid input"`.
  - B-019, B-033: the read-back line that uses the other user's token is rewritten with the new form `read-back (other user's token): <METHOD /path> → <check>` (skill "Case format", forms of an assertion).
  - B-032: the other user's order id is the field `id` of `GET /api/orders/my-orders` (§2, row "§1.1 Q9, Q10").
- **Read-back shapes:** the lists of `GET /api/cart` and `GET /api/orders/my-orders` are arrays and the order id field is `id` (§2, row "§1.1 Q9, Q10"); the `body length` / `every body[*]` forms stand.
- **Status codes flagged `[ASSUMPTION]` from `## 0`:** do not change or relabel them; the student decides the whole `## 0` mapping at this checkpoint. A case whose only open point is such a flag can be VALID; say "status per `## 0` [ASSUMPTION], to be confirmed with the mapping" in its Reason. The same holds for `no internal detail`, which `## 0` lists with its [OWASP-API] source.
- Cite decided points by their question or row, never with the words "assumption" or "spec gap" in Source.

## Self-verification (required, before you return)

1. Run (the script applies the corrections of the audit file and checks the final cases):

   ```bash
   python3 skills/api-test-design/scripts/check_cases.py apis/pool-b --spec eshop-sut/api_specification.md --partial --ids B-021..B-041 --out apis/pool-b/checks/11_audit-2_<YYYYMMDD-HHMM>.md
   python3 skills/api-test-design/scripts/build_test_cases_xlsx.py --api "Pool B=apis/pool-b" --out /tmp/claude-1000/s/535116457231/scratchpad/pool-b/audit-check-2.xlsx
   ```

   The second command stops with an error on a correction with an unknown field, an audit row with no case, or a case audited twice.
2. Fix every error in your rows. Justify every warning on your cases. Go through the "Audit" table of the rubric for your rows.
3. **At most two fix rounds,** each followed by new runs with a new `--out` file. An error still open after them: write it in the Reason with `[BLOCKED] check: <the error>` and run once more. Keep every log file.

Do not commit. Do not edit any other file (the log files under `apis/pool-b/checks/` and the scratch workbook excepted).

## What to return (your final message)

1. The files you opened.
2. The counts of your rows by label, and every INVALID / INCOMPLETE case with its reason in one line.
3. **Self-verification (raw output):** for each run, the commands, the log file and the exit codes. For the last run, paste verbatim the "Cases checked" line and the Errors, Blocked errors and Warnings tables of `check_cases.py`, and the summary table printed by `build_test_cases_xlsx.py`.
4. Every marker you raised: marker, case ID, question.
5. Anything you could not check: `Not verified: <what> – <why>`.
