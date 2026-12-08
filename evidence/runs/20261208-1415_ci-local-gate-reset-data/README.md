# Run evidence: 20261208-1415_ci-local-gate-reset-data

| Item | Value |
| --- | --- |
| Run by | agent |
| Started / ended | 2026-12-08T14:15:29+07:00 / 2026-12-08T14:15:34+07:00 |
| Hostname | hg |
| Command | see [command.txt](command.txt) |
| Exit code | 0 |

## Files

| File | Size (bytes) |
| --- | ---: |
| [command.txt](command.txt) | 505 |
| [console.log](console.log) | 35784 |
| [environment.txt](environment.txt) | 439 |
| [exit_code.txt](exit_code.txt) | 2 |
| [report.html](report.html) | 1409702 |
| [report.json](report.json) | 1021432 |

## Results

**Local check of the CI groups** by the agent, `ciGroup=gate`, the `reset-data` call of the workflow ([command.txt](command.txt)). Purpose: check that the collection-level skip logic selects the right cases; it is not an official run.

**Backend not restarted before this run.** Port 3000 was already served by a backend the agent did not start (PID 616353, `node server.js` in `eshop-sut/backend`, started 08/12/2026 13:56:50, the time of the student's official run), so the agent did not stop it (project rule: stop only the process you started) and ran against it ([environment.txt](environment.txt), `backend=`). The data were therefore not fresh from the seed. Each case registers its own accounts (`postman/COLLECTION_DESIGN.md` §1, isolation option a), so the cases do not depend on the seed state.

**Counts** (from [results.md](results.md), built from [report.json](report.json)): 18 executed, 18 passed, 0 failed, 0 without assertions. Newman: 116 items, 72 requests sent, 108 assertions, 0 failed; 72 test scripts and 152 pre-request scripts run, 0 and 0 failed (`run.stats` of report.json; Newman summary table at the end of [console.log](console.log)). Exit code 0 ([exit_code.txt](exit_code.txt)).

**Failures:** none.

**Passed:** A-013, A-015, A-016, A-017, A-018, A-019, A-021, A-022, A-024, A-025, A-026, A-027, A-028, A-056, A-057, A-058, A-059, A-069.

**Not run (skipped by the collection, as designed):** 11 cases in `knownDefectCases`, 44 requests, one `'skip', <ID>, 'gate'` line each in [console.log](console.log): A-014, A-029, A-030, A-031, A-032, A-033, A-035, A-036, A-037, A-038, A-039. A skipped request ran neither its own pre-request script nor its tests: test scripts run = requests sent (72 = 72), and pre-request scripts run = items (116, collection script) + the request-level pre-request scripts of the sent requests only (checked with a script against the collection).

**Group check:** no executed case is in `knownDefectCases` (executed: A-013, A-015, A-016, A-017, A-018, A-019, A-021, A-022, A-024, A-025, A-026, A-027, A-028, A-056, A-057, A-058, A-059, A-069).

**Comparison with the official run** [`../20261208-1357_official-pool-a-reset-data/`](../20261208-1357_official-pool-a-reset-data/results.md): every executed case has the same result and the same first failure (script comparison of the `results.md` rows, the 4-digit OTP values in the messages masked).

**Not verified:** the same run on the GitHub runner – it runs only after the orchestrator pushes the workflow.
