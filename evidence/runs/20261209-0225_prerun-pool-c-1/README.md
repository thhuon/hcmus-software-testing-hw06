# Run evidence: 20261209-0225_prerun-pool-c-1

| Item | Value |
| --- | --- |
| Run by | agent |
| Started / ended | 2026-12-09T02:25:21+07:00 / 2026-12-09T02:25:25+07:00 |
| Hostname | hg |
| Command | see [command.txt](command.txt) |
| Exit code | 0 |

## Files

| File | Size (bytes) |
| --- | ---: |
| [command.txt](command.txt) | 253 |
| [console.log](console.log) | 21279 |
| [environment.txt](environment.txt) | 243 |
| [exit_code.txt](exit_code.txt) | 2 |
| [report.json](report.json) | 451573 |
| [results.md](results.md) | added by the agent (`newman_results.py`) |

## Results

Pre-run of the pool C requests (probe collection `postman/probes/pool-c_prerun.postman_collection.json`), sent to the local echo listener `postman/probes/echo_server.js` on 127.0.0.1:3997. Not a run against the system under test.

- **Counts** (from [report.json](report.json) and the summary table at the end of [console.log](console.log)): 21 requests, 56 assertions, 0 failed. [results.md](results.md) was made with `newman_results.py --console`. The probe request names carry no case ID, so it lists 21 requests without a case ID, 0 failed.
- **Failures:** none.
- **Not run:** nothing. Every probe request ran once (1 iteration).
- **Results per point:** P1 `Content-Type: text/plain` sent once in all 4 variants (console.log l. 75–153). P2 invalid JSON sent byte for byte (l. 163–199). P3 empty body: 0 bytes and `Content-Type: application/json` still sent (l. 210–241). P4 search query UTF-8 percent-encoded once (l. 253–298). P5 `\n` / `\r\n` sent as escapes (l. 310–319). P6 path `%20` kept, no `%2520` (l. 332–351). P7 names of 255 / 256 characters received exactly, and C-126's spaces kept (l. 361–418). P8: `F-Setup` ran first although the command gives `--folder F-Case --folder F-Setup` (l. 9, 63, 431). Token building in the sandbox: l. 10–21, 61. The offline token check is in `../20261209-0225_prerun-pool-c-2/`.
- **Not verified:** the raw header lines on the wire. The listener's `req.headers` keeps one value for a repeated `Content-Type`, so the count "exactly one" comes from the request header list in report.json (it includes the runtime's own headers: `User-Agent`, `Host`, `Content-Length`) and from `pm.request.headers` (console.log l. 75, 97, 119, 141).

