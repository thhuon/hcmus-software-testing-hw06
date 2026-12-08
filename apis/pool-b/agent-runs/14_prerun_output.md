# Sub-agent run – pool B, Automation: pre-run of the at-risk cases

Brief: [14_prerun_brief.md](../../../14_prerun_brief.md). Model: claude-opus-5-5. Started 02:22 09/12/2026, finished 02:28 09/12/2026 (from the sub-agent transcript).
Written by `extract_subagent_run.py`: the commands and the report are copied from the transcript, not retyped.

## Tool calls of the sub-agent

1. `Bash: grep -n "^#" skills/shared-rules.md | head -40; grep -n "Core rules\|Collection design\|From the case format\|Run and triage\|^#" skills/api-test-automation/SKILL.md | head -40; grep -n "^#" postman/C`
2. `Bash: sed -n 33,95p skills/shared-rules.md; echo ======; sed -n 36,43p skills/api-test-automation/SKILL.md; sed -n 58,82p skills/api-test-automation/SKILL.md; sed -n 96,112p skills/api-test-automation/SKILL`
3. `Bash: sed -n 1,455p postman/COLLECTION_DESIGN.md`
4. `Bash: sed -n 1,120p postman/COLLECTION_DESIGN.md`
5. `Bash: sed -n 300,330p postman/COLLECTION_DESIGN.md; echo ----; sed -n 424,862p postman/COLLECTION_DESIGN.md`
6. `Bash: sed -n 313,323p postman/COLLECTION_DESIGN.md; echo ----; sed -n 431,500p postman/COLLECTION_DESIGN.md`
7. `Bash: sed -n 500,700p postman/COLLECTION_DESIGN.md`
8. `Bash: sed -n 700,862p postman/COLLECTION_DESIGN.md`
9. `Bash: grep -n -i "jwt\|HS256\|secret" code-facts.md; echo ----; cat postman/probes/echo_server.js; echo ----; cat postman/probes/pool-a_prerun.postman_collection.json`
10. `Bash: cd /home/hg/source/software-testing/week06/apis/pool-b && grep -n "B-02[5-9]\|B-030\|B-041" 01_generation.md | head -30; echo ----; grep -n "B-02[5-9]\|B-030\|B-041" 02_audit.md | head -40; echo ----;`
11. `Bash: mkdir -p /tmp/claude-1000/s/535116457231/scratchpad/pool-b && cd /tmp/claude-1000/s/535116457231/scratchpad/pool-b && node --version && (ss -ltnp 2>/dev/null | grep -E ':3998|:3997' || echo "3998 free`
12. `Bash: cd /tmp/claude-1000/s/535116457231/scratchpad/pool-b && cat > gen_probe.js <<'EOF'`
13. `Bash: cd /tmp/claude-1000/s/535116457231/scratchpad/pool-b && cat > raw_listener.js <<'EOF'`
14. `Bash: node postman/probes/echo_server.js 3998 > /tmp/claude-1000/s/535116457231/scratchpad/pool-b/echo.log 2>&1 &`
15. `Bash: cd /home/hg/source/software-testing/week06/evidence/runs/20261209-0225_prerun-pool-b-1 && cat -n console.log | cut -c1-400`
16. `Bash: node /tmp/claude-1000/s/535116457231/scratchpad/pool-b/raw_listener.js 3998 > /tmp/claude-1000/s/535116457231/scratchpad/pool-b/raw.log 2>&1 &`
17. `Bash: cd /home/hg/source/software-testing/week06/evidence/runs/20261209-0226_prerun-pool-b-2 && sed -n 134,160p console.log; sed -n 214,236p console.log; sed -n 280,296p console.log; sed -n 324,345p console`
18. `Bash: TS=$(date +%Y%m%d-%H%M); R=evidence/runs/${TS}_prerun-pool-b-3; echo "RUN=$R"`
19. `Bash: cd /home/hg/source/software-testing/week06/evidence/runs/20261209-0226_prerun-pool-b-2 && grep -n "P8 folder\|P8 first\|P1 raw\|P2 raw\|P2 authorization\|P3 \|P4 raw\|P4 content\|P5 body\|P6 body hex\`
20. `Bash: cd /home/hg/source/software-testing/week06/evidence/runs && python3 - <<'EOF'`
21. `Bash: cd /home/hg/source/software-testing/week06/evidence/runs && sed -i 's/('console.log' l. 9–18): 8 expectations, 8 met;/('console.log' l. 9–18, 20): 7 expectations, 7 met;/' 20261209-0226_prerun-pool-b-`
22. `Write: /tmp/claude-1000/s/535116457231/scratchpad/pool-b/prerun-results.md`
23. `Bash: ss -ltn 2>/dev/null | grep ':3998' || echo "3998 closed"; ls /home/hg/source/software-testing/week06/postman/probes/; cat /tmp/claude-1000/s/535116457231/scratchpad/pool-b/raw.log | head -2 | cut -c1-`

## Final report (verbatim)

---

## Pool B pre-run: result

All 11 points passed. Every result below comes from the evidence files. Nothing was sent to `localhost:3000`, the backend was not started, and nothing was committed.

**The bytes Newman sends (P1–P8):**
- **P1 (B-029):** Newman sends exactly one line, `Authorization: Bearer `, with the trailing space kept.
- **P2 (B-030):** the token goes out alone, with no `Bearer` added.
- **P3 (B-025):** with `noauth` and no header, no `Authorization` line is sent.
- **P4 (B-041):** `disabledSystemHeaders` plus an explicit `Content-Type: text/plain` gives exactly one `Content-Type` line, and the body is unchanged.
- **P5 (B-045):** the literal `1e20` arrives as written.
- **P6 (B-048):** the body carries the bytes `5c 6e` (backslash, `n`) and no `0a`.
- **P7 (B-042):** the address arrives as UTF-8: 92 bytes for 86 characters.
- **P8 (run order):** Newman runs the folders in collection order. `F-Setup` ran first even though the command listed `--folder F-Case --folder F-Setup`.

**The tokens (P9–P11):**
- **P9 (B-028):** the expired token is refused with `TokenExpiredError` (`jwt expired`). It verifies once `exp` is ignored, so only `exp` refuses it.
- **P10 (B-028):** the control token verifies.
- **P11 (B-027):** the forged token is refused with `JsonWebTokenError: invalid signature`, and the unforged base token verifies.

### One change to the run plan: a second listener
`echo_server.js` cannot show P1's trailing space or a duplicate header line, because Node's `http` parser removes both before the listener sees them. A scratch check confirmed this, and run 1 shows `"Bearer"` where run 2 shows `"Bearer "`.

So run 2 sent the same probe to a raw TCP listener on the same port 3998, which returns the bytes exactly as received. That listener is a scratch script outside the repo. Run 2 cannot be repeated from the repo alone unless the student keeps the script in `postman/probes/`.

The run 1 result also matters for triage: a server built on Node's `http` module receives B-029's header as `Bearer`, without the space.

## 1. Files opened and written

**Opened (all on the allowed list):**
- `skills/shared-rules.md` §2
- `skills/api-test-automation/SKILL.md`: Core rules, Collection design, From the case format to a request, Run and triage
- `postman/COLLECTION_DESIGN.md`: header, §1–§3, §8, Orchestrator review, Pre-run results (08/12) and §9.0–§9.9. I skipped §4–§7 of pool A except the end of §7.2.
- `code-facts.md`: grep for the JWT rows only (rows 10 and 13)
- `postman/probes/echo_server.js` and `postman/probes/pool-a_prerun.postman_collection.json`
- `apis/pool-b/01_generation.md`, `02_audit.md` and `03_extension.md`: grep for the probed cases only
- `jsonwebtoken` was loaded with `require` in the check script, never read. The script also loads its `package.json` to print the version (9.0.3).
- The wrapper's generated `README.md`, `command.txt` and `environment.txt`

**Written:**
- `/home/hg/source/software-testing/week06/postman/probes/pool-b_prerun.postman_collection.json`
- `/home/hg/source/software-testing/week06/postman/probes/pool-b_token_check.js`
- The three evidence folders below. In each `README.md` I replaced only the wrapper's "Not added yet" placeholder with the results summary that shared rules §2 asks for.
- `/tmp/claude-1000/s/535116457231/scratchpad/pool-b/prerun-results.md` (the draft)

**Scratch files, outside the repo:**
- `/tmp/claude-1000/s/535116457231/scratchpad/pool-b/raw_listener.js` (the run 2 listener)
- `/tmp/claude-1000/s/535116457231/scratchpad/pool-b/gen_probe.js` (generator of the collection)
- `/tmp/claude-1000/s/535116457231/scratchpad/pool-b/trimcheck.js`
- `/tmp/claude-1000/s/535116457231/scratchpad/pool-b/echo.log`, `/tmp/claude-1000/s/535116457231/scratchpad/pool-b/raw.log`
- `/tmp/claude-1000/s/535116457231/scratchpad/pool-b/run1.out`, `/tmp/claude-1000/s/535116457231/scratchpad/pool-b/run2.out`, `/tmp/claude-1000/s/535116457231/scratchpad/pool-b/run3.out`

I did not touch `postman/probes/header_listener.js` or the pool C files, which were already in the folder.

## 2. Run plan followed

All runs were made by the agent from `/home/hg/source/software-testing/week06` on host `hg`, with Newman 6.2.3 and Node v22.22.1. Each listener was started in the background, its PID was kept in `EPID`, and it was stopped with `kill $EPID`. Port 3998 was free before and closed after. No `pkill` or `killall` was used.

| Run | Command | Target | Evidence folder | Exit code |
| --- | --- | --- | --- | --- |
| 1 | `run_with_evidence.sh … -- npx newman run postman/probes/pool-b_prerun.postman_collection.json --folder F-Case --folder F-Setup -r cli,json --reporter-json-export …/report.json` | `node postman/probes/echo_server.js 3998` | `evidence/runs/20261209-0225_prerun-pool-b-1/` | 0 (20/20 assertions) |
| 2 | Same command | Raw TCP listener `raw_listener.js 3998` (scratch) | `evidence/runs/20261209-0226_prerun-pool-b-2/` | 0 (26/26 assertions) |
| 3 | `run_with_evidence.sh … --version-cmd "node --version" -- node postman/probes/pool-b_token_check.js evidence/runs/20261209-0225_prerun-pool-b-1/report.json` | Offline, no network | `evidence/runs/20261209-0226_prerun-pool-b-3/` | 0 (7/7 expectations met) |

## 3. Draft content (full)

### 9.10 Pre-run results (09/12/2026)

Agent runs of `postman/probes/pool-b_prerun.postman_collection.json` (two top-level folders `F-Setup`, `F-Case`; every request `noauth`) against a local listener on `127.0.0.1:3998`, and an offline check of the tokens with `postman/probes/pool-b_token_check.js`. Nothing was sent to the system under test, and the backend was not started. Newman 6.2.3, Node v22.22.1, `jsonwebtoken` 9.0.3 (the library of `eshop-sut/backend`). The tokens use a sample payload `{ "id": 9999, "role": "user" }`, because no login is possible without the backend.

Evidence folders:

- `evidence/runs/20261209-0225_prerun-pool-b-1/`: probe run against `postman/probes/echo_server.js` (Node `http` module), with `--folder F-Case --folder F-Setup`. Exit code 0; 13 requests, 20 assertions, 0 failed (`console.log` l. 230–241). It shows what a Node HTTP server receives after parsing.
- `evidence/runs/20261209-0226_prerun-pool-b-2/`: the same probe, the same command, against a raw TCP listener on the same port. That listener answers with the header lines exactly as received (no trimming, duplicate lines kept) and the body bytes in hex. Exit code 0; 13 requests, 26 assertions, 0 failed (`console.log` l. 333–344). Why this second run: a Node `http` listener trims a trailing space from a header value and keeps only one of two `Content-Type` lines, so `echo_server.js` cannot show P1's bytes or a duplicate header line (run 1 l. 114 shows `"Bearer"`, against `"Bearer "` in run 2 l. 154). The listener is a scratch script, `raw_listener.js`, kept outside the repository (agent judgement; see "Not verified").
- `evidence/runs/20261209-0226_prerun-pool-b-3/`: offline token check of the tokens that run 1 sent (read from the `authorization` header echoed in `…-1/report.json`). Each token is verified with `jsonwebtoken` and the key of `code-facts.md` (JWT key row). Exit code 0; 7 expectations, 7 met (`console.log` l. 9–18, 20).

| Point | Case | Result | Evidence (folder, file and line) | Consequence for the request |
| --- | --- | --- | --- | --- |
| P1 | B-029 | **Kept.** Newman sends exactly one line, `Authorization: Bearer ` (`Bearer`, one space, nothing else). The line's hex ends `…42 65 61 72 65 72 20`. Newman's report records the header value `"Bearer "`. A Node `http` listener receives the value as `"Bearer"`: the receiving parser trims the space, not Newman | `…-2/console.log` l. 146, 154–159; `…-1/console.log` l. 106–116 (l. 114 `"Bearer"`) | Written as planned: header value `Bearer ` typed literally, request `noauth`. For triage only: a server built on Node's `http` module sees `Bearer` without the space. The case's bytes leave Newman as designed, so no option is needed |
| P2 | B-030 | **As written.** One `Authorization` line whose value is the token alone: no `Bearer` added, no second line | `…-2/console.log` l. 182, 192–193; `…-1/console.log` l. 129–140 | Written as planned: `Authorization: {{bBuyerToken}}`, `noauth` |
| P3 | B-025 | **No header.** With `noauth` and no `Authorization` header, no `Authorization` line is sent | `…-2/console.log` l. 205, 212–213; `…-1/console.log` l. 145–153 | Written as planned |
| P4 | B-041 | **Works.** Raw body with no language option, `protocolProfileBehavior.disabledSystemHeaders` `{"content-type": true}`, explicit header `Content-Type: text/plain`. Exactly one `Content-Type` line, `text/plain`. The body arrives unchanged (66 bytes) | `…-2/console.log` l. 226–227, 234–236; `…-1/console.log` l. 158–168 | Written with this mechanism (§9.6 proposal) |
| P5 | B-045 | **Literal kept.** The text template `{"total_amount": 1e20, …}`, passed through the marker replacement as text (no `JSON.stringify`), arrives as `"total_amount": 1e20,`, byte for byte equal to the template | `…-2/console.log` l. 260–264; `…-1/console.log` l. 172–189 | Written as planned in the accepted data folder. The probe held the template in a collection variable, not in a `-d` data file (see "Not verified") |
| P6 | B-048 | **Escape kept.** The raw body written with `\\n` in the collection JSON arrives with the bytes `5c 6e` (`\`, `n`) and no `0a`. The body is valid JSON, and its parsed address holds one line feed | `…-2/console.log` l. 291–295; `…-1/console.log` l. 202–207 | Written as planned: single request, `\\n` in the collection JSON |
| P7 | B-042 | **UTF-8.** `"12/4A Lê Lợi, P. Bến Nghé, Q.1, TP.HCM"` in the body: 86 characters, `bodyLength` 92 = its UTF-8 byte length. `Lê` = `4c c3 aa`, and the body decodes back unchanged | `…-2/console.log` l. 322–330; `…-1/console.log` l. 222–228 | Written as planned in the accepted data folder (template path: see "Not verified") |
| P8 | run order | **Collection order.** With `--folder F-Case --folder F-Setup` (reverse order on the command line), `F-Setup` ran first, then `F-Case` (order `F-Setup > F-Case` in both runs) | `…-1/console.log` l. 8–12, 97–101; `…-2/console.log` l. 8–12, 129–133; command in `…-1/command.txt` | `FR-08 Setup` runs first because it is the first sub-folder in the collection, whatever the order of the `--folder` options. Keep it first in the collection. Shown for top-level folders only (see "Not verified") |
| P9 | B-028 | **`TokenExpiredError`** (`jwt expired`). The expired token (header `{"alg":"HS256","typ":"JWT"}`, payload `{"id":9999,"role":"user","exp":<built at − 3600>}`) was signed with `CryptoJS.HmacSHA256` in the Newman sandbox. It verifies when `exp` is ignored, so only `exp` refuses it | `…-3/console.log` l. 3, 7–11; tokens built at `…-1/console.log` l. 18–31 | The B-028 builder works as written in §9.5.1. The sandbox prints a deprecation notice for the global `CryptoJS` (`…-1/console.log` l. 16–17): the request may use `require('crypto-js')` instead (agent judgement; same library) |
| P10 | B-028 | **Verifies.** Control token (same payload, `exp` = built at + 3600): `jwt.verify` returns the payload | `…-3/console.log` l. 4, 12–13 | The control request `B-028 setup control token` can stay as designed. Its acceptance by the running backend is still checked in the first dev run (see "Not verified") |
| P11 | B-027 | **`JsonWebTokenError: invalid signature`.** The forged token (base token with the first signature character `I` replaced by `A`) is refused, while the unforged base token verifies. Their decoded signature bytes differ | `…-3/console.log` l. 5–6, 14–18; base and forged at `…-1/console.log` l. 20–22, 29–31 | The forging rule of §9.5.1 (first character, `A` or `B`) works as written |

No point failed, so no fallback option is needed for B-025, B-027..B-030, B-041, B-042, B-045 or B-048.

Not verified:

- `Not verified: the -d data-file path for B-045 and B-042 – the probe held the body template in a collection variable (read from the collection JSON file), not in a Newman data file. The first dev run of the accepted data folder shows it (the same tests can be kept there).`
- `Not verified: the run order when the selected folders are sub-folders of "Pool B – FR-08 Checkout" – P8 used two top-level folders, as briefed.`
- `Not verified: acceptance of a script-signed token by the running backend, and the backend's own verify options – the backend was not started and its code was not read in this step. The control request of the first dev run checks it.`
- `Not verified: tokens built from a real login token – the base token is a sample built in the sandbox with payload { id: 9999, role: "user", iat }, because no login is possible without the backend.`
- `Not verified (kept outside the repository): the raw TCP listener of run …-2 is a scratch script, so the run cannot be repeated from the repository alone. Whether to keep it as postman/probes/ is the student's choice.`

## 4. Not verified
- Not verified: the data-file (`-d`) path for B-045 and B-042 – the probe used a collection variable as the template.
- Not verified: the `--folder` order for nested sub-folders of `Pool B – FR-08 Checkout` – P8 used top-level folders, as briefed.
- Not verified: whether the running backend accepts a script-signed token – the backend was not started in this step.
- Not verified: tokens derived from a real login token – a sandbox-built sample payload `{id: 9999, role: "user", iat}` was used.
- Not verified: run 2 cannot be repeated from the repo – its raw listener is only in the scratchpad (`/tmp/claude-1000/s/535116457231/scratchpad/pool-b/raw_listener.js`). Keeping it as a repo file is the student's choice.
