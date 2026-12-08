# Sub-agent brief – pool C, Review the requests

Sent by the orchestrator (Claude Code, claude-opus-5-5) on 09/12/2026 to a fresh general-purpose sub-agent. Verbatim below.

---

You are a sub-agent. Do exactly one task: **review the Postman requests of pool C** against their final test cases and the skill's review checklist, and write the findings into one draft file. You review; you do not change the collection, and you do not run anything.

Working directory: `/home/hg/source/software-testing/week06`. Another session's sub-agent works on pool B at the same time in the same repository.

## Read these files, and nothing else

1. `skills/shared-rules.md`, section 1 (facts and markers).
2. `skills/api-test-automation/SKILL.md`: the bullets under "**Core rules:**", "Requests of one API", "From the case format to a request", "Review the requests".
3. `skills/api-test-automation/review-rubric.md`: the tables "Requests of one API" and "Review the requests".
4. `postman/COLLECTION_DESIGN.md`: the header, §1–§8 (the general rules), "Pre-run results (08/12/2026)" §9.11 (request rules for both pools) and **all of §10** (pool C: decisions, pre-run results §10.10, batch reviews §10.11). Do not read the rest of §9.
5. From `postman/HW06_EShop_API.postman_collection.json`: the collection-level scripts, the folder `Pool C – FR-15 Product management` and the `c…` variables only. Read them with a script of your own in `/tmp/claude-1000/s/535116457231/scratchpad/pool-c-review/`; the file is too long to read by eye, and other pools' folders are out of scope. The data files `postman/data/fr15_post_rejections.json`, `postman/data/fr15_put_rejections.json`, `postman/data/fr15_delete_rejections.json`.
6. The final cases: `apis/pool-c/01_generation.md` (`## 0` and the case tables), `apis/pool-c/02_audit.md` (§1 corrections and §2 decisions), `apis/pool-c/03_extension.md` (added cases and the coverage rows). A case's final form is the generated case with its audit correction applied, or the added case.
7. The `results.md` and `README.md` of the last dev run of each batch, only to see which checks already ran: `evidence/runs/20261209-0242_dev-pool-c-R2/` (it reran the batch R1 cases), `20261209-0248_dev-pool-c-R3/`, `20261209-0253_dev-pool-c-R4/`, `20261209-0258_dev-pool-c-R5-injection/`, `20261209-0259_dev-pool-c-R5-delete/`, `20261209-0303_dev-pool-c-R6/`, `20261209-0308_dev-pool-c-R7/`.

`CLAUDE.md` is loaded for you automatically. **Do not open or search** anything else: not `eshop-sut/` (code or documents), not `code-facts.md`, not `spec/`, not `bugs/`, not `apis/pool-a/` or `apis/pool-b/`, not the other evidence folders, not the source of any script, not other weeks' folders, not the web. Do not run Newman, `scripts/with_backend.sh` or the system.

## What to check (the skill's review checklist), for all 133 final cases

1. **Count:** every final case C-001..C-133 has its request(s) or data row (design §10.1: 63 single cases in `FR-15 Main`, 65 data rows in D1–D3), except C-066..C-070 (not automated, §10.6). Report any missing or extra case ID.
2. **Names:** every request and every test name starts with its case ID (data rows: the test names start with the row's `caseId`). Requests that belong to no case: the setup requests start with `Pool C setup` (§9.11); the shared requests of the data folders keep the names of §10.4.
3. **Assertions against the final case:** for each case, every line of its Expected status and Expected assertions has a test, and every test checks what the case says, with the value the case gives. No test checks a value that is in no case (for example a value copied from a response). Note any case whose test checks less than the case asks (status-only, a missing read-back, a missing body check) or more.
4. **`(assumption)`:** the suffix appears exactly on the tests whose value rests on the case's `[ASSUMPTION]` flag, and on no other test (decision 5a); no test joins two checks with different sources. Data rows: the suffix follows the row's `statusAssumption`.
5. **No test always true; no `pm.test` inside an `if`** that can skip it.
6. **State:** a state-changing case has its read-back(s); every case's setup builds its own preconditions (its own setup products, §10.1); no case depends on another case's leftovers; the first request of each case unsets the case-level variables (§10.2).
7. **Header:** the collection-level pre-request script sets `X-Student-Id` from `studentId` with `pm.request.headers.upsert` and logs it with the resolved URL; no pool C request overrides it.
8. **Design rules of §10:** `FR-15 Setup` is the first sub-folder and the injection folder is the last folder of `FR-15 Main` (§10.1); every request sends the `Authorization` header the case or the data row's `auth` column gives (none, malformed, forged with `role` `admin`, expired, user, admin; §10.5); C-119 and C-124 use `protocolProfileBehavior.disabledSystemHeaders` with an explicit `Content-Type: text/plain` (pre-run §10.10); C-131 / C-132 keep the `\n` / `\r\n` escapes; the 255 / 256-character names are built as §10.5 says; the setup patterns of §10.1 (one product, two products, deleted, updated, re-created); C-125's guard; every `no internal detail` test uses the same six-pattern list (§9.11). Known open point, do not repeat it as a new finding: the `read-back 2` line of C-071..C-074 (§10.11 R3 row).

## What to write

Write a draft `/tmp/claude-1000/s/535116457231/scratchpad/pool-c-review/review.md` with a section `## Pool C – FR-15` that holds:

1. **A summary table of the eight checks above:** check, result (pass / findings), how you checked it (the script you ran, in one line).
2. **A findings table:** `# | Case | Check | Finding | Evidence (request or test name, line of the case table) | Proposed fix | Kind`, where Kind is `request defect` (the request does not do what the case says), `design point` (a choice for the student), or `note`. Only real findings; do not list a case that is fine.
3. **Cases whose class the dev runs could not test,** if the evidence shows it (for example a case whose result depends on the id parity of its setup product, §10.11 R2 row), as `note`s.

Every finding cites where it is: the request name, the test name, and the case's row. A judgement of yours says so. The orchestrator merges the draft into `postman/REQUEST_REVIEW.md`.

Do not change any file in the repository. Do not commit.

## What to return (your final message)

1. The files you opened and the script(s) you ran.
2. The summary table and the findings table, copied in full.
3. Anything you could not check: `Not verified: <what> – <why>`.
