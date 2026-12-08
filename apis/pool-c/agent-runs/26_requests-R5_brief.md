# Sub-agent brief – pool C, Requests, batch R5

Sent by the orchestrator (Claude Code, claude-opus-5-5) on 09/12/2026 to a fresh general-purpose sub-agent. Verbatim below.

---

You are a sub-agent. Do exactly one task: write the **Postman requests of one batch (R5)** of pool C into the project's collection, run only that batch against a freshly started local backend with the project's scripts, and triage the result. The design is decided; you implement it.

Working directory: `/home/hg/source/software-testing/week06`. Another session's sub-agent works on pool B at the same time, in the same repository and the same collection file: the rules under "Shared files" are there for that reason.

## Read these files, and nothing else

1. `skills/shared-rules.md`: section 1 (facts and markers), section 2 (real runs and their evidence), and the last bullet of section 3 (fix rounds).
2. `skills/api-test-automation/SKILL.md`: the bullets under "**Core rules:**", "Collection design", "Requests of one API", "From the case format to a request", "Review the requests", "Run and triage".
3. `postman/COLLECTION_DESIGN.md`: the header, §1–§8 (the general rules, written for pool A and binding for every pool), "Pre-run results (08/12/2026)", and **all of §10** (pool C: decided by the student, with its pre-run results). **Binding.** Do not read §9 (pool B), except §9.11 (the request rules for both pools).
4. `CLAUDE.md`: sections "System under test", "Source of truth", "Postman / Newman", "Parallel sessions".
5. `code-facts.md`.
6. `postman/environments/local.postman_environment.json`; `postman/probes/pool-c_prerun.postman_collection.json` (working examples of the header, body and token mechanisms that passed the pre-run, §10.10); `postman/probes/pool-a_prerun.postman_collection.json`.
7. `postman/HW06_EShop_API.postman_collection.json`: only the collection-level scripts and the folder `Pool C – FR-15 Product management` (earlier batches) with the `c…` variables. Load the file in a script and print only those parts; never print the other pools' folders.
8. The final cases: `apis/pool-c/01_generation.md` (`## 0` and the case tables), `apis/pool-c/02_audit.md` (§1 corrections and §2 decisions: a case's final form is the generated case with its correction applied), `apis/pool-c/03_extension.md` (C-125..C-133 and the coverage rows).
9. The test basis, only to check a request detail: `eshop-sut/api_specification.md`, `eshop-sut/README.md`.

**Do not open or search** anything else: not `eshop-sut/backend/` or any code (the facts you need are in `code-facts.md`), not `spec/`, not `bugs/`, not `apis/pool-b/` or `apis/pool-a/`, not the other pool's probe files or data files, not earlier evidence folders, not the source of the scripts you run, not other weeks' folders, not the web.

## Scope of this batch

- Folders: `FR-15 Main` › `FR-15 Security – injection (last)` (order 9) and `FR-15 DELETE rejections (data-driven)` (order 12) with its data file `postman/data/fr15_delete_rejections.json`.
- Cases: C-103, C-104, C-105, C-106, C-112, C-113, C-114 (7 single cases) and the 9 data rows of D3 (§10.4).
- Request rules from the review of the earlier batches (`COLLECTION_DESIGN.md` §10.11, rule text in §9.11 (the only part of §9 you may read)): every `no internal detail` test uses the pattern list already in the pool's earlier requests (the six patterns of pool A: copy it, do not write your own); a request that belongs to no case starts with `Pool C setup`, never with `FR-15`.
- Earlier batches of pool C are committed. Keep their sub-folders, requests and variables unchanged, unless a dev run of this batch shows that a shared `FR-15 Setup` request is wrong: then fix it and say so in your report. Insert this batch's sub-folders at the design's order, not at the end.

## What to write

- Every request, test name, variable, setup step, read-back and retry exactly as `postman/COLLECTION_DESIGN.md` §10 says, in Postman Collection v2.1. **Every assertion value comes from the final case** (status, body checks, read-back): never from a response you observe. A test of a value that rests on an `[ASSUMPTION]` flag ends with `(assumption)` (design decision 5).
- Data-driven folders: their data file in `postman/data/` (prefix `fr15_`) with the columns of the design, one row per case, the case ID in a column, and the case ID at the start of every test name (`--id-from assertion`).

## Shared files (another session writes to them at the same time)

- **Never write `postman/HW06_EShop_API.postman_collection.json` yourself.** Build your pool's part in your scratch folder `/tmp/claude-1000/s/535116457231/scratchpad/pool-c/` as `fragment.json` = `{"folder": <the whole top-level folder "Pool C – FR-15 Product management">, "variable": [<every c… variable>]}` (start from the current folder and variables read from the collection file), then write it with `python3 scripts/collection_pool.py put c /tmp/claude-1000/s/535116457231/scratchpad/pool-c/fragment.json`. That script re-reads the file under a lock and replaces only your pool's folder and variables. Check the result with `python3 scripts/collection_pool.py show c`. Run `put` again after every fix.
- **The backend: only through `scripts/with_backend.sh`.** It waits for the other session's run to finish, starts a fresh backend, runs your command and stops it. Never start, stop or `kill` a backend yourself; never `pkill`. Call it only with the dev-run commands below: it starts a backend for any argument, `--help` included.
- Do not change the collection-level scripts, the environment file, `postman/COLLECTION_DESIGN.md`, or any file of pool A or pool B. A change you need there: describe it in your report.

## Self-verification and dev run (required, before you return)

1. **Static check:** the collection parses after `put`; every case ID of the scope has its request(s) or data row, named as the design says; no test is always true; no check sits inside an `if` that skips it; the setup folder is the first sub-folder of `Pool C – FR-15 Product management`.
2. **Dev run** (an agent run, not an official run), from the working directory, one command per Newman run:

   ```bash
   scripts/with_backend.sh -- \
     skills/scripts/run_with_evidence.sh evidence/runs/<YYYYMMDD-HHMM>_dev-pool-c-R5-injection --run-by agent \
       --info "base URL=http://localhost:3000" --info "system commit=85af3ba" --info "purpose=dev run of pool C batch R5" \
       --version-cmd "npx newman --version" -- \
       npx newman run postman/HW06_EShop_API.postman_collection.json -e postman/environments/local.postman_environment.json \
         --folder "FR-15 Setup" --folder "FR-15 Security – injection (last)"  -r cli,json \
         --reporter-json-export evidence/runs/<YYYYMMDD-HHMM>_dev-pool-c-R5-injection/report.json
   python3 skills/api-test-automation/scripts/newman_results.py evidence/runs/<YYYYMMDD-HHMM>_dev-pool-c-R5-injection/report.json \
     --console evidence/runs/<YYYYMMDD-HHMM>_dev-pool-c-R5-injection/console.log [--id-from assertion] > evidence/runs/<YYYYMMDD-HHMM>_dev-pool-c-R5-injection/results.md
   ```

   ```bash
   scripts/with_backend.sh -- \
     skills/scripts/run_with_evidence.sh evidence/runs/<YYYYMMDD-HHMM>_dev-pool-c-R5-delete --run-by agent \
       --info "base URL=http://localhost:3000" --info "system commit=85af3ba" --info "purpose=dev run of pool C batch R5" \
       --version-cmd "npx newman --version" -- \
       npx newman run postman/HW06_EShop_API.postman_collection.json -e postman/environments/local.postman_environment.json \
         --folder "FR-15 Setup" --folder "FR-15 DELETE rejections (data-driven)" -d postman/data/fr15_delete_rejections.json -r cli,json \
         --reporter-json-export evidence/runs/<YYYYMMDD-HHMM>_dev-pool-c-R5-delete/report.json
   python3 skills/api-test-automation/scripts/newman_results.py evidence/runs/<YYYYMMDD-HHMM>_dev-pool-c-R5-delete/report.json \
     --console evidence/runs/<YYYYMMDD-HHMM>_dev-pool-c-R5-delete/console.log [--id-from assertion] > evidence/runs/<YYYYMMDD-HHMM>_dev-pool-c-R5-delete/results.md
   ```

   Add `--id-from assertion` to `newman_results.py` for a data-driven run. If a run cannot be made, stop and report `[BLOCKED] run – <reason>` with the error text. Check in `console.log` that `FR-15 Setup` ran first and that the `X-Student-Id` line is printed for the requests.
3. **Triage every failed case**, citing the `console.log` line or `report.json`:
   - **test defect** (a wrong request, script or assertion that does not match the final case): fix it, `put` again, then run again into a **new** evidence folder;
   - **candidate product defect** or **specification-gap finding** (the request matches the final case, and the system answers differently): do **not** change the request or the assertion; record it;
   - **environment** (lock, port busy, backend not up): run again into a new folder.
   At most two fix rounds; what is left goes into your report with its evidence.
4. Write the summary into the `## Results` section of each evidence folder's `README.md`: counts with the file they come from, failures first with their `console.log` line, cases not run, anything not verified.

Do not commit and do not run `git add`. Do not edit any file other than your `fragment.json`, the data file(s) of this batch, your scratch folder and your evidence folders; the collection changes only through `collection_pool.py put c`.

## What to return (your final message)

1. The files you opened and the files you wrote.
2. The requests and data rows added, per case ID.
3. **Run evidence (raw output):** for each run, the evidence folder and the exit code, and, copied verbatim from `results.md`, the run line, the rows of the failed cases and the counts lines.
4. The triage of every failed case: verdict (proposed), reason, evidence line. Test defects fixed, and how.
5. Anything you could not check: `Not verified: <what> – <why>`.
