# Sub-agent run – pool A, Requests, batch R6

Brief: [11_requests-R6_brief.md](11_requests-R6_brief.md). Model: claude-opus-5-5. Started 12:47 08/12/2026, finished 12:53 08/12/2026 (from the sub-agent transcript).
Written by `extract_subagent_run.py`: the commands and the report are copied from the transcript, not retyped.

## Tool calls of the sub-agent

1. `Bash: wc -l skills/shared-rules.md skills/api-test-automation/SKILL.md postman/COLLECTION_DESIGN.md CLAUDE.md code-facts.md apis/pool-a/0*.md && ls postman postman/data postman/probes evidence/runs | head -`
2. `Read: /home/hg/source/software-testing/week06/postman/COLLECTION_DESIGN.md`
3. `Bash: cat skills/shared-rules.md && cat code-facts.md && cat postman/environments/local.postman_environment.json`
4. `Read: /home/hg/source/software-testing/week06/skills/api-test-automation/SKILL.md`
5. `Bash: sed -n 1,80p apis/pool-a/01_generation.md`
6. `Bash: grep -n "^#\|A-066\|A-067\|A-068" apis/pool-a/01_generation.md | head -60`
7. `Bash: sed -n 444,454p apis/pool-a/01_generation.md | cut -c1-400; echo ----; cat apis/pool-a/02_audit.md | grep -n "A-066\|A-067\|A-068\|A-070\|A-071\|A-072\|A-073\|A-074\|A-075" | cut -c1-3000`
8. `Bash: cat apis/pool-a/03_extension.md`
9. `Bash: python3 -c "`
10. `Bash: python3 -c "`
11. `Bash: python3 -c "`
12. `Bash: python3 -c "`
13. `Bash: mkdir -p /tmp/claude-1000/s/511220597062/scratchpad && cat > /tmp/claude-1000/s/511220597062/scratchpad/add_r6.py <<'PYEOF'`
14. `Bash: cd /tmp/claude-1000/s/511220597062/scratchpad && python3 - <<'EOF'`
15. `Bash: python3 /tmp/claude-1000/s/511220597062/scratchpad/add_r6.py && python3 - <<'EOF'`
16. `Bash: python3 - > /tmp/claude-1000/s/511220597062/scratchpad/scripts.json <<'EOF'`
17. `Bash: (curl -s -o /dev/null -w "%{http_code}\n" http://localhost:3000/api/products || echo "port 3000 free"); npx newman --version; ls skills/scripts/run_with_evidence.sh skills/api-test-automation/scripts/`
18. `Bash: cd /home/hg/source/software-testing/week06/eshop-sut/backend`
19. `Bash: RUN=evidence/runs/20261208-1249_dev-pool-a-R6 && python3 - $RUN <<'EOF'`
20. `Bash: cd /tmp/claude-1000/s/511220597062/scratchpad && python3 - <<'EOF'`
21. `Bash: (curl -s -o /dev/null -w "%{http_code}\n" http://localhost:3000/api/products || true)`
22. `Bash: RUN=evidence/runs/20261208-1250_dev-pool-a-R6-fix1 && python3 - $RUN <<'EOF'`
23. `Bash: cat > /tmp/claude-1000/s/511220597062/scratchpad/hdr_listener.js <<'EOF'`
24. `Bash: sed -n 330,385p evidence/runs/20261208-1250_dev-pool-a-R6-fix1/console.log | sed 's/ *$//'; for d in 20261208-1249_dev-pool-a-R6 20261208-1250_dev-pool-a-R6-fix1 20261208-1251_dev-pool-a-R6-A075-heade`
25. `Bash: python3 -c "`
26. `Bash: cd /home/hg/source/software-testing/week06/evidence/runs && python3 - <<'PYEOF'`
27. `Bash: python3 -c "import json;json.load(open('postman/HW06_EShop_API.postman_collection.json'));print('json ok')"; curl -s -o /dev/null -w "%{http_code}\n" http://localhost:3000/api/products; ls postman/dat`

## Final report (verbatim)

---

## Batch R6 of pool A: requests written and dev-run

All 9 cases of the batch are in the collection and ran against a freshly started backend. In the final run 3 cases pass and 6 fail; none of the 6 failures is a test defect. The first run showed one apparent test defect in A-075's request. I fixed it in one fix round and then confirmed the fixed request's wire headers with a header check against a scratch listener (not the system under test). Nothing is committed.

### 1. Files opened and files written

**Opened:**
- `skills/shared-rules.md`
- `skills/api-test-automation/SKILL.md`
- `postman/COLLECTION_DESIGN.md`
- `CLAUDE.md` (given in context)
- `code-facts.md`
- `postman/environments/local.postman_environment.json`
- `postman/probes/pool-a_prerun.postman_collection.json`
- `postman/HW06_EShop_API.postman_collection.json`
- `apis/pool-a/01_generation.md` (header, `## 0`, §4 rows A-066..A-068)
- `apis/pool-a/02_audit.md` (grep of the rows for A-066..A-075 and the decision rows)
- `apis/pool-a/03_extension.md`
- `postman/data/fr03_forgot_rejections.json` (head only, to copy the existing style)
- `evidence/runs/20261208-1236_dev-pool-a-R5/README.md` (to copy the Results format)

I did not open `eshop-sut/` code, `spec/`, `bugs/`, other `apis/` folders, the pre-run evidence folders or `postman/probes/echo_server.js`.

**Written:**
- `/home/hg/source/software-testing/week06/postman/HW06_EShop_API.postman_collection.json`: 4 sub-folders added after `FR-03 Security` and before the data-driven folders, in design order. A diff against a backup shows every other folder and the collection-level keys unchanged. The JSON parses, and all 45 new scripts pass a `node` syntax check.
- Evidence folders:
  - `/home/hg/source/software-testing/week06/evidence/runs/20261208-1249_dev-pool-a-R6/`
  - `/home/hg/source/software-testing/week06/evidence/runs/20261208-1250_dev-pool-a-R6-fix1/`
  - `/home/hg/source/software-testing/week06/evidence/runs/20261208-1251_dev-pool-a-R6-A075-header-check/` (includes `listener.log`)
  - Each has a `## Results` section in its `README.md`.
- No data file: none of folders 6–9 is data-driven (design §1, §5).
- The builder script is in the scratchpad: `/tmp/claude-1000/s/511220597062/scratchpad/add_r6.py`.

### 2. Requests added, per case

Every request that has a body sends `Content-Type: application/json`, except A-075. The first setup request of each case unsets all `a*` variables and sets `aUser1Email = fr03.user1.<id>.<Date.now()>@example.com`.

Precondition tests on setup requests:
- register: `status 200`
- OTP: `status 200` and `resetToken exists`. The 6-digit format is not checked in setup, as the design requires.

**`FR-03 Schema and errors`**
- **A-066** `setup register user1` · `forgot-password response schema` · `read-back` (`Init123!`). Tests:
  - `status 200`
  - `schema: POST /api/forgot-password success response ([API] §1.3 l. 42)`: `jsonSchema` with an object, `message` string, `resetToken` string with pattern `^[0-9]{6}$`, both required, other properties open
  - `body is object`
  - `header Content-Type == application/json (assumption)`: media type before `;`
  - `body.message == "Mã đặt lại mật khẩu đã được tạo"`
  - `body.resetToken matches ^[0-9]{6}$`
  - `read-back: POST /api/login → body.token exists`
- **A-067** `setup register user1` · `forgot-password with unknown field note` (body has `"note": "x"`) · `read-back` (`Init123!`). Tests: `status 200`, `body.message == …`, `body.resetToken matches ^[0-9]{6}$`, read-back token exists.
- **A-068** `setup register user1` · `setup OTP user1` · `reset with unknown field note` (`NewPass1!`, `"note": "x"`) · `read-back` (`NewPass1!`). Tests: `status 2xx`, read-back token exists.

**`FR-03 Added cases`**
- **A-070** register · OTP · `reset with newPassword equal to current password` (`Init123!`) · `read-back` (`Init123!`). Tests: `status 2xx`, read-back token exists.
- **A-071** register · `forgot-password with spaces around email` (`" {{aUser1Email}} "`), no read-back. Tests: `status 400 (assumption)`, `body.resetToken absent`, `body.message exists`, `no internal detail`.
- **A-072** register · OTP · `reset with spaces around resetToken` (`" {{aOtp}} "`, `NewPass1!`) · `read-back` (`Init123!`). Tests: `status 400 (assumption)`, `body.message exists`, `no internal detail`, read-back token exists.
- **A-074** register · OTP · `reset response holds a confirmation message` (`NewPass1!`) · `read-back` (`NewPass1!`). Tests: `status 2xx`, `body.message exists (assumption)`, read-back token exists.

**`FR-03 Lockout (slow)`**
- **A-073** requests, in order:
  - `setup register user1`
  - `setup failed login 1`, `2`, `3`: each sends `Wrong123!` and has the test `precondition: failed login N body.token absent`. The 3rd stores `aLockedAt`.
  - `setup OTP user1`: the two OTP preconditions, plus `precondition: OTP user1 sent within 30 s of the 3rd failed login`.
  - `reset while account is locked` (`NewPass1!`): `precondition: reset sent within 30 s of the 3rd failed login` and `status 2xx`.
  - `read-back` (`NewPass1!`): its pre-request `setTimeout` waits until `aLockedAt + 35000 ms`, then the test is `body.token exists`.
- The two "within 30 s" precondition tests are my own judgement. They come from the case's Preconditions ("within the 30 s") and are not listed in the design's §6 table.

**`FR-03 No Content-Type`**
- **A-075** `setup register user1` · `forgot-password with no Content-Type header`. The request has no header list, a raw body with `language: json` and `protocolProfileBehavior.disabledSystemHeaders: {"content-type": true}`, the same configuration as pre-run P1. Tests: `status 400 (assumption)`, `body.resetToken absent`, `no internal detail` (the same pattern list as the data folders).

Static check:
- 9 of 9 cases in scope have requests, named as the design says.
- `(assumption)` appears only on the test that each flag covers (A-066 header, A-071/A-072/A-075 status, A-074 `body.message exists`). No test joins two checks from different sources.
- No `if` statements and no always-true tests.

### 3. Run evidence (raw output)

**Run 1:** `evidence/runs/20261208-1249_dev-pool-a-R6/`, exit code 1. This run is superseded by run 2.
```
Run of `HW06 EShop API` started 2026-12-08T12:49:30+07:00: 1 iteration(s), 33 request(s), 55 assertion(s), 9 failed.
| A-066 | … | 200 | 2 / 8 | Fail | A-066 schema: POST /api/forgot-password success response ([API] §1.3 l. 42): expected data to satisfy schema but found following errors:  data.resetToken should match pattern "^[0-9]{6}$" | 6 |
| A-067 | … | 200 | 1 / 5 | Fail | A-067 body.resetToken matches ^[0-9]{6}$: expected '2728' to match /^[0-9]{6}$/ | 35 |
| A-071 | … | 200, 404 | 2 / 5 | Fail | A-071 status 400 (assumption): expected response to have status code 400 but got 404 | 128 |
| A-072 | … | 200, 400 | 1 / 7 | Fail | A-072 body.message exists: message key in the body: expected false to equal true | 147 |
| A-073 | … | 200, 401, 403 | 1 / 10 | Fail | A-073 read-back: POST /api/login → body.token exists: token key in the login body: expected false to equal true | 217 |
| A-075 | … | 200, 500 | 2 / 4 | Fail | A-075 status 400 (assumption): expected response to have status code 400 but got 500 | 295 |
Cases: 9 executed, 3 passed, 6 failed, 0 without assertions.
Requests without a case ID (setup, helpers): 0, 0 failed.
```

**Run 2 (fix round 1):** `evidence/runs/20261208-1250_dev-pool-a-R6-fix1/`, exit code 1.
```
Run of `HW06 EShop API` started 2026-12-08T12:50:52+07:00: 1 iteration(s), 33 request(s), 55 assertion(s), 9 failed.
| A-066 | A-066 setup register user1<br>A-066 forgot-password response schema<br>A-066 read-back | 200 | 2 / 8 | Fail | A-066 schema: POST /api/forgot-password success response ([API] §1.3 l. 42): expected data to satisfy schema but found following errors:  data.resetToken should match pattern "^[0-9]{6}$" | 6 |
| A-067 | A-067 setup register user1<br>A-067 forgot-password with unknown field note<br>A-067 read-back | 200 | 1 / 5 | Fail | A-067 body.resetToken matches ^[0-9]{6}$: expected '5973' to match /^[0-9]{6}$/ | 35 |
| A-071 | A-071 setup register user1<br>A-071 forgot-password with spaces around email | 200, 404 | 2 / 5 | Fail | A-071 status 400 (assumption): expected response to have status code 400 but got 404 | 128 |
| A-072 | A-072 setup register user1<br>A-072 setup OTP user1<br>A-072 reset with spaces around resetToken<br>A-072 read-back | 200, 400 | 1 / 7 | Fail | A-072 body.message exists: message key in the body: expected false to equal true | 147 |
| A-073 | A-073 setup register user1<br>A-073 setup failed login 1<br>A-073 setup failed login 2<br>A-073 setup failed login 3<br>A-073 setup OTP user1<br>A-073 reset while account is locked<br>A-073 read-back | 200, 401, 403 | 1 / 10 | Fail | A-073 read-back: POST /api/login → body.token exists: token key in the login body: expected false to equal true | 217 |
| A-075 | A-075 setup register user1<br>A-075 forgot-password with no Content-Type header | 200, 500 | 2 / 4 | Fail | A-075 status 400 (assumption): expected response to have status code 400 but got 500 | 295 |

Cases: 9 executed, 3 passed, 6 failed, 0 without assertions.
Requests without a case ID (setup, helpers): 0, 0 failed.
```
Passed in both runs: A-068, A-070, A-074.

**Header check:** `evidence/runs/20261208-1251_dev-pool-a-R6-A075-header-check/`, exit code 1. Only folder 9 ran, against a scratch listener on `127.0.0.1:3998` via `--env-var baseUrl`. It has no `results.md`, because the assertions against the listener's `{}` answers mean nothing. `listener.log` line 2:
```
POST /api/forgot-password ["X-Student-Id","23120046","User-Agent","PostmanRuntime/7.39.1","Accept","*/*","Cache-Control","no-cache","Postman-Token","…","Host","127.0.0.1:3998","Accept-Encoding","gzip, deflate, br","Connection","keep-alive","Content-Length","54"] bodyLength 54
```

The backend was started for each run as `CLAUDE.md` says and stopped with `kill $BPID`. Port 3000 was confirmed down at the end.

### 4. Triage (proposed; the verdicts are the student's)

| Case | Verdict (proposed) | Reason | Evidence |
| --- | --- | --- | --- |
| A-075 (run 1) | Test defect, fixed | `report.json` listed `Content-Type: text/plain`. My request had no raw `language` option, unlike the pre-run P1 configuration. **Fix:** set `options.raw.language = json`, as in P1, and rerun into a new folder. Caveat: run 2 showed that `report.json` request headers are not the wire headers (see "Not verified"), so this verdict rests on a doubtful report field. Either way, the fixed request now follows the binding P1 configuration, and the header check confirmed its wire headers | run 1 `report.json`; `console.log` l. 303–308 |
| A-066 | Candidate product defect | 4-digit OTP `'3669'`, against [SRS] FR-03 l. 51 (the same defect as R1–R5). The schema test and the regex test both fail on this one cause. The `Content-Type (assumption)` test passed | fix1 `console.log` l. 335–344 |
| A-067 | Candidate product defect | 4-digit OTP `'5973'`. The unknown field was ignored: status 200, message and read-back passed | fix1 l. 346–349 |
| A-071 | Specification-gap finding (status and `body.message`) | Got 404 `{"error":"User not found"}`. The 400 rests on the case's `[ASSUMPTION]`. No document gives an error body; the system uses an `error` key, not `message` | fix1 l. 136–141, 351–359 |
| A-072 | Specification-gap finding (`body.message`) | 400 as assumed. Body `{"error":"Invalid token or email"}` has no `message`. The read-back with `Init123!` passed | fix1 l. 164–169, 361–364 |
| A-073 | Candidate product defect | Read-back login got 403 "Tài khoản đã bị khóa…" 35027 ms after the 3rd failed login (l. 248, 288–289), against the 30 s lock of [SRS] FR-02 l. 42. The preconditions held: the 3rd login answered 403 "locked", the OTP went 15 ms and the reset 50 ms after it, and the reset answered 2xx while the account was locked | fix1 l. 241–291, 366–369 |
| A-075 (run 2) | `no internal detail`: candidate product defect. Status 500 vs the assumed 400: specification-gap finding on the code, but a 5xx for a client request should be named to the student | 500 HTML page `TypeError: Cannot destructure property 'email' of 'req.body' as it is undefined` with a stack, `node_modules` and absolute paths. 4 of the 5 patterns matched: stack-frame line, `node_modules`, absolute path, `Error:` with a stack. Source: [OWASP-API] API8 | fix1 l. 303–308, 371–379 |

None of the 4-digit OTP, the `newPassword` breaking FR-01, or the login response leaking `password`/`reset_token` made any setup step fail in this batch. All precondition tests passed.

### 5. Not verified

- **`report.json` request headers:** they do not show the wire headers when a header is disabled. Run 2's report lists `Content-Type: application/json` for A-075, but the backend did not parse the body and the listener shows no `Content-Type`. Run 1's configuration was not sent to the listener, so its real wire header is unknown.
- **A-073 password change:** whether the reset changed the password to `NewPass1!`. The read-back cannot tell, because the lock was still active.
- **A-073 lock length:** how long the lock really lasts. Only one login at 35 s was made, as the design says.
- **Random OTP collision:** the 10^-6 collision risk does not apply to this batch's cases.

### Notes for the orchestrator

- **Two precondition tests not in the design:** the A-073 "within 30 s" timing checks. They are my own judgement, and the student may drop them.
- **`report.json` limitation, for later batches:** after a run, check a disabled system header with a listener, not with `report.json`.
- **Extra run:** the header check is one run beyond "the batch once". It went to a scratch listener, not the system under test, and has its own evidence folder.
