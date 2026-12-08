# HW06 – API Testing: project profile for the testing skills

Skills are generic (one per testing topic). Every value that belongs to this homework is here; a skill reads it from this file.

## Assignment and policies

- Brief: `2026.HW06.API Testing_En.md` (converted from the course PDF; course material, git-ignored, not submitted), cited as "brief §N". Vietnamese reading copy `2026.HW06.API Testing_Vi.md` (local only). Task list and execution order: `PLAN.md`. **Steps are named, never coded**: refer to a step by its name ("AI generates the domain-partition cases", "audit of API A"), not by short codes.
- Policies: `../___2026.Homework.Policies.md` (Task Complexity: a too-simple task caps the grade). Missing any required document = 0 points (brief §17); copying between students, prompts included = 0 for both.
- Integrity (brief §11, verified by the TAs): the `X-Student-Id` console screenshot, the Newman run output (hostname `localhost` / `127.0.0.1`) and the test-generator diagram are real and the student's own. **The agent never draws the generator diagram** and never fabricates a run, a report or a screenshot.
- Tester: **HỒ THÙY HƯƠNG – 23120046** (CQ2023/3). Machine `hostname` = `hg`. Header on every request: `X-Student-Id: 23120046`.
- Lecture: `EN.API Testing (Redesigned) — Requirements, Techniques, Examples.pdf` (course material, git-ignored), cited as `[SLIDE] p. N`: what to assert on p. 6 (status, body, schema, headers, latency, side-effects), environment setup p. 8, functional technique p. 9 (positive / negative, EP and BVA, assert status + schema + value, read back side-effects), contract testing p. 10–13, the 9 NFRs p. 14–23 (security p. 17: auth matrix and BOLA; reliability / idempotency p. 19; rate limiting p. 20; error handling p. 22), HTTP status codes p. 24, OWASP API Security Top 10 (2023) p. 26, layered strategy p. 27, tools p. 28–32, CI/CD pipeline p. 33, AI-assisted API testing p. 34 (generate from spec = guide; fuzzing, triage = sensors), AI-generated tests are a draft to review p. 31.

## Language

- Skills, `CLAUDE.md`, scripts, Postman collection, reports, test cases and commit messages: English.
- `PLAN.md`: Vietnamese (as HW02–HW05). The course AI forms (AI-02, AI-03, AI-05) stay in Vietnamese.
- Temporary Vietnamese reading copies `<name>.vi.md`: only for the student's review, local only, git-ignored, never committed; kept in sync with the English file; deleted once the student says they read and approved it, all removed before submission.
- Verbatim records stay as they are: prompts, AI output, requirement quotes, API messages.

## System under test

- EShop, local copy `eshop-sut/` (git-ignored; copied from `../week05/eshop-sut`, upstream `ttbhanh/eshop-sut` commit `85af3ba`, still the upstream HEAD on 06/12/2026). **Backend API `http://localhost:3000`** (the only component HW06 needs).
- Test basis: API specification `eshop-sut/api_specification.md` ([API]); requirements and the security requirements **SEC-01–SEC-07** in `eshop-sut/README.md` ([SRS], section "Yêu cầu Bảo mật"; the brief §4 says the API spec defines them, but in this repo they are in the README). Backend code `eshop-sut/backend/server.js`, `database.js`. **Facts taken from the code or from runs are not in this file** (it is loaded by every agent, the generation sub-agents included): they are in `code-facts.md`, read only from the audit step on.
- Start the backend: `cd eshop-sut/backend` (own line), then `node server.js > /dev/null 2>&1 &` and `BPID=$!`; stop with `kill $BPID`. Never `cd … && node … &`, never a `pkill` pattern (other node apps run on this machine). Seed accounts: [SRS] §1 only; never invent them. How a start affects the data: `code-facts.md` (from the audit step on).
- **Black-box generation:** in the generation steps the AI gets the test basis only (API spec + SRS + SEC list). It does not read `server.js` / `database.js` or the earlier bug reports (HW02–HW05 issues) there, so the audit and the "why the AI missed it" analysis stay honest. The code is read from the audit step onwards (expected results, root cause of a failure). **The OpenAPI file `spec/eshop-openapi.yaml` is not given to the AI in the generation steps either** (student 07/12/2026): it is itself AI-written and holds assumed status codes, so it would leak into the expected results. It is never a source of truth: a friendly, easy-to-read view of [API] / [SRS] only (student 08/12/2026); every fact taken from it is cited from [API] / [SRS].

## Source of truth (student 08/12/2026)

Generic rule and table: `skills/SOURCES.md` › "Source of truth by kind of fact". The project's files:

| Kind of fact | Source of truth in this project |
| --- | --- |
| Endpoint, request fields, success status, response shape | [API] `eshop-sut/api_specification.md` (`check_cases.py --spec eshop-sut/api_specification.md`). Success status is stated only for `POST /api/register`, `/api/login`, `/api/forgot-password` ("200 OK", §1.1–1.3) |
| Error status codes | Neither [API] nor [SRS] states any 4xx or 5xx code (grep on 08/12/2026: the only 3-digit match is the price "500,000 ₫", README line 133). **Exact codes are taken from the lecture's status code table, [SLIDE] p. 24, marked `[ASSUMPTION]`; the student audits them later** (decision 1). A case that fails only on an assumed code is a spec-gap finding, not a bug |
| Business rules, validation, order states | [SRS] `eshop-sut/README.md`, FR-xx |
| Security rules | [SRS] SEC-01–SEC-07: **mandatory requirements** although the README section is titled "Tham khảo", because brief §6.1 requires them (decision 2) |
| Test accounts and seed data | [SRS] §1 (admin and test accounts), FR-09 coupon table |
| Technique, what to assert | [SLIDE] (the skills' `[REF]`), ISTQB |
| Targets, deliverables, evidence | brief (wins over this file) |
| Not a source | `spec/eshop-openapi.yaml` (a friendly, easy-to-read view only, decision 3), the backend code, observed responses |

## Selected APIs (brief §5)

One API per pool (A, B, C), not the same set of three as another group member. **Chosen by the student on 06/12/2026** in the group sheet `HW06_Chon_feature_Nhom.xlsx` (group rule: one person per FR; the sheet's CSV exports were removed from the repo on 07/12/2026 once the choice was final; other members then: Ngọc FR-01 / FR-07 / FR-18, An not chosen yet). Checked against the brief (`PLAN.md` §1): right pools, endpoints in [API], set differs from the other members, all four test groups of §6.1 coverable. FR-08 kept although its state transitions are moderate (student 06/12).

| Pool | Feature (FR) | Endpoint(s) | Folder |
| --- | --- | --- | --- |
| A | FR-03 Forgot password and reset (two steps) | `POST /api/forgot-password`, `POST /api/reset-password` ([API] §1.3–1.4) | `apis/pool-a/` |
| B | FR-08 Checkout (order creation, initial FR-10 state `pending`) | `POST /api/checkout` ([API] §4.3); setup: `POST /api/login`, `POST /api/cart` | `apis/pool-b/` |
| C | FR-15 Product management (CRUD) | `POST /api/products`, `PUT /api/products/:id`, `DELETE /api/products/:id` ([API] §3.3); read-back: `GET /api/products/:id` | `apis/pool-c/` |

Commit scopes: `[A-FR03]`, `[B-FR08]`, `[C-FR15]`. OpenAPI for the three APIs (brief §14, optional; student 06/12): `spec/`.

## Pipeline per API (brief §6) and files

Each step is its own prompt (or several prompts for generation), its own commit, pushed right away.

| Step | File in `apis/pool-<x>/` | Content |
| --- | --- | --- |
| Generate | `01_generation.md` | The test basis given to the AI; six sub-steps of `api-test-design`, one per prompt (cases in batches of at most 5 inputs or 15 cases, student 08/12/2026; the student reviews the model and the class table before cases are written): input and output model → equivalence classes and boundaries → domain cases on every parameter → state transitions (FR-10 order states, cancel rules, where the API touches them) → security (SEC-01–SEC-07: SQL injection, IDOR, role escalation, missing / forged token…) → schema and error responses + coverage table. Sections follow the skill's `templates/generation.md` (copied over the skeleton when the API starts). AI output saved **verbatim** (≥ 35 cases per API, brief §6.1). |
| Audit | `02_audit.md` | Every AI case labelled VALID / INVALID / INCOMPLETE with reasoning (cite [API], [SRS], SEC-xx, code line); corrected version of each INVALID / INCOMPLETE case. Labels are proposals until the student confirms. |
| Extend | `03_extension.md` | ≥ 5 cases the AI missed (focus: security and state transitions), each with "why the AI missed it" (prompt quality / model limitation / API characteristic) — the student decides the reason. |
| Execute | `04_execution.md` | Postman request per case, run command, result per case (pass / fail), link to the Newman HTML report and the failure → bug mapping. |
| Bugs | `bugs/BUG_REPORT.md` | Genuine defects only, with a screenshot; issue on GitHub (see "Bug reports"). |

- Test-case ID (student 08/12/2026): `<pool>-<NNN>` for **every** case, generated by the AI or added by the student, in one sequence per pool (`A-001`, `A-002` …; the added cases continue after the last generated one). Who wrote a case is shown by the workbook's Origin column (AI / Human, from the file the case is in), not by the ID. Columns: the fixed case format of `api-test-design` (ID · Endpoint · Category · Technique · Target · Preconditions · Auth · Request data · Expected status · Expected assertions · Source · Flag), plus audit label, reason, correction, Postman request, result and bug in the workbook.
- Excel deliverable (brief §14): `test-cases/HW06_Test_Cases.xlsx` (one sheet per API + Summary), built from the Markdown files by `skills/api-test-design/scripts/build_test_cases_xlsx.py --api "Pool A FR-03=apis/pool-a" [--api "Pool B FR-08=apis/pool-b"] [--api "Pool C FR-15=apis/pool-c"] --out test-cases/HW06_Test_Cases.xlsx`, never edited by hand; rebuilt after every change of the cases, audit or execution files.
- Optional OpenAPI spec (brief §14): `spec/eshop-openapi.yaml`, a readable view of [API] / [SRS], never a source of truth (student 08/12/2026); AI-written, so audited in `spec/openapi_audit.md` (one row per element: VALID / INVALID / INCOMPLETE, reason, fix). Audit order (student 07/12): pool A elements now; pool B elements when pool B starts; pool C elements when pool C starts. A response shape the spec leaves open stays an `x-spec-gap` and becomes an audit finding: never fill it from the code or from observed responses (a schema case would then check the system against itself).

## Postman / Newman

- Tool: Postman + Newman (brief §8 default; student 08/12/2026). Newman 6.2.3 and `newman-reporter-htmlextra` 1.23.1 are dev dependencies in `package.json` (Node v22.22.1; `npm install`, run with `npx newman`). `npm audit` lists transitive advisories whose only "fix" is a downgrade to Newman 4.6.1: kept the latest versions (local tool against `localhost` only). The Postman desktop app and the cloud features (workspace, monitor, mock server) are the student's, with their own Postman account.
- Collection `postman/HW06_EShop_API.postman_collection.json` (one folder per API, sub-folders per technique); environment `postman/environments/local.postman_environment.json` (`baseUrl`, `studentId`, tokens set by scripts); data files for data-driven runs `postman/data/`.
- **`X-Student-Id`**: set in the **collection-level pre-request script** from the `studentId` variable (`pm.request.headers.upsert`) and logged with `console.log` (brief §6.4, §11); log the resolved URL (`pm.variables.replaceIn(pm.request.url.toString())`), otherwise the console shows `{{baseUrl}}`. Smoke-tested with Newman on 06/12/2026. Console screenshot (brief §11 "a console screenshot from your pre-request script"; student 08/12/2026: the terminal of the official Newman run, which prints the pre-request script's `console.log`, since Postman Desktop is not installed), taken by the student, in `evidence/x-student-id/`.
- Newman: run against `http://localhost:3000` (brief §11). Every run goes through `skills/scripts/run_with_evidence.sh` into its own evidence folder `evidence/runs/<YYYYMMDD-HHMM>_<scope>/` (command, environment with hostname and system commit, `console.log`, exit code, `report.json`, `report.html`, `results.md` from `newman_results.py --console`, README index with the summary; skill shared rules §2). The official runs that count as the student's own evidence (brief §11) are run by the student with the same wrapper (`--run-by human`); the agent then collects and indexes them. Never edit a report by hand.
- Postman features used: listed in `postman/POSTMAN_FEATURES.md` with evidence (screenshot or file) per feature, copied into the main report.

## CI/CD (brief §6)

- GitHub Actions workflow `.github/workflows/api-tests.yml` in this repo: check out `ttbhanh/eshop-sut` at `85af3ba`, install the backend, start it on `localhost:3000`, run Newman, upload the HTML report as an artifact.
- Two sample commits: one run with all API cases passing, one run with exactly one failing case. Report `ci/CI_REPORT.md` (configuration, both runs, screenshots `ci/screenshots/`, links to the runs).
- Known-defect cases (student 08/12/2026, CI decision 1-a): two Newman groups. The **gate** group runs the cases that pass on the current system and decides the job result; the **known-defects** group runs the cases whose failure is a confirmed product defect or a specification-gap finding (`apis/pool-<x>/04_execution.md` §3), in steps with `continue-on-error: true`, so the report still shows them. The list of known-defect case IDs lives in a CI-only environment; the collection skips the other group's requests (`pm.execution.skipRequest()`), never by weakening an assertion. Sample commit "one failing": move exactly one known-defect case into the gate.
- Timing (student 08/12/2026, CI decision 2-a): the workflow is written now and run for real with pool A; the two sample commits and `ci/CI_REPORT.md` come after pools B and C.

## AI test generator (brief §7)

- Design in `generator/`: `DESIGN.md` (decisions, inputs / outputs, pseudocode), `pseudocode.md` or `generator.py`, diagram `generator/diagram.png` (+ source file) **drawn by the student**; the agent may describe the components in text only.
- Optional: implement it as an Agent Skill (`skills/`) and record a demo video (YouTube, unlisted) of it generating tests for one API.

## Skills (`skills/`, student approved the five skills on 07/12/2026)

Generic skills: no homework, course or student names, no slide pages. Values come from this file. Every pipeline step of every pool uses them:

| Step | Skill |
| --- | --- |
| OpenAPI audit, generate, audit, extend, Excel workbook | `api-test-design` (its six Generate sub-steps are the AI test generator of brief §7) |
| Postman collection, requests, review, Newman run and triage, CI, Postman features | `api-test-automation` |
| Bug report and GitHub issues | `automation-bug-reporting` |
| Commits | `git-commit-conventions` (this file's message format wins) |
| Prompt log | `ai-session-logging` |

- `[REF]` in the skills = the lecture (`[SLIDE]`, page map above).
- Vietnamese reading copies `skills/*/SKILL.vi.md`: local only, deleted once the student approves each skill.

## Orchestration (student 08/12/2026)

- Rules: `orchestration-rules.md`. An orchestrator agent runs the whole flow (§8: design → audit → extend → automation → runs → triage → documents → bug reports last) with one sub-agent per sub-step or batch, reviews every sub-agent output (§7) and stops at every pause point.
- **Sub-agent logging (option A):**
  - The brief is saved verbatim as `apis/pool-<x>/agent-runs/<NN>_<step>_brief.md` before launch.
  - The run record `<NN>_<step>_output.md` is written by `skills/ai-session-logging/scripts/extract_subagent_run.py`: tool calls plus the final report, verbatim.
  - Both are linked from the orchestrating prompt's `prompt_log.md` entry and from its AI-02 row.
- **Human-owned items in this project** (§9.4). The agent prepares the frame and collects; it does not write them as final:

  | Item | Source |
  | --- | --- |
  | Audit labels, expected results left open, severity, "why the AI missed it", triage verdicts | Rules below |
  | The ≥ 5 added cases per API ("Add at least five test cases of your own") | Brief §6.3. The agent may list coverage holes as hints and format the student's cases |
  | The `X-Student-Id` console screenshot, the official Newman run output, the generator diagram | Brief §11 |
  | Postman cloud features (workspace, monitor, mock server) | The student's own account |
  | Column 5 of AI-02 ("Bản SV sửa") | AI-02 form |

- **Drafted by the agent, then reviewed and rewritten by the student** (student 08/12/2026):
  - the AI Critique (brief §10), drafted from AI-02 and the logs;
  - the self-assessed grades in README (brief §14–15), proposed per criterion with their evidence.
- **Pause points of the case sub-steps** (student 08/12/2026, `orchestration-rules.md` §8 phase 4):
  - The student reviews the model and the class table.
  - The case batches then run one after another, each reviewed by the orchestrator.
  - The student reviews again when all case sub-steps are done, or earlier on a `[BLOCKED]` item.

## Parallel sessions: pools B and C (student 08/12/2026)

Pools B and C run at the same time: **one orchestrator session** runs both flows and launches the sub-agents of pool B and pool C side by side (at most one running sub-agent per pool). Every sub-agent works on **its own pool only** (its `apis/pool-<x>/`, its commit scope); briefs and run records go to `apis/pool-<x>/agent-runs/`, numbered from 01 per pool. The orchestrator reviews every output and stops at every pause point of either pool, handing both pools' open points over together, labelled by pool. Pool A is done and is not edited, except to fix a shared file both pools need (say so in the commit). Read `orchestration-rules.md` first; the flow, pause points and logging are the same as pool A. The rules below hold for every sub-agent and for the orchestrator, because two of them may write at the same time.

- **Backend: one at a time.** One port and one database, and a start re-seeds the data, so two sessions must never start, use or stop the backend at the same time. Every backend use (pre-run, dev run, official run, smoke check) goes through `scripts/with_backend.sh -- <command>`: it waits for an exclusive lock, refuses if something already answers on port 3000, starts a fresh backend, runs the command and stops only that backend. Never start the backend by hand in these sessions; never `pkill`. A run that does not need the backend (design, review, script checks) takes no lock. The student's official runs use the same script.
- **Collection (`postman/HW06_EShop_API.postman_collection.json`), one shared JSON file.** Each pool owns one top-level folder (`Pool B – FR-08 Checkout`, `Pool C – FR-15 Product management`) and its own collection variables with a prefix (`b…` / `c…`; pool A uses `a…`). Change it only with one script that re-reads the file, replaces or adds **only the own folder and own variables**, writes it back (`indent=2`, `ensure_ascii=False`, final newline) and is followed by `git add <file> && git commit` **in the same command**. The collection-level scripts and the other pools' folders are not touched; a needed change there is asked of the student. The script is `scripts/collection_pool.py` (09/12/2026): `put <pool> <fragment.json>` writes the pool's folder and variables under a `flock` lock; `stage <pool>` stages HEAD's file plus only that pool's part, so the other pool's unfinished part never enters the commit. Data files: `postman/data/fr08_*.json`, `fr15_*.json`.
- **Shared Markdown files** (`AI-02_AI_Audit_Report.md`, `prompt_log.md`, `HW06_Report.md`, `README.md`, `PLAN.md`, `code-facts.md`, `spec/openapi_audit.md`, `bugs/BUG_REPORT.md`, `ci/CI_REPORT.md`): re-read right before an edit, edit only the own pool's rows or section, then `git add <paths> && git commit -m … && git push` in **one** command (another session's commit takes whatever is staged). Run `git status` first and never stage another session's files. If a push is rejected, `git pull --rebase` and push again; never force-push, never rebase a commit another session made on top.
- **Numbers taken from a shared sequence** (AI-02 `Artifact #n`, `BUG-NN`): read the highest number from the file right before writing and take the next one; write the row first, then cite the number elsewhere.
- **Prompt log:** each session logs its own transcript, found by its session id (not `ls -t`: the newest file may be the other session's), with `ai-session-logging`; entries take the next free number.
- **Workbook:** built only from committed files, always with all three pools that have files: `--api "Pool A FR-03=apis/pool-a" --api "Pool B FR-08=apis/pool-b" --api "Pool C FR-15=apis/pool-c"` (leave out a pool whose folder has no case file yet), committed in the same command.
- **Left for after both pools finish** (one session, when the other has stopped): the CI workflow and `knownDefectCases` of the CI environment, the merged test summary, the CI sample commits and `ci/CI_REPORT.md` §2–3, the self-assessment.

## Bug reports

- Report `bugs/BUG_REPORT.md`; screenshots `bugs/screenshots/`.
- Issue tracker (student 08/12/2026): **the Issues page of this repo, `thhuon/hcmus-software-testing-hw06`** (brief §6.5 "your GitHub Issues page"), `gh` account `thhuon`. HW04 and HW05 used the HW02 group repo; HW06 does not. Label: to be created in the bug-reporting phase.
- Proof for the submission: screenshot of the Issues page filtered to HW06 plus each issue.
- Reporter line: `HỒ THÙY HƯƠNG – 23120046`.

## Rules for this homework

- **One step per prompt, one commit per step**, pushed right after the commit. Never several steps or several files of different purpose in one commit. The student's corrections are their own commits.
- **Commit message format** (student 08/12/2026, follows the group README §3 `[<scope>][<step>] <Verb> …`, English, imperative, no full stop): `[A-FR03|B-FR08|C-FR15][generate|audit|extend|execute|bugs] …` per API, `[spec]` for the OpenAPI file and its audit; otherwise `[setup]`, `[postman]`, `[ci]`, `[generator]`, `[skill]`, `[report]`, `[forms]` (AI-02, AI-03, AI-05, prompt log). **No `Co-Authored-By` trailer.** Remote `git@github-home:thhuon/hcmus-software-testing-hw06.git` (SSH alias `github-home`), branch `master`; private while working, public at submission.
- **The student decides** every audit label, expected result, severity and "why the AI missed it"; agent proposals are marked `(proposed)` (`(đề xuất)` in AI-02). Every number or rule names its source ([API], [SRS], SEC-xx, code line, brief §) or is marked agent judgement.
- **AI-02 row in the same turn as every artifact** (`AI-02_AI_Audit_Report.md` §3, Vietnamese), committed on its own (`[forms] Add AI-02 row for <artifact>`). Skill changes are `Artifact #Sn`. Small follow-up changes within one step go into that step's existing row.
- Prompt log: `prompt_log.md`, filled with the `ai-session-logging` skill at the end of each work session.
- Before submission: delete the Vietnamese copies and the course materials from the repo and the zip; export the PDFs (`pdf/`), `git_log.txt`, zip `23120046_HW06_AI_API_<grade>.zip`.
- `orchestration-rules.md` is **not** put into the submission zip (student 09/12/2026); it stays in the repository.
