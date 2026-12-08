# Run evidence: 20261209-0242_dev-pool-c-R2

| Item | Value |
| --- | --- |
| Run by | agent |
| Started / ended | 2026-12-09T02:42:58+07:00 / 2026-12-09T02:43:03+07:00 |
| Hostname | hg |
| Command | see [command.txt](command.txt) |
| Exit code | 1 |

## Files

| File | Size (bytes) |
| --- | ---: |
| [command.txt](command.txt) | 356 |
| [console.log](console.log) | 46218 |
| [environment.txt](environment.txt) | 267 |
| [exit_code.txt](exit_code.txt) | 2 |
| [report.json](report.json) | 2648162 |

## Results

Dev run of pool C batch R2 (agent run, not an official run): folders `FR-15 Setup`, `FR-15 Domain – POST` (batch R1, rerun for the changed `no internal detail` checks and the setup names) and `FR-15 Domain – PUT` (batch R2). Table: [results.md](results.md) (from `newman_results.py` on `report.json` with `--console console.log`).

**Counts** (`results.md`, last lines; `console.log` l. 885–893):

- 92 requests, 184 assertions, 8 assertions failed; exit code 1 (`exit_code.txt`).
- 29 cases executed: 22 passed, 7 failed, 0 without assertions. 13 of them are batch R2 cases: 7 passed, 6 failed.
- Requests without a case ID (the `FR-15 Setup` folder, now `Pool C setup …`): 3, 0 failed.
- `FR-15 Setup` ran first (`console.log` l. 5–41); 92 `X-Student-Id: 23120046` lines for the 92 requests (`report.json` `run.executions`).

**Failures** (first failure message, `console.log` line):

| Case | Failed / total | First failure | `console.log` | Proposed triage |
| --- | ---: | --- | ---: | --- |
| C-029 (batch R1) | 2 / 3 | `C-029 status 400 (assumption)`: expected 400, got 200; read-back `none body[*].name == …` failed (the product was stored) | 248, 258 | Unchanged from the R1 dev run (COLLECTION_DESIGN.md §10.11): candidate product defect or specification-gap finding, for the triage step. `C-029 no internal detail` passes with the new pattern list (l. 249) |
| C-042 | 1 / 9 | `C-042 read-back: GET /api/products/:id → body.price == 100000 (assumption)`: expected '100000' to deeply equal 100000 | 491 | Candidate product defect (proposed): the PUT sent the JSON number 100000 and the read-back returns the string '100000' |
| C-045 | 1 / 9 | `… body.price == 100000 (assumption)`: expected '100000' to deeply equal 100000 | 574 | As C-042 |
| C-046 | 1 / 8 | `C-046 read-back: GET /api/products/:id → body.price == 1 (assumption)`: expected '1' to deeply equal 1 | 611 | As C-042 |
| C-058 | 1 / 8 | `… body.price == 100000 (assumption)`: expected '100000' to deeply equal 100000 | 685 | As C-042 |
| C-061 | 1 / 8 | `… body.price == 100000 (assumption)`: expected '100000' to deeply equal 100000 | 758 | As C-042 |
| C-063 | 1 / 8 | `… body.price == 100000 (assumption)`: expected '100000' to deeply equal 100000 | 832 | As C-042 |

The six R2 failures all fail on `body.price` only; every other read-back line of these cases passes. Their setup product ids are even: 26, 28, 30, 32, 34, 36. The cases that pass have odd ids: C-036 23, C-041 25, C-044 27, C-049 31, C-059 33, C-062 35, C-065 37 (`report.json` `run.executions[].request.url.path` of the PUT requests). This matches `code-facts.md` (`GET /api/products/:id`, `server.js` l. 163: an even id gets its price as a string). The requests and assertions match the final cases (Request data sends a JSON number; Expected assertions `body.price == <number>`). Verdicts are the student's.

**Not run:** C-066..C-070 (not automated, COLLECTION_DESIGN.md §10.6: `[NEEDS_CONFIRMATION]` §1.1 Q6).

**Not verified:**

- Whether a PUT case passes depends on the parity of its setup product id, which depends on how many products were created before it in the run. A run with other folders, or rows added before this folder, can move a case between pass and fail. Not verified, because only this one run was made.
- `report.html` was not produced: the brief's command uses `-r cli,json`.
