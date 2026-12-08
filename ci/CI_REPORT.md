# HW06 – CI/CD report

<!-- Brief §6 "Integrate into CI/CD" and §14: pipeline configuration + two sample runs (one all-passing, one with exactly one failing case), with screenshots and links. -->

| Item | Value |
| --- | --- |
| Pipeline | GitHub Actions, `.github/workflows/api-tests.yml` |
| Trigger | `push` that changes `postman/**`, `.github/workflows/**`, `package.json` or `package-lock.json` (any branch); `workflow_dispatch` (manual run) |
| SUT on the runner | `ttbhanh/eshop-sut` @ `85af3ba`, backend on `http://localhost:3000` |
| Test command | Newman 6.2.3 (`npm ci` from `package-lock.json`), 20 calls (10 per group): `npx newman run postman/HW06_EShop_API.postman_collection.json -e postman/environments/ci.postman_environment.json --env-var "ciGroup=<gate\|known-defects>"` with the folders and data files of each pool's official runs (`command.txt` of `evidence/runs/20261208-1357_official-pool-a-*`, `20261209-0331_official-pool-b-*`, `20261209-0337_official-pool-c-*`), each `-r cli,json,htmlextra`. The calls are listed in §1 |
| Report artifact | `api-test-reports`: the folder `reports/ci/` with one sub-folder per call (§1), each with `report.html` (htmlextra) and `report.json` |

## 1. Pipeline configuration

**Steps of the workflow** (`.github/workflows/api-tests.yml`, one job on `ubuntu-latest`):

- Check out this repo, then `ttbhanh/eshop-sut` at commit `85af3ba` into `sut/`. Set up Node `22.22.1`, the version of the local runs.
- `npm ci` for the test tools (Newman and `newman-reporter-htmlextra` from `package-lock.json`), then `npm ci` in `sut/backend`.
- Start the backend in the background with `node server.js`, its log in `$RUNNER_TEMP/sut.log`. Wait up to 30 s for `GET http://localhost:3000/api/products` to answer `2xx`. A start drops and re-seeds the database, so the job starts from the seed data.
- Run the ten gate calls (pool A, then B, then C), then the ten known-defects calls in the same order (table below). Each call writes `cli`, `json` and `htmlextra` reports into its own folder under `reports/ci/`. No JUnit report: nothing in the job reads it.
- Always (`if: always()`): print the backend log, then upload `reports/ci/` as the artifact `api-test-reports`.
- The workflow needs no secret. The token values of the CI environment are empty, as in the local environment.

**Newman calls** (folders and data files as in the official runs; report folder per group: `reports/ci/<gate|known-defects>-<suffix>/`):

| Pool | Run | `--folder` | `-d` | Report folder suffix |
| --- | --- | --- | --- | --- |
| A | main | `FR-03 Domain – forgot-password`, `FR-03 Domain – reset-password`, `FR-03 State transitions`, `FR-03 Security`, `FR-03 Schema and errors`, `FR-03 Added cases`, `FR-03 Lockout (slow)`, `FR-03 No Content-Type` | | `main` |
| A | forgot-password data rows | `FR-03 Forgot-password rejections (data-driven)` | `postman/data/fr03_forgot_rejections.json` | `forgot-data` |
| A | reset-password data rows | `FR-03 Reset-password rejections (data-driven)` | `postman/data/fr03_reset_rejections.json` | `reset-data` |
| B | main | `FR-08 Setup`, `FR-08 Domain – cart, owner, default address`, `FR-08 State transitions`, `FR-08 Security – auth matrix`, `FR-08 Security – object level, exposure, injection`, `FR-08 Schema and errors`, `FR-08 Added cases` | | `pool-b-main` |
| B | accepted bodies data rows | `FR-08 Setup`, `FR-08 Accepted bodies (data-driven)` | `postman/data/fr08_accepted_bodies.json` | `pool-b-accepted` |
| B | rejected bodies data rows | `FR-08 Setup`, `FR-08 Rejected bodies (data-driven)` | `postman/data/fr08_rejected_bodies.json` | `pool-b-rejected` |
| C | main | `FR-15 Setup`, `FR-15 Main` | | `pool-c-main` |
| C | POST rejections data rows | `FR-15 Setup`, `FR-15 POST rejections (data-driven)` | `postman/data/fr15_post_rejections.json` | `pool-c-post` |
| C | PUT rejections data rows | `FR-15 Setup`, `FR-15 PUT rejections (data-driven)` | `postman/data/fr15_put_rejections.json` | `pool-c-put` |
| C | DELETE rejections data rows | `FR-15 Setup`, `FR-15 DELETE rejections (data-driven)` | `postman/data/fr15_delete_rejections.json` | `pool-c-delete` |

Step names start with the group and the pool (`Gate – pool B main folders`, `Known defects – pool C PUT rejections data rows` …). Pool A's steps were renamed the same way (`Gate – pool A …`, `Known defects – pool A …`), accepted by the student on 09/12/2026; their report folders are unchanged.

**Two groups of cases** (student decision of 08/12/2026, `CLAUDE.md` › CI/CD):

- **Gate:** 74 cases that passed in the official runs: pool A 39, pool B 4, pool C 31 (the official runs' passing cases minus the 8 pool C cases below). These calls decide the job result: a failed gate call makes the job red.
- **Known defects:** 178 cases: pool A 35, pool B 46, pool C 97. That is the 170 cases whose failure is a confirmed product defect, a specification-gap finding or a setup precondition that a product defect breaks, plus the 8 pool C cases whose result depends on the id parity (below). Their calls have `continue-on-error: true`, so their failures do not make the job red, and the HTML reports still show the failed assertions.
- **Not in CI:** C-066..C-070, not automated (`apis/pool-c/04_execution.md` §2). The 252 automated cases of the three pools are each in exactly one group.
- **Where the list comes from:** `knownDefectCases` in `postman/environments/ci.postman_environment.json`, a CI-only environment. It holds the 170 IDs of the three triage tables, every failed case of the official runs whatever its verdict, plus 8 pool C IDs that passed (see "Difference from the triage tables"): `apis/pool-a/04_execution.md` §3 (35 IDs, verdicts confirmed by the student on 08/12/2026; A-041 included), `apis/pool-b/04_execution.md` §3 (46 IDs) and `apis/pool-c/04_execution.md` §3 (89 IDs), both confirmed by the student on 09/12/2026. The local environment does not have it.
- **Difference from the triage tables:** C-036, C-041, C-044, C-049, C-059, C-062, C-065 and C-082 passed in the official run (`evidence/runs/20261209-0337_official-pool-c-*`), on odd setup ids, so they are not in `apis/pool-c/04_execution.md` §3. Each of them reads `body.price` back with `GET /api/products/:id`, which returns the price as a string for an even id (BUG-15, [#15](https://github.com/thhuon/hcmus-software-testing-hw06/issues/15)). Skipping the known-defect cases in the gate changes the ids: in the local check with the 170 triage IDs, C-036, C-041, C-049, C-062 and C-082 failed on the even ids 22, 24, 26, 28 and 32 (`evidence/runs/20261209-0450_ci-local-bc-gate-c-main/`). The student decided on 09/12/2026 to list all 8 under known defects, with BUG-15 as the reason, so the gate does not depend on the id parity. In the known-defects group, these 8 and C-042, C-045, C-046, C-058, C-061, C-063 and C-105 may pass or fail with the parity; `continue-on-error` makes that harmless. In the local check with the 178 IDs, the 8 passed on odd ids and the other 7 failed (`evidence/runs/20261209-0511_ci-local-bc2-known-defects-c-main/`).
- **How a group is selected:** each call sets `--env-var "ciGroup=gate"` or `"ciGroup=known-defects"`. The collection-level pre-request script reads the case ID from the request name (`A-001 …`, `B-015 …`, `C-036 …`) or, in the data-driven folders, from the data row's `caseId`. In a data-driven run, the requests of `FR-08 Setup` / `FR-15 Setup` take the row's `caseId` too, so a gate data-driven call of pools B and C, whose rows are all known defects, sends no request. Setup requests of the single-case folders carry no case ID and always run. It skips with `pm.execution.skipRequest()` every request of a case in the other group and prints `skip <ID> <group>` in the console. A skipped request runs neither its own scripts nor its tests. When `ciGroup` is not set (local and official runs), nothing is skipped. An unknown `ciGroup` value fails the run. No assertion, request or data row was changed to build the groups.
- **Gate calls after a failure:** the later calls run even when an earlier one failed. Every gate and known-defects step has `if: ${{ !cancelled() && steps.wait-api.outcome == 'success' }}`, instead of the default "only if everything before succeeded". The job still ends red, because a failed gate step has no `continue-on-error`.
- **Same backend for both groups:** the backend starts once per job, so all 20 calls run on the same data, the known-defects calls after the gate calls. Pools A and B: each case registers its own accounts (`postman/COLLECTION_DESIGN.md` §1), so no case depends on another one. Pool C: each case creates its own products, but the ids they get depend on how many products were created before; skipping the other group's cases changes that count, and the read-back by id of an even id returns the price as a string (BUG-15, `postman/COLLECTION_DESIGN.md` §10.11 row R2). The gate therefore holds no case that reads the price by id (next bullet); local check with the 178 IDs: `evidence/runs/20261209-0510_ci-local-bc2-gate-c-main/`, 31 executed, 31 passed.

**How a case moves between groups:**

- Edit only the `knownDefectCases` value of `postman/environments/ci.postman_environment.json`: add an ID to move a case to the known-defects group, remove it to move the case to the gate.
- Change the list only when the triage changes: a fixed defect, a spec-gap finding resolved by the student, or a new confirmed defect. Each change cites the row of `04_execution.md` §3.
- The push of that file starts the workflow (`postman/**` trigger).

**Sample commit "one failing case"** (made later, after pools B and C):

- Remove exactly one ID from `knownDefectCases`, in its own commit. That case then runs in the gate, fails on its confirmed defect, and makes the job red with exactly one failed case in the gate reports.
- The known-defects group then has one case fewer. No assertion changes.
- The "all passing" sample is a run with the full list: every gate case passes, and the job is green.

## 2. Run with all API cases passing

| Commit | Run | Executed / passed / failed | Screenshot |
| --- | --- | --- | --- |
| [`546507b`](https://github.com/thhuon/hcmus-software-testing-hw06/commit/546507b) "[ci] Run the pool B and C folders in the gate and known-defects groups" | [48174194085](https://github.com/thhuon/hcmus-software-testing-hw06/actions/runs/48174194085), 09/12/2026 05:14–05:16 (+07:00), **success** (job green) | **Gate: 74 / 74 / 0** (pool A 39 = main 20, forgot-data 1, reset-data 18; pool B 4 = main 4; pool C 31 = main 31). Known defects (`continue-on-error`): 178 executed / 8 passed / 170 failed (pool A 35 / 0 / 35; pool B 46 / 0 / 46; pool C 97 / 8 / 89: the 8 passes are the id-parity cases of §1 on odd ids) | [run-all-passing.png](screenshots/run-all-passing.png) (the student, 09/12/2026 05:45: run summary, status Success, commit `546507b`; the 10 error annotations are the known-defects steps under `continue-on-error`) |

Counts from the run's artifact `api-test-reports`, through `newman_results.py --id-from assertion` (one `results.md` per call); they equal the second local copy of the job (`evidence/runs/20261209-05*_ci-local-bc2-*`). The gate data-driven calls of pools B and C execute 0 cases: every row of these folders is a known defect, so the collection script skips the whole row (§1). The "all passing" job is the one whose gate cases all pass; the known-defects steps show their failed assertions in the reports without making the job red.

## 3. Run with one failing case

| Commit | Run | Failing case | Executed / passed / failed | Screenshot |
| --- | --- | --- | --- | --- |
| [`7e9d14a`](https://github.com/thhuon/hcmus-software-testing-hw06/commit/7e9d14a) "[ci] Move B-032 into the gate as the sample run with one failing case": `B-032` removed from `knownDefectCases`, nothing else changed | [48174786774](https://github.com/thhuon/hcmus-software-testing-hw06/actions/runs/48174786774), 09/12/2026 05:17–05:20 (+07:00), **failure** at the step "Gate – pool B main folders" (every other step green) | **B-032** "buyer reads the other user's order": `B-032 status 403 (assumption)` got `200`, and the `absent` tests of `total_amount` and `shipping_address` fail ([BUG-11](https://github.com/thhuon/hcmus-software-testing-hw06/issues/11)) | **Gate: 75 / 74 / 1** (pool B main 5 / 4 / 1; every other gate call as in §2). Known defects: 177 executed (pool B main 24 / 0 / 24) | [run-one-failing.png](screenshots/run-one-failing.png) (the student, 09/12/2026 05:50: job log of the step "Gate – pool B main folders", Newman summary with 3 failed assertions and the three B-032 failures, `X-Student-Id: 23120046` line) |

Afterwards [`12f1feb`](https://github.com/thhuon/hcmus-software-testing-hw06/commit/12f1feb) put B-032 back in the list (a revert of `7e9d14a`); its run [48175369218](https://github.com/thhuon/hcmus-software-testing-hw06/actions/runs/48175369218) (09/12/2026 05:20–05:23) is green again. B-032 was chosen because its failure does not depend on the run order or on any id (a confirmed product defect, BUG-11).

## 4. Check runs of the workflow (pool A only, not the sample runs)

Real runs on GitHub Actions while the workflow was built with the pool A folders (CI decision 2-a of 08/12/2026). Counts from the downloaded artifact `api-test-reports`, through `newman_results.py --id-from assertion`.

| Commit | Run | Result | Cases |
| --- | --- | --- | --- |
| `f681d0d` | [48009839896](https://github.com/thhuon/hcmus-software-testing-hw06/actions/runs/48009839896) | Failure at "Check out the system under test": `actions/checkout` read the short SHA `85af3ba` as a branch name (`fetch … +refs/heads/85af3ba*`). Workflow defect, fixed in `ef9bc57` (full SHA) | none run |
| `ebab180` | [48009896782](https://github.com/thhuon/hcmus-software-testing-hw06/actions/runs/48009896782) | Same failure (pushed before the fix) | none run |
| `ef9bc57` | [48010038557](https://github.com/thhuon/hcmus-software-testing-hw06/actions/runs/48010038557) | **Success** (job green, 1 min 18 s). The three known-defects steps ended with exit code 1 under `continue-on-error` | Gate 39 executed / 39 passed / 0 failed (main 20, forgot-data 1, reset-data 18). Known defects 35 executed / 0 passed / 35 failed (14, 10, 11). Same per-group counts as the local checks `evidence/runs/20261208-1415_ci-local-*` |

Annotation on every run: "Node.js 20 is deprecated" for `actions/checkout@v4`, `actions/setup-node@v4`, `actions/upload-artifact@v4` (a warning; the actions ran on Node.js 24).
