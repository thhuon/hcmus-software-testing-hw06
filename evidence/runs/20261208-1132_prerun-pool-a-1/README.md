# Run evidence: 20261208-1132_prerun-pool-a-1

| Item | Value |
| --- | --- |
| Run by | agent |
| Started / ended | 2026-12-08T11:32:24+07:00 / 2026-12-08T11:33:02+07:00 |
| Hostname | hg |
| Command | see [command.txt](command.txt) |
| Exit code | 1 |

## Files

| File | Size (bytes) |
| --- | ---: |
| [command.txt](command.txt) | 220 |
| [console.log](console.log) | 5503 |
| [environment.txt](environment.txt) | 372 |
| [exit_code.txt](exit_code.txt) | 2 |
| [report.json](report.json) | 104365 |

## Results

Pre-run 1 (agent run), target: the local echo listener, not the system under test.

| Counts (from `results.md`) | |
| --- | --- |
| Probes executed | 5 (P1–P5), exit code 1 |
| Passed | 4: P1, P3, P4, P5 |
| Failed | 1: P2 |

Failures first:

| Probe | First failure | Where to read |
| --- | --- | --- |
| P2 `pm.request.headers.remove('Content-Type')` | `P2 no content-type header`: the listener still received `content-type` | `console.log` l. 21 (headers received), l. 30 and l. 104 (assertion) |

What the passed probes show:
- P1: `protocolProfileBehavior.disabledSystemHeaders` sends the body with no `Content-Type` (`console.log` l. 8, 15–16).
- P3: an empty variable as raw body sends 0 body bytes (l. 35, 42).
- P4: a 35 s `setTimeout` in a pre-request script is awaited: 35027 ms (l. 46–55).
- P5: `pm.execution.setNextRequest` loops 3 times (l. 60–80).

Not run: none. Not verified: none for these probes.
