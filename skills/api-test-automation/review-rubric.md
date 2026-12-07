# Review rubric – API test automation

The shared rules (scoring, gate, output, process criteria) are in [../review-rubric-shared.md](../review-rubric-shared.md).

Sources: [POSTMAN], [NEWMAN], [GHA], [SPEC], [REQ], [PROJECT].

## Collection design

| # | M/S | Criterion | How to check |
| --- | --- | --- | --- |
| 1 | M | Required headers are set once, at collection level, and logged | Collection pre-request script with `headers.upsert`; `console.log` shows the header and the resolved URL |
| 2 | M | Every folder's state changes and their reset are listed | Design §1 and §4; no folder breaks a later one |
| 3 | M | Test accounts come from the system's documentation | Source column filled; no invented account |
| 4 | S | Variables have the narrowest scope that works | No hard-coded URL or token in a request |

## Requests of one API

| # | M/S | Criterion | How to check |
| --- | --- | --- | --- |
| 5 | M | Every final case has a request, a data row, or a reason it is not automated | Count: final cases = requests + rows + not automated |
| 6 | M | Every request or assertion name carries the case ID | `newman_results.py` puts no case under "without a case ID" |
| 7 | M | Every assertion value comes from the audited expected result | Compare each `pm.expect` with the case's Expected; nothing copied from a response |
| 8 | M | Not status-only; read-back after state changes | Body checks and read-back present where the case names them |
| 9 | M | Schemas only for documented responses | Each `jsonSchema` traces to the specification |

## Review the requests

| # | M/S | Criterion | How to check |
| --- | --- | --- | --- |
| 10 | M | Findings listed before fixes, fixes in their own commit | Reply and `git log` |
| 11 | M | No assertion is always true or hidden in a condition | Read every test script |

## Run and triage

| # | M/S | Criterion | How to check |
| --- | --- | --- | --- |
| 12 | M | The run is real and fresh | Report from this run; system started as the project says; command recorded |
| 13 | M | The results table comes from the script | Execution file rows equal `newman_results.py` output; no hand-typed result |
| 14 | M | Every failed case has a triage verdict | Verdict `(proposed)` until the human confirms; product defects linked to a bug entry |
| 15 | M | No case without assertions | Script reports 0 "without assertions" |
| 16 | M | The tester's own evidence is left to the tester | No agent-made screenshot or run claimed as the tester's |

## CI pipeline

| # | M/S | Criterion | How to check |
| --- | --- | --- | --- |
| 17 | M | The workflow runs the suite against the system at a fixed commit | `ref` set; Newman step; report uploaded with `if: always()` |
| 18 | M | The treatment of known-defect cases is the human's decision and is written down | CI report section; no weakened assertion |
| 19 | M | The sample runs are real workflow runs | Links to the runs; screenshots by the human |

## Tool features

| # | M/S | Criterion | How to check |
| --- | --- | --- | --- |
| 20 | M | Every listed feature has evidence | File, request name or screenshot per feature |
| 21 | S | Account features are marked as the human's | Workspace, monitor, mock server set up and captured by the human |
