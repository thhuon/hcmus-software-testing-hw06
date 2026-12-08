# Run evidence: 20261208-1251_dev-pool-a-R6-A075-header-check

| Item | Value |
| --- | --- |
| Run by | agent |
| Started / ended | 2026-12-08T12:51:59+07:00 / 2026-12-08T12:52:04+07:00 |
| Hostname | hg |
| Command | see [command.txt](command.txt) |
| Exit code | 1 |

## Files

| File | Size (bytes) |
| --- | ---: |
| [command.txt](command.txt) | 358 |
| [console.log](console.log) | 4192 |
| [environment.txt](environment.txt) | 360 |
| [exit_code.txt](exit_code.txt) | 2 |
| [report.json](report.json) | 381728 |

## Results

Header check for A-075 (agent run, **not against the system under test**): folder `FR-03 No Content-Type` sent once to a scratch listener on `http://127.0.0.1:3998` (`--env-var baseUrl=…`) that prints each request's raw headers and body length. The listener's output is [listener.log](listener.log), copied in after the run. The test results of this run have no meaning: the listener answers `{}` to every request. No `results.md` was made for that reason.

**Result** ([listener.log](listener.log), line 2): `POST /api/forgot-password` arrived with the headers `X-Student-Id`, `User-Agent`, `Accept`, `Cache-Control`, `Postman-Token`, `Host`, `Accept-Encoding`, `Connection`, `Content-Length: 54`, with **no `Content-Type`**, and `bodyLength 54`. The setup `POST /api/register` (line 1) carried `Content-Type: application/json`, as written. This matches pre-run P1: A-075's request (raw `language: json` plus `protocolProfileBehavior.disabledSystemHeaders.content-type`) sends the JSON body with no `Content-Type` header.

**Counts:** not applicable (not a test run). Exit code 1 ([exit_code.txt](exit_code.txt)), from the assertions against the listener's `{}` answer.

**Not verified:** the wire headers of the earlier configuration (no raw `language` option, run `20261208-1249_dev-pool-a-R6`); it was not sent to the listener.
