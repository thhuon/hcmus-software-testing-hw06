# Run evidence: 20261208-1352_official-pool-a-forgot-data

| Item | Value |
| --- | --- |
| Run by | human |
| Started / ended | 2026-12-08T13:53:26+07:00 / 2026-12-08T13:53:29+07:00 |
| Hostname | hg |
| Command | see [command.txt](command.txt) |
| Exit code | 1 |

## Files

| File | Size (bytes) |
| --- | ---: |
| [command.txt](command.txt) | 493 |
| [console.log](console.log) | 49181 |
| [environment.txt](environment.txt) | 263 |
| [exit_code.txt](exit_code.txt) | 2 |
| [report.html](report.html) | 490238 |
| [report.json](report.json) | 886108 |

## Results

Official run of pool A by the student (`run by: human`, [environment.txt](environment.txt)). **Not valid as the official run:** the backend stopped listening on `localhost:3000` during the main run, in the 35 s wait of A-073 (`connect ECONNREFUSED 127.0.0.1:3000` from A-073's read-back on, main run `console.log` l. 1429–1432). No request was in flight when it stopped (A-073's reset answered 200, 26 ms after the 3rd failed login; the read-back was sent 35013 ms after it). Cause not recorded: the backend's own terminal output was not captured. The backend code has no timer or `process.exit` (grep of `server.js`, `database.js`), and the same sequence ran with the backend up in the agent's dev run [`../20261208-1327_dev-pool-a-full-main/`](../20261208-1327_dev-pool-a-full-main/). Kept as it is (never edited); **superseded by the rerun** [`../20261208-1357_official-pool-a-forgot-data/`](../20261208-1357_official-pool-a-forgot-data/).

**Counts** (from [results.md](results.md), built from [report.json](report.json)): 11 cases, every request `request error: ECONNREFUSED` (44 refused-connection lines in [console.log](console.log)); 22 requests, 44 assertions, 22 failed. Exit code 1. **No case result of this run is valid.**

**Not verified:** why the backend stopped.
