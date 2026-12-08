# Sub-agent run – pool A, Requests, batch R3

Brief: [11_requests-R3_brief.md](11_requests-R3_brief.md). Model: claude-opus-5-5. Started 12:26 08/12/2026, finished 12:30 08/12/2026 (from the sub-agent transcript).
Written by `extract_subagent_run.py`: the commands and the report are copied from the transcript, not retyped.

## Tool calls of the sub-agent

1. `Bash: grep -n "^#" skills/shared-rules.md | head -40 && wc -l skills/shared-rules.md skills/api-test-automation/SKILL.md postman/COLLECTION_DESIGN.md CLAUDE.md code-facts.md apis/pool-a/*.md && ls postman p`
2. `Bash: sed -n 1,95p skills/shared-rules.md && sed -n 114,119p skills/shared-rules.md`
3. `Bash: cat skills/api-test-automation/SKILL.md`
4. `Bash: cat postman/COLLECTION_DESIGN.md`
5. `Read: /home/hg/.claude/projects/-home-hg-source-software-testing/f82f3eda-8b77-4a61-b859-58a3aeee1932/tool-results/bu3ye5n5w.txt`
6. `Bash: cat code-facts.md && cat postman/environments/local.postman_environment.json && cat postman/probes/pool-a_prerun.postman_collection.json | head -c 6000 && cat postman/data/fr03_forgot_rejections.json`
7. `Bash: python3 - <<'EOF'`
8. `Bash: python3 - <<'EOF'`
9. `Bash: grep -n "^#" apis/pool-a/01_generation.md | head -60`
10. `Bash: sed -n 17,60p apis/pool-a/01_generation.md && sed -n 248,350p apis/pool-a/01_generation.md`
11. `Read: /home/hg/.claude/projects/-home-hg-source-software-testing/f82f3eda-8b77-4a61-b859-58a3aeee1932/tool-results/br0771023.txt`
12. `Bash: grep -nE "^\| A-0(56|57|58|59|69) " apis/pool-a/01_generation.md`
13. `Bash: sed -n 1,60p apis/pool-a/02_audit.md | cut -c1-900; grep -nE "A-0(1[3-9]|2[0-9]|3[0-9]|5[6-9]|69)" apis/pool-a/02_audit.md | cut -c1-400 | head -40`
14. `Bash: ls evidence/runs/20261208-1137_dev-pool-a-R1-folder10/ && cat evidence/runs/20261208-1137_dev-pool-a-R1-folder10/command.txt && sed -n '/## Results/,$p' evidence/runs/20261208-1137_dev-pool-a-R1-folde`
15. `Bash: sed -n 1,12p apis/pool-a/03_extension.md | cut -c1-400; sed -n 20,60p eshop-sut/api_specification.md`
16. `Bash: mkdir -p /tmp/claude-1000/s/511220597062/scratchpad && cat > /tmp/claude-1000/s/511220597062/scratchpad/add_r3.py <<'EOF'`
17. `Bash: diff <(head -c 100000000 /tmp/claude-1000/s/511220597062/scratchpad/coll_before.json) postman/HW06_EShop_API.postman_collection.json | head -5; diff /tmp/claude-1000/s/511220597062/scratchpad/coll_bef`
18. `Bash: python3 - <<'EOF'`
19. `Bash: curl -s -o /dev/null -w "%{http_code}\n" http://localhost:3000/api/products; ss -ltnp 2>/dev/null | grep ':3000 ' ; npx newman --version`
20. `Bash: cd /home/hg/source/software-testing/week06/eshop-sut/backend`
21. `Bash: R=evidence/runs/20261208-1228_dev-pool-a-R3; ls $R; cat $R/exit_code.txt; cat $R/results.md; tail -40 /home/hg/.claude/projects/-home-hg-source-software-testing/f82f3eda-8b77-4a61-b859-58a3aeee1932/to`
22. `Bash: R=evidence/runs/20261208-1228_dev-pool-a-R3; grep -nE "^Iteration|[0-9]+\. .*(A-0[0-9]+)|^\s+[0-9]+\. " $R/console.log | head -80; grep -nE "OTP from setup" $R/console.log | head -3; grep -n "│ 'A-0" `
23. `Bash: python3 - <<'EOF'`
24. `Bash: R=evidence/runs/20261208-1228_dev-pool-a-R3; cat $R/README.md; cat $R/environment.txt; sed -n 1175,1195p $R/console.log; sed -n 1196,1200p $R/console.log | cut -c1-250`
25. `Bash: python3 - <<'EOF'`
26. `Bash: R=evidence/runs/20261208-1228_dev-pool-a-R3 && python3 - "$R/README.md" <<'EOF'`
27. `Bash: sed -n 1170,1176p evidence/runs/20261208-1228_dev-pool-a-R3/console.log; wc -l evidence/runs/20261208-1228_dev-pool-a-R3/console.log; ls evidence/runs`
28. `Bash: sed -i 's/console.log) l. 1175–1192):/console.log) l. 1174–1192):/; s/(console.log l. 1196–1300)/(console.log l. 1194–1299)/' evidence/runs/20261208-1228_dev-pool-a-R3/README.md && grep -n "l. 1174\|l`

## Final report (verbatim)

---

## Batch R3 of pool A: reset-password rejections, data-driven (design folder 11)

I added the folder and its 29-row data file, then ran it once against a freshly started backend. 18 cases passed and 11 failed. None of the 11 failures is a test defect, so I made no fix round. I did not commit anything.

### 1. Files opened and written

**Opened:**
- `skills/shared-rules.md` §1, §2 and the loop-limit bullet of §3
- `skills/api-test-automation/SKILL.md`
- `postman/COLLECTION_DESIGN.md`
- `CLAUDE.md`
- `code-facts.md`
- `postman/environments/local.postman_environment.json`
- `postman/probes/pool-a_prerun.postman_collection.json`
- `postman/HW06_EShop_API.postman_collection.json`
- `postman/data/fr03_forgot_rejections.json` (the R1 pattern)
- `apis/pool-a/01_generation.md`: §0, and the rows of 1.3.b–e, A-056..A-059 and A-069
- `apis/pool-a/02_audit.md` §1: every in-scope case is VALID with no correction
- `apis/pool-a/03_extension.md` (skimmed; no case of it is in scope)
- `eshop-sut/api_specification.md` §1.1–1.4
- The README and command of `evidence/runs/20261208-1137_dev-pool-a-R1-folder10/`
- No code, `spec/`, `bugs/`, other `apis/` folders or the web.

**Written:**
- `/home/hg/source/software-testing/week06/postman/HW06_EShop_API.postman_collection.json`: the change is additions only. A diff against a copy taken before the edit shows only added lines. The folders of other batches are byte-identical, and the file keeps its 2-space indentation.
- `/home/hg/source/software-testing/week06/postman/data/fr03_reset_rejections.json` (new).
- `/home/hg/source/software-testing/week06/evidence/runs/20261208-1228_dev-pool-a-R3/`: the wrapper's files, plus `results.md` and the `## Results` section of `README.md`.
- The helper script is `/tmp/claude-1000/s/511220597062/scratchpad/add_r3.py`, outside the project.

### 2. What was added

The folder `FR-03 Reset-password rejections (data-driven)` sits under `Pool A – FR-03 Forgot password and reset`, after folder 10. Its four requests run once per data row (design §5):

1. **`FR-03 reset rejections setup register user1`**
   - The pre-request script clears every `a*` variable and sets `aUser1Email = fr03.user1.<caseid>.<Date.now()>@example.com` (design §4.1).
   - Test: `<caseId> precondition: register user1 status 200`.
2. **`FR-03 reset rejections setup OTP user1`**
   - Stores `aOtp` from the response.
   - Tests: `<caseId> precondition: OTP user1 status 200` and `<caseId> precondition: OTP user1 resetToken exists`. The 6-digit format is not checked, per the student's change of 08/12.
3. **`FR-03 reset rejections case request`**
   - `POST {{baseUrl}}/api/reset-password` with the raw body `{{aBody}}`.
   - The pre-request script fills the markers `<USER1_EMAIL>`, `<UNREGISTERED_EMAIL>` and `<OTP>`, and derives values from the OTP actually returned:
     - `<OTP_5>`: last digit removed;
     - `<OTP_7>`: `0` appended;
     - `<OTP_ALPHA>`: last digit replaced by `a`;
     - `<OTP_WRONG>`: last digit d replaced by (d + 1) mod 10.
   - Tests:
     - `<caseId> status 400 (assumption)`, taken from `expectedStatus` and `statusAssumption`;
     - `<caseId> no internal detail`, with the same pattern list as folder 10.
4. **`FR-03 reset rejections read-back`**
   - `POST /api/login` with `{{aUser1Email}}` and `{{aUser1Password}}` (`Init123!`).
   - Test: `<caseId> read-back: POST /api/login → body.token exists`.

**Data rows:** 29, each with `caseId`, `title`, `body`, `expectedStatus` = 400 and `statusAssumption` = true. Each body is the case's Request data, with the e-mail replaced by the case's own address as design §4.1 says.

| Case | Body sent |
| --- | --- |
| A-013 | empty |
| A-014 | valid body with the closing brace missing |
| A-015 | array of the three values |
| A-016 | `email` missing |
| A-017 | `email` null |
| A-018 | `email` 12345 |
| A-019 | `email` "" |
| A-021 | `resetToken` missing |
| A-022 | `resetToken` null |
| A-024 | `resetToken` "" |
| A-025 | `<OTP_5>` |
| A-026 | `<OTP_7>` |
| A-027 | `<OTP_ALPHA>` |
| A-028 | `<OTP_WRONG>` |
| A-029 | `newPassword` missing |
| A-030 | `newPassword` null |
| A-031 | `newPassword` 12345678 |
| A-032 | `newPassword` "" |
| A-033 | `NewPa1!` |
| A-035 | `newpass1!` |
| A-036 | `NEWPASS1!` |
| A-037 | `NewPassw!` |
| A-038 | `NewPass12` |
| A-039 | `NewPass1#` |
| A-056 | `email` `' OR '1'='1' --` |
| A-057 | `email` `<script>alert(1)</script>` |
| A-058 | `resetToken` `' OR '1'='1' --` |
| A-059 | `resetToken` `<script>alert(1)</script>` |
| A-069 | `email` = `<UNREGISTERED_EMAIL>`, with user1's OTP; read-back is user1's |

**Static check:**
- Both JSON files parse.
- Every one of the 29 case IDs has a row, and every test name starts with `${caseId}`.
- No test is always true, and no `pm.test` sits inside an `if`. The only `if` is in a pre-request script and only writes a console warning.

### 3. Run evidence (raw output)

Evidence folder: `evidence/runs/20261208-1228_dev-pool-a-R3/`. Exit code (`exit_code.txt`): **1**.

- **Backend:** started fresh as `CLAUDE.md` says (BPID 443698; `/api/products` answered 200) and stopped with `kill $BPID`.
- **Pre-check:** port 3000 was free before the start, and `npx newman --version` returned 6.2.3.

Verbatim from `results.md`:

```
Run of `HW06 EShop API` started 2026-12-08T12:28:45+07:00: 29 iteration(s), 116 request(s), 174 assertion(s), 21 failed.
| A-014 | FR-03 reset rejections setup register user1<br>FR-03 reset rejections setup OTP user1<br>FR-03 reset rejections case request<br>FR-03 reset rejections read-back | 200, 400 | 1 / 6 | Fail | A-014 no internal detail: internal detail patterns found: expected [ 'stack-frame line', …(3) ] to deeply equal [] | 8 |
| A-029 | … | 200, 401 | 2 / 6 | Fail | A-029 status 400 (assumption): expected response to have status code 400 but got 200 | 8 |
| A-030 | … | 200, 401 | 2 / 6 | Fail | A-030 status 400 (assumption): expected response to have status code 400 but got 200 | 8 |
| A-031 | … | 200, 401 | 2 / 6 | Fail | A-031 status 400 (assumption): expected response to have status code 400 but got 200 | 8 |
| A-032 | … | 200, 401 | 2 / 6 | Fail | A-032 status 400 (assumption): expected response to have status code 400 but got 200 | 8 |
| A-033 | … | 200, 401 | 2 / 6 | Fail | A-033 status 400 (assumption): expected response to have status code 400 but got 200 | 8 |
| A-035 | … | 200, 401 | 2 / 6 | Fail | A-035 status 400 (assumption): expected response to have status code 400 but got 200 | 8 |
| A-036 | … | 200, 401 | 2 / 6 | Fail | A-036 status 400 (assumption): expected response to have status code 400 but got 200 | 8 |
| A-037 | … | 200, 401 | 2 / 6 | Fail | A-037 status 400 (assumption): expected response to have status code 400 but got 200 | 8 |
| A-038 | … | 200, 401 | 2 / 6 | Fail | A-038 status 400 (assumption): expected response to have status code 400 but got 200 | 8 |
| A-039 | … | 200, 401 | 2 / 6 | Fail | A-039 status 400 (assumption): expected response to have status code 400 but got 200 | 8 |
Cases: 29 executed, 18 passed, 11 failed, 0 without assertions.
Requests without a case ID (setup, helpers): 0, 0 failed.
```

In the failed rows above, `…` replaces the same four request names as in the A-014 row. Every setup precondition passed: none appears in the failure list (`console.log` l. 1194–1299).

### 4. Triage (proposed; the verdict is the student's)

**A-014: candidate product defect ([OWASP-API] API8).**
- Status 400 and the read-back passed. Only `no internal detail` failed.
- The malformed-JSON response is an HTML page with a `SyntaxError` stack trace (`at JSON.parse`, `at parse (/hom…`) and absolute paths (report.json, iteration 2).
- It is the same behaviour as A-003 in R1.
- Evidence: `console.log` l. 75 (iteration l. 44, detail l. 1196).

**A-029, A-030, A-031, A-032, A-033, A-035, A-036, A-037, A-038, A-039: candidate product defect.**
- What happened: the reset answers `200 {"message":"Password reset successfully"}` for `newPassword` missing, null, a number, empty, 7 characters, no uppercase, no lowercase, no digit, no symbol, or `#` as its only symbol. The read-back login with the unchanged `Init123!` then gets `401 {"error":"Invalid email or password"}`, so the password really was changed. Checked in report.json, for example A-029 (body `{"email": "...", "resetToken": "8544"}`) and A-039 (`"newPassword": "NewPass1#"`).
- Why not a spec gap: the status test alone rests on the `[ASSUMPTION]` 400. But the read-back rests on [SRS] FR-03 l. 58, 60 and FR-01 l. 34, and a 2xx with a changed password is no rejection at all.
- Each case fails on two tests, the status and the read-back. Evidence lines (`console.log`):

  | Case | Status test | Read-back test |
  | --- | --- | --- |
  | A-029 | l. 595 | l. 604 |
  | A-030 | l. 635 | l. 644 |
  | A-031 | l. 675 | l. 684 |
  | A-032 | l. 715 | l. 724 |
  | A-033 | l. 756 | l. 765 |
  | A-035 | l. 797 | l. 806 |
  | A-036 | l. 838 | l. 847 |
  | A-037 | l. 879 | l. 888 |
  | A-038 | l. 920 | l. 929 |
  | A-039 | l. 961 | l. 970 |

- These ten cases probably come from one defect: step 2 does not check `newPassword` against FR-01.

**No test defects.** The bodies in report.json match the cases' Request data, so no fix round and no rerun. The 4-digit OTP is a step-1 issue already known from R1 and R2. With the precondition the student set on 08/12, it does not fail any setup here.

### 5. Not verified

- **A-025..A-028 did not test their boundary values:** all 29 setup OTPs had 4 digits. The values were derived from the OTP actually returned, as the cases say, so A-025 sent 3 digits, A-026 5 digits, A-027 4 characters and A-028 4 digits. Their passes do not cover the 5-digit, 7-digit or 6-character inputs the cases are about. That can only be checked once step 1 returns 6-digit OTPs.
- **The `Console line` column of `results.md` is wrong for this run:** it shows `8` for every case, so `newman_results.py` did not find the line where each iteration starts. I found the lines above with `grep -n`.
- **An observation, not tested by this batch:** the login response returns `user.password` in plain text, for example `"password":"Init123!"` in any read-back response in report.json. It may matter for SEC-01. The student decides whether to follow it up.
