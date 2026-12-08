# Sub-agent brief – pool C, Apply the request review decisions and run the whole pool

Sent by the orchestrator (Claude Code, claude-opus-5-5) on 09/12/2026 to a fresh general-purpose sub-agent. Verbatim below.

---

You are a sub-agent. Do exactly one task: **apply the student's decisions on the review of the pool C requests** to the collection, then run the **whole of pool C** once against freshly started local backends, as the official runs will run it, and triage the result.

Working directory: `/home/hg/source/software-testing/week06`.

## Read these files, and nothing else

1. `skills/shared-rules.md`: section 1, section 2 and the last bullet of section 3 (fix rounds).
2. `skills/api-test-automation/SKILL.md`: the bullets under "**Core rules:**", "Requests of one API", "From the case format to a request", "Run and triage".
3. `postman/COLLECTION_DESIGN.md`: the header, §1–§8, "Pre-run results (08/12/2026)", §9.11 (request rules for both pools) and **all of §10** (pool C). Do not read the other pool's section (§9 except §9.11).
4. `postman/REQUEST_REVIEW.md`: only the section `## Pool C – FR-15`.
5. `CLAUDE.md` (loaded for you), `code-facts.md`, `postman/environments/local.postman_environment.json`.
6. From `postman/HW06_EShop_API.postman_collection.json`: the collection-level scripts, the folder `Pool C – FR-15 Product management` and the `c…` variables only, printed by a script of yours in `/tmp/claude-1000/s/535116457231/scratchpad/pool-c/`. The data files `postman/data/fr15_*.json`.
7. The final cases: `apis/pool-c/01_generation.md` (`## 0` and the rows you change), `apis/pool-c/02_audit.md` (§1 rows and §2, including its last row: the request review decisions of 09/12/2026), `apis/pool-c/03_extension.md`.

**Do not open or search** anything else: not `eshop-sut/` code, not `spec/`, not `bugs/`, not `apis/pool-a/` or `apis/pool-b/`, not the other pool's data or probe files, not earlier evidence folders, not the source of the scripts you run, not the web. Call `scripts/with_backend.sh` only with the commands below: it starts a backend for any argument, `--help` included.

## What to change (the student's decisions on the request review, 09/12/2026, recorded in the last row of `apis/pool-c/02_audit.md` §2)

1. **C-071, C-072, C-073, C-074 – the full-list read-back line.** The audit now says (corrections of C-071..C-073 and the new correction of C-074): `read-back: GET /api/products → none body[*].name == "HW06-C <ID> <run id>"`. Change the test in each case's full-list read-back request: it checks that no item's `name` equals the name the case request sent, and its name is that line with the case ID first and `(assumption)` at the end (field-name flag, decision 5a), replacing the old `none body[*].description …` test. Keep the request names (`read-back 1` by id, `read-back 2` full list: REQUEST_REVIEW finding #2 needs no change).
2. **C-105:** no change (decision: the two identical test names stay).

Nothing else changes.

## Shared files (another session may write to them at the same time)

- Never write the collection file yourself: build `/tmp/claude-1000/s/535116457231/scratchpad/pool-c/fragment.json` = `{"folder": <the whole folder "Pool C – FR-15 Product management">, "variable": [<every c… variable>]}` from the current file, then `python3 scripts/collection_pool.py put c /tmp/claude-1000/s/535116457231/scratchpad/pool-c/fragment.json`; check with `python3 scripts/collection_pool.py show c`. Change only the requests named above; every other request, folder and variable stays byte-equal (check it by script before `put`).
- The backend only through `scripts/with_backend.sh`; never start, stop or kill a backend yourself; never `pkill`. The other pool's runs wait for the same lock, so a run may start late.
- Do not change the collection-level scripts, the environment, `postman/COLLECTION_DESIGN.md`, `postman/REQUEST_REVIEW.md`, the case files or any file of pool A or pool B. Do not commit and do not run `git add`.

## Dev runs and triage (required, before you return)

1. **Static check:** the collection parses after `put`; the changed requests and tests are named as the design and the case say; no test is always true; no `pm.test` inside an `if`.
2. **Full dev runs of pool C** (agent runs, not the official runs: they check the whole pool once, as the official runs will run it), one command per run, in this order:

   ```bash
   scripts/with_backend.sh -- \
     skills/scripts/run_with_evidence.sh evidence/runs/<YYYYMMDD-HHMM>_dev-pool-c-full-main --run-by agent \
       --info "base URL=http://localhost:3000" --info "system commit=85af3ba" --info "purpose=full dev run of pool C before the official run (main)" \
       --version-cmd "npx newman --version" -- \
       npx newman run postman/HW06_EShop_API.postman_collection.json -e postman/environments/local.postman_environment.json \
         --folder "FR-15 Setup" --folder "FR-15 Main"  -r cli,json,htmlextra \
         --reporter-json-export evidence/runs/<same folder>/report.json --reporter-htmlextra-export evidence/runs/<same folder>/report.html
   python3 skills/api-test-automation/scripts/newman_results.py evidence/runs/<same folder>/report.json \
     --console evidence/runs/<same folder>/console.log > evidence/runs/<same folder>/results.md
   ```

   ```bash
   scripts/with_backend.sh -- \
     skills/scripts/run_with_evidence.sh evidence/runs/<YYYYMMDD-HHMM>_dev-pool-c-full-post --run-by agent \
       --info "base URL=http://localhost:3000" --info "system commit=85af3ba" --info "purpose=full dev run of pool C before the official run (post)" \
       --version-cmd "npx newman --version" -- \
       npx newman run postman/HW06_EShop_API.postman_collection.json -e postman/environments/local.postman_environment.json \
         --folder "FR-15 Setup" --folder "FR-15 POST rejections (data-driven)" -d postman/data/fr15_post_rejections.json -r cli,json,htmlextra \
         --reporter-json-export evidence/runs/<same folder>/report.json --reporter-htmlextra-export evidence/runs/<same folder>/report.html
   python3 skills/api-test-automation/scripts/newman_results.py evidence/runs/<same folder>/report.json \
     --console evidence/runs/<same folder>/console.log --id-from assertion > evidence/runs/<same folder>/results.md
   ```

   ```bash
   scripts/with_backend.sh -- \
     skills/scripts/run_with_evidence.sh evidence/runs/<YYYYMMDD-HHMM>_dev-pool-c-full-put --run-by agent \
       --info "base URL=http://localhost:3000" --info "system commit=85af3ba" --info "purpose=full dev run of pool C before the official run (put)" \
       --version-cmd "npx newman --version" -- \
       npx newman run postman/HW06_EShop_API.postman_collection.json -e postman/environments/local.postman_environment.json \
         --folder "FR-15 Setup" --folder "FR-15 PUT rejections (data-driven)" -d postman/data/fr15_put_rejections.json -r cli,json,htmlextra \
         --reporter-json-export evidence/runs/<same folder>/report.json --reporter-htmlextra-export evidence/runs/<same folder>/report.html
   python3 skills/api-test-automation/scripts/newman_results.py evidence/runs/<same folder>/report.json \
     --console evidence/runs/<same folder>/console.log --id-from assertion > evidence/runs/<same folder>/results.md
   ```

   ```bash
   scripts/with_backend.sh -- \
     skills/scripts/run_with_evidence.sh evidence/runs/<YYYYMMDD-HHMM>_dev-pool-c-full-delete --run-by agent \
       --info "base URL=http://localhost:3000" --info "system commit=85af3ba" --info "purpose=full dev run of pool C before the official run (delete)" \
       --version-cmd "npx newman --version" -- \
       npx newman run postman/HW06_EShop_API.postman_collection.json -e postman/environments/local.postman_environment.json \
         --folder "FR-15 Setup" --folder "FR-15 DELETE rejections (data-driven)" -d postman/data/fr15_delete_rejections.json -r cli,json,htmlextra \
         --reporter-json-export evidence/runs/<same folder>/report.json --reporter-htmlextra-export evidence/runs/<same folder>/report.html
   python3 skills/api-test-automation/scripts/newman_results.py evidence/runs/<same folder>/report.json \
     --console evidence/runs/<same folder>/console.log --id-from assertion > evidence/runs/<same folder>/results.md
   ```

3. **Compare with the batch dev runs** (`postman/COLLECTION_DESIGN.md` §10.11): for every case, say whether its result is the same as in its batch run. A case whose result changed: find why in `console.log` / `report.json` (a changed request of this task, run order or id parity, a test defect). A **test defect**: fix it, `put` again, rerun that one Newman run into a new folder (at most two fix rounds). A **candidate product defect** or **specification-gap finding**: record it, change nothing.
4. Write the summary into the `## Results` section of each evidence folder's `README.md`.

## What to return (your final message)

1. The files you opened and the files you wrote.
2. The requests changed, per case ID, with the test names before and after.
3. **Run evidence (raw output):** for each run, the evidence folder, the exit code, and, verbatim from `results.md`, the run line, the failed rows and the counts lines.
4. The comparison with the batch dev runs: the cases whose result changed, with the reason and the evidence line.
5. Anything you could not check: `Not verified: <what> – <why>`.
