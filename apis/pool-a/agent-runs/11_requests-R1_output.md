# Sub-agent run – pool A, Requests, batch R1

Brief: [11_requests-R1_brief.md](11_requests-R1_brief.md). Model: claude-opus-5-5. Started 11:34 08/12/2026, finished 11:38 08/12/2026 (from the sub-agent transcript).
Written by `extract_subagent_run.py`: the commands and the report are copied from the transcript, not retyped.

## Tool calls of the sub-agent

1. `Bash: grep -n "^#" skills/shared-rules.md && wc -l skills/shared-rules.md skills/api-test-automation/SKILL.md postman/COLLECTION_DESIGN.md CLAUDE.md code-facts.md && ls postman postman/* apis/pool-a`
2. `Bash: sed -n 1,95p skills/shared-rules.md && echo ------ && sed -n 114,119p skills/shared-rules.md`
3. `Bash: cat skills/api-test-automation/SKILL.md`
4. `Bash: cat postman/COLLECTION_DESIGN.md`
5. `Read: /home/hg/source/software-testing/week06/postman/COLLECTION_DESIGN.md`
6. `Bash: cat code-facts.md && cat postman/environments/local.postman_environment.json && cat postman/probes/pool-a_prerun.postman_collection.json; ls postman/HW06_EShop_API.postman_collection.json`
7. `Bash: grep -n "^#" apis/pool-a/01_generation.md | head -50; wc -l apis/pool-a/0*.md`
8. `Bash: sed -n 17,60p apis/pool-a/01_generation.md && echo ------ && sed -n 211,247p apis/pool-a/01_generation.md && echo ---- && sed -n 401,443p apis/pool-a/01_generation.md`
9. `Read: /home/hg/.claude/projects/-home-hg-source-software-testing/f82f3eda-8b77-4a61-b859-58a3aeee1932/tool-results/b271swkav.txt`
10. `Bash: cat apis/pool-a/02_audit.md | cut -c1-1500`
11. `Bash: grep -nE "^\| A-0(0[0-9]|1[01]|5[12]) " apis/pool-a/02_audit.md | cut -c1-2000; echo; grep -n "^#" apis/pool-a/02_audit.md`
12. `Bash: sed -n 90,124p apis/pool-a/02_audit.md | grep -nE "Q4|Q5|Q12|row 14|internal|raw" | cut -c1-900; echo ----; cut -c1-400 apis/pool-a/03_extension.md`
13. `Bash: sed -n 1,55p eshop-sut/api_specification.md; ls skills/scripts skills/api-test-automation/scripts; ls evidence/runs | tail -5`
14. `Bash: python3 skills/api-test-automation/scripts/newman_results.py --help; skills/scripts/run_with_evidence.sh --help 2>&1 | head -30; npx newman --version`
15. `Write: /tmp/claude-1000/s/511220597062/scratchpad/build_r1.py`
16. `Bash: python3 /tmp/claude-1000/s/511220597062/scratchpad/build_r1.py && python3 - <<'EOF'`
17. `Bash: mkdir -p /tmp/claude-1000/s/511220597062/scratchpad/js && python3 - <<'EOF'`
18. `Bash: cd /tmp/claude-1000/s/511220597062/scratchpad && python3 - <<'EOF'`
19. `Bash: curl -s -o /dev/null -w "%{http_code}\n" http://localhost:3000/api/products; ss -ltnp 2>/dev/null | grep ':3000 ' || echo "port 3000 free"`
20. `Bash: cd /home/hg/source/software-testing/week06/eshop-sut/backend`
21. `Bash: for d in evidence/runs/20261208-1137_dev-pool-a-R1-folder2 evidence/runs/20261208-1137_dev-pool-a-R1-folder10; do echo "== $d"; ls $d; cat $d/exit_code.txt; cat $d/results.md; done`
22. `Bash: R2=evidence/runs/20261208-1137_dev-pool-a-R1-folder2; R10=evidence/runs/20261208-1137_dev-pool-a-R1-folder10; head -c 600 $R2/console.log | cat -A | head -8; echo; grep -nE "^\s*(↳|[0-9]+\.|✓)|Iterati`
23. `Bash: python3 - <<'EOF'`
24. `Bash: sed -n '50,51p;284p' eshop-sut/README.md`
25. `Bash: cat evidence/runs/20261208-1137_dev-pool-a-R1-folder2/README.md; cat evidence/runs/20261208-1137_dev-pool-a-R1-folder2/command.txt`
26. `Bash: python3 - <<'EOF'`
27. `Bash: python3 -c "import json;json.load(open('postman/HW06_EShop_API.postman_collection.json'));json.load(open('postman/data/fr03_forgot_rejections.json'));print('json ok')"; curl -s -o /dev/null -w "%{http`

## Final report (verbatim)

---

## Batch R1 of pool A: done

I wrote both folders, ran each one once against a freshly started backend, and triaged every failure. **No failure was a test defect, so I made no fix round.** Of 13 cases, 1 passed (A-010) and 12 failed. Three of the failures are candidate product defects and nine are specification-gap findings. Nothing was committed.

### 1. Files

**Opened:**
- `skills/shared-rules.md` (§1, §2, the loop limit of §3)
- `skills/api-test-automation/SKILL.md`
- `postman/COLLECTION_DESIGN.md`
- `CLAUDE.md`
- `code-facts.md`
- `postman/environments/local.postman_environment.json`
- `postman/probes/pool-a_prerun.postman_collection.json`
- `apis/pool-a/01_generation.md` (`## 0`, §1.3.a, §3)
- `apis/pool-a/02_audit.md` (the rows of the batch's cases and the §2 decisions). None of the batch's cases has a correction.
- `apis/pool-a/03_extension.md` (skimmed)
- `eshop-sut/api_specification.md` §1.1–1.4
- `eshop-sut/README.md` l. 50–51 and l. 284, only to confirm the 6-digit source
- I also ran `--help` of `newman_results.py` and of `run_with_evidence.sh`.

**Written:**
- `/home/hg/source/software-testing/week06/postman/HW06_EShop_API.postman_collection.json` (new)
- `/home/hg/source/software-testing/week06/postman/data/fr03_forgot_rejections.json` (new)
- `/home/hg/source/software-testing/week06/evidence/runs/20261208-1137_dev-pool-a-R1-folder2/` (wrapper files, `results.md`, and `## Results` in `README.md`)
- `/home/hg/source/software-testing/week06/evidence/runs/20261208-1137_dev-pool-a-R1-folder10/` (same)
- The builder script is outside the project: `/tmp/claude-1000/s/511220597062/scratchpad/build_r1.py`. It loads the collection or creates it, then adds or replaces only this batch's folders.

### 2. What was added

**Collection level:**
- The pre-request script of design §3, verbatim.
- The 14 collection variables of design §2. The five with initial values come from `## 0`; the script-set ones start empty.
- The top folder `Pool A – FR-03 Forgot password and reset`.

**Folder `FR-03 Domain – forgot-password`:**

| Case | Requests in order |
| --- | --- |
| A-001 | `A-001 setup register user1`, `A-001 forgot-password user1`, `A-001 read-back` |
| A-011 | `A-011 setup register user1`, `A-011 setup OTP user1`, `A-011 forgot-password user1 (second request)`, `A-011 read-back` |

- **Setup register:** its pre-request script unsets every script-set `a*` variable and sets `aUser1Email = fr03.user1.a001.<Date.now()>@example.com` (`a011` for A-011). Test: `<ID> precondition: register user1 status 200`.
- **Setup OTP (A-011):** stores `aOtp`. Tests: `A-011 precondition: OTP user1 status 200` and `A-011 precondition: OTP user1 resetToken matches ^[0-9]{6}$`.
- **Case request tests:** `<ID> status 200`, `<ID> body.message == "Mã đặt lại mật khẩu đã được tạo"`, `<ID> body.resetToken matches ^[0-9]{6}$`.
- **Read-back:** login with `Init123!`. Test: `<ID> read-back: POST /api/login → body.token exists`.

**Folder `FR-03 Forgot-password rejections (data-driven)`:**
- Two requests: `FR-03 forgot rejections setup register user1` (test `${caseId} precondition: register user1 status 200`) and `FR-03 forgot rejections case request` (raw body `{{aBody}}`, built from the row's template).
- Tests: `${caseId} status ${expectedStatus} (assumption)`, `${caseId} body.resetToken absent`, `${caseId} no internal detail`. The last one uses the pattern list of design §6.
- The data file has one row per case, with the columns `caseId`, `title`, `body`, `expectedStatus` and `statusAssumption` (true on every row):

| Case | Expected status | Body |
| --- | --- | --- |
| A-002 | 400 | empty (no body) |
| A-003 | 400 | `{"email": "<USER1_EMAIL>"` (malformed on purpose) |
| A-004 | 400 | `["<USER1_EMAIL>"]` |
| A-005 | 400 | `{}` |
| A-006 | 400 | `{"email": null}` |
| A-007 | 400 | `{"email": 12345}` |
| A-008 | 400 | `{"email": ""}` |
| A-009 | 400 | `{"email": "<USER1_EMAIL_NO_AT>"}` |
| A-010 | 404 | `{"email": "<UNREGISTERED_EMAIL>"}` |
| A-051 | 400 | `{"email": "' OR '1'='1' --"}` |
| A-052 | 400 | `{"email": "<script>alert(1)</script>"}` |

**Static check (passed):**
- Both JSON files parse.
- `node --check` passes on all 14 scripts.
- No script contains an `if`, and no assertion is always true.
- I tested the `no internal detail` patterns on synthetic strings only: they match a Node stack trace (plain text and HTML), a Windows path and `SQLITE_ERROR`, and do not match plain JSON or a URL path.

### 3. Run evidence (raw output)

One backend start (PID 335267, port 3000 checked free first). I ran folder 2, then folder 10 with its data file, then ran `kill 335267`. Afterwards `curl` returns 000, so the backend is stopped.

**Run 1:** `evidence/runs/20261208-1137_dev-pool-a-R1-folder2/`, exit code 1

```
Run of `HW06 EShop API` started 2026-12-08T11:37:15+07:00: 1 iteration(s), 7 request(s), 12 assertion(s), 3 failed.
| A-001 | A-001 setup register user1<br>A-001 forgot-password user1<br>A-001 read-back | 200 | 1 / 5 | Fail | A-001 body.resetToken matches ^[0-9]{6}$: expected '7154' to match /^[0-9]{6}$/ | not found |
| A-011 | A-011 setup register user1<br>A-011 setup OTP user1<br>A-011 forgot-password user1 (second request)<br>A-011 read-back | 200 | 2 / 7 | Fail | A-011 precondition: OTP user1 resetToken matches ^[0-9]{6}$: expected '6456' to match /^[0-9]{6}$/ | not found |
Cases: 2 executed, 0 passed, 2 failed, 0 without assertions.
Requests without a case ID (setup, helpers): 0, 0 failed.
```

**Run 2:** `evidence/runs/20261208-1137_dev-pool-a-R1-folder10/`, exit code 1

```
Run of `HW06 EShop API` started 2026-12-08T11:37:18+07:00: 11 iteration(s), 22 request(s), 44 assertion(s), 10 failed.
| A-002 | FR-03 forgot rejections setup register user1<br>FR-03 forgot rejections case request | 200, 404 | 1 / 4 | Fail | A-002 status 400 (assumption): expected response to have status code 400 but got 404 | not found |
| A-003 | FR-03 forgot rejections setup register user1<br>FR-03 forgot rejections case request | 200, 400 | 1 / 4 | Fail | A-003 no internal detail: internal detail patterns found: expected [ 'stack-frame line', …(3) ] to deeply equal [] | not found |
| A-004 | FR-03 forgot rejections setup register user1<br>FR-03 forgot rejections case request | 200, 404 | 1 / 4 | Fail | A-004 status 400 (assumption): expected response to have status code 400 but got 404 | not found |
| A-005 | FR-03 forgot rejections setup register user1<br>FR-03 forgot rejections case request | 200, 404 | 1 / 4 | Fail | A-005 status 400 (assumption): expected response to have status code 400 but got 404 | not found |
| A-006 | FR-03 forgot rejections setup register user1<br>FR-03 forgot rejections case request | 200, 404 | 1 / 4 | Fail | A-006 status 400 (assumption): expected response to have status code 400 but got 404 | not found |
| A-007 | FR-03 forgot rejections setup register user1<br>FR-03 forgot rejections case request | 200, 404 | 1 / 4 | Fail | A-007 status 400 (assumption): expected response to have status code 400 but got 404 | not found |
| A-008 | FR-03 forgot rejections setup register user1<br>FR-03 forgot rejections case request | 200, 404 | 1 / 4 | Fail | A-008 status 400 (assumption): expected response to have status code 400 but got 404 | not found |
| A-009 | FR-03 forgot rejections setup register user1<br>FR-03 forgot rejections case request | 200, 404 | 1 / 4 | Fail | A-009 status 400 (assumption): expected response to have status code 400 but got 404 | not found |
| A-051 | FR-03 forgot rejections setup register user1<br>FR-03 forgot rejections case request | 200, 404 | 1 / 4 | Fail | A-051 status 400 (assumption): expected response to have status code 400 but got 404 | not found |
| A-052 | FR-03 forgot rejections setup register user1<br>FR-03 forgot rejections case request | 200, 404 | 1 / 4 | Fail | A-052 status 400 (assumption): expected response to have status code 400 but got 404 | not found |
Cases: 11 executed, 1 passed, 10 failed, 0 without assertions.
Requests without a case ID (setup, helpers): 0, 0 failed.
```

A-010 passed (404 `(assumption)`, no `resetToken`, no internal detail). Every precondition test passed in both runs.

### 4. Triage (verdicts are proposed; the student decides)

| Case(s) | Proposed verdict | Reason | Evidence |
| --- | --- | --- | --- |
| A-001, A-011 | Candidate product defect | The step-1 OTP has 4 digits (`'7154'`, `'6456'`, `'9256'`: 3 of 3). [SRS] FR-03 l. 51 says "6 chữ số ngẫu nhiên" and SEC-07 l. 284 says "tối thiểu 6 chữ số". The check rests on the SRS, not on an `[ASSUMPTION]`. A-011 also fails at its setup precondition because of the same defect. Status, `message` and read-back pass. | folder2 `console.log` l. 22, 47, 57; failure details l. 89, 94, 99 |
| A-003 | Candidate product defect ([OWASP-API] API8) | Malformed JSON gets a 400 (the assumed status passes), but the body is a `text/html` Express error page with a `SyntaxError` stack trace and absolute paths `/home/hg/.../backend/node_modules/body-parser/...` and `raw-body`. I read the body from `report.json` (iteration 2) to confirm the match is genuine, not a false positive of the pattern. | folder10 `console.log` l. 48, detail l. 276 |
| A-002, A-004..A-009, A-051, A-052 (9 cases) | Specification-gap finding | The expected 400 rests on the `## 0` `[ASSUMPTION]` ([SLIDE] p. 24). The system answers 404. For A-002 the body is `{"error":"User not found"}` (from `report.json`). `body.resetToken absent` and `no internal detail` pass for all nine. | folder10 `console.log` l. 23, 68, 90, 112, 134, 156, 179, 223, 245; details l. 271–316 |

### 5. Points for you to check

1. **Marker added for A-010.** Design §5 lists only `<USER1_EMAIL>` and `<USER1_EMAIL_NO_AT>` for this data file, but design §2 says A-010 uses `aUnregisteredEmail`. To satisfy both, I added a third marker `<UNREGISTERED_EMAIL>`, replaced from that variable. The body sent is still `fr03.unregistered@example.com`, as written in the case.
2. **resetToken must be a string.** The `resetToken matches ^[0-9]{6}$` test first requires a string (from the [API] §1.3 example `"123456"` and design §6, "string, pattern"). This is agent judgement; the observed values were strings, so it did not affect the failures.
3. **A-002 header.** A-002 sends an empty body (0 bytes, pre-run P3) but still carries the explicit `Content-Type: application/json`, because the data folder shares one request (design §5, §6). The case does not say whether "no body" also means no header.

### 6. Not verified

- Not verified: the "Console line" column of `results.md` – `newman_results.py --console` printed "not found" for every case in both runs. I took the line numbers from `console.log` with `grep -n` and put them in both READMEs. The cause was not investigated because the script is outside the files allowed for this task.
- Not verified: whether the OTP is always 4 digits – only 3 OTPs were seen in one run.
- Not verified: the HTML report – the brief's command uses `-r cli,json`, so no `report.html` was produced.
