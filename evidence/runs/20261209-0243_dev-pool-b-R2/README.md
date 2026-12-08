# Run evidence: 20261209-0243_dev-pool-b-R2

| Item | Value |
| --- | --- |
| Run by | agent |
| Started / ended | 2026-12-09T02:43:36+07:00 / 2026-12-09T02:43:41+07:00 |
| Hostname | hg |
| Command | see [command.txt](command.txt) |
| Exit code | 1 |

## Files

| File | Size (bytes) |
| --- | ---: |
| [command.txt](command.txt) | 431 |
| [console.log](console.log) | 64467 |
| [environment.txt](environment.txt) | 267 |
| [exit_code.txt](exit_code.txt) | 2 |
| [report.json](report.json) | 4184104 |

## Results

Dev run (agent) of pool B, batch R2 (folders `FR-08 State transitions`, `FR-08 Security – auth matrix`) plus the batch R1 folder rerun with the new `no internal detail` pattern list. Fresh backend started by `scripts/with_backend.sh` (re-seeded), system commit `85af3ba`, `http://localhost:3000`. **Superseded by `../20261209-0244_dev-pool-b-R2/`** (round 1 fix of a test defect in `B-028 setup control token`).

**Counts** ([results.md](results.md), first and last lines; [report.json](report.json)): 118 requests, 209 assertions, 23 failed; 17 cases executed, 3 passed (B-025, B-029, B-030), 14 failed, 0 without assertions; 3 setup requests without a case ID, 0 failed. 118 `X-Student-Id` lines in [console.log](console.log) for 118 requests; `FR-08 Setup` ran first (console.log l. 5, then l. 43, 475, 780).

**Failures** (first failure per case from [results.md](results.md); full list console.log l. 1254–1370):

| Case | First failure | console.log | Proposed verdict |
| --- | --- | ---: | --- |
| B-028 | `SyntaxError: Identifier 'CryptoJS' has already been declared` in the pre-request script of `B-028 setup control token` (l. 1004, 1344–1346); the tokens were not built, so the control and the case were sent with an empty token (403) | 965 | **Test defect**: fixed (local name `CJS` for `require('crypto-js')`) and rerun in `../20261209-0244_dev-pool-b-R2/` |
| B-015..B-020, B-021..B-024, B-026, B-027, B-031 | Same as in the rerun (see `../20261209-0244_dev-pool-b-R2/README.md`) | 44–1153 | Candidate product defects / specification-gap findings, as listed there |

**Not run:** nothing of the selected folders; the loop branch of B-031 (extra P1 on a total collision) did not run, because the fresh admin had no earlier order (l. 1180 area of the rerun shows `[]`).

**Not verified:** nothing beyond the rerun's list.

