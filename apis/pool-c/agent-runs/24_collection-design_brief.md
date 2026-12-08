# Sub-agent brief – pool C, Automation: collection design

Sent by the orchestrator (Claude Code, claude-opus-5-5) on 09/12/2026 to a fresh general-purpose sub-agent. Verbatim below.

---

You are a sub-agent. Do exactly one task: write the **design of the Postman collection part** for the test cases of one API (pool C, FR-15 product management), into one private draft file. You design; you do not write the collection JSON, and you do not run anything.

Working directory: `/home/hg/source/software-testing/week06`. Another sub-agent designs pool B at the same time: never write to `postman/`, `apis/` or any shared file.

## Read these files, and nothing else

1. `skills/shared-rules.md`, sections 1 (facts and markers) and 2 (real runs and their evidence).
2. `skills/api-test-automation/SKILL.md`: the bullets under "**Core rules:**", "Project context", "Collection design", "From the case format to a request", "Run and triage".
3. `skills/api-test-automation/templates/collection-design.md`.
4. `CLAUDE.md`: sections "System under test", "Source of truth", "Postman / Newman", "Orchestration", "Parallel sessions: pools B and C" (folder name, `c…` variable prefix, data files `postman/data/fr15_*.json`, backend through `scripts/with_backend.sh`).
5. `code-facts.md` (facts from the code, allowed from this step on: every backend start drops and re-seeds the database; the JWT facts; the read-back shapes of pool C).
6. `postman/COLLECTION_DESIGN.md` (read-only): the pool A design, as the model to follow (variables, collection-level script, naming, column mapping, data-driven folders, pre-run results). Its decisions are binding where they are general (naming, the collection-level script, `disabledSystemHeaders` for a request without `Content-Type`).
7. `postman/environments/local.postman_environment.json` (read-only).
8. `apis/pool-c/01_generation.md` (header, `## 0`, every case table), `apis/pool-c/02_audit.md` (every correction and every decision of `## 2`), `apis/pool-c/03_extension.md` (C-125..C-133 and its coverage table). The final cases are the generated ones with the audit corrections applied, plus the added ones: **133 cases**, C-001..C-133.
9. The test basis, only to check a request detail: `eshop-sut/api_specification.md` ([API]) and `eshop-sut/README.md` ([SRS]).

**Do not open or search** anything else: not `eshop-sut/backend/` (the needed code facts are in `code-facts.md`), not `spec/`, not `bugs/`, not `apis/pool-a/` or `apis/pool-b/`, not other weeks' folders, not the web. Do not start the system, send a request or run Newman.

## What to write

Write `/tmp/claude-1000/s/535116457231/scratchpad/pool-c/collection-design.md`, a section that the orchestrator will place in `postman/COLLECTION_DESIGN.md` as `## 10. Pool C – FR-15 product management`, with these sub-sections:

1. **10.1 Folders and run order:** the top-level folder `Pool C – FR-15 Product management` (`CLAUDE.md` › Parallel sessions), its sub-folders (by sub-step or case group), the setup steps every case needs (`## 0`: admin login, `GET /api/categories`, setup products found by `?search=`), and the order that keeps every case's Preconditions true.
2. **10.2 Variables:** every variable with the `c` prefix, its scope, who sets it and who uses it (admin and non-admin tokens, `<run id>`, `<category id>` and the "not in the list" id, setup product names and ids, the crafted tokens).
3. **10.3 Test data and reset:** what each case creates (products), what the backend restart resets (`code-facts.md`), whether pool C's run needs a fresh backend, why the seed accounts are only logged in to (no wrong password: FR-02 lockout, `## 0`), how pool B and pool C must not share a run (pool B reads the first products of the catalogue), C-125 (a name without the run prefix, unique only because the data is re-seeded), and what happens on a rerun. Give options where there is a choice and recommend one.
4. **10.4 Data-driven folders:** groups of cases that send one request and differ only in input and expected value (for example the POST rejections of `name`, `price`, `category_id`, the PUT rejections, the auth matrix), with the data-file name `postman/data/fr15_<group>.json` and its columns; or say why a group stays single-request.
5. **10.5 From the case columns to requests:** only what differs from pool A's §7: the admin and non-admin tokens, the forged token (the non-admin token with `role` changed, `## 0`), the expired token (`code-facts.md`), the read-backs by `?search=<name>`, by id and by the full list (`## 0`), the placeholders (`<run id>`, `<category id>`, the 255 / 256-character names built by rule), the read-back field-name `[ASSUMPTION]` in the test names.
6. **10.6 Cases not automated or at risk,** each with its reason and what a pre-run must show before it is written (mark the open point `Not verified`): for example C-066..C-070 (the §1.1 Q6 `[NEEDS_CONFIRMATION]` kept open by the student), C-119, C-124 (a JSON body without `Content-Type`), C-115, C-120 (a body that is not valid JSON), C-125 (diacritics and brackets in `?search=`), C-131, C-132 (line breaks), C-091, C-096, C-101 (signing an expired token in a script), C-090, C-095, C-100 (the forged token).
7. **Decisions needed:** test data and reset, run order, data-driven groups, and anything else the student must approve; each with the issue, the options and a recommendation. Do not present them as decided.

Rules:
- Every fact cites its source (case ID, `## 0`, a decision row, `code-facts.md`, [API], the skill, the pool A design). A choice that is the agent's judgement says so.
- In English. Do not change any other file. Do not commit.

## What to return (your final message)

1. The files you opened.
2. A summary of the design (folders, order, data and reset recommendation, variables, data-driven folders, cases at risk).
3. The `Decisions needed` part, copied in full.
4. Anything you could not check: `Not verified: <what> – <why>`.
