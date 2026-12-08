# Run evidence: 20261209-0226_prerun-pool-b-2

| Item | Value |
| --- | --- |
| Run by | agent |
| Started / ended | 2026-12-09T02:26:11+07:00 / 2026-12-09T02:26:14+07:00 |
| Hostname | hg |
| Command | see [command.txt](command.txt) |
| Exit code | 0 |

## Files

| File | Size (bytes) |
| --- | ---: |
| [command.txt](command.txt) | 253 |
| [console.log](console.log) | 17903 |
| [environment.txt](environment.txt) | 305 |
| [exit_code.txt](exit_code.txt) | 2 |
| [report.json](report.json) | 564953 |

## Results

The same probe collection as run `20261209-0225_prerun-pool-b-1`, against a raw TCP listener on 127.0.0.1:3998 that answers with the header lines exactly as received (no trimming, duplicates kept) and the body bytes in hex. The listener is a scratch script (`raw_listener.js`, outside the repository). Not the system under test.

1. **Counts** (`console.log` l. 333–344): 13 requests, 26 assertions, 0 failed; exit code 0 (`exit_code.txt`).
2. **Failures:** none.
3. **What it shows:** P1 (l. 146–159): one line `Authorization: Bearer ` with the trailing space (line hex ends `…6172657220`). P2 (l. 182–193): one `Authorization` line, the token alone. P3 (l. 205–213): no `Authorization` line. P4 (l. 226–236): one `Content-Type: text/plain` line, body unchanged. P5 (l. 260–264): literal `1e20`. P6 (l. 291–295): bytes `5c 6e`, no `0a`. P7 (l. 322–330): 92 bytes = UTF-8 length, `Lê` = `4c c3 aa`. P8 (l. 8–12, 129–133): F-Setup first.
4. **Not run:** nothing of the probe.
5. **Not verified:** the data-file path of the data-driven folders; the listener script is not kept in the repository.
