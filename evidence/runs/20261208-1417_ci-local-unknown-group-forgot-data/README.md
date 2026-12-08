# Run evidence: 20261208-1417_ci-local-unknown-group-forgot-data

| Item | Value |
| --- | --- |
| Run by | agent |
| Started / ended | 2026-12-08T14:17:49+07:00 / 2026-12-08T14:17:53+07:00 |
| Hostname | hg |
| Command | see [command.txt](command.txt) |
| Exit code | 1 |

## Files

| File | Size (bytes) |
| --- | ---: |
| [command.txt](command.txt) | 528 |
| [console.log](console.log) | 38721 |
| [environment.txt](environment.txt) | 483 |
| [exit_code.txt](exit_code.txt) | 2 |
| [report.html](report.html) | 539979 |
| [report.json](report.json) | 948404 |

## Results

**Negative check of the skip logic** by the agent: the `forgot-data` call with a misspelt group, `--env-var "ciGroup=gates"` ([command.txt](command.txt)). Purpose: check that an unknown `ciGroup` value fails the run instead of silently running every case. Not an official run.

**Backend not restarted before this run.** Port 3000 was already served by a backend the agent did not start (PID 616353, `node server.js` in `eshop-sut/backend`, started 08/12/2026 13:56:50), so the agent ran against it ([environment.txt](environment.txt), `backend=`).

**Counts** (from [results.md](results.md), built from [report.json](report.json)): 11 executed, 0 passed, 11 failed, 0 without assertions. Newman: 22 items, 22 requests sent, 44 assertions, 10 failed; 44 pre-request scripts run, 22 failed (`run.stats`). Exit code 1 ([exit_code.txt](exit_code.txt)).

**Failures first.** Every one of the 22 collection-level pre-request scripts failed with `Unknown ciGroup "gates": use gate or known-defects` (failure list at the end of [console.log](console.log), from l. 316). The script throws before the skip check, so nothing was skipped and every request was still sent; the run is red because of the script errors. The first failure per case in [results.md](results.md) is that script error for every case (A-010 included, whose assertions passed); the 10 assertion failures are the same as in the official run (`404` for the assumed `400`, A-003 stack trace).

**Not run:** none (no `skip` line in [console.log](console.log)).

**Not verified:** the same behaviour on the GitHub runner – no workflow step sets an unknown value.
