# Run evidence: 20261208-1416_ci-local-no-group-main

| Item | Value |
| --- | --- |
| Run by | agent |
| Started / ended | 2026-12-08T14:16:42+07:00 / 2026-12-08T14:17:23+07:00 |
| Hostname | hg |
| Command | see [command.txt](command.txt) |
| Exit code | 1 |

## Files

| File | Size (bytes) |
| --- | ---: |
| [command.txt](command.txt) | 659 |
| [console.log](console.log) | 67556 |
| [environment.txt](environment.txt) | 439 |
| [exit_code.txt](exit_code.txt) | 2 |
| [report.html](report.html) | 3150618 |
| [report.json](report.json) | 2699110 |

## Results

**Local check of the CI groups** by the agent, no `ciGroup` (local environment), the `main` call of the workflow ([command.txt](command.txt)). Purpose: check that the collection-level skip logic selects the right cases; it is not an official run.

**Backend not restarted before this run.** Port 3000 was already served by a backend the agent did not start (PID 616353, `node server.js` in `eshop-sut/backend`, started 08/12/2026 13:56:50, the time of the student's official run), so the agent did not stop it (project rule: stop only the process you started) and ran against it ([environment.txt](environment.txt), `backend=`). The data were therefore not fresh from the seed. Each case registers its own accounts (`postman/COLLECTION_DESIGN.md` §1, isolation option a), so the cases do not depend on the seed state.

**Counts** (from [results.md](results.md), built from [report.json](report.json)): 34 executed, 20 passed, 14 failed, 0 without assertions. Newman: 162 items, 162 requests sent, 236 assertions, 20 failed; 162 test scripts and 211 pre-request scripts run, 0 and 0 failed (`run.stats` of report.json; Newman summary table at the end of [console.log](console.log)). Exit code 1 ([exit_code.txt](exit_code.txt)).

**Failures first.** First failure and `console.log` line from [results.md](results.md). The verdicts are the ones confirmed in `apis/pool-a/04_execution.md` §3; every case below is in `knownDefectCases`.

| Case | First failure | `console.log` line |
| --- | --- | ---: |
| A-001 | A-001 body.resetToken matches ^[0-9]{6}$: expected '2234' to match /^[0-9]{6}$/ | 12 |
| A-011 | A-011 body.resetToken matches ^[0-9]{6}$: expected '8960' to match /^[0-9]{6}$/ | 38 |
| A-023 | A-023 status 400 (assumption): expected response to have status code 400 but got 200 | 162 |
| A-041 | A-041 precondition: reset NewPa1! rejected (4xx): expected 200 to be within 400..499 | 258 |
| A-045 | A-045 body.resetToken matches ^[0-9]{6}$: expected '9730' to match /^[0-9]{6}$/ | 383 |
| A-053 | A-053 body.resetToken matches ^(?!123456$)[0-9]{6}$: expected '6524' to match /^(?!123456$)[0-9]{6}$/ | 686 |
| A-054 | A-054 body.resetToken matches ^[0-9]{6}$: expected '4415' to match /^[0-9]{6}$/ | 712 |
| A-055 | A-055 body.resetToken matches ^[0-9]{6}$: expected '1085' to match /^[0-9]{6}$/ | 739 |
| A-066 | A-066 schema: POST /api/forgot-password success response ([API] §1.3 l. 42): expected data to satisfy schema but found following errors:  data.resetToken should match pattern "^[0-9]{6}$" | 1152 |
| A-067 | A-067 body.resetToken matches ^[0-9]{6}$: expected '4880' to match /^[0-9]{6}$/ | 1181 |
| A-071 | A-071 status 400 (assumption): expected response to have status code 400 but got 404 | 1274 |
| A-072 | A-072 body.message exists: message key in the body: expected false to equal true | 1293 |
| A-073 | A-073 read-back: POST /api/login → body.token exists: token key in the login body: expected false to equal true | 1363 |
| A-075 | A-075 status 400 (assumption): expected response to have status code 400 but got 500 | 1441 |

**Passed:** A-012, A-020, A-034, A-040, A-042, A-044, A-046, A-047, A-048, A-049, A-050, A-060, A-061, A-062, A-063, A-064, A-065, A-068, A-070, A-074.

**Not run:** none; no `skip` line in [console.log](console.log).

**Comparison with the official run** [`../20261208-1357_official-pool-a-main/`](../20261208-1357_official-pool-a-main/results.md): every executed case has the same result and the same first failure (script comparison of the `results.md` rows, the 4-digit OTP values in the messages masked).

**Not verified:** the same run on the GitHub runner – it runs only after the orchestrator pushes the workflow.
