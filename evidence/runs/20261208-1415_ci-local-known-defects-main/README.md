# Run evidence: 20261208-1415_ci-local-known-defects-main

| Item | Value |
| --- | --- |
| Run by | agent |
| Started / ended | 2026-12-08T14:15:52+07:00 / 2026-12-08T14:16:31+07:00 |
| Hostname | hg |
| Command | see [command.txt](command.txt) |
| Exit code | 1 |

## Files

| File | Size (bytes) |
| --- | ---: |
| [command.txt](command.txt) | 698 |
| [console.log](console.log) | 54112 |
| [environment.txt](environment.txt) | 439 |
| [exit_code.txt](exit_code.txt) | 2 |
| [report.html](report.html) | 1103187 |
| [report.json](report.json) | 1793812 |

## Results

**Local check of the CI groups** by the agent, `ciGroup=known-defects`, the `main` call of the workflow ([command.txt](command.txt)). Purpose: check that the collection-level skip logic selects the right cases; it is not an official run.

**Backend not restarted before this run.** Port 3000 was already served by a backend the agent did not start (PID 616353, `node server.js` in `eshop-sut/backend`, started 08/12/2026 13:56:50, the time of the student's official run), so the agent did not stop it (project rule: stop only the process you started) and ran against it ([environment.txt](environment.txt), `backend=`). The data were therefore not fresh from the seed. Each case registers its own accounts (`postman/COLLECTION_DESIGN.md` §1, isolation option a), so the cases do not depend on the seed state.

**Counts** (from [results.md](results.md), built from [report.json](report.json)): 14 executed, 0 passed, 14 failed, 0 without assertions. Newman: 153 items, 53 requests sent, 92 assertions, 20 failed; 53 test scripts and 170 pre-request scripts run, 0 and 0 failed (`run.stats` of report.json; Newman summary table at the end of [console.log](console.log)). Exit code 1 ([exit_code.txt](exit_code.txt)).

**Failures first.** First failure and `console.log` line from [results.md](results.md). The verdicts are the ones confirmed in `apis/pool-a/04_execution.md` §3; every case below is in `knownDefectCases`.

| Case | First failure | `console.log` line |
| --- | --- | ---: |
| A-001 | A-001 body.resetToken matches ^[0-9]{6}$: expected '3090' to match /^[0-9]{6}$/ | 12 |
| A-011 | A-011 body.resetToken matches ^[0-9]{6}$: expected '4240' to match /^[0-9]{6}$/ | 38 |
| A-023 | A-023 status 400 (assumption): expected response to have status code 400 but got 200 | 144 |
| A-041 | A-041 precondition: reset NewPa1! rejected (4xx): expected 200 to be within 400..499 | 231 |
| A-045 | A-045 body.resetToken matches ^[0-9]{6}$: expected '4267' to match /^[0-9]{6}$/ | 343 |
| A-053 | A-053 body.resetToken matches ^(?!123456$)[0-9]{6}$: expected '5543' to match /^(?!123456$)[0-9]{6}$/ | 604 |
| A-054 | A-054 body.resetToken matches ^[0-9]{6}$: expected '8533' to match /^[0-9]{6}$/ | 630 |
| A-055 | A-055 body.resetToken matches ^[0-9]{6}$: expected '8486' to match /^[0-9]{6}$/ | 657 |
| A-066 | A-066 schema: POST /api/forgot-password success response ([API] §1.3 l. 42): expected data to satisfy schema but found following errors:  data.resetToken should match pattern "^[0-9]{6}$" | 916 |
| A-067 | A-067 body.resetToken matches ^[0-9]{6}$: expected '5195' to match /^[0-9]{6}$/ | 945 |
| A-071 | A-071 status 400 (assumption): expected response to have status code 400 but got 404 | 1028 |
| A-072 | A-072 body.message exists: message key in the body: expected false to equal true | 1047 |
| A-073 | A-073 read-back: POST /api/login → body.token exists: token key in the login body: expected false to equal true | 1111 |
| A-075 | A-075 status 400 (assumption): expected response to have status code 400 but got 500 | 1189 |

**Passed:** none.

**Not run (skipped by the collection, as designed):** 20 cases not in `knownDefectCases`, 100 requests, one `'skip', <ID>, 'known-defects'` line each in [console.log](console.log): A-012, A-020, A-034, A-040, A-042, A-044, A-046, A-047, A-048, A-049, A-050, A-060, A-061, A-062, A-063, A-064, A-065, A-068, A-070, A-074. A skipped request ran neither its own pre-request script nor its tests: test scripts run = requests sent (53 = 53), and pre-request scripts run = items (153, collection script) + the request-level pre-request scripts of the sent requests only (checked with a script against the collection).

**Items: 153 here, 162 in the official main run.** A-065 is a gate case: its request `A-065 setup wrong guess` repeats itself through `pm.execution.setNextRequest` in its own scripts; skipped here, its scripts did not run, so it was visited once: 162 − 153 = 9 items fewer (`run.stats.items` of both report.json files). A-073's 35 s wait did run (A-073 is a known-defect case).

**Group check:** every executed case is in `knownDefectCases` (executed: A-001, A-011, A-023, A-041, A-045, A-053, A-054, A-055, A-066, A-067, A-071, A-072, A-073, A-075).

**Comparison with the official run** [`../20261208-1357_official-pool-a-main/`](../20261208-1357_official-pool-a-main/results.md): every executed case has the same result and the same first failure (script comparison of the `results.md` rows, the 4-digit OTP values in the messages masked).

**Not verified:** the same run on the GitHub runner – it runs only after the orchestrator pushes the workflow.
