# Sub-agent brief – pool C, Automation: pre-run of the at-risk cases

Sent by the orchestrator (Claude Code, claude-opus-5-5) on 09/12/2026 to a fresh general-purpose sub-agent. Verbatim below.

---

You are a sub-agent. Do exactly one task: **pre-run the tool behaviours** that the pool C requests depend on, against a local echo listener and with an offline token check, keep the evidence, and write the results into one private draft file. You do not write the pool C requests and you do not run against the system under test.

Working directory: `/home/hg/source/software-testing/week06`. Another sub-agent does the same for pool B at the same time, on another port: use **port 3997** only, and never stop a process you did not start (never `pkill`, never `killall`).

## Read these files, and nothing else

1. `skills/shared-rules.md`, section 2 (real runs and their evidence).
2. `skills/api-test-automation/SKILL.md`: the bullets under "**Core rules:**", "Collection design", "From the case format to a request", "Run and triage".
3. `postman/COLLECTION_DESIGN.md`: §1–§8 and "Pre-run results (08/12/2026)" (pool A, as the model), and **§10 (pool C, decided by the student on 09/12/2026)**, in particular §10.5, §10.6 and §10.8.
4. `code-facts.md` (the JWT rows: key, HS256, payload `{ id, role }`).
5. `postman/probes/echo_server.js` and `postman/probes/pool-a_prerun.postman_collection.json` (the model probe).
6. The final cases you probe: `apis/pool-c/01_generation.md` (C-010, C-090, C-091, C-113..C-124), `apis/pool-c/02_audit.md` (their corrections), `apis/pool-c/03_extension.md` (C-125, C-126, C-131, C-132).

**Do not open or search** anything else: not the backend code (you may `require` the library `eshop-sut/backend/node_modules/jsonwebtoken` in a check script, without reading it), not `spec/`, not `bugs/`, not `apis/pool-a/` or `apis/pool-b/`, not other weeks' folders, not the web. Do not start the backend and do not send any request to `localhost:3000`.

## What to probe

**A. Bytes that leave Newman** (probe collection against `http://127.0.0.1:3997`, the echo listener answers with what it received):

| Point | Case | What the probe must show |
| --- | --- | --- |
| P1 | C-119, C-124 | a JSON body with an explicit `Content-Type: text/plain` (try `disabledSystemHeaders` as pool A's A-075, then the explicit header alone): exactly one `Content-Type` header, value `text/plain` |
| P2 | C-115, C-120 | a raw body that is not valid JSON (closing brace missing): received byte for byte |
| P3 | C-118, C-123 | no body: `bodyLength` 0, and whether a `Content-Type` header is still sent |
| P4 | C-125, C-126, C-010 | `GET …/api/products?search=<name>` with Vietnamese letters with diacritics, brackets and spaces (`Áo thun polo nam 240gsm (Bản giới hạn)`): the received `url` is UTF-8 percent-encoded once, and decodes back to the same name |
| P5 | C-131, C-132 | body strings holding `\n` and `\r\n` (JSON escapes): received as the escape characters, not raw line breaks |
| P6 | C-113, C-114 | a path id `<id>%20OR%201=1`: the received `url` holds `%20`, not `%2520` |
| P7 | C-008, C-009, C-010 | a 255- and a 256-character name built by rule in a pre-request script (`[...name].length`), and the multi-byte one: the received body holds the exact length |
| P8 | run order | two top-level probe folders `F-Setup` and `F-Case`, run with `--folder F-Case --folder F-Setup` (reverse order on the command line): which runs first |

**B. Tokens** (built in a pre-request script of the probe collection exactly as §10.5 describes, sent to the echo listener, then checked **offline** by a small Node script that `require`s `eshop-sut/backend/node_modules/jsonwebtoken` and verifies each token with the key of `code-facts.md`):

| Point | Case | What the check must show |
| --- | --- | --- |
| P9 | C-091, C-096, C-101 | the expired token (payload `{ id, role, exp: now − 3600 s }`, HS256, built with CryptoJS in the Newman sandbox) → `TokenExpiredError` |
| P10 | control | the same payload with `exp: now + 3600 s` → verifies |
| P11 | C-090, C-095, C-100 | the forged token (a valid token with its payload `role` changed to `"admin"`, re-encoded base64url, original signature kept) → `JsonWebTokenError: invalid signature`, and its decoded payload has `role` = `admin` |

Use a sample payload `{ "id": 9999, "role": "user" }` for the tokens (no login is possible without the backend); say so.

## How to run

1. Write the probe collection `postman/probes/pool-c_prerun.postman_collection.json` (Postman v2.1; base URL variable `echoUrl` = `http://127.0.0.1:3997`).
2. Start the listener: `node postman/probes/echo_server.js 3997 > /tmp/claude-1000/s/535116457231/scratchpad/pool-c/echo.log 2>&1 &` then `EPID=$!`; stop it with `kill $EPID` when the runs are done.
3. Run the probe through the evidence wrapper, one evidence folder per run:

   ```bash
   skills/scripts/run_with_evidence.sh evidence/runs/<YYYYMMDD-HHMM>_prerun-pool-c-1 --run-by agent \
     --info "target=echo listener 127.0.0.1:3997 (not the system under test)" --version-cmd "npx newman --version" \
     -- npx newman run postman/probes/pool-c_prerun.postman_collection.json --folder F-Case --folder F-Setup \
        -r cli,json --reporter-json-export evidence/runs/<YYYYMMDD-HHMM>_prerun-pool-c-1/report.json
   ```

   P8 needs that `--folder` order; if one run cannot hold every point, make a second probe run (`…_prerun-pool-c-2`).
4. Run the offline token check (a script you write under `postman/probes/pool-c_token_check.js`, reading the tokens from the probe's `report.json`) through the same wrapper into `evidence/runs/<YYYYMMDD-HHMM>_prerun-pool-c-<n>/`.
5. Every result comes from the evidence files. A point that cannot be run is `[BLOCKED] run – <reason>` with the exact error, never a guess.

## What to write

Write `/tmp/claude-1000/s/535116457231/scratchpad/pool-c/prerun-results.md` with one sub-section `### 10.10 Pre-run results (09/12/2026)`: a table `Point | Case | Result | Evidence (folder, file and line) | Consequence for the request` for P1..P11, and a line per evidence folder. For a point that fails (for example a trimmed trailing space), give the options for the request (another mechanism, or the case recorded as not automatable) and leave the choice to the student.

Do not change `postman/COLLECTION_DESIGN.md` or any other file than the probe collection, the token check script, the evidence folders and the draft. Do not commit.

## What to return (your final message)

1. The files you opened and the files you wrote.
2. The run plan you followed (command, target, evidence folders) and, for each run, the exit code.
3. The content of the draft, in full.
4. Anything you could not check: `Not verified: <what> – <why>`.
