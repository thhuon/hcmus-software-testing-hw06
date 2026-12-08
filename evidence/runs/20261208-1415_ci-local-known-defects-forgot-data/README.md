# Run evidence: 20261208-1415_ci-local-known-defects-forgot-data

| Item | Value |
| --- | --- |
| Run by | agent |
| Started / ended | 2026-12-08T14:16:31+07:00 / 2026-12-08T14:16:35+07:00 |
| Hostname | hg |
| Command | see [command.txt](command.txt) |
| Exit code | 1 |

## Files

| File | Size (bytes) |
| --- | ---: |
| [command.txt](command.txt) | 536 |
| [console.log](console.log) | 18461 |
| [environment.txt](environment.txt) | 439 |
| [exit_code.txt](exit_code.txt) | 2 |
| [report.html](report.html) | 449644 |
| [report.json](report.json) | 673867 |

## Results

**Local check of the CI groups** by the agent, `ciGroup=known-defects`, the `forgot-data` call of the workflow ([command.txt](command.txt)). Purpose: check that the collection-level skip logic selects the right cases; it is not an official run.

**Backend not restarted before this run.** Port 3000 was already served by a backend the agent did not start (PID 616353, `node server.js` in `eshop-sut/backend`, started 08/12/2026 13:56:50, the time of the student's official run), so the agent did not stop it (project rule: stop only the process you started) and ran against it ([environment.txt](environment.txt), `backend=`). The data were therefore not fresh from the seed. Each case registers its own accounts (`postman/COLLECTION_DESIGN.md` §1, isolation option a), so the cases do not depend on the seed state.

**Counts** (from [results.md](results.md), built from [report.json](report.json)): 10 executed, 0 passed, 10 failed, 0 without assertions. Newman: 22 items, 20 requests sent, 40 assertions, 10 failed; 20 test scripts and 42 pre-request scripts run, 0 and 0 failed (`run.stats` of report.json; Newman summary table at the end of [console.log](console.log)). Exit code 1 ([exit_code.txt](exit_code.txt)).

**Failures first.** First failure and `console.log` line from [results.md](results.md). The verdicts are the ones confirmed in `apis/pool-a/04_execution.md` §3; every case below is in `knownDefectCases`.

| Case | First failure | `console.log` line |
| --- | --- | ---: |
| A-002 | A-002 status 400 (assumption): expected response to have status code 400 but got 404 | 14 |
| A-003 | A-003 no internal detail: internal detail patterns found: expected [ 'stack-frame line', …(3) ] to deeply equal [] | 35 |
| A-004 | A-004 status 400 (assumption): expected response to have status code 400 but got 404 | 58 |
| A-005 | A-005 status 400 (assumption): expected response to have status code 400 but got 404 | 80 |
| A-006 | A-006 status 400 (assumption): expected response to have status code 400 but got 404 | 102 |
| A-007 | A-007 status 400 (assumption): expected response to have status code 400 but got 404 | 124 |
| A-008 | A-008 status 400 (assumption): expected response to have status code 400 but got 404 | 146 |
| A-009 | A-009 status 400 (assumption): expected response to have status code 400 but got 404 | 168 |
| A-051 | A-051 status 400 (assumption): expected response to have status code 400 but got 404 | 207 |
| A-052 | A-052 status 400 (assumption): expected response to have status code 400 but got 404 | 229 |

**Passed:** none.

**Not run (skipped by the collection, as designed):** 1 case not in `knownDefectCases`, 2 requests, one `'skip', <ID>, 'known-defects'` line each in [console.log](console.log): A-010. A skipped request ran neither its own pre-request script nor its tests: test scripts run = requests sent (20 = 20), and pre-request scripts run = items (22, collection script) + the request-level pre-request scripts of the sent requests only (checked with a script against the collection).

**Group check:** every executed case is in `knownDefectCases` (executed: A-002, A-003, A-004, A-005, A-006, A-007, A-008, A-009, A-051, A-052).

**Comparison with the official run** [`../20261208-1357_official-pool-a-forgot-data/`](../20261208-1357_official-pool-a-forgot-data/results.md): every executed case has the same result and the same first failure (script comparison of the `results.md` rows, the 4-digit OTP values in the messages masked).

**Not verified:** the same run on the GitHub runner – it runs only after the orchestrator pushes the workflow.
