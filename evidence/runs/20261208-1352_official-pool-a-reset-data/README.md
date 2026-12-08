# Run evidence: 20261208-1352_official-pool-a-reset-data

| Item | Value |
| --- | --- |
| Run by | human |
| Started / ended | 2026-12-08T13:53:29+07:00 / 2026-12-08T13:53:35+07:00 |
| Hostname | hg |
| Command | see [command.txt](command.txt) |
| Exit code | 1 |

## Files

| File | Size (bytes) |
| --- | ---: |
| [command.txt](command.txt) | 489 |
| [console.log](console.log) | 275185 |
| [environment.txt](environment.txt) | 263 |
| [exit_code.txt](exit_code.txt) | 2 |
| [report.html](report.html) | 2487951 |
| [report.json](report.json) | 4007990 |

## Results

Official run of pool A by the student (`run by: human`, [environment.txt](environment.txt)). **Not valid as the official run:** the backend stopped listening on `localhost:3000` during the main run, in the 35 s wait of A-073 (`connect ECONNREFUSED 127.0.0.1:3000` from A-073's read-back on, main run `console.log` l. 1429–1432). No request was in flight when it stopped (A-073's reset answered 200, 26 ms after the 3rd failed login; the read-back was sent 35013 ms after it). Cause not recorded: the backend's own terminal output was not captured. The backend code has no timer or `process.exit` (grep of `server.js`, `database.js`), and the same sequence ran with the backend up in the agent's dev run [`../20261208-1327_dev-pool-a-full-main/`](../20261208-1327_dev-pool-a-full-main/). Kept as it is (never edited); **superseded by the rerun** [`../20261208-1357_official-pool-a-reset-data/`](../20261208-1357_official-pool-a-reset-data/).

**Counts** (from [results.md](results.md), built from [report.json](report.json)): 29 cases, every request `request error: ECONNREFUSED` (232 refused-connection lines in [console.log](console.log)); 116 requests, 174 assertions, 145 failed. Exit code 1. **No case result of this run is valid.**

**Not verified:** why the backend stopped.
