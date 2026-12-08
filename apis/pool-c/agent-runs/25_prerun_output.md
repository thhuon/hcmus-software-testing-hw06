# Sub-agent run – pool C, Automation: pre-run of the at-risk cases

Brief: [25_prerun_brief.md](25_prerun_brief.md). Model: claude-opus-5-5. Started 02:22 09/12/2026, finished 02:27 09/12/2026 (from the sub-agent transcript).
Written by `extract_subagent_run.py`: the commands and the report are copied from the transcript, not retyped.

## Tool calls of the sub-agent

1. `Bash: grep -n "^## \|^### " skills/shared-rules.md | head -50; wc -l skills/shared-rules.md skills/api-test-automation/SKILL.md postman/COLLECTION_DESIGN.md code-facts.md postman/probes/echo_server.js postm`
2. `Bash: sed -n 33,95p skills/shared-rules.md; echo ======; grep -n "Core rules\|^## \|^### " skills/api-test-automation/SKILL.md`
3. `Bash: cat code-facts.md postman/probes/echo_server.js; cat postman/probes/pool-a_prerun.postman_collection.json`
4. `Bash: sed -n 30,43p skills/api-test-automation/SKILL.md; echo ----; sed -n 58,112p skills/api-test-automation/SKILL.md; echo ----; sed -n 128,169p skills/api-test-automation/SKILL.md`
5. `Bash: grep -n "^## \|^### " postman/COLLECTION_DESIGN.md`
6. `Bash: sed -n 1,330p postman/COLLECTION_DESIGN.md`
7. `Read: /home/hg/.claude/projects/-home-hg-source-software-testing/87a5de8a-ca6c-478c-b71d-78bfc51e9117/tool-results/b5kaek6ug.txt`
8. `Bash: sed -n 442,455p postman/COLLECTION_DESIGN.md; echo =====; sed -n 863,1283p postman/COLLECTION_DESIGN.md`
9. `Read: /home/hg/.claude/projects/-home-hg-source-software-testing/87a5de8a-ca6c-478c-b71d-78bfc51e9117/tool-results/b4b8c3t3q.txt`
10. `Bash: grep -n "^#\|C-010 \|C-008 \|C-009 \|C-090\|C-091\|C-11[3-9]\|C-12[0-4]" apis/pool-c/01_generation.md | head -80`
11. `Bash: grep -n "^| C-0\(08\|09\|10\|90\|91\) \|^| C-1\(1[3-9]\|2[0-4]\) " apis/pool-c/01_generation.md | cut -c1-2500`
12. `Bash: grep -n "C-091\|C-09[06]\|C-101\|C-119\|C-12[1-4]\|C-115\|C-120\|C-113\|C-010" apis/pool-c/02_audit.md | cut -c1-1800; echo ====; cat apis/pool-c/03_extension.md | cut -c1-3000`
13. `Bash: grep -n "^| C-091\|^| C-119\|^| C-124\|^| C-123\|^| C-115\|^| C-120\|^| C-113\|^| C-114\|^| C-118" apis/pool-c/02_audit.md | cut -c1-2200`
14. `Bash: grep -n "^| C-12[56] \|^| C-13[12] " apis/pool-c/03_extension.md | cut -c1-2500; grep -n "C-091, C-096, C-101\|§4 C-119" apis/pool-c/02_audit.md | grep -v "^1[0-4][0-9]:" | cut -c1-1500`
15. `Bash: ls skills/scripts/ postman/probes/ && test -d eshop-sut/backend/node_modules/jsonwebtoken && echo JWT_LIB_PRESENT; npx newman --version; node --version; ls evidence/runs | tail -5; (ss -ltn 2>/dev/nul`
16. `Write: /tmp/claude-1000/s/535116457231/scratchpad/pool-c/build_probe.js`
17. `Bash: cd /tmp/claude-1000/s/535116457231/scratchpad/pool-c && python3 - <<'EOF'`
18. `Write: /home/hg/source/software-testing/week06/postman/probes/pool-c_token_check.js`
19. `Bash: cd /home/hg/source/software-testing/week06`
20. `Bash: RUN=evidence/runs/20261209-0225_prerun-pool-c-1 && node -e '`
21. `Bash: cd /home/hg/source/software-testing/week06`
22. `Bash: cd /home/hg/source/software-testing/week06; source /tmp/claude-1000/s/535116457231/scratchpad/pool-c/epid.txt; echo $EPID; ps -p $EPID -o pid,cmd; kill $EPID; sleep 0.5; ps -p $EPID -o pid= || echo st`
23. `Bash: cd /home/hg/source/software-testing/week06; R=evidence/runs/20261209-0225_prerun-pool-c-1; ls skills/api-test-automation/scripts/; python3 skills/api-test-automation/scripts/newman_results.py $R/repor`
24. `Bash: cd /home/hg/source/software-testing/week06; R=evidence/runs/20261209-0225_prerun-pool-c-1/console.log; grep -n "✓\|✗\|received url'\|'P4a received url\|'P4c received url\|received url length\|P9 sandb`
25. `Bash: cd /home/hg/source/software-testing/week06; python3 - <<'EOF'`
26. `Write: /tmp/claude-1000/s/535116457231/scratchpad/pool-c/prerun-results.md`
27. `Bash: cd /home/hg/source/software-testing/week06; sed -n 5,11p evidence/runs/20261209-0225_prerun-pool-c-1/console.log; sed -n 66,70p evidence/runs/20261209-0225_prerun-pool-c-1/console.log; (ss -ltn | grep`

## Final report (verbatim)

---

All 11 points (P1–P11) passed on real runs, so no case is blocked by a pre-run. One result changes the design: **P8, the order in the collection decides which folder runs first, not the order of the `--folder` flags.** Both runs exited with code 0. Nothing was sent to `localhost:3000`, no backend was started, nothing was committed and `postman/COLLECTION_DESIGN.md` was not changed.

## 1. Files opened and files written

**Opened (only these):**
- `skills/shared-rules.md` §2
- `skills/api-test-automation/SKILL.md`: Core rules, Collection design, From the case format to a request, Run and triage
- `postman/COLLECTION_DESIGN.md` §1–§8, "Pre-run results (08/12/2026)", §10 (including §10.5, §10.6, §10.8)
- `code-facts.md`
- `postman/probes/echo_server.js`
- `postman/probes/pool-a_prerun.postman_collection.json`
- The case rows of `apis/pool-c/01_generation.md`, `02_audit.md` and `03_extension.md`
- The wrapper-written files in my own evidence folders

`CLAUDE.md` was loaded by the harness. I did not open `postman/probes/header_listener.js`, which another session had created; it only showed up in a directory listing. I ran `skills/api-test-automation/scripts/newman_results.py` to make `results.md` without opening it. I loaded the `jsonwebtoken` library with `require` and did not read it.

**Written:**
- `/home/hg/source/software-testing/week06/postman/probes/pool-c_prerun.postman_collection.json`: the probe collection. It has two top-level folders, `F-Setup` (first in the collection) and `F-Case` (second), and `echoUrl` = `http://127.0.0.1:3997`.
- `/home/hg/source/software-testing/week06/postman/probes/pool-c_token_check.js`: the offline token check.
- `/home/hg/source/software-testing/week06/evidence/runs/20261209-0225_prerun-pool-c-1/`: files written by the wrapper, plus `results.md` and a results summary I added to `README.md`.
- `/home/hg/source/software-testing/week06/evidence/runs/20261209-0225_prerun-pool-c-2/`: files written by the wrapper, plus a results summary I added to `README.md`.
- `/tmp/claude-1000/s/535116457231/scratchpad/pool-c/prerun-results.md`: the draft.
- Scratchpad helpers:
  - `/tmp/claude-1000/s/535116457231/scratchpad/pool-c/build_probe.js` (it generates the collection)
  - `/tmp/claude-1000/s/535116457231/scratchpad/pool-c/echo.log`
  - `/tmp/claude-1000/s/535116457231/scratchpad/pool-c/epid.txt`

## 2. Run plan and exit codes

| Item | Value |
| --- | --- |
| Working directory | `/home/hg/source/software-testing/week06` |
| Pre-checks | Newman 6.2.3, Node v22.22.1, `eshop-sut/backend/node_modules/jsonwebtoken` present (version 9.0.3), port 3997 free |
| Listener | `node postman/probes/echo_server.js 3997 > …/scratchpad/pool-c/echo.log 2>&1 &`, PID 293754. I stopped it with `kill 293754` after both runs. I stopped no other process; port 3997 is free again |
| Run 1 | `skills/scripts/run_with_evidence.sh evidence/runs/20261209-0225_prerun-pool-c-1 --run-by agent --info "target=echo listener 127.0.0.1:3997 (not the system under test)" --version-cmd "npx newman --version" -- npx newman run postman/probes/pool-c_prerun.postman_collection.json --folder F-Case --folder F-Setup -r cli,json --reporter-json-export evidence/runs/20261209-0225_prerun-pool-c-1/report.json` |
| Run 1 result | Exit code **0**. 21 requests, 56 assertions, 0 failed |
| Run 2 | `skills/scripts/run_with_evidence.sh evidence/runs/20261209-0225_prerun-pool-c-2 --run-by agent --info "target=offline token check …" --info "library=…jsonwebtoken; key=code-facts.md JWT key row" --version-cmd "node --version" -- node postman/probes/pool-c_token_check.js evidence/runs/20261209-0225_prerun-pool-c-1/report.json` |
| Run 2 result | Exit code **0**. 15 checks, 0 failed |

One probe run covered every point, so no second probe run was needed. `results.md` of run 1 lists 21 requests and no case rows, because the probe request names carry no case ID.

## 3. Content of the draft (in full)

### 10.10 Pre-run results (09/12/2026)

Evidence: `evidence/runs/20261209-0225_prerun-pool-c-1/` and `…-2/`. These are agent runs of `postman/probes/pool-c_prerun.postman_collection.json` against the local echo listener `postman/probes/echo_server.js` on `127.0.0.1:3997`, then an offline token check, `postman/probes/pool-c_token_check.js`. Neither run touches the system under test, and no backend was started.

- **Tokens.** The probe tokens use a sample payload `{ "id": 9999, "role": "user" }`. No login is possible without the backend. The sample "user token" stands in for the backend's login token. It is signed in the sandbox with the key of `code-facts.md` and carries `iat`, as `jwt.sign` adds one by default. The `iat` is agent judgement: `code-facts.md` names only `{ id, role }`.
- **Variants.** The probe runs more variants than the brief listed. P1 has four variants (a–d). P4 also searches C-126's trimmed name. P7 also checks C-126's body name, which has spaces at both ends.
- **Line numbers** below are lines of `console.log` in the evidence folder named in the row.

| Point | Case | Result | Evidence (folder, file and line) | Consequence for the request |
| --- | --- | --- | --- | --- |
| P1 | C-119, C-124 | **Works.** Each of the 4 variants sends exactly one `Content-Type`, with the value `text/plain`. The body is present (168 bytes) and equals the resolved template. The variants are: (a) raw body with no language, explicit `text/plain`, `disabledSystemHeaders`; (b) the explicit header alone; (c) language `json` plus explicit `text/plain`; (d) as (c) plus `disabledSystemHeaders`, on a PUT. Newman did not add `application/json` in any variant. In Newman's report, the as-sent header list of each request (with `User-Agent`, `Host`, `Content-Length`) holds a single `Content-Type: text/plain` | `…-1/console.log` l. 75, 84–87 (P1a); l. 97, 106–109 (P1b); l. 119, 128–131 (P1c); l. 141, 150–153 (P1d); `…-1/report.json` `run.executions[2..5].request.header` | C-119 and C-124 can be automated with option (a) of decision 8, as decided: raw body with no language, explicit `Content-Type: text/plain`, `disabledSystemHeaders: {"content-type": true}`. Option (b), the explicit header alone, gives the same bytes. `disabledSystemHeaders` is therefore not needed for this header, and the student may drop it |
| P2 | C-115, C-120 | **Works.** The body with the closing brace left out arrives byte for byte: the received text equals the resolved template, 167 bytes, and it does not end with `}`. The header `Content-Type: application/json` arrives once. The same holds for the literal raw body on a POST (P2a) and for the D1 / D2 form, a `{{cBody}}` local variable built from a template with markers, on a PUT (P2b) | `…-1/console.log` l. 163–179 (P2a), l. 190–199 (P2b) | The C-115 (D1) and C-120 (D2) rows can stay in their data files. `{{cBody}}` with language `json` and the explicit `application/json` header sends the invalid text unchanged |
| P3 | C-118, C-123 | **Works.** `bodyLength` is 0 and `Content-Length: 0` is sent. The explicit `Content-Type: application/json` is **still sent**, for both an empty literal raw body on a POST (P3a) and an empty `{{cBody}}` on a PUT (P3b) | `…-1/console.log` l. 210, 217, 219–220 (P3a); l. 231, 238, 240–241 (P3b) | C-118 (single request, empty raw body) and the C-123 row of D2 (`body` empty) send what the cases state: no body, with `Content-Type: application/json`. This closes the §10.6 `Not verified` on the header |
| P4 | C-125, C-126, C-010 | **Works.** The query value is UTF-8 percent-encoded once, and `decodeURIComponent` of the received value gives back the exact name. There is no `%25` and no raw space or non-ASCII byte. C-125's name arrives as `/api/products?search=%C3%81o%20thun%20polo%20nam%20240gsm%20(B%E1%BA%A3n%20gi%E1%BB%9Bi%20h%E1%BA%A1n)`: `(` and `)` are left as they are, which is still a valid query. C-010's 255-character name (`{{cLongName}}`, 711 UTF-8 bytes) arrives as a 2106-character URL and decodes to the same 255 characters. C-126's trimmed name with `{{probeRunId}}` behaves the same way | `…-1/console.log` l. 253, 257–259 (C-125); l. 272, 277–279 (C-010); l. 292, 296–298 (C-126) | The search read-backs of C-125, C-126 and C-010 can be written as in §10.5, with the name typed in the URL or put in a variable. What the backend does with the decoded value (its query parser, SQLite `LIKE` on non-ASCII text) is a property of the system: a failure there goes to triage, not to the pre-run (§10.6) |
| P5 | C-131, C-132 | **Works.** The received body holds the escape text `\n` (bytes `5C 6E`) and `\r\n` (`5C 72 5C 6E`), and no raw `0A` or `0D`. `JSON.parse(body).name` holds U+000A, and `.description` holds U+000D U+000A. The collection file stores them as `\\n` and `\\r\\n` in the raw string | `…-1/console.log` l. 310, 316–319 | C-131 and C-132 can be automated as in §10.5. Their tests compare with JS strings that hold the real U+000A and U+000D U+000A |
| P6 | C-113, C-114 | **Works.** The path `{{probeSetupId}}%20OR%201=1` arrives as `/api/products/42%20OR%201=1` on both PUT and DELETE, with no `%2520` | `…-1/console.log` l. 332, 334–335 (PUT); l. 348, 350–351 (DELETE) | C-113 and C-114 can use `{{cSetupId}}%20OR%201=1` in the URL as written in §10.5 |
| P7 | C-008, C-009, C-010 (and C-126) | **Works.** The guard `[...name].length` passes in the pre-request script (255, 256, 255). The received `name` equals the built name: C-008 has 255 characters (255 bytes), C-009 has 256 characters through the `<NAME_256>` marker of the data-folder form, and C-010 has 255 characters (711 UTF-8 bytes). `bodyLength` equals the UTF-8 byte length of the resolved body (397 and 853). C-126's body name keeps its 1 leading and 2 trailing spaces: nothing trims them | `…-1/console.log` l. 361, 364, 367–368 (C-008); l. 397, 400, 402 (C-009); l. 379, 382, 385–386 (C-010); l. 415, 418 (C-126) | The name rule and guard of §10.5 can be used as designed, in single requests (`{{cLongName}}`) and in D1 / D2 rows (`<NAME_256>` replaced in `cBody`) |
| P8 | run order | **Collection order wins.** The command gives `--folder F-Case --folder F-Setup`, yet `F-Setup` (first in the collection) ran first and `F-Case` second. The recorded order is `F-Setup/S1;F-Setup/S2;F-Case/P1a;…;F-Case/END;` | `…-1/console.log` l. 5–9, 63, 66–70, 431, 437; `…-1/command.txt` | `FR-15 Setup` runs first in every pool C run as long as it comes **before** the other selected folder in the collection. The order of the `--folder` flags does not matter. Keep `FR-15 Setup` as the first pool C sub-folder when the requests are written. Limit: the probe folders are top-level, while the pool C folders are nested under `Pool C – FR-15 Product management` (see Not verified) |
| P9 | C-091, C-096, C-101 | **Works.** The expired token is built in the Newman sandbox with `CryptoJS.HmacSHA256` and base64url: payload `{ id, role, exp: now − 3600 }`, header `{"alg":"HS256","typ":"JWT"}`. It reaches the listener unchanged, both as `Authorization: Bearer …` and as a probe header. Offline, `jwt.verify` gives `TokenExpiredError: jwt expired`, so the signature is valid and only the expiry is wrong. The sandbox has `CryptoJS` (`object`), `atob` and `btoa` (`function`). Newman prints a warning that the global `CryptoJS` is deprecated ("Use require('crypto-js') instead") | `…-1/console.log` l. 10–12, 17, 61; `…-2/console.log` l. 17–23 | C-091, C-096 and C-101 can be automated with the builder of §10.5. The warning does not fail the run. Using `require('crypto-js')` instead of the global would remove it. That form was not run, so the request either keeps the global or is pre-run again |
| P10 | control | **Works.** The same payload with `exp` = now + 3600 verifies (`jwt.verify: OK`), with HS256 and payload keys `id, role, exp`. The sample user token signed the same way also verifies | `…-2/console.log` l. 7–8, 12–15 | It confirms that the CryptoJS signature and the key of `code-facts.md` match what `jsonwebtoken` 9.0.3 accepts. P9 then fails only because of `exp` |
| P11 | C-090, C-095, C-100 | **Works.** The forged token is the user token with its payload `role` changed to `"admin"`, re-encoded as base64url, with the original header and signature kept. The two precondition tests pass in the sandbox. Offline, `jwt.verify` gives `JsonWebTokenError: invalid signature`. The decoded payload has `role` = `admin` and is otherwise equal to the user payload. Its header and signature parts equal the user token's | `…-1/console.log` l. 20–21, 61; `…-2/console.log` l. 26–32 | C-090, C-095 and C-100 can be automated with the builder and the two precondition tests of §10.5 (decision 6a) |

No point failed, so no point needs another mechanism, and no case is recorded as not automatable because of a pre-run.

**Evidence folders**

- `evidence/runs/20261209-0225_prerun-pool-c-1/` – Newman 6.2.3, `npx newman run postman/probes/pool-c_prerun.postman_collection.json --folder F-Case --folder F-Setup -r cli,json --reporter-json-export …/report.json`. Target: echo listener `127.0.0.1:3997`, not the system under test. Run by the agent. Exit code 0. 21 requests, 56 assertions, 0 failed (`console.log` summary, `report.json`, `results.md`).
- `evidence/runs/20261209-0225_prerun-pool-c-2/` – `node postman/probes/pool-c_token_check.js evidence/runs/20261209-0225_prerun-pool-c-1/report.json`. Offline: `jsonwebtoken` 9.0.3 from `eshop-sut/backend/node_modules`, the key of `code-facts.md`, no network and no backend. Run by the agent. Exit code 0. 15 checks, 0 failed (`console.log` l. 34).

**Not verified**

- `Not verified: the raw Content-Type header lines on the wire – echo_server.js returns Node's req.headers, which keeps one value for a repeated Content-Type; "exactly one" rests on the as-sent header list in report.json and on pm.request.headers.`
- `Not verified: the folder order when both selected folders are nested under the pool C top-level folder – P8 used two top-level folders.` Pool A's P6 showed only that a nested folder can be selected by name.
- `Not verified: tokens from a real POST /api/login – no backend in this pre-run; the sample payload { "id": 9999, "role": "user" } (with iat) was used.`
- `Not verified: require('crypto-js') in the Newman 6.2.3 sandbox – only the global CryptoJS was run.`

## 4. Not verified

- Not verified: the raw `Content-Type` header lines on the wire – the echo listener returns Node's `req.headers`, which keeps one value for a repeated `Content-Type`. "Exactly one" rests on the as-sent header list in `report.json` and on `pm.request.headers`.
- Not verified: the run order when both selected folders are nested under `Pool C – FR-15 Product management` – the probe used top-level folders.
- Not verified: tokens from a real `POST /api/login` – no backend was allowed in this pre-run. I used the sample payload `{ "id": 9999, "role": "user" }`, and the stand-in user token carries `iat` (agent judgement).
- Not verified: `require('crypto-js')` in the sandbox – only the global `CryptoJS` was run. It works but prints a deprecation warning.
- Not verified: how the backend handles the decoded search value, a `text/plain` body or an empty body – that is system behaviour, left to the real runs and triage, as the brief requires.
