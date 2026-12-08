# Run evidence: 20261209-0236_dev-pool-c-R1

| Item | Value |
| --- | --- |
| Run by | agent |
| Started / ended | 2026-12-09T02:36:48+07:00 / 2026-12-09T02:36:52+07:00 |
| Hostname | hg |
| Command | see [command.txt](command.txt) |
| Exit code | 1 |

## Files

| File | Size (bytes) |
| --- | ---: |
| [command.txt](command.txt) | 323 |
| [console.log](console.log) | 20785 |
| [environment.txt](environment.txt) | 267 |
| [exit_code.txt](exit_code.txt) | 2 |
| [report.json](report.json) | 1126504 |

## Results

Dev run of pool C batch R1 (agent run, not an official run): folders `FR-15 Setup` and `FR-15 Main` › `FR-15 Domain – POST`, fresh backend started by `scripts/with_backend.sh` (system commit `85af3ba`, `http://localhost:3000`). Results table: [results.md](results.md) (made by `newman_results.py --console` from [report.json](report.json)).

**Counts**

- Newman: 1 iteration, 35 requests (0 failed), 75 assertions, 2 failed (`console.log` l. 358–376 summary table; `results.md` run line).
- Cases: 16 executed (C-001, C-007, C-008, C-010, C-011, C-012, C-015, C-026..C-033, C-035), 15 passed, 1 failed, 0 without assertions. `results.md` prints "17 executed, 16 passed": its first row, `FR-15`, is the `FR-15 Setup` folder (3 requests, 6 precondition assertions, all passed), whose test names begin with `FR-15` and are read as a case ID by the script. It is not a case.
- Exit code 1 ([exit_code.txt](exit_code.txt)): an assertion failed.

**Failures**

| Case | Failed assertion | Evidence | Proposed verdict |
| --- | --- | --- | --- |
| C-029 | `C-029 status 400 (assumption)`: expected 400, got 200 | `console.log` l. 247–248 (`POST http://localhost:3000/api/products [200 OK …]`, `1. C-029 status 400 (assumption)`); l. 380–381 | Proposed: candidate product defect, or specification-gap finding (the student decides). The request sends `"description": 12345`, as the final case states. The type rule rests on [API] §3.3 l. 96 (a string in the example) and decision §1.2 Q3; the exact code 400 is an `[ASSUMPTION]` |
| C-029 | `C-029 read-back: … → none body[*].name == "HW06-C C-029 <run id>" (assumption)` | `console.log` l. 257–258; l. 385–386. In `report.json`, the response of `C-029 read-back` holds one product with this name | Same finding: the rejected-by-decision POST was stored (decision §1.1 Q21: a rejected POST changes no data). Not a test defect |

**Not run:** none of the 16 cases in scope. No other folder was selected.

**Checks on the run**

- `FR-15 Setup` ran first: `console.log` l. 5 (`❏ … / FR-15 Setup`) before l. 41 (`❏ … / FR-15 Domain – POST`), although both folders are nested under `Pool C – FR-15 Product management` (closes the P8 limit of COLLECTION_DESIGN.md §10.10 for this pair of folders).
- The `X-Student-Id: 23120046` line is printed for every request: 35 lines in `console.log`, 35 requests.
- Newman prints a deprecation note for the global `CryptoJS` (`console.log` l. 14–15, 27–28); it does not fail the run (pre-run P9).

**Not verified**

- `Not verified: the expired and forged tokens against the backend – no case of this batch sends them (C-090, C-091 and the other auth rows are in later batches).` Only their precondition tests ran (passed).
