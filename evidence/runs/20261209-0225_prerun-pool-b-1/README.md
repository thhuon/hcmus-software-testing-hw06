# Run evidence: 20261209-0225_prerun-pool-b-1

| Item | Value |
| --- | --- |
| Run by | agent |
| Started / ended | 2026-12-09T02:25:57+07:00 / 2026-12-09T02:26:00+07:00 |
| Hostname | hg |
| Command | see [command.txt](command.txt) |
| Exit code | 0 |

## Files

| File | Size (bytes) |
| --- | ---: |
| [command.txt](command.txt) | 253 |
| [console.log](console.log) | 12317 |
| [environment.txt](environment.txt) | 243 |
| [exit_code.txt](exit_code.txt) | 2 |
| [report.json](report.json) | 223351 |

## Results

Pre-run of the pool B requests (`postman/COLLECTION_DESIGN.md` §9.6) against the local echo listener `postman/probes/echo_server.js` on 127.0.0.1:3998 (Node `http` module). Not the system under test.

1. **Counts** (`console.log` l. 230–241): 13 requests, 20 assertions, 0 failed; exit code 0 (`exit_code.txt`).
2. **Failures:** none.
3. **What it shows:** P8 folder order (l. 8–12, 97–101): F-Setup ran first although the command lists `--folder F-Case --folder F-Setup`. P1 (l. 106–116): a Node `http` listener receives `authorization` = `"Bearer"`, the trailing space removed by the receiving parser; the bytes sent are in run `…-2`. P2 (l. 129–140), P3 (l. 145–153), P4 (l. 158–168), P5 (l. 172–189), P6 (l. 202–207), P7 (l. 222–228). Tokens of P9–P11 built in the sandbox (l. 18–31), checked offline in run `20261209-0226_prerun-pool-b-3`.
4. **Not run:** nothing of the probe. Duplicate header lines and trailing spaces cannot show here (the Node parser merges and trims them): see run `…-2`.
5. **Not verified:** the data-file path of the data-driven folders (P5, P7 used a collection variable as the template).
