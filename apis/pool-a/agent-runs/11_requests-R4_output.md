# Sub-agent run – pool A, Requests, batch R4

Brief: [11_requests-R4_brief.md](11_requests-R4_brief.md). Model: claude-opus-5-5. Started 12:31 08/12/2026, finished 12:34 08/12/2026 (from the sub-agent transcript).
Written by `extract_subagent_run.py`: the commands and the report are copied from the transcript, not retyped.

## Tool calls of the sub-agent

1. `Bash: wc -l skills/shared-rules.md skills/api-test-automation/SKILL.md postman/COLLECTION_DESIGN.md CLAUDE.md code-facts.md apis/pool-a/01_generation.md apis/pool-a/02_audit.md apis/pool-a/03_extension.md &`
2. `Bash: cat skills/shared-rules.md && cat CLAUDE.md && cat code-facts.md`
3. `Bash: cat postman/COLLECTION_DESIGN.md`
4. `Read: /home/hg/.claude/projects/-home-hg-source-software-testing/f82f3eda-8b77-4a61-b859-58a3aeee1932/tool-results/b6tgi5xpf.txt`
5. `Bash: grep -n "" skills/api-test-automation/SKILL.md | sed -n '1,223p'`
6. `Bash: grep -n "^## 0" -A 60 apis/pool-a/01_generation.md | head -90; grep -n "^#" apis/pool-a/01_generation.md`
7. `Bash: sed -n 351,400p apis/pool-a/01_generation.md; grep -n "A-04[4-9]\|A-050" apis/pool-a/02_audit.md apis/pool-a/03_extension.md`
8. `Bash: cat postman/environments/local.postman_environment.json; python3 -c "`
9. `Bash: python3 -c "`
10. `Bash: python3 -c "`
11. `Write: /tmp/claude-1000/s/511220597062/scratchpad/add_r4.py`
12. `Bash: cp postman/HW06_EShop_API.postman_collection.json /tmp/claude-1000/s/511220597062/scratchpad/collection_before.json && python3 -c "`
13. `Bash: python3 /tmp/claude-1000/s/511220597062/scratchpad/add_r4.py postman/HW06_EShop_API.postman_collection.json && python3 - <<'EOF'`
14. `Bash: (curl -s -o /dev/null -w "%{http_code}\n" http://localhost:3000/api/products || echo "port 3000 not answering"); ls evidence/runs/20261208-1228_dev-pool-a-R3; sed -n '1,200p' evidence/runs/20261208-12`
15. `Bash: cd /home/hg/source/software-testing/week06/eshop-sut/backend`
16. `Bash: cd /home/hg/source/software-testing/week06/evidence/runs/20261208-1233_dev-pool-a-R4 && grep -n "A-045\|resetToken matches\|1020\|A-050 OTP\|┌\|executed\|failed\|#  failure" console.log | head -40; wc`
17. `Bash: cd /home/hg/source/software-testing/week06/evidence/runs/20261208-1233_dev-pool-a-R4 && grep -n "AssertionError\|expected '1020'\|iterations\|requests  \|assertions\|#  failure\|test-script\|prereques`
18. `Bash: cd /home/hg/source/software-testing/week06/evidence/runs/20261208-1233_dev-pool-a-R4 && grep -n "A-050 OTP from setup\|A-044 read-back 1\|A-046 read-back 1\|401 Unauthorized" console.log; ls; grep -n `
19. `Bash: cd /home/hg/source/software-testing/week06/evidence/runs/20261208-1233_dev-pool-a-R4 && python3 - <<'EOF'`
20. `Bash: cd /home/hg/source/software-testing/week06/evidence/runs/20261208-1233_dev-pool-a-R4 && sed -n 366,367p console.log && sed -i 's/l\. 348–366/l. 349–366/' README.md && grep -n "349–366" README.md; rm /`

## Final report (verbatim)

---

## Batch R4 of pool A (folder `FR-03 State transitions`, A-044..A-050): requests written and dev run made

**1. Files**

- **Opened:**
  - `skills/shared-rules.md`
  - `skills/api-test-automation/SKILL.md`
  - `postman/COLLECTION_DESIGN.md`
  - `CLAUDE.md`
  - `code-facts.md`
  - `postman/environments/local.postman_environment.json`
  - `postman/probes/pool-a_prerun.postman_collection.json`
  - `postman/HW06_EShop_API.postman_collection.json`
  - `apis/pool-a/01_generation.md` (`## 0` and §2: the case table and the state tables)
  - `apis/pool-a/02_audit.md` (rows A-044..A-050: all VALID, none has a correction)
  - `apis/pool-a/03_extension.md` (grep hits only: it has no case in this scope)
  - `evidence/runs/20261208-1228_dev-pool-a-R3/README.md`, opened only to copy the layout of its Results section
  - I did not need to open `eshop-sut/api_specification.md` or `README.md`.
- **Written:**
  - `/home/hg/source/software-testing/week06/postman/HW06_EShop_API.postman_collection.json`. One new sub-folder `FR-03 State transitions`, placed after `FR-03 Domain – reset-password`. I added it with the script `/tmp/claude-1000/s/511220597062/scratchpad/add_r4.py` (load, insert, save with indent 2 as the file had). A check showed the other folders and the collection's variables and events are byte-identical to the backup.
  - `/home/hg/source/software-testing/week06/evidence/runs/20261208-1233_dev-pool-a-R4/`: the files written by the wrapper, plus `results.md` and the `## Results` section of `README.md`.
  - No data file: this folder is not data-driven.

**2. Requests added (41), per case**

The first setup request of each case unsets the `a*` variables and sets the per-case e-mails (design §2, §4.1). Each OTP setup checks only `status 200` and that `resetToken` exists. Rejected setup calls check `4xx`. Successful setup resets check `2xx`. None of the 7 cases has a `[ASSUMPTION]` flag, so no test name ends with `(assumption)`.

- **A-044:** setup register user1, setup OTP user1, then `reset NewPass1! with valid OTP` (`A-044 status 2xx`).
  - read-back 1 logs in with `Init123!` and checks `body.token absent`.
  - read-back 2 logs in with `NewPass1!` and checks `body.token exists`.
- **A-045:** setup register user1, OTP user1, setup reset `NewPass1!` (2xx), then `forgot-password after a successful reset`. Its tests are `status 200`, `body.message == "Mã đặt lại mật khẩu đã được tạo"` and `body.resetToken matches ^[0-9]{6}$`. The read-back logs in with `NewPass1!` and checks `token exists`.
- **A-046:** setup register, OTP user1, setup reset `NewPass1!` (2xx), setup second OTP user1 (`aOtp2`), then `second reset NewPass2@ with new OTP` (2xx).
  - read-back 1 logs in with `NewPass1!` and checks `token absent`.
  - read-back 2 logs in with `NewPass2@` and checks `token exists`.
- **A-047:** setup register, OTP user1, second OTP user1 (`aOtp2`), then `reset NewPass1! with newest of two OTPs` (2xx). The read-back logs in with `NewPass1!` and checks `token exists`.
- **A-048:** setup register user1 and user2, OTP user1, OTP user2 (`aOtpUser2`), setup reset user1 `NewPass1!` (2xx), then `reset user2 with its own OTP after user1 reset` (2xx). The read-back logs in as user2 with `NewPass1!` and checks `token exists`.
- **A-049:** setup register user1 and user2, OTP user1, OTP user2, setup reset with user2's e-mail and user1's OTP (rejected, 4xx), then `reset user1 after rejected call with user2 e-mail` (2xx). The read-back logs in as user1 with `NewPass1!` and checks `token exists`.
- **A-050:** setup register, OTP user1, setup reset with the wrong OTP (rejected, 4xx; its pre-request script builds the last digit d → (d+1) mod 10), then `reset with right OTP after a wrong guess` (2xx). The read-back logs in with `NewPass1!` and checks `token exists`.

**Static check:**
- The JSON parses.
- All 7 IDs are present, and every request and test name starts with its case ID.
- No test is always true, and no `pm.test` sits inside an `if` (the only `if` logs a warning in A-050).

**3. Run evidence (raw output)**

Evidence folder `evidence/runs/20261208-1233_dev-pool-a-R4/`, exit code `1` (`exit_code.txt`). One run: the folder alone, no `-d`, so `newman_results.py` ran without `--id-from assertion`. I started the backend fresh before the run and stopped it with `kill $BPID`.

```
Run of `HW06 EShop API` started 2026-12-08T12:33:12+07:00: 1 iteration(s), 41 request(s), 54 assertion(s), 1 failed.
| A-045 | A-045 setup register user1<br>A-045 setup OTP user1<br>A-045 setup reset NewPass1! (2xx)<br>A-045 forgot-password after a successful reset<br>A-045 read-back | 200 | 1 / 8 | Fail | A-045 body.resetToken matches ^[0-9]{6}$: expected '1020' to match /^[0-9]{6}$/ | 47 |
Cases: 7 executed, 6 passed, 1 failed, 0 without assertions.
Requests without a case ID (setup, helpers): 0, 0 failed.
```

Every setup precondition passed: none appears in the failure list (console.log l. 369–374).

**4. Triage**

| Case | Verdict (proposed) | Reason | Evidence |
| --- | --- | --- | --- |
| A-045 | Candidate product defect | The new OTP issued after a successful reset is `"1020"`, 4 digits. [SRS] FR-03 l. 51 says 6 random digits and SEC-07 l. 284 says at least 6. This is the same 4-digit OTP defect seen in R1–R3. The request matches the case (body `{"email": <user1 e-mail>}`, report.json). `status 200`, `body.message` and the read-back passed (l. 78, 79, 88) | console.log l. 80, detail l. 371–374 |

There were no test defects, so I ran no fix round.

**5. Not verified**

- Not verified: the class "a wrong 6-digit `resetToken`" of A-050 – every OTP in this run had 4 digits (report.json), so the wrong OTP built from the returned OTP was `4167` for `4166` (console.log l. 327). Likewise, A-049's rejected call sent a 4-digit OTP. The two passes exercise the 6-digit classes only once step 1 returns 6-digit OTPs.
- Not verified: no status is asserted on the `body.token absent` read-backs of A-044 and A-046, because the design names none. Their passes rest on a login that answered 401 with no `token` (console.log l. 36, 137).
- Not verified: A-049 and A-048 have no automatic retry when user1's and user2's OTPs are equal. Design decision 8 gives a retry to A-020 only. With 4-digit OTPs a collision is about 1 in 10,000; it did not happen in this run (A-048: 2723 / 2779, A-049: 6959 / 6355, report.json).

Nothing was committed.
