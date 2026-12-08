# HW06 – CI/CD report

<!-- Brief §6 "Integrate into CI/CD" and §14: pipeline configuration + two sample runs (one all-passing, one with exactly one failing case), with screenshots and links. -->

| Item | Value |
| --- | --- |
| Pipeline | GitHub Actions, `.github/workflows/api-tests.yml` |
| Trigger | `push` that changes `postman/**`, `.github/workflows/**`, `package.json` or `package-lock.json` (any branch); `workflow_dispatch` (manual run) |
| SUT on the runner | `ttbhanh/eshop-sut` @ `85af3ba`, backend on `http://localhost:3000` |
| Test command | Newman 6.2.3 (`npm ci` from `package-lock.json`), six calls: `npx newman run postman/HW06_EShop_API.postman_collection.json -e postman/environments/ci.postman_environment.json --env-var "ciGroup=<gate\|known-defects>"` with the folders and data files of the official run (main folders; `FR-03 Forgot-password rejections (data-driven)` `-d postman/data/fr03_forgot_rejections.json`; `FR-03 Reset-password rejections (data-driven)` `-d postman/data/fr03_reset_rejections.json`), each `-r cli,json,htmlextra` |
| Report artifact | `api-test-reports`: the folder `reports/ci/` with one sub-folder per call (`gate-main`, `gate-forgot-data`, `gate-reset-data`, `known-defects-main`, `known-defects-forgot-data`, `known-defects-reset-data`), each with `report.html` (htmlextra) and `report.json` |

## 1. Pipeline configuration

**Steps of the workflow** (`.github/workflows/api-tests.yml`, one job on `ubuntu-latest`):

- Check out this repo, then `ttbhanh/eshop-sut` at commit `85af3ba` into `sut/`. Set up Node `22.22.1`, the version of the local runs.
- `npm ci` for the test tools (Newman and `newman-reporter-htmlextra` from `package-lock.json`), then `npm ci` in `sut/backend`.
- Start the backend in the background with `node server.js`, its log in `$RUNNER_TEMP/sut.log`. Wait up to 30 s for `GET http://localhost:3000/api/products` to answer `2xx`. A start drops and re-seeds the database, so the job starts from the seed data.
- Run the three gate calls, then the three known-defects calls (below). Each call writes `cli`, `json` and `htmlextra` reports into its own folder `reports/ci/<group>-<run>/`. No JUnit report: nothing in the job reads it.
- Always (`if: always()`): print the backend log, then upload `reports/ci/` as the artifact `api-test-reports`.
- The workflow needs no secret. The token values of the CI environment are empty, as in the local environment.

**Two groups of cases** (student decision of 08/12/2026, `CLAUDE.md` › CI/CD):

- **Gate:** the 39 cases that passed in the official run of pool A. These calls decide the job result: a failed gate call makes the job red.
- **Known defects:** the 35 cases whose failure is a confirmed product defect or a specification-gap finding. Their calls have `continue-on-error: true`, so their failures do not make the job red, and the HTML reports still show the failed assertions.
- **Where the list comes from:** `knownDefectCases` in `postman/environments/ci.postman_environment.json`, a CI-only environment. It holds exactly the 35 IDs with a verdict in the triage table of `apis/pool-a/04_execution.md` §3 (verdicts confirmed by the student on 08/12/2026; A-041 included). The local environment does not have it.
- **How a group is selected:** each call sets `--env-var "ciGroup=gate"` or `"ciGroup=known-defects"`. The collection-level pre-request script reads the case ID from the request name (`A-001 …`) or, in the data-driven folders, from the data row's `caseId`. It skips with `pm.execution.skipRequest()` every request of a case in the other group and prints `skip <ID> <group>` in the console. A skipped request runs neither its own scripts nor its tests. When `ciGroup` is not set (local and official runs), nothing is skipped. An unknown `ciGroup` value fails the run. No assertion, request or data row was changed to build the groups.
- **Gate calls after a failure:** the later calls run even when an earlier one failed. Every gate and known-defects step has `if: ${{ !cancelled() && steps.wait-api.outcome == 'success' }}`, instead of the default "only if everything before succeeded". The job still ends red, because a failed gate step has no `continue-on-error`.
- **Same backend for both groups:** the backend starts once per job, so the known-defects calls run after the gate calls on the same data. Each case registers its own accounts (`postman/COLLECTION_DESIGN.md` §1), so no case depends on another one.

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
| | | | |

## 3. Run with one failing case

| Commit | Run | Failing case | Executed / passed / failed | Screenshot |
| --- | --- | --- | --- | --- |
| | | | | |

## 4. Check runs of the workflow (pool A only, not the sample runs)

Real runs on GitHub Actions while the workflow was built with the pool A folders (CI decision 2-a of 08/12/2026). Counts from the downloaded artifact `api-test-reports`, through `newman_results.py --id-from assertion`.

| Commit | Run | Result | Cases |
| --- | --- | --- | --- |
| `f681d0d` | [48009839896](https://github.com/thhuon/hcmus-software-testing-hw06/actions/runs/48009839896) | Failure at "Check out the system under test": `actions/checkout` read the short SHA `85af3ba` as a branch name (`fetch … +refs/heads/85af3ba*`). Workflow defect, fixed in `ef9bc57` (full SHA) | none run |
| `ebab180` | [48009896782](https://github.com/thhuon/hcmus-software-testing-hw06/actions/runs/48009896782) | Same failure (pushed before the fix) | none run |
| `ef9bc57` | [48010038557](https://github.com/thhuon/hcmus-software-testing-hw06/actions/runs/48010038557) | **Success** (job green, 1 min 18 s). The three known-defects steps ended with exit code 1 under `continue-on-error` | Gate 39 executed / 39 passed / 0 failed (main 20, forgot-data 1, reset-data 18). Known defects 35 executed / 0 passed / 35 failed (14, 10, 11). Same per-group counts as the local checks `evidence/runs/20261208-1415_ci-local-*` |

Annotation on every run: "Node.js 20 is deprecated" for `actions/checkout@v4`, `actions/setup-node@v4`, `actions/upload-artifact@v4` (a warning; the actions ran on Node.js 24).
