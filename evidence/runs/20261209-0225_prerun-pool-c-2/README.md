# Run evidence: 20261209-0225_prerun-pool-c-2

| Item | Value |
| --- | --- |
| Run by | agent |
| Started / ended | 2026-12-09T02:25:37+07:00 / 2026-12-09T02:25:38+07:00 |
| Hostname | hg |
| Command | see [command.txt](command.txt) |
| Exit code | 0 |

## Files

| File | Size (bytes) |
| --- | ---: |
| [command.txt](command.txt) | 158 |
| [console.log](console.log) | 2588 |
| [environment.txt](environment.txt) | 413 |
| [exit_code.txt](exit_code.txt) | 2 |

## Results

Offline check of the tokens that the echo listener received in run `../20261209-0225_prerun-pool-c-1/` (request S2, read from its report.json). The check loads `jsonwebtoken` 9.0.3 from `eshop-sut/backend/node_modules` and uses the key of `code-facts.md` (JWT key row). It makes no network call and needs no backend.

- **Counts** (from [console.log](console.log)): 15 checks, 0 failed (l. 34).
- **Failures:** none.
- **Results:** the sample user token verifies (l. 7–8). P10, the control token with `exp` = now + 3600, verifies; HS256; payload keys `id, role, exp` (l. 12–15). P9, the expired token, gives `TokenExpiredError: jwt expired` (l. 19–23). P11, the forged token, gives `JsonWebTokenError: invalid signature`. Its decoded `role` is `admin`, and its header and signature parts equal the user token's (l. 27–32).
- **Not run:** nothing.
- **Not verified:** a token from a real `POST /api/login` (no backend is used in this pre-run). The tokens use the sample payload `{ "id": 9999, "role": "user" }`.

