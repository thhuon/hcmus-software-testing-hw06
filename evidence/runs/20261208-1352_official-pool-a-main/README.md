# Run evidence: 20261208-1352_official-pool-a-main

| Item | Value |
| --- | --- |
| Run by | human |
| Started / ended | 2026-12-08T13:52:45+07:00 / 2026-12-08T13:53:26+07:00 |
| Hostname | hg |
| Command | see [command.txt](command.txt) |
| Exit code | 1 |

## Files

| File | Size (bytes) |
| --- | ---: |
| [command.txt](command.txt) | 655 |
| [console.log](console.log) | 70802 |
| [environment.txt](environment.txt) | 263 |
| [exit_code.txt](exit_code.txt) | 2 |
| [report.html](report.html) | 3144048 |
| [report.json](report.json) | 2676377 |

## Results

Official run of pool A by the student (`run by: human`, [environment.txt](environment.txt)). **Not valid as the official run:** the backend stopped listening on `localhost:3000` during the main run, in the 35 s wait of A-073 (`connect ECONNREFUSED 127.0.0.1:3000` from A-073's read-back on, main run `console.log` l. 1429–1432). No request was in flight when it stopped (A-073's reset answered 200, 26 ms after the 3rd failed login; the read-back was sent 35013 ms after it). Cause not recorded: the backend's own terminal output was not captured. The backend code has no timer or `process.exit` (grep of `server.js`, `database.js`), and the same sequence ran with the backend up in the agent's dev run [`../20261208-1327_dev-pool-a-full-main/`](../20261208-1327_dev-pool-a-full-main/). Kept as it is (never edited); **superseded by the rerun** [`../20261208-1357_official-pool-a-main/`](../20261208-1357_official-pool-a-main/).

**Counts** (from [results.md](results.md), built from [report.json](report.json)): 34 cases executed, 20 passed, 14 failed; 162 requests, 236 assertions, 20 failed; 0 failed test or pre-request scripts (Newman summary table in [console.log](console.log)). Exit code 1.

**Failures first.** A-001, A-011, A-023, A-041, A-045, A-053, A-054, A-055, A-066, A-067, A-071, A-072: same first failure as in the dev run (`results.md`; the OTP values differ, e.g. a 4-digit `resetToken` again). **A-073** (read-back) and **A-075** (both requests): `request error: ECONNREFUSED`, so neither case got an answer; their results are not valid.

**Passed:** the other 20 cases, the same as in the dev run.

**Not run:** none; A-073's read-back and A-075 were sent but got no answer.

**Not verified:** why the backend stopped.
