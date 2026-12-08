# Sub-agent brief – pool A, CI workflow (draft and local check)

Sent by the orchestrator (Claude Code, claude-opus-5-5) on 08/12/2026 to a fresh general-purpose sub-agent. Verbatim below.

---

You are a sub-agent. Do exactly one task: **draft the GitHub Actions pipeline for the API tests of pool A**, and check it locally with real Newman runs. The orchestrator reviews your work, commits it, pushes it and watches the real GitHub run. **You do not commit, push, or call `gh`.**

Working directory: `/home/hg/source/software-testing/week06`.

## Decisions already taken by the student (08/12/2026): follow them, do not reopen them

From `CLAUDE.md` › "CI/CD (brief §6)":

- **Two Newman groups.**
  - The **gate** group runs the cases that pass on the current system, and decides the job result.
  - The **known-defects** group runs the cases whose failure is a confirmed product defect or a specification-gap finding. It runs in steps with `continue-on-error: true`, so the HTML report still shows them failing.
- **How the groups are separated.**
  - The list of known-defect case IDs lives in a CI-only environment file.
  - The collection skips the requests of the other group with `pm.execution.skipRequest()`.
  - **Never weaken, remove or rename an assertion**, and never change a case request's body, URL or tests.
- **Now:** the workflow, checked with pool A. The two sample commits and `ci/CI_REPORT.md` §2–3 come later, after pools B and C. Do not make them.

## Read these files, and nothing else

1. `skills/shared-rules.md`: §1 (facts and markers) and §2 (real runs and their evidence).
2. `skills/api-test-automation/SKILL.md`: "**Core rules:**", "Run and triage", "CI pipeline".
3. `skills/api-test-automation/templates/api-tests.yml`: the starting point of the workflow.
4. `apis/pool-a/04_execution.md`. §1 gives the results; §3 is the triage, **confirmed by the student**. The known-defect list is exactly the 35 IDs with a verdict in §3 (every failed case, A-041 included).
5. `postman/COLLECTION_DESIGN.md`: the folder table and the data-driven design, to know which requests belong to a case.
6. `postman/HW06_EShop_API.postman_collection.json`, `postman/environments/local.postman_environment.json`, `postman/data/*.json`. Read the collection with a script of your own in `/tmp/claude-1000/s/511220597062/scratchpad/`, not by eye.
7. `package.json`, `package-lock.json` (the test tools).
8. `ci/CI_REPORT.md` (the skeleton).
9. The evidence of the student's official run, `evidence/runs/20261208-1357_official-pool-a-*/` (`command.txt`, `results.md`). These are the commands CI must reproduce.

`CLAUDE.md` is loaded for you automatically. **Do not open or search:** `eshop-sut/` (except the two facts below), `code-facts.md`, `spec/`, `bugs/`, other weeks' folders, the web.

Facts about the system under test, checked by the orchestrator:
- The backend lives in the folder `backend/` of `ttbhanh/eshop-sut`, commit `85af3ba`. The repo is public.
- The backend has a `package.json` and a `package-lock.json`, with `sqlite3` among its dependencies. It starts with `node server.js` on port 3000, and every start drops and re-seeds the database.
- `GET /api/products` answers without login.

## What to build

1. **Skip logic in the collection-level pre-request script.** Keep the two existing lines (the `X-Student-Id` upsert and the `console.log`) first and unchanged. Then add the skip logic:
   - Read two variables, `knownDefectCases` (a comma-separated list of IDs) and `ciGroup` (`gate`, `known-defects`, or empty).
   - **When `ciGroup` is empty or not set, nothing is skipped.** The local runs and the student's official command must behave exactly as before.
   - Take the request's case ID from its name prefix (`A-001 …`). For the shared requests of the data-driven folders, take it from `pm.iterationData.get('caseId')`. Check the data files for the exact key name.
   - In group `gate`, skip every request of a listed case. In group `known-defects`, skip every request of a case that is not listed.
   - Log one `console.log` line per skipped request (`'skip', <ID>, <ciGroup>`), so the console shows why the request was skipped.
   - Collection-level pre-request scripts run before the request's own pre-request script. Check in a real run that a skipped request runs neither its own scripts nor its tests.
2. **`postman/environments/ci.postman_environment.json`.**
   - Copy the values of `local`: `baseUrl` `http://localhost:3000`, `studentId` `23120046`, the empty tokens.
   - Add `knownDefectCases`, the 35 IDs of `04_execution.md` §3 in ID order.
   - Leave `ciGroup` out of the file. Each workflow step sets it with `--env-var "ciGroup=gate"` or `--env-var "ciGroup=known-defects"`. Check that this Newman flag exists with `npx newman run --help`.
3. **`.github/workflows/api-tests.yml`,** from the template. Requirements:
   - **Triggers:** `push` limited by `paths` to `postman/**`, `.github/workflows/**`, `package.json` and `package-lock.json`, plus `workflow_dispatch`.
   - **SUT:** check out `ttbhanh/eshop-sut` at `85af3ba` into `sut/`. Use Node 22; local runs used v22.22.1.
   - **Install:** `npm ci` for the tests, `npm ci` in `sut/backend`.
   - **Start:** start the backend in the background with its log in `$RUNNER_TEMP`, then wait for `GET /api/products`.
   - **Gate group:** three Newman steps, in the same order and with the same folders and data files as the official run (main folders, then forgot-data, then reset-data), each with `-e postman/environments/ci.postman_environment.json --env-var "ciGroup=gate"`.
   - **Known-defects group:** the same three steps with `ciGroup=known-defects` and `continue-on-error: true`.
   - **Reports:** each step writes `-r cli,json,htmlextra` (add `junit` if you see a use for it) into its own folder under `reports/ci/<group>-<run>/`.
   - **Gate steps and the job result:** a failing gate step must not stop the other gate steps from running. Use `if: always()` on the later steps, or an equivalent, and say which. The job must still end red when any gate step failed.
   - **Last steps:** print the backend log (`if: always()`), then upload `reports/ci/` as one artifact (`if: always()`).
   - Do not add secrets. No step may need one.
4. **`ci/CI_REPORT.md` › "1. Pipeline configuration" only.** Fill the header table rows Trigger, Test command and Report artifact. Then explain, in a few bullets each:
   - the steps of the workflow;
   - the two groups and where the list of IDs comes from (`04_execution.md` §3, the student's decision of 08/12/2026);
   - how a case moves between groups;
   - how the "one failing case" sample commit will be made later (move one ID out of `knownDefectCases`).
   Leave §2 and §3 empty.

## Check it locally (real runs, shared rules §2)

Start the backend as `CLAUDE.md` says, on its own lines: `cd eshop-sut/backend`, then `node server.js > /dev/null 2>&1 &` and `BPID=$!`. Stop it with `kill $BPID`. **Never use `pkill`**, because other node apps run on this machine. Restart the backend before each group, so each group starts from the seed, as the CI job does once per job.

Run each Newman call through `skills/scripts/run_with_evidence.sh evidence/runs/<YYYYMMDD-HHMM>_ci-local-<group>-<run> --run-by agent --info "base URL=http://localhost:3000" --info "system commit=85af3ba" --info "purpose=local check of the CI groups" --version-cmd "npx newman --version" -- …`, with the same Newman options as the workflow step. Then build `results.md` with `python3 skills/api-test-automation/scripts/newman_results.py <run>/report.json --id-from assertion --console <run>/console.log > <run>/results.md`.

Expected results. Report what you get; never adjust a list to make them come true:
- **Gate:** 39 cases executed, 39 passed, 0 failed, across the three runs, with no known-defect ID among the executed cases.
- **Known-defects:** 35 cases executed, all failed with the same first failure as in the official run's `results.md`, and no gate ID executed.
- **Without `ciGroup`:** one run of the main folders with `-e postman/environments/local.postman_environment.json`. Same per-case results as the official main run, with nothing skipped.

Run the GitHub Actions workflow file through a YAML parser (`python3 -c "import yaml,sys; yaml.safe_load(open(sys.argv[1]))" .github/workflows/api-tests.yml`). If `yaml` is missing, say so; do not install packages globally.

Write the Results section of each evidence folder's `README.md` (shared rules §2: counts with their source file, failures first, cases not run, anything not verified).

## Your final report

1. **Files changed or created,** each with one line on what changed. For the collection: the new collection-level pre-request script, verbatim, and a statement, checked with a script, that no request, test or data row changed.
2. **The workflow, verbatim.**
3. **Run evidence (raw output),** for each local run:
   - the folder;
   - the exit code;
   - the Newman summary table, copied from `console.log`;
   - the first line of `results.md`;
   - the executed / passed / failed counts by group.
4. **What could not be checked locally:** for example, the runner's `npm ci` of `sqlite3`, or the artifact upload. Mark each one `Not verified: <what> – <why>`.
5. **Open points for the orchestrator.** List only real ones.
