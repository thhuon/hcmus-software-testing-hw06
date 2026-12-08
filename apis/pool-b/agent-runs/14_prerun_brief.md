# Sub-agent brief – pool B, Automation: pre-run of the at-risk cases

Sent by the orchestrator (Claude Code, claude-opus-5-5) on 09/12/2026 to a fresh general-purpose sub-agent. Verbatim below.

---

You are a sub-agent. Do exactly one task: **pre-run the tool behaviours** that the pool B requests depend on, against a local echo listener and with an offline token check, keep the evidence, and write the results into one private draft file. You do not write the pool B requests and you do not run against the system under test.

Working directory: `/home/hg/source/software-testing/week06`. Another sub-agent does the same for pool C at the same time, on another port: use **port 3998** only, and never stop a process you did not start (never `pkill`, never `killall`).

## Read these files, and nothing else

1. `skills/shared-rules.md`, section 2 (real runs and their evidence).
2. `skills/api-test-automation/SKILL.md`: the bullets under "**Core rules:**", "Collection design", "From the case format to a request", "Run and triage".
3. `postman/COLLECTION_DESIGN.md`: §1–§8 and "Pre-run results (08/12/2026)" (pool A, as the model), and **§9 (pool B, decided by the student on 09/12/2026)**, in particular §9.5, §9.6 and §9.8.
4. `code-facts.md` (the JWT rows: key, HS256, payload `{ id, role }`).
5. `postman/probes/echo_server.js` and `postman/probes/pool-a_prerun.postman_collection.json` (the model probe).
6. The final cases you probe: `apis/pool-b/01_generation.md` (B-025..B-030 in §3, B-041 in §4), `apis/pool-b/02_audit.md` (their corrections), `apis/pool-b/03_extension.md` (B-042, B-045, B-048).

**Do not open or search** anything else: not the backend code (you may `require` the library `eshop-sut/backend/node_modules/jsonwebtoken` in a check script, without reading it), not `spec/`, not `bugs/`, not `apis/pool-a/` or `apis/pool-c/`, not other weeks' folders, not the web. Do not start the backend and do not send any request to `localhost:3000`.

## What to probe

**A. Bytes that leave Newman** (probe collection against `http://127.0.0.1:3998`, the echo listener answers with what it received):

| Point | Case | What the probe must show |
| --- | --- | --- |
| P1 | B-029 | `Authorization: Bearer ` (`Bearer`, one space, nothing): the header value as received, byte for byte (trailing space kept or trimmed) |
| P2 | B-030 | `Authorization: <token>` without the scheme: sent as written |
| P3 | B-025 | no `Authorization` header at all with auth `noauth` |
| P4 | B-041 | a JSON body with `Content-Type: text/plain` (explicit header, `disabledSystemHeaders` as pool A's A-075): exactly one `Content-Type` header, value `text/plain`, body unchanged |
| P5 | B-045 | the raw body `{"total_amount": 1e20, …}`: the literal `1e20` reaches the listener unchanged |
| P6 | B-048 | a body whose JSON string holds `\n` (backslash, `n`): the listener receives the two characters, not a raw line feed |
| P7 | B-042 | a body with Vietnamese letters with diacritics (`"12/4A Lê Lợi, P. Bến Nghé, Q.1, TP.HCM"`): received as UTF-8, `bodyLength` = its UTF-8 byte length |
| P8 | run order | two top-level probe folders `F-Setup` and `F-Case`, run with `--folder F-Case --folder F-Setup` (reverse order on the command line): which runs first |

**B. Tokens** (built in a pre-request script of the probe collection exactly as §9.5 describes, sent to the echo listener, then checked **offline** by a small Node script that `require`s `eshop-sut/backend/node_modules/jsonwebtoken` and verifies each token with the key of `code-facts.md`):

| Point | Case | What the check must show |
| --- | --- | --- |
| P9 | B-028 | the expired token (payload `{ id, role, exp: now − 3600 s }`, HS256, built with CryptoJS in the Newman sandbox) → `TokenExpiredError` |
| P10 | B-028 | the control token (same payload, `exp: now + 3600 s`) → verifies |
| P11 | B-027 | the forged token (a real-format token with the first character of its signature changed) → `JsonWebTokenError: invalid signature` |

Use a sample payload `{ "id": 9999, "role": "user" }` for the tokens (no login is possible without the backend); say so.

## How to run

1. Write the probe collection `postman/probes/pool-b_prerun.postman_collection.json` (Postman v2.1; base URL variable `echoUrl` = `http://127.0.0.1:3998`).
2. Start the listener: `node postman/probes/echo_server.js 3998 > /tmp/claude-1000/s/535116457231/scratchpad/pool-b/echo.log 2>&1 &` then `EPID=$!`; stop it with `kill $EPID` when the runs are done.
3. Run the probe through the evidence wrapper, one evidence folder per run:

   ```bash
   skills/scripts/run_with_evidence.sh evidence/runs/<YYYYMMDD-HHMM>_prerun-pool-b-1 --run-by agent \
     --info "target=echo listener 127.0.0.1:3998 (not the system under test)" --version-cmd "npx newman --version" \
     -- npx newman run postman/probes/pool-b_prerun.postman_collection.json --folder F-Case --folder F-Setup \
        -r cli,json --reporter-json-export evidence/runs/<YYYYMMDD-HHMM>_prerun-pool-b-1/report.json
   ```

   P8 needs that `--folder` order; if one run cannot hold every point, make a second probe run (`…_prerun-pool-b-2`).
4. Run the offline token check (a script you write under `postman/probes/pool-b_token_check.js`, reading the tokens from the probe's `report.json`) through the same wrapper into `evidence/runs/<YYYYMMDD-HHMM>_prerun-pool-b-<n>/`.
5. Every result comes from the evidence files. A point that cannot be run is `[BLOCKED] run – <reason>` with the exact error, never a guess.

## What to write

Write `/tmp/claude-1000/s/535116457231/scratchpad/pool-b/prerun-results.md` with one sub-section `### 9.10 Pre-run results (09/12/2026)`: a table `Point | Case | Result | Evidence (folder, file and line) | Consequence for the request` for P1..P11, and a line per evidence folder. For a point that fails (for example a trimmed trailing space), give the options for the request (another mechanism, or the case recorded as not automatable) and leave the choice to the student.

Do not change `postman/COLLECTION_DESIGN.md` or any other file than the probe collection, the token check script, the evidence folders and the draft. Do not commit.

## What to return (your final message)

1. The files you opened and the files you wrote.
2. The run plan you followed (command, target, evidence folders) and, for each run, the exit code.
3. The content of the draft, in full.
4. Anything you could not check: `Not verified: <what> – <why>`.
