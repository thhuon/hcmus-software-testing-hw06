# Sub-agent brief – pool B, Requests, batch R2

Sent by the orchestrator (Claude Code, claude-opus-5-5) on 09/12/2026 to a fresh general-purpose sub-agent. Verbatim below.

---

You are a sub-agent. Do exactly one task: write the **Postman requests of one batch (R2)** of pool B into the project's collection, run only that batch against a freshly started local backend with the project's scripts, and triage the result. The design is decided; you implement it.

Working directory: `/home/hg/source/software-testing/week06`. Another session's sub-agent works on pool C at the same time, in the same repository and the same collection file: the rules under "Shared files" are there for that reason.

## Read these files, and nothing else

1. `skills/shared-rules.md`: section 1 (facts and markers), section 2 (real runs and their evidence), and the last bullet of section 3 (fix rounds).
2. `skills/api-test-automation/SKILL.md`: the bullets under "**Core rules:**", "Collection design", "Requests of one API", "From the case format to a request", "Review the requests", "Run and triage".
3. `postman/COLLECTION_DESIGN.md`: the header, §1–§8 (the general rules, written for pool A and binding for every pool), "Pre-run results (08/12/2026)", and **all of §9** (pool B: decided by the student, with its pre-run results). **Binding.** Do not read §10 (pool C).
4. `CLAUDE.md`: sections "System under test", "Source of truth", "Postman / Newman", "Parallel sessions".
5. `code-facts.md`.
6. `postman/environments/local.postman_environment.json`; `postman/probes/pool-b_prerun.postman_collection.json` (working examples of the header, body and token mechanisms that passed the pre-run, §9.10); `postman/probes/pool-a_prerun.postman_collection.json`.
7. `postman/HW06_EShop_API.postman_collection.json`: only the collection-level scripts and the folder `Pool B – FR-08 Checkout` (earlier batches) with the `b…` variables. Load the file in a script and print only those parts; never print the other pools' folders.
8. The final cases: `apis/pool-b/01_generation.md` (`## 0` and the case tables), `apis/pool-b/02_audit.md` (§1 corrections and §2 decisions: a case's final form is the generated case with its correction applied), `apis/pool-b/03_extension.md` (B-042..B-050).
9. The test basis, only to check a request detail: `eshop-sut/api_specification.md`, `eshop-sut/README.md`.

**Do not open or search** anything else: not `eshop-sut/backend/` or any code (the facts you need are in `code-facts.md`), not `spec/`, not `bugs/`, not `apis/pool-c/` or `apis/pool-a/`, not the other pool's probe files or data files, not earlier evidence folders, not the source of the scripts you run, not other weeks' folders, not the web.

## Scope of this batch

- Folders: `FR-08 State transitions` (order 2) and `FR-08 Security – auth matrix` (order 3).
- Cases: B-021..B-024 and B-025..B-031 (11 single cases).
- Earlier batches of pool B are committed. Keep their sub-folders, requests and variables unchanged, unless a dev run of this batch shows that a shared `FR-08 Setup` request is wrong: then fix it and say so in your report. Insert this batch's sub-folders at the design's order, not at the end.

## Changes to earlier batches (orchestrator review of batch R1)

1. **`no internal detail`: one pattern list for every pool.** Replace the pattern list of every `no internal detail` test of pool B (the batch R1 requests included) by exactly this block, the list of the pool A requests (`COLLECTION_DESIGN.md` §9.11; same test name as now):

   ```js
   const patterns = {
     'stack-frame line': /\bat\s+(?:\S+\s+\()?\/?[^\s()]+:\d+:\d+/,
     'node_modules': /node_modules/,
     'absolute file path': /(?:^|[\s"'(=])(?:\/(?:home|usr|var|opt|root|tmp|srv|app|Users)\/[^\s"'<>]+|\/(?:[\w.-]+\/)+[\w.-]+\.(?:js|mjs|cjs|ts|json|sqlite|db)\b|[A-Za-z]:\\[^\s"'<>]+)/,
     'SQLite name': /sqlite/i,
     'SQL statement': /\b(SELECT|INSERT|UPDATE|DELETE)\b[\s\S]{0,200}\b(FROM|INTO|SET|WHERE)\b/i,
     'Error: followed by a stack': /Error:[^\n]*(?:\n|<br\s*\/?>)\s*(?:&nbsp;|\s)*at\s/
   };
   const found = Object.keys(patterns).filter((name) => patterns[name].test(pm.response.text()));
   pm.test('<ID> no internal detail', () => {
     pm.expect(found, 'internal detail patterns found').to.eql([]);
   });
   ```
2. **Setup request names.** Keep the rule of batch R1: a request that belongs to no case starts with `Pool B setup` (`COLLECTION_DESIGN.md` §9.11).
3. **Rerun of batch R1:** add `--folder` for the batch R1 case folder to your dev run (after the setup folder), so the changed checks run once. Its earlier failures are known candidate defects (`COLLECTION_DESIGN.md` §9.11): report any change in them, do not fix them.

## What to write

- Every request, test name, variable, setup step, read-back and retry exactly as `postman/COLLECTION_DESIGN.md` §9 says, in Postman Collection v2.1. **Every assertion value comes from the final case** (status, body checks, read-back): never from a response you observe. A test of a value that rests on an `[ASSUMPTION]` flag ends with `(assumption)` (design decision 5).
- Data-driven folders: their data file in `postman/data/` (prefix `fr08_`) with the columns of the design, one row per case, the case ID in a column, and the case ID at the start of every test name (`--id-from assertion`).

## Shared files (another session writes to them at the same time)

- **Never write `postman/HW06_EShop_API.postman_collection.json` yourself.** Build your pool's part in your scratch folder `/tmp/claude-1000/s/535116457231/scratchpad/pool-b/` as `fragment.json` = `{"folder": <the whole top-level folder "Pool B – FR-08 Checkout">, "variable": [<every b… variable>]}` (start from the current folder and variables read from the collection file), then write it with `python3 scripts/collection_pool.py put b /tmp/claude-1000/s/535116457231/scratchpad/pool-b/fragment.json`. That script re-reads the file under a lock and replaces only your pool's folder and variables. Check the result with `python3 scripts/collection_pool.py show b`. Run `put` again after every fix.
- **The backend: only through `scripts/with_backend.sh`.** It waits for the other session's run to finish, starts a fresh backend, runs your command and stops it. Never start, stop or `kill` a backend yourself; never `pkill`.
- Do not change the collection-level scripts, the environment file, `postman/COLLECTION_DESIGN.md`, or any file of pool A or pool C. A change you need there: describe it in your report.

## Self-verification and dev run (required, before you return)

1. **Static check:** the collection parses after `put`; every case ID of the scope has its request(s) or data row, named as the design says; no test is always true; no check sits inside an `if` that skips it; the setup folder is the first sub-folder of `Pool B – FR-08 Checkout`.
2. **Dev run** (an agent run, not an official run), from the working directory, one command per Newman run:

   ```bash
   scripts/with_backend.sh -- \
     skills/scripts/run_with_evidence.sh evidence/runs/<YYYYMMDD-HHMM>_dev-pool-b-R2 --run-by agent \
       --info "base URL=http://localhost:3000" --info "system commit=85af3ba" --info "purpose=dev run of pool B batch R2" \
       --version-cmd "npx newman --version" -- \
       npx newman run postman/HW06_EShop_API.postman_collection.json -e postman/environments/local.postman_environment.json \
         --folder "FR-08 Setup" --folder "FR-08 Domain – cart, owner, default address" --folder "FR-08 State transitions" --folder "FR-08 Security – auth matrix"  -r cli,json \
         --reporter-json-export evidence/runs/<YYYYMMDD-HHMM>_dev-pool-b-R2/report.json
   python3 skills/api-test-automation/scripts/newman_results.py evidence/runs/<YYYYMMDD-HHMM>_dev-pool-b-R2/report.json \
     --console evidence/runs/<YYYYMMDD-HHMM>_dev-pool-b-R2/console.log [--id-from assertion] > evidence/runs/<YYYYMMDD-HHMM>_dev-pool-b-R2/results.md
   ```

   Add `--id-from assertion` to `newman_results.py` for a data-driven run. If a run cannot be made, stop and report `[BLOCKED] run – <reason>` with the error text. Check in `console.log` that `FR-08 Setup` ran first and that the `X-Student-Id` line is printed for the requests.
3. **Triage every failed case**, citing the `console.log` line or `report.json`:
   - **test defect** (a wrong request, script or assertion that does not match the final case): fix it, `put` again, then run again into a **new** evidence folder;
   - **candidate product defect** or **specification-gap finding** (the request matches the final case, and the system answers differently): do **not** change the request or the assertion; record it;
   - **environment** (lock, port busy, backend not up): run again into a new folder.
   At most two fix rounds; what is left goes into your report with its evidence.
4. Write the summary into the `## Results` section of each evidence folder's `README.md`: counts with the file they come from, failures first with their `console.log` line, cases not run, anything not verified.

Do not commit and do not run `git add`. Do not edit any file other than your `fragment.json`, the data file(s) of this batch, your scratch folder and your evidence folders; the collection changes only through `collection_pool.py put b`.

## What to return (your final message)

1. The files you opened and the files you wrote.
2. The requests and data rows added, per case ID.
3. **Run evidence (raw output):** for each run, the evidence folder and the exit code, and, copied verbatim from `results.md`, the run line, the rows of the failed cases and the counts lines.
4. The triage of every failed case: verdict (proposed), reason, evidence line. Test defects fixed, and how.
5. Anything you could not check: `Not verified: <what> – <why>`.
