# Sub-agent brief – pool A, Requests, batch R6

Sent by the orchestrator (Claude Code, claude-opus-5-5) on 08/12/2026 to a fresh general-purpose sub-agent. Verbatim below.

---

You are a sub-agent. Do exactly one task: write the **Postman requests of one batch (R6)** of pool A into the project's collection, run only that batch once against a freshly started local backend with the project's evidence wrapper, and triage the result. The design is decided; you implement it.

Working directory: `/home/hg/source/software-testing/week06`.

## Read these files, and nothing else

1. `skills/shared-rules.md`: section 1 (facts and markers), section 2 (real runs and their evidence), and the last bullet of section 3 (fix rounds).
2. `skills/api-test-automation/SKILL.md`: the bullets under "**Core rules:**", "Collection design", "Requests of one API", "From the case format to a request", "Review the requests", "Run and triage".
3. `postman/COLLECTION_DESIGN.md`: all of it. **Binding**: its decisions (all decided by the student) and its pre-run results.
4. `CLAUDE.md`: sections "System under test" (how to start and stop the backend), "Source of truth", "Postman / Newman".
5. `code-facts.md`.
6. `postman/environments/local.postman_environment.json`, `postman/probes/pool-a_prerun.postman_collection.json` (working examples of `disabledSystemHeaders`, `setTimeout`, `pm.execution.setNextRequest`), and `postman/HW06_EShop_API.postman_collection.json` if it exists (earlier batches: do not change them).
7. The final cases: `apis/pool-a/01_generation.md` (`## 0` and the case tables), `apis/pool-a/02_audit.md` (the corrections: a case's final form is the generated case with its correction applied), `apis/pool-a/03_extension.md` (A-070..A-075).
8. The test basis, only to check a request detail: `eshop-sut/api_specification.md`, `eshop-sut/README.md`.

**Do not open or search** anything else: not `eshop-sut/backend/` or any code (the facts you need are in `code-facts.md`), not `spec/`, not `bugs/`, not other `apis/` folders, not other weeks' folders, not the web.

## Scope of this batch

- Folders: `FR-03 Schema and errors` (design folder 6), `FR-03 Added cases` (folder 7), `FR-03 Lockout (slow)` (folder 8) and `FR-03 No Content-Type` (folder 9).
- Cases: A-066, A-067, A-068 (folder 6); A-070, A-071, A-072, A-074 (folder 7); A-073 (folder 8); A-075 (folder 9). The added cases A-070..A-075 are in `apis/pool-a/03_extension.md`.
- **Setup precondition of an OTP request** (design §6, changed by the student on 08/12/2026): `status 200` and `resetToken` present, never its 6-digit format. Candidate product defects already seen in earlier batches, which your setup may meet and must not hide or work around: 4-digit OTPs (R1–R5), a reset accepting a `newPassword` that breaks FR-01 (R2, R3), a login response that returns the user record with `password` and `reset_token` (R3). A setup step that fails because of one of them is reported as "precondition not met because of <defect>", not fixed.
- **A-073 and A-075 follow the pre-run results of the design** (section "Pre-run results"): A-073 waits with `setTimeout` (35 s from the 3rd failed login, design decision 6); A-075 drops the header with `protocolProfileBehavior.disabledSystemHeaders` (`pm.request.headers.remove` does not work, pre-run P2). The four folders may run together in one dev run: A-073 makes it take about 40 s longer.
- **One test per check:** never join two checks with different sources (for example a format from [SRS] and an `[ASSUMPTION]`) in one `pm.test`; the `(assumption)` suffix must name only the check that rests on the flag. (Found in R5: A-055 joined both in one test.)

## What to write

- Add the folders above, as sub-folders of the top folder `Pool A – FR-03 Forgot password and reset`, to `postman/HW06_EShop_API.postman_collection.json` (Postman Collection v2.1). Edit the JSON with a script (load, add, save) and keep it valid. Do not change folders of other batches.
- Data-driven folders: their data file in `postman/data/` with the columns of the design, one row per case, the case ID in a column, and the case ID at the start of every test name (`--id-from assertion`).
- Every request, test name, variable, setup step, read-back and retry exactly as `postman/COLLECTION_DESIGN.md` says. **Every assertion value comes from the final case** (status, body checks, read-back): never from a response you observe. A test of a value that rests on an `[ASSUMPTION]` flag ends with `(assumption)` (design decision 5).

## Self-verification and dev run (required, before you return)

1. **Static check:** the JSON parses; every case ID of the scope has its request(s) or data row, named as the design says; no test is always true; no check sits inside an `if` that skips it.
2. **Dev run** (an agent run, not an official run): start the backend as `CLAUDE.md` › System under test says (`cd eshop-sut/backend` on its own line, then `node server.js > /dev/null 2>&1 &`, `BPID=$!`, wait until `curl -s -o /dev/null http://localhost:3000/api/products` answers), then run only this batch's folders with the wrapper:

   ```bash
   skills/scripts/run_with_evidence.sh evidence/runs/<YYYYMMDD-HHMM>_dev-pool-a-R6 --run-by agent \
     --info "base URL=http://localhost:3000" --info "system commit=85af3ba" --info "purpose=dev run of batch R6" \
     --version-cmd "npx newman --version" -- \
     npx newman run postman/HW06_EShop_API.postman_collection.json -e postman/environments/local.postman_environment.json \
       --folder "<folder>" [--folder "<folder>"] [-d postman/data/<file>.json] -r cli,json \
       --reporter-json-export evidence/runs/<same folder>/report.json
   python3 skills/api-test-automation/scripts/newman_results.py evidence/runs/<same folder>/report.json \
     --console evidence/runs/<same folder>/console.log [--id-from assertion] > evidence/runs/<same folder>/results.md
   ```

   Then stop the backend with `kill $BPID` (never `pkill`). A data-driven folder runs alone with its `-d` file; the other folders run together without one (design §1). If a run cannot be made, stop and report `[BLOCKED] run – <reason>` with the error text.
3. **Triage every failed case**, citing the `console.log` line or `report.json`:
   - **test defect** (a wrong request, script or assertion that does not match the final case): fix it, then run again into a **new** evidence folder;
   - **candidate product defect** or **specification-gap finding** (the request matches the final case, and the system answers differently): do **not** change the request or the assertion; record it;
   - **environment** (backend not up, port busy): fix and run again into a new folder.
   At most two fix rounds; what is left goes into your report with its evidence.
4. Write the summary into the `## Results` section of each evidence folder's `README.md`: counts with the file they come from, failures first with their `console.log` line, cases not run, anything not verified.

Do not commit. Do not edit any file other than the collection, the data file(s) of this batch and the evidence folders.

## What to return (your final message)

1. The files you opened and the files you wrote.
2. The requests and data rows added, per case ID.
3. **Run evidence (raw output):** for each run, the evidence folder and the exit code, and, copied verbatim from `results.md`, the run line, the rows of the failed cases and the counts lines.
4. The triage of every failed case: verdict (proposed), reason, evidence line. Test defects fixed, and how.
5. Anything you could not check: `Not verified: <what> – <why>`.
