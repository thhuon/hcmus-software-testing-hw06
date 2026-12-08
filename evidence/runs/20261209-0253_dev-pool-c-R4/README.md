# Run evidence: 20261209-0253_dev-pool-c-R4

| Item | Value |
| --- | --- |
| Run by | agent |
| Started / ended | 2026-12-09T02:53:34+07:00 / 2026-12-09T02:53:38+07:00 |
| Hostname | hg |
| Command | see [command.txt](command.txt) |
| Exit code | 1 |

## Files

| File | Size (bytes) |
| --- | ---: |
| [command.txt](command.txt) | 405 |
| [console.log](console.log) | 24071 |
| [environment.txt](environment.txt) | 267 |
| [exit_code.txt](exit_code.txt) | 2 |
| [report.json](report.json) | 2272184 |
| [results.md](results.md) | 2586 |

## Results

Dev run (agent run, not an official run) of pool C batch R4: `FR-15 Setup` + folders 6–8 (`FR-15 Security – exposure and HTML`, `FR-15 Schema and errors`, `FR-15 Added cases`), on a fresh backend started by `scripts/with_backend.sh`.

**Counts** (`results.md`, from `report.json`; Newman summary `console.log` l. 398–406):

- 14 cases executed, 9 passed, 5 failed, 0 without assertions; 3 setup requests without a case ID, 0 failed.
- 42 requests, 73 assertions, 8 failed; exit code 1 (`exit_code.txt`).
- `FR-15 Setup` ran first (`console.log` l. 5–40); 42 `X-Student-Id:` lines for 42 requests (`grep -c 'X-Student-Id:' console.log`).

**Failures** (the request and assertions match the final case in each row; verdicts are proposals for the student):

| Case | First failure | Evidence | Proposed verdict |
| --- | --- | --- | --- |
| C-118 | `C-118 status 400 (assumption)`: got 200 | `console.log` l. 201–202; `report.json` response `{"message":"Product created","id":11}` for an empty body | Candidate product defect: a POST with none of the required fields ([SRS] FR-15 l. 195–197) is accepted and reports a product created; 200 is outside the 4xx class |
| C-119 | `C-119 status 400 (assumption)`: got 500; `C-119 no internal detail` fails | `console.log` l. 210–212; `report.json` response: HTML page `TypeError: Cannot destructure property 'name' of 'req.body' as it is undefined` with stack frames and absolute paths (`…/eshop-sut/backend/server.js:168:11`, `node_modules`) | Candidate product defect ([OWASP-API] API8, internal detail in the error response); the 500 instead of the assumed 400 is also a specification-gap finding. Read-back passed: nothing stored |
| C-124 | `C-124 status 400 (assumption)`: got 500; `C-124 no internal detail` fails | `console.log` l. 244–246; `report.json` response: the same stack trace (`server.js:180:11`) | As C-119. Read-back passed: the setup product is unchanged |
| C-129 | `C-129 status 400 (assumption)`: got 200; read-back `none body[*].name == …` fails | `console.log` l. 311–312, 321–322; `report.json` read-back shows the product stored with `"description":"1"` | Candidate product defect: a boolean `description` is accepted and stored (converted to `"1"`), [API] §3.3 l. 96 (string), decision §1.2 Q3; same class of finding as C-029 (R1) |
| C-133 | `C-133 status 404 (assumption)`: got 200 | `console.log` l. 390–391; `report.json` response `{}` | Specification-gap finding: only the assumed code fails; `body.name absent (assumption)` and `no internal detail` pass |

**Not run:** none of the 14 cases of the batch was left out.

**Not verified:** the response bodies are not printed in `console.log` (Newman CLI reporter); they were read from `report.json` (`run.executions[].response.stream`).
