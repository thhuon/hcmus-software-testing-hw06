# Run evidence: 20261208-1415_ci-local-gate-main

| Item | Value |
| --- | --- |
| Run by | agent |
| Started / ended | 2026-12-08T14:15:21+07:00 / 2026-12-08T14:15:26+07:00 |
| Hostname | hg |
| Command | see [command.txt](command.txt) |
| Exit code | 0 |

## Files

| File | Size (bytes) |
| --- | ---: |
| [command.txt](command.txt) | 671 |
| [console.log](console.log) | 43531 |
| [environment.txt](environment.txt) | 439 |
| [exit_code.txt](exit_code.txt) | 2 |
| [report.html](report.html) | 2081595 |
| [report.json](report.json) | 1240980 |

## Results

**Local check of the CI groups** by the agent, `ciGroup=gate`, the `main` call of the workflow ([command.txt](command.txt)). Purpose: check that the collection-level skip logic selects the right cases; it is not an official run.

**Backend not restarted before this run.** Port 3000 was already served by a backend the agent did not start (PID 616353, `node server.js` in `eshop-sut/backend`, started 08/12/2026 13:56:50, the time of the student's official run), so the agent did not stop it (project rule: stop only the process you started) and ran against it ([environment.txt](environment.txt), `backend=`). The data were therefore not fresh from the seed. Each case registers its own accounts (`postman/COLLECTION_DESIGN.md` §1, isolation option a), so the cases do not depend on the seed state.

**Counts** (from [results.md](results.md), built from [report.json](report.json)): 20 executed, 20 passed, 0 failed, 0 without assertions. Newman: 162 items, 109 requests sent, 144 assertions, 0 failed; 109 test scripts and 194 pre-request scripts run, 0 and 0 failed (`run.stats` of report.json; Newman summary table at the end of [console.log](console.log)). Exit code 0 ([exit_code.txt](exit_code.txt)).

**Failures:** none.

**Passed:** A-012, A-020, A-034, A-040, A-042, A-044, A-046, A-047, A-048, A-049, A-050, A-060, A-061, A-062, A-063, A-064, A-065, A-068, A-070, A-074.

**Not run (skipped by the collection, as designed):** 14 cases in `knownDefectCases`, 53 requests, one `'skip', <ID>, 'gate'` line each in [console.log](console.log): A-001, A-011, A-023, A-041, A-045, A-053, A-054, A-055, A-066, A-067, A-071, A-072, A-073, A-075. A skipped request ran neither its own pre-request script nor its tests: test scripts run = requests sent (109 = 109), and pre-request scripts run = items (162, collection script) + the request-level pre-request scripts of the sent requests only (checked with a script against the collection).

**Group check:** no executed case is in `knownDefectCases` (executed: A-012, A-020, A-034, A-040, A-042, A-044, A-046, A-047, A-048, A-049, A-050, A-060, A-061, A-062, A-063, A-064, A-065, A-068, A-070, A-074).

**Comparison with the official run** [`../20261208-1357_official-pool-a-main/`](../20261208-1357_official-pool-a-main/results.md): every executed case has the same result and the same first failure (script comparison of the `results.md` rows, the 4-digit OTP values in the messages masked).

**Not verified:** the same run on the GitHub runner – it runs only after the orchestrator pushes the workflow.
