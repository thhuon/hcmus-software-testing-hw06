# Sub-agent brief – pool B, Automation: collection design

Sent by the orchestrator (Claude Code, claude-opus-5-5) on 09/12/2026 to a fresh general-purpose sub-agent. Verbatim below.

---

You are a sub-agent. Do exactly one task: write the **design of the Postman collection part** for the test cases of one API (pool B, FR-08 checkout), into one private draft file. You design; you do not write the collection JSON, and you do not run anything.

Working directory: `/home/hg/source/software-testing/week06`. Another sub-agent designs pool C at the same time: never write to `postman/`, `apis/` or any shared file.

## Read these files, and nothing else

1. `skills/shared-rules.md`, sections 1 (facts and markers) and 2 (real runs and their evidence).
2. `skills/api-test-automation/SKILL.md`: the bullets under "**Core rules:**", "Project context", "Collection design", "From the case format to a request", "Run and triage".
3. `skills/api-test-automation/templates/collection-design.md`.
4. `CLAUDE.md`: sections "System under test", "Source of truth", "Postman / Newman", "Orchestration", "Parallel sessions: pools B and C" (folder name, `b…` variable prefix, data files `postman/data/fr08_*.json`, backend through `scripts/with_backend.sh`).
5. `code-facts.md` (facts from the code, allowed from this step on: every backend start drops and re-seeds the database; carts are kept in memory; the JWT facts; the read-back shapes of pool B).
6. `postman/COLLECTION_DESIGN.md` (read-only): the pool A design, as the model to follow (variables, collection-level script, naming, column mapping, data-driven folders, pre-run results). Its decisions are binding where they are general (naming, the collection-level script, `disabledSystemHeaders` for a request without `Content-Type`).
7. `postman/environments/local.postman_environment.json` (read-only).
8. `apis/pool-b/01_generation.md` (header, `## 0`, every case table), `apis/pool-b/02_audit.md` (every correction and every decision of `## 2`), `apis/pool-b/03_extension.md` (B-042..B-050). The final cases are the generated ones with the audit corrections applied, plus the added ones: **50 cases**, B-001..B-050.
9. The test basis, only to check a request detail: `eshop-sut/api_specification.md` ([API]) and `eshop-sut/README.md` ([SRS]).

**Do not open or search** anything else: not `eshop-sut/backend/` (the needed code facts are in `code-facts.md`), not `spec/`, not `bugs/`, not `apis/pool-a/` or `apis/pool-c/`, not other weeks' folders, not the web. Do not start the system, send a request or run Newman.

## What to write

Write `/tmp/claude-1000/s/535116457231/scratchpad/pool-b/collection-design.md`, a section that the orchestrator will place in `postman/COLLECTION_DESIGN.md` as `## 9. Pool B – FR-08 checkout`, with these sub-sections:

1. **9.1 Folders and run order:** the top-level folder `Pool B – FR-08 Checkout` (`CLAUDE.md` › Parallel sessions), its sub-folders (by sub-step or case group), the setup steps every case needs (`## 0`: a fresh buyer per case, P1 / P2 from `GET /api/products`, the cart), and the order that keeps every case's Preconditions true.
2. **9.2 Variables:** every variable with the `b` prefix, its scope, who sets it and who uses it (buyer e-mail and token per case, other user, admin token, P1 / P2 id, name and catalogue price, `<cart total>` values, order ids).
3. **9.3 Test data and reset:** what each case creates (users, carts, orders), what the backend restart resets (`code-facts.md`), whether pool B's run needs a fresh backend, how pool B and pool C must not share a run (their data), and what happens on a rerun. Give options where there is a choice and recommend one.
4. **9.4 Data-driven folders:** groups of cases that send one request and differ only in input and expected value (for example the ignored `total_amount` values, the `shipping_address` rejections), with the data-file name `postman/data/fr08_<group>.json` and its columns; or say why a group stays single-request.
5. **9.5 From the case columns to requests:** only what differs from pool A's §7: the auth matrix tokens (malformed, forged, expired from `code-facts.md`, `Bearer ` with an empty token, a token without `Bearer`), the read-back forms `read-back (buyer token): …` and `read-back (other user's token): …` (skill › From the case format to a request), `<cart total>` computed in setup, the body placeholders.
6. **9.6 Cases not automated or at risk,** each with its reason and what a pre-run must show before it is written (mark the open point `Not verified`): for example B-029 (`Bearer` followed by a space and nothing), B-030, B-041 (`Content-Type: text/plain`), B-045 (`1e20` in the raw body), B-048 (a line feed in the JSON string), B-028 (signing an expired token in a script).
7. **Decisions needed:** test data and reset, run order, data-driven groups, and anything else the student must approve; each with the issue, the options and a recommendation. Do not present them as decided.

Rules:
- Every fact cites its source (case ID, `## 0`, a decision row, `code-facts.md`, [API], the skill, the pool A design). A choice that is the agent's judgement says so.
- In English. Do not change any other file. Do not commit.

## What to return (your final message)

1. The files you opened.
2. A summary of the design (folders, order, data and reset recommendation, variables, data-driven folders, cases at risk).
3. The `Decisions needed` part, copied in full.
4. Anything you could not check: `Not verified: <what> – <why>`.
