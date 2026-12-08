# Sub-agent brief – pool A, Review the requests

Sent by the orchestrator (Claude Code, claude-opus-5-5) on 08/12/2026 to a fresh general-purpose sub-agent. Verbatim below.

---

You are a sub-agent. Do exactly one task: **review the Postman requests of pool A** against their final test cases and the skill's review checklist, and write the findings into one new file. You review; you do not change the collection, and you do not run anything.

Working directory: `/home/hg/source/software-testing/week06`.

## Read these files, and nothing else

1. `skills/shared-rules.md`, section 1 (facts and markers).
2. `skills/api-test-automation/SKILL.md`: the bullets under "**Core rules:**", "Requests of one API", "From the case format to a request", "Review the requests".
3. `skills/api-test-automation/review-rubric.md`: the tables "Requests of one API" and "Review the requests".
4. `postman/COLLECTION_DESIGN.md` (all of it: the decisions, the change of 08/12/2026 on the OTP precondition, the pre-run results).
5. `postman/HW06_EShop_API.postman_collection.json` and the data files `postman/data/fr03_forgot_rejections.json`, `postman/data/fr03_reset_rejections.json`. Read the collection with a script of your own (outside the project, for example in `/tmp/claude-1000/s/511220597062/scratchpad/`); it is too long to read by eye.
6. The final cases: `apis/pool-a/01_generation.md` (`## 0` and the case tables), `apis/pool-a/02_audit.md` (the corrections and the decisions), `apis/pool-a/03_extension.md`. A case's final form is the generated case with its audit correction applied, or the added case.
7. The `results.md` and `README.md` of the dev runs, only to see which checks already ran: `evidence/runs/20261208-1222_dev-pool-a-R1-folder2-rerun/`, `20261208-1137_dev-pool-a-R1-folder10/`, `20261208-1224_dev-pool-a-R2/`, `20261208-1228_dev-pool-a-R3/`, `20261208-1233_dev-pool-a-R4/`, `20261208-1236_dev-pool-a-R5/`, `20261208-1250_dev-pool-a-R6-fix1/`.

`CLAUDE.md` is loaded for you automatically. **Do not open or search** anything else: not `eshop-sut/` (code or documents), not `code-facts.md`, not `spec/`, not `bugs/`, not other weeks' folders, not the web. Do not run Newman or the system.

## What to check (the skill's review checklist), for all 75 final cases

1. **Count:** every final case has its request(s) or data row, except A-043 (`[BLOCKED]`, not automated by design §8). Report any missing or extra case ID.
2. **Names:** every request and every test name starts with its case ID (data rows: the test names start with `${caseId}`).
3. **Assertions against the final case:** for each case, every line of its Expected status and Expected assertions has a test, and every test checks what the case says, with the value the case gives. No test checks a value that is in no case (for example a value copied from a response). Note any case whose test checks less than the case asks (status-only, a missing read-back, a missing body check) or more.
4. **`(assumption)`:** the suffix appears exactly on the tests whose value rests on the case's `[ASSUMPTION]` flag, and on no other test; no test joins two checks with different sources.
5. **No test always true; no `pm.test` inside an `if`** that can skip it.
6. **State:** a state-changing case has its read-back(s); every case's setup builds its own preconditions (design §4.1); no case depends on another case's leftovers.
7. **Header:** the collection-level pre-request script sets `X-Student-Id` from `studentId` with `pm.request.headers.upsert` and logs it with the resolved URL; no request overrides it.
8. **Design rules:** the precondition tests of OTP setups check `status 200` and that `resetToken` exists only (design change of 08/12/2026); retries only in setup (decision 8); A-073 waits with `setTimeout`; A-075 uses `protocolProfileBehavior.disabledSystemHeaders` with a raw body of language `json` (pre-run P1).

## What to write

Create `postman/REQUEST_REVIEW.md` with a section `## Pool A – FR-03` that holds:

1. **A summary table of the eight checks above:** check, result (pass / findings), how you checked it (the script you ran, in one line).
2. **A findings table:** `# | Case | Check | Finding | Evidence (request or test name, line of the case table) | Proposed fix | Kind`, where Kind is `request defect` (the request does not do what the case says), `design point` (a choice for the student), or `note`. Only real findings; do not list a case that is fine.
3. **Cases whose class the dev runs could not test,** if the evidence shows it (for example a value derived from a 4-digit OTP), as `note`s.

Every finding cites where it is: the request name, the test name, and the case's row. A judgement of yours says so.

Do not change any other file. Do not commit.

## What to return (your final message)

1. The files you opened and the script(s) you ran.
2. The summary table and the findings table, copied in full.
3. Anything you could not check: `Not verified: <what> – <why>`.
