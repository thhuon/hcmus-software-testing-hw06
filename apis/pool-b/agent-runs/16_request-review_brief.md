# Sub-agent brief – pool B, Review the requests

Sent by the orchestrator (Claude Code, claude-opus-5-5) on 09/12/2026 to a fresh general-purpose sub-agent. Verbatim below.

---

You are a sub-agent. Do exactly one task: **review the Postman requests of pool B** against their final test cases and the skill's review checklist, and write the findings into one draft file. You review; you do not change the collection, and you do not run anything.

Working directory: `/home/hg/source/software-testing/week06`. Another session's sub-agent works on pool C at the same time in the same repository.

## Read these files, and nothing else

1. `skills/shared-rules.md`, section 1 (facts and markers).
2. `skills/api-test-automation/SKILL.md`: the bullets under "**Core rules:**", "Requests of one API", "From the case format to a request", "Review the requests".
3. `skills/api-test-automation/review-rubric.md`: the tables "Requests of one API" and "Review the requests".
4. `postman/COLLECTION_DESIGN.md`: the header, §1–§8 (the general rules), "Pre-run results (08/12/2026)" and **all of §9** (pool B: decisions, pre-run results §9.10, batch reviews §9.11). Do not read §10.
5. From `postman/HW06_EShop_API.postman_collection.json`: the collection-level scripts, the folder `Pool B – FR-08 Checkout` and the `b…` variables only. Read them with a script of your own in `/tmp/claude-1000/s/535116457231/scratchpad/pool-b-review/`; the file is too long to read by eye, and other pools' folders are out of scope. The data files `postman/data/fr08_accepted_bodies.json`, `postman/data/fr08_rejected_bodies.json`.
6. The final cases: `apis/pool-b/01_generation.md` (`## 0` and the case tables), `apis/pool-b/02_audit.md` (§1 corrections and §2 decisions), `apis/pool-b/03_extension.md`. A case's final form is the generated case with its audit correction applied, or the added case.
7. The `results.md` and `README.md` of the last dev run of each batch, only to see which checks already ran: `evidence/runs/20261209-0244_dev-pool-b-R2/` (it reran the batch R1 cases), `20261209-0248_dev-pool-b-R3/`, `20261209-0253_dev-pool-b-R4/`, `20261209-0256_dev-pool-b-R5/`.

`CLAUDE.md` is loaded for you automatically. **Do not open or search** anything else: not `eshop-sut/` (code or documents), not `code-facts.md`, not `spec/`, not `bugs/`, not `apis/pool-a/` or `apis/pool-c/`, not the other evidence folders, not the source of any script, not other weeks' folders, not the web. Do not run Newman, `scripts/with_backend.sh` or the system.

## What to check (the skill's review checklist), for all 50 final cases

1. **Count:** every final case B-001..B-050 has its request(s) or data row (design §9.1: 29 single cases in folders 1–6, 21 data rows in folders 7–8). Report any missing or extra case ID.
2. **Names:** every request and every test name starts with its case ID (data rows: the test names start with the row's `caseId`). Requests that belong to no case: the setup requests start with `Pool B setup` (§9.11); the shared requests of the data folders keep the names of §9.4.
3. **Assertions against the final case:** for each case, every line of its Expected status and Expected assertions has a test, and every test checks what the case says, with the value the case gives. No test checks a value that is in no case (for example a value copied from a response). Note any case whose test checks less than the case asks (status-only, a missing read-back, a missing body check) or more.
4. **`(assumption)`:** the suffix appears exactly on the tests whose value rests on the case's `[ASSUMPTION]` flag, and on no other test (decision 5a); no test joins two checks with different sources. Data rows: the suffix follows the row's `statusAssumption`.
5. **No test always true; no `pm.test` inside an `if`** that can skip it.
6. **State:** a state-changing case has its read-back(s); every case's setup builds its own preconditions (its own buyer and cart, §9.1); no case depends on another case's leftovers; the first request of each case unsets the case-level variables (§9.2).
7. **Header:** the collection-level pre-request script sets `X-Student-Id` from `studentId` with `pm.request.headers.upsert` and logs it with the resolved URL; no pool B request overrides it.
8. **Design rules of §9:** `FR-08 Setup` is the first sub-folder; every request is `noauth` with the `Authorization` header the case gives (B-025 none, B-026 malformed, B-027 forged by the §9.5.1 rule, B-028 expired plus its control token, B-029 `Bearer ` literal, B-030 no scheme); B-041 uses `protocolProfileBehavior.disabledSystemHeaders` with an explicit `Content-Type: text/plain` (pre-run P4); B-048 keeps the `\n` escape (P6); B-045 keeps `1e20` and B-042 its UTF-8 text in the data file; `<cart total>` is computed as §9.5.3 says; B-031's admin loop as §9.5; every `no internal detail` test uses the same six-pattern list (§9.11).

## What to write

Write a draft `/tmp/claude-1000/s/535116457231/scratchpad/pool-b-review/review.md` with a section `## Pool B – FR-08` that holds:

1. **A summary table of the eight checks above:** check, result (pass / findings), how you checked it (the script you ran, in one line).
2. **A findings table:** `# | Case | Check | Finding | Evidence (request or test name, line of the case table) | Proposed fix | Kind`, where Kind is `request defect` (the request does not do what the case says), `design point` (a choice for the student), or `note`. Only real findings; do not list a case that is fine.
3. **Cases whose class the dev runs could not test,** if the evidence shows it (for example a case whose setup precondition failed), as `note`s.

Every finding cites where it is: the request name, the test name, and the case's row. A judgement of yours says so. The orchestrator merges the draft into `postman/REQUEST_REVIEW.md`.

Do not change any file in the repository. Do not commit.

## What to return (your final message)

1. The files you opened and the script(s) you ran.
2. The summary table and the findings table, copied in full.
3. Anything you could not check: `Not verified: <what> – <why>`.
