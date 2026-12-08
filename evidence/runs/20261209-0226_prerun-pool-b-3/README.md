# Run evidence: 20261209-0226_prerun-pool-b-3

| Item | Value |
| --- | --- |
| Run by | agent |
| Started / ended | 2026-12-09T02:26:23+07:00 / 2026-12-09T02:26:23+07:00 |
| Hostname | hg |
| Command | see [command.txt](command.txt) |
| Exit code | 0 |

## Files

| File | Size (bytes) |
| --- | ---: |
| [command.txt](command.txt) | 158 |
| [console.log](console.log) | 1445 |
| [environment.txt](environment.txt) | 336 |
| [exit_code.txt](exit_code.txt) | 2 |

## Results

Offline check (no network) of the tokens that run `20261209-0225_prerun-pool-b-1` sent to the echo listener: `postman/probes/pool-b_token_check.js` verifies each one with `eshop-sut/backend/node_modules/jsonwebtoken` (9.0.3, `console.log` l. 19) and the key of `code-facts.md` (JWT key row). Sample payload `{ id: 9999, role: "user" }` (no login without the backend).

1. **Counts** (`console.log` l. 9–18, 20): 7 expectations, 7 met; exit code 0 (`exit_code.txt`).
2. **Failures:** none.
3. **What it shows:** P9 (l. 3, 7–11): expired token → `TokenExpiredError: jwt expired`; accepted with `ignoreExpiration`, so only `exp` refuses it. P10 (l. 4, 12–13): control token verifies. P11 (l. 5–6, 14–18): unforged base verifies; forged → `JsonWebTokenError: invalid signature`.
4. **Not run:** acceptance of a script-signed token by the running backend (not started in this step).
5. **Not verified:** the backend's own verify options (code not read in this step).
