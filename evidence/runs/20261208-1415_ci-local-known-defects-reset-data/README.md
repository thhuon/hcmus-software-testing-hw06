# Run evidence: 20261208-1415_ci-local-known-defects-reset-data

| Item | Value |
| --- | --- |
| Run by | agent |
| Started / ended | 2026-12-08T14:16:35+07:00 / 2026-12-08T14:16:40+07:00 |
| Hostname | hg |
| Command | see [command.txt](command.txt) |
| Exit code | 1 |

## Files

| File | Size (bytes) |
| --- | ---: |
| [command.txt](command.txt) | 532 |
| [console.log](console.log) | 49096 |
| [environment.txt](environment.txt) | 439 |
| [exit_code.txt](exit_code.txt) | 2 |
| [report.html](report.html) | 931738 |
| [report.json](report.json) | 1090822 |

## Results

**Local check of the CI groups** by the agent, `ciGroup=known-defects`, the `reset-data` call of the workflow ([command.txt](command.txt)). Purpose: check that the collection-level skip logic selects the right cases; it is not an official run.

**Backend not restarted before this run.** Port 3000 was already served by a backend the agent did not start (PID 616353, `node server.js` in `eshop-sut/backend`, started 08/12/2026 13:56:50, the time of the student's official run), so the agent did not stop it (project rule: stop only the process you started) and ran against it ([environment.txt](environment.txt), `backend=`). The data were therefore not fresh from the seed. Each case registers its own accounts (`postman/COLLECTION_DESIGN.md` §1, isolation option a), so the cases do not depend on the seed state.

**Counts** (from [results.md](results.md), built from [report.json](report.json)): 11 executed, 0 passed, 11 failed, 0 without assertions. Newman: 116 items, 44 requests sent, 66 assertions, 21 failed; 44 test scripts and 138 pre-request scripts run, 0 and 0 failed (`run.stats` of report.json; Newman summary table at the end of [console.log](console.log)). Exit code 1 ([exit_code.txt](exit_code.txt)).

**Failures first.** First failure and `console.log` line from [results.md](results.md). The verdicts are the ones confirmed in `apis/pool-a/04_execution.md` §3; every case below is in `knownDefectCases`.

| Case | First failure | `console.log` line |
| --- | --- | ---: |
| A-014 | A-014 no internal detail: internal detail patterns found: expected [ 'stack-frame line', …(3) ] to deeply equal [] | 44 |
| A-029 | A-029 status 400 (assumption): expected response to have status code 400 but got 200 | 445 |
| A-030 | A-030 status 400 (assumption): expected response to have status code 400 but got 200 | 485 |
| A-031 | A-031 status 400 (assumption): expected response to have status code 400 but got 200 | 525 |
| A-032 | A-032 status 400 (assumption): expected response to have status code 400 but got 200 | 565 |
| A-033 | A-033 status 400 (assumption): expected response to have status code 400 but got 200 | 605 |
| A-035 | A-035 status 400 (assumption): expected response to have status code 400 but got 200 | 646 |
| A-036 | A-036 status 400 (assumption): expected response to have status code 400 but got 200 | 687 |
| A-037 | A-037 status 400 (assumption): expected response to have status code 400 but got 200 | 728 |
| A-038 | A-038 status 400 (assumption): expected response to have status code 400 but got 200 | 769 |
| A-039 | A-039 status 400 (assumption): expected response to have status code 400 but got 200 | 810 |

**Passed:** none.

**Not run (skipped by the collection, as designed):** 18 cases not in `knownDefectCases`, 72 requests, one `'skip', <ID>, 'known-defects'` line each in [console.log](console.log): A-013, A-015, A-016, A-017, A-018, A-019, A-021, A-022, A-024, A-025, A-026, A-027, A-028, A-056, A-057, A-058, A-059, A-069. A skipped request ran neither its own pre-request script nor its tests: test scripts run = requests sent (44 = 44), and pre-request scripts run = items (116, collection script) + the request-level pre-request scripts of the sent requests only (checked with a script against the collection).

**Group check:** every executed case is in `knownDefectCases` (executed: A-014, A-029, A-030, A-031, A-032, A-033, A-035, A-036, A-037, A-038, A-039).

**Comparison with the official run** [`../20261208-1357_official-pool-a-reset-data/`](../20261208-1357_official-pool-a-reset-data/results.md): every executed case has the same result and the same first failure (script comparison of the `results.md` rows, the 4-digit OTP values in the messages masked).

**Not verified:** the same run on the GitHub runner – it runs only after the orchestrator pushes the workflow.
