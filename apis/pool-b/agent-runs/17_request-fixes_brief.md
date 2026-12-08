# Sub-agent brief – pool B, Apply the request review decisions and run the whole pool

Sent by the orchestrator (Claude Code, claude-opus-5-5) on 09/12/2026 to a fresh general-purpose sub-agent. Verbatim below.

---

You are a sub-agent. Do exactly one task: **apply the student's decisions on the review of the pool B requests** to the collection, then run the **whole of pool B** once against freshly started local backends, as the official runs will run it, and triage the result.

Working directory: `/home/hg/source/software-testing/week06`.

## Read these files, and nothing else

1. `skills/shared-rules.md`: section 1, section 2 and the last bullet of section 3 (fix rounds).
2. `skills/api-test-automation/SKILL.md`: the bullets under "**Core rules:**", "Requests of one API", "From the case format to a request", "Run and triage".
3. `postman/COLLECTION_DESIGN.md`: the header, §1–§8, "Pre-run results (08/12/2026)", and **all of §9** (pool B). Do not read the other pool's section (§10).
4. `postman/REQUEST_REVIEW.md`: only the section `## Pool B – FR-08`.
5. `CLAUDE.md` (loaded for you), `code-facts.md`, `postman/environments/local.postman_environment.json`.
6. From `postman/HW06_EShop_API.postman_collection.json`: the collection-level scripts, the folder `Pool B – FR-08 Checkout` and the `b…` variables only, printed by a script of yours in `/tmp/claude-1000/s/535116457231/scratchpad/pool-b/`. The data files `postman/data/fr08_*.json`.
7. The final cases: `apis/pool-b/01_generation.md` (`## 0` and the rows you change), `apis/pool-b/02_audit.md` (§1 rows and §2, including its last row: the request review decisions of 09/12/2026), `apis/pool-b/03_extension.md`.

**Do not open or search** anything else: not `eshop-sut/` code, not `spec/`, not `bugs/`, not `apis/pool-a/` or `apis/pool-c/`, not the other pool's data or probe files, not earlier evidence folders, not the source of the scripts you run, not the web. Call `scripts/with_backend.sh` only with the commands below: it starts a backend for any argument, `--help` included.

## What to change (the student's decisions on the request review, 09/12/2026, recorded in the last row of `apis/pool-b/02_audit.md` §2)

1. **B-021, B-023, B-046 – the state after the first checkout.** Their Preconditions say the first checkout "returned 2xx (1 order `pending`, cart emptied)". Right after the case's first-checkout setup request, add:
   - `<ID> setup cart after first checkout`: `GET /api/cart` with the buyer token; test `<ID> precondition: cart emptied by the first checkout (body length == 0)`;
   - for B-021 and B-023 also `<ID> setup orders after first checkout`: `GET /api/orders/my-orders` with the buyer token; test `<ID> precondition: one order after the first checkout (body length == 1)`.
   For B-046, add only the cart read. Keep the existing `first checkout status 2xx` precondition.
2. **B-022, B-024, B-049 – no order after the refused call.** Right after the refused setup call, add `<ID> setup orders after refused checkout`: `GET /api/orders/my-orders` with the buyer token; test `<ID> precondition: no order after the refused checkout (body length == 0)`.
3. **B-028 – the `exp` precondition.** Replace the test `B-028 precondition: expired token exp is in the past` (true by construction: REQUEST_REVIEW finding #1) by a test of the same name that decodes the payload of the token actually sent (`bExpiredToken`, base64url middle part) at test time and checks `exp < Math.floor(Date.now() / 1000)`; keep `payload id == bBuyerId`.

Every added request is `noauth` with the explicit `Authorization: Bearer {{bBuyerToken}}` header, like the other setup reads of pool B, and its tests start with the case ID. Nothing else changes.

## Shared files (another session may write to them at the same time)

- Never write the collection file yourself: build `/tmp/claude-1000/s/535116457231/scratchpad/pool-b/fragment.json` = `{"folder": <the whole folder "Pool B – FR-08 Checkout">, "variable": [<every b… variable>]}` from the current file, then `python3 scripts/collection_pool.py put b /tmp/claude-1000/s/535116457231/scratchpad/pool-b/fragment.json`; check with `python3 scripts/collection_pool.py show b`. Change only the requests named above; every other request, folder and variable stays byte-equal (check it by script before `put`).
- The backend only through `scripts/with_backend.sh`; never start, stop or kill a backend yourself; never `pkill`. The other pool's runs wait for the same lock, so a run may start late.
- Do not change the collection-level scripts, the environment, `postman/COLLECTION_DESIGN.md`, `postman/REQUEST_REVIEW.md`, the case files or any file of pool A or pool C. Do not commit and do not run `git add`.

## Dev runs and triage (required, before you return)

1. **Static check:** the collection parses after `put`; the changed requests and tests are named as the design and the case say; no test is always true; no `pm.test` inside an `if`.
2. **Full dev runs of pool B** (agent runs, not the official runs: they check the whole pool once, as the official runs will run it), one command per run, in this order:

   ```bash
   scripts/with_backend.sh -- \
     skills/scripts/run_with_evidence.sh evidence/runs/<YYYYMMDD-HHMM>_dev-pool-b-full-main --run-by agent \
       --info "base URL=http://localhost:3000" --info "system commit=85af3ba" --info "purpose=full dev run of pool B before the official run (main)" \
       --version-cmd "npx newman --version" -- \
       npx newman run postman/HW06_EShop_API.postman_collection.json -e postman/environments/local.postman_environment.json \
         --folder "FR-08 Setup" --folder "FR-08 Domain – cart, owner, default address" --folder "FR-08 State transitions" --folder "FR-08 Security – auth matrix" --folder "FR-08 Security – object level, exposure, injection" --folder "FR-08 Schema and errors" --folder "FR-08 Added cases"  -r cli,json,htmlextra \
         --reporter-json-export evidence/runs/<same folder>/report.json --reporter-htmlextra-export evidence/runs/<same folder>/report.html
   python3 skills/api-test-automation/scripts/newman_results.py evidence/runs/<same folder>/report.json \
     --console evidence/runs/<same folder>/console.log > evidence/runs/<same folder>/results.md
   ```

   ```bash
   scripts/with_backend.sh -- \
     skills/scripts/run_with_evidence.sh evidence/runs/<YYYYMMDD-HHMM>_dev-pool-b-full-accepted --run-by agent \
       --info "base URL=http://localhost:3000" --info "system commit=85af3ba" --info "purpose=full dev run of pool B before the official run (accepted)" \
       --version-cmd "npx newman --version" -- \
       npx newman run postman/HW06_EShop_API.postman_collection.json -e postman/environments/local.postman_environment.json \
         --folder "FR-08 Setup" --folder "FR-08 Accepted bodies (data-driven)" -d postman/data/fr08_accepted_bodies.json -r cli,json,htmlextra \
         --reporter-json-export evidence/runs/<same folder>/report.json --reporter-htmlextra-export evidence/runs/<same folder>/report.html
   python3 skills/api-test-automation/scripts/newman_results.py evidence/runs/<same folder>/report.json \
     --console evidence/runs/<same folder>/console.log --id-from assertion > evidence/runs/<same folder>/results.md
   ```

   ```bash
   scripts/with_backend.sh -- \
     skills/scripts/run_with_evidence.sh evidence/runs/<YYYYMMDD-HHMM>_dev-pool-b-full-rejected --run-by agent \
       --info "base URL=http://localhost:3000" --info "system commit=85af3ba" --info "purpose=full dev run of pool B before the official run (rejected)" \
       --version-cmd "npx newman --version" -- \
       npx newman run postman/HW06_EShop_API.postman_collection.json -e postman/environments/local.postman_environment.json \
         --folder "FR-08 Setup" --folder "FR-08 Rejected bodies (data-driven)" -d postman/data/fr08_rejected_bodies.json -r cli,json,htmlextra \
         --reporter-json-export evidence/runs/<same folder>/report.json --reporter-htmlextra-export evidence/runs/<same folder>/report.html
   python3 skills/api-test-automation/scripts/newman_results.py evidence/runs/<same folder>/report.json \
     --console evidence/runs/<same folder>/console.log --id-from assertion > evidence/runs/<same folder>/results.md
   ```

3. **Compare with the batch dev runs** (`postman/COLLECTION_DESIGN.md` §9.11): for every case, say whether its result is the same as in its batch run. A case whose result changed: find why in `console.log` / `report.json` (a changed request of this task, run order or id parity, a test defect). A **test defect**: fix it, `put` again, rerun that one Newman run into a new folder (at most two fix rounds). A **candidate product defect** or **specification-gap finding**: record it, change nothing.
4. Write the summary into the `## Results` section of each evidence folder's `README.md`.

## What to return (your final message)

1. The files you opened and the files you wrote.
2. The requests changed, per case ID, with the test names before and after.
3. **Run evidence (raw output):** for each run, the evidence folder, the exit code, and, verbatim from `results.md`, the run line, the failed rows and the counts lines.
4. The comparison with the batch dev runs: the cases whose result changed, with the reason and the evidence line.
5. Anything you could not check: `Not verified: <what> – <why>`.
