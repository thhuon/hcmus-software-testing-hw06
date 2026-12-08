# Sub-agent brief – pool A, Automation: collection design

Sent by the orchestrator (Claude Code, claude-opus-5-5) on 08/12/2026 to a fresh general-purpose sub-agent. Verbatim below.

---

You are a sub-agent. Do exactly one task: write the **design of a Postman collection** for the test cases of one API (pool A), in one new file. You design; you do not write the collection JSON, and you do not run anything.

Working directory: `/home/hg/source/software-testing/week06`.

## Read these files, and nothing else

1. `skills/shared-rules.md`, sections 1 (facts and markers) and 2 (real runs and their evidence).
2. `skills/api-test-automation/SKILL.md`: the bullets under "**Core rules:**", "Project context", "Collection design", "From the case format to a request", "Run and triage" (for what the design must make possible).
3. `skills/api-test-automation/templates/collection-design.md` (the template you fill).
4. `CLAUDE.md`: sections "System under test", "Source of truth", "Postman / Newman", "Orchestration".
5. `code-facts.md` (facts from the code, allowed from this step on; verified: every backend start drops and re-seeds the database).
6. `postman/environments/local.postman_environment.json`.
7. `apis/pool-a/01_generation.md` (the header, `## 0` conventions, and every case table), `apis/pool-a/02_audit.md` (the corrections and the decisions in `## 2`), `apis/pool-a/03_extension.md` (the added cases A-070..A-075). The final cases are the generated ones with the audit corrections applied, plus the added ones: 75 cases.
8. The test basis, only to check a request detail: `eshop-sut/api_specification.md` ([API]) and `eshop-sut/README.md` ([SRS]).

**Do not open or search** anything else: not `eshop-sut/backend/` (the needed code facts are in `code-facts.md`), not `spec/`, not `bugs/`, not other `apis/` folders, not other weeks' folders, not the web. Do not start the system, send a request or run Newman.

## What to write

Create `postman/COLLECTION_DESIGN.md` from the template. It is the design of the whole collection `postman/HW06_EShop_API.postman_collection.json`; fill the parts that pool A needs, and leave a short placeholder line for pools B and C.

The design must answer, for pool A:

1. **Folders and run order:** a setup part, the folders of the cases (by sub-step or by case group), and the order that keeps every case's Preconditions true.
2. **Test data isolation.** Many cases change user1's password or use its OTP, a read-back login with a wrong password counts towards the FR-02 lock (at most 2 consecutive failures per account, `## 0`), and `POST /api/register` of an e-mail that already exists cannot create it again. Propose options and recommend one, for example:
   - (a) every case registers its own accounts, with e-mails unique per case and per run (the case's user1 / user2 roles and passwords kept as written), so the cases are independent and the order matters little;
   - (b) the fixed accounts of `## 0`, a strict order, and backend restarts between folders.
   Say what each option means for the case data as written (the e-mails in Request data) and whether that changes a case's class.
3. **Variables and scopes:** base URL, the student ID header value, the accounts, the OTP captured from each forgot-password response, the case's e-mails.
4. **Collection-level script:** the `X-Student-Id` header (`CLAUDE.md` › Postman / Newman), logged with the resolved URL.
5. **Mapping of the case columns** to requests, by the skill's table: names `<ID> <short title>`, read-backs `<ID> read-back`, the status class check for `2xx` / `4xx`, `(assumption)` in the names of tests whose case carries an `[ASSUMPTION]` flag.
6. **Data-driven folders:** which groups of cases share one request and differ only in input and expected value, if any, with the data-file columns.
7. **Cases not automated or at risk,** each with its reason: A-043 is `[BLOCKED]` (OTP lifetime); A-073 (the lockout case) needs a 30 s wait; A-075 must send a JSON body with **no** `Content-Type` header, which Postman / Newman may add by itself. For the last two, say what a pre-run must show before they are written, and mark the open point `Not verified`.

Rules:
- Every fact cites its source (case ID, `## 0`, a decision row, `code-facts.md`, [API], the skill). A choice that is the agent's judgement says so.
- The test data isolation, the run order and anything else the student must approve go into a final section `## Decisions needed`, each with the issue, the options and a recommendation. Do not present them as decided.
- In English. Do not change any other file. Do not commit.

## What to return (your final message)

1. The files you opened.
2. A summary of the design (folders, order, isolation recommendation, variables, data-driven folders, cases not automated).
3. The `## Decisions needed` section, copied in full.
4. Anything you could not check: `Not verified: <what> – <why>`.
