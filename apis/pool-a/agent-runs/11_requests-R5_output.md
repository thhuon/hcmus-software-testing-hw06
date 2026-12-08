# Sub-agent run – pool A, Requests, batch R5

Brief: [11_requests-R5_brief.md](11_requests-R5_brief.md). Model: claude-opus-5-5. Started 12:34 08/12/2026, finished 12:37 08/12/2026 (from the sub-agent transcript).
Written by `extract_subagent_run.py`: the commands and the report are copied from the transcript, not retyped.

## Tool calls of the sub-agent

1. `Bash: ls; ls postman postman/data postman/probes evidence/runs 2>/dev/null; wc -l skills/shared-rules.md skills/api-test-automation/SKILL.md postman/COLLECTION_DESIGN.md CLAUDE.md code-facts.md apis/pool-a/`
2. `Bash: cat skills/shared-rules.md`
3. `Bash: cat skills/api-test-automation/SKILL.md`
4. `Bash: cat postman/COLLECTION_DESIGN.md`
5. `Read: /home/hg/.claude/projects/-home-hg-source-software-testing/f82f3eda-8b77-4a61-b859-58a3aeee1932/tool-results/by1lrx52x.txt`
6. `Bash: cat code-facts.md; cat postman/environments/local.postman_environment.json; cat postman/probes/pool-a_prerun.postman_collection.json`
7. `Bash: python3 -c "`
8. `Bash: python3 -c "`
9. `Bash: python3 -c "`
10. `Bash: grep -n '^#' apis/pool-a/01_generation.md | head -50; sed -n '/^## 0/,/^## 1/p' apis/pool-a/01_generation.md | head -80`
11. `Bash: sed -n 401,455p apis/pool-a/01_generation.md`
12. `Bash: grep -E '^\| A-0(53|54|55|60|61|62|63|64|65) ' apis/pool-a/01_generation.md`
13. `Bash: cat apis/pool-a/02_audit.md | sed -n 1,124p | grep -nE 'A-05[345]|A-06[0-5]|unknown body field|row 14|^#|Q1 |Q6|Q7|Q8|Q11' | head -60`
14. `Bash: sed -n 1,60p eshop-sut/api_specification.md`
15. `Bash: python3 -c "`
16. `Write: /tmp/claude-1000/s/511220597062/scratchpad/add_r5.py`
17. `Bash: head -c 300 postman/HW06_EShop_API.postman_collection.json; echo; tail -c 50 postman/HW06_EShop_API.postman_collection.json | od -c | tail -3; cp postman/HW06_EShop_API.postman_collection.json /tmp/cl`
18. `Bash: sed -i 's/indent=1)/indent=2)/' /tmp/claude-1000/s/511220597062/scratchpad/add_r5.py && python3 /tmp/claude-1000/s/511220597062/scratchpad/add_r5.py postman/HW06_EShop_API.postman_collection.json && d`
19. `Bash: python3 - <<'EOF'`
20. `Bash: cd /home/hg/source/software-testing/week06/eshop-sut/backend`
21. `Bash: ps -o pid,cmd -p $(cat /tmp/claude-1000/s/511220597062/scratchpad/bpid); cd /home/hg/source/software-testing/week06 && RUN=evidence/runs/$(date +%Y%m%d-%H%M)_dev-pool-a-R5 && echo $RUN > /tmp/claude-1`
22. `Bash: RUN=$(cat /tmp/claude-1000/s/511220597062/scratchpad/run1) && grep -nE 'resetToken matches|A-055 OTP of user1|A-065 OTP from setup|AssertionError|^ *[0-9]+\. ' $RUN/console.log | head -40; grep -n 'A-`
23. `Bash: BPID=$(cat /tmp/claude-1000/s/511220597062/scratchpad/bpid); kill $BPID; sleep 1; ps -p $BPID >/dev/null && echo still running || echo stopped; curl -s -o /dev/null -w "%{http_code}\n" http://localhos`
24. `Bash: RUN=$(cat /tmp/claude-1000/s/511220597062/scratchpad/run1) && python3 - "$RUN/README.md" <<'EOF'`
25. `Bash: RUN=$(cat /tmp/claude-1000/s/511220597062/scratchpad/run1) && python3 -c "`

## Final report (verbatim)

---

## Batch R5 (`FR-03 Security`): requests written, one dev run, no fix round needed

The batch's 9 cases are in the collection as 41 requests. The dev run shows 6 passed and 3 failed, and all 3 failures come from the same cause: the 4-digit OTP already seen in R1–R4. I found no test defect, so I changed nothing after the run and made only one run.

### 1. Files

**Opened:**
- `skills/shared-rules.md`, `skills/api-test-automation/SKILL.md`, `postman/COLLECTION_DESIGN.md`, `CLAUDE.md`, `code-facts.md`
- `postman/environments/local.postman_environment.json`, `postman/probes/pool-a_prerun.postman_collection.json`, `postman/HW06_EShop_API.postman_collection.json`
- `apis/pool-a/01_generation.md` (`## 0` and the cases, by grep), `apis/pool-a/02_audit.md` (by grep)
- `eshop-sut/api_specification.md` l. 1–60, to check the `id` field of the register response
- Not opened: `03_extension.md` (A-070..A-075 are not in this batch) and `eshop-sut/README.md`.

**Written:**
- `/home/hg/source/software-testing/week06/postman/HW06_EShop_API.postman_collection.json`:
  - New sub-folder `FR-03 Security`, placed after `FR-03 State transitions`.
  - I edited it with the script `/tmp/claude-1000/s/511220597062/scratchpad/add_r5.py` (load, add, save, indent 2 as before).
  - The JSON parses, and every other folder is byte-for-byte unchanged (I compared it with a copy taken before the edit).
- `/home/hg/source/software-testing/week06/evidence/runs/20261208-1236_dev-pool-a-R5/`: the wrapper's files, plus `results.md` and the `## Results` section of its `README.md`.
- No data file: this batch has no data-driven folder.

### 2. Requests added, per case
Every case's first request is `setup register user1`. Its pre-request script clears the old `a*` values and sets the per-case e-mails.

- **A-053:**
  - Requests: register user1; `A-053 forgot-password with client resetToken 123456`; `A-053 read-back` (login with `Init123!`).
  - Tests: status 200; `body.message == "Mã đặt lại mật khẩu đã được tạo"`; `body.resetToken matches ^(?!123456$)[0-9]{6}$`; read-back `body.token exists`.
  - This is the case after its audit correction (no flag).
- **A-054:**
  - Requests: register user1; `A-054 forgot-password response holds no password`; read-back with `Init123!`.
  - Tests: status 200; message; `body.resetToken matches ^[0-9]{6}$`; `body.password absent (assumption)`; token exists.
- **A-055:**
  - Requests: register user1 and user2; `setup OTP user1`; `A-055 forgot-password user2 OTP differs from user1 OTP`; read-back of user2 with `Init456!`.
  - Tests: status 200; message; `body.resetToken matches ^(?!<OTP of user1>$)[0-9]{6}$ (assumption)`; token exists.
  - The pattern is built at run time from `aOtp`, with regex characters escaped.
- **A-060:**
  - Requests: register user1 and user2; OTP user1; `A-060 reset with SQL metacharacters in newPassword` (`Pass1!'--`); read-back 1 (user1, `Pass1!'--`); read-back 2 (user2, `Init456!`).
  - Tests: status 2xx; token exists on both read-backs.
- **A-061:**
  - Requests: register user1; OTP user1; `A-061 reset with HTML in newPassword` (`<b>Pass1!</b>`); read-back with `<b>Pass1!</b>`.
  - Tests: status 2xx; token exists.
- **A-062:**
  - Requests: register user1 and user2; OTP user1; `A-062 reset user2 with user1 OTP, user2 has no OTP`; read-back of user2 with `Init456!`.
  - Tests: `status 400 (assumption)`; `no internal detail`; token exists.
- **A-063:**
  - Requests: register user1; register user2, which stores `aUser2Id`; OTP user1; `A-063 reset user1 with extra id of user2` (`"id": {{aUser2Id}}`, not quoted); read-back 1 (user2, `Init456!`); read-back 2 (user1, `NewPass1!`). The second read-back is the audit correction.
  - Tests: status 2xx; token exists on both read-backs.
- **A-064:**
  - Requests: register user1; OTP user1; `A-064 reset response holds no password`; read-back with `NewPass1!`.
  - Tests: status 2xx; `body.password absent (assumption)`; `body.newPassword absent (assumption)`; token exists.
- **A-065:**
  - Requests: register user1; OTP user1; `A-065 setup wrong guess`, looped 10 times with `pm.execution.setNextRequest`, where guess k = (OTP + k) mod 1000000 padded to 6 digits; `A-065 11th wrong OTP guess`; read-back with `Init123!`.
  - Tests: each loop pass has its own `precondition: wrong guess k rejected (4xx)`; the case request has `status 400 (assumption)`, `body.resetToken absent (assumption)` and `no internal detail`; then token exists.
- **Every OTP setup** checks only `status 200` and that `resetToken` is present, as design §6 now says.

**Static check:**
- All 9 IDs have their requests, and every name starts with its case ID.
- Every script passes `node --check`.
- No test is always true, and no check sits inside an `if`. The only `if` is the A-065 loop control, which runs no check.

### 3. Run evidence (raw output)
Folder: `evidence/runs/20261208-1236_dev-pool-a-R5/`. Exit code `1`.

Command: `--folder "FR-03 Security"`, no `-d`, reports `-r cli,json`. The backend was started fresh (PID 460920), `/api/products` answered 200, and I stopped it with `kill $BPID` afterwards.

From `results.md`:
```
Run of `HW06 EShop API` started 2026-12-08T12:36:54+07:00: 1 iteration(s), 50 request(s), 70 assertion(s), 3 failed.
| A-053 | A-053 setup register user1<br>A-053 forgot-password with client resetToken 123456<br>A-053 read-back | 200 | 1 / 5 | Fail | A-053 body.resetToken matches ^(?!123456$)[0-9]{6}$: expected '4208' to match /^(?!123456$)[0-9]{6}$/ | 6 |
| A-054 | A-054 setup register user1<br>A-054 forgot-password response holds no password<br>A-054 read-back | 200 | 1 / 6 | Fail | A-054 body.resetToken matches ^[0-9]{6}$: expected '5187' to match /^[0-9]{6}$/ | 32 |
| A-055 | A-055 setup register user1<br>A-055 setup register user2<br>A-055 setup OTP user1<br>A-055 forgot-password user2 OTP differs from user1 OTP<br>A-055 read-back | 200 | 1 / 8 | Fail | A-055 body.resetToken matches ^(?!<OTP of user1>$)[0-9]{6}$ (assumption): expected '8131' to match /^(?!1805$)[0-9]{6}$/ | 59 |
Cases: 9 executed, 6 passed, 3 failed, 0 without assertions.
Requests without a case ID (setup, helpers): 0, 0 failed.
```
Passed: A-060, A-061, A-062, A-063, A-064, A-065.

### 4. Triage (proposed verdicts; the student decides)
All three are **candidate product defects**: a 4-digit OTP, against [SRS] FR-03 l. 51 "6 chữ số". The requests and assertions match the final cases, so I changed nothing.

| Case | Evidence | What the response shows |
| --- | --- | --- |
| A-053 | `console.log` l. 22, 492–495 | Response `{"message":"Mã đặt lại mật khẩu đã được tạo","resetToken":"4208"}` (`report.json`). The client's `123456` was not taken over, so the mass-assignment part holds; the test fails only on the format |
| A-054 | `console.log` l. 48, 497–500 | `resetToken` is '5187'. `body.password absent (assumption)` passed |
| A-055 | `console.log` l. 93, 96, 502–505 | user1's OTP is '1805' and user2's is '8131', so the assumed part (the two OTPs differ) holds. The failure comes from the 6-digit format, which rests on [SRS], not on the assumption. The `(assumption)` suffix on this combined test name should therefore not be read as a spec-gap finding here |

- Test defects fixed: none. Fix rounds: 0.
- The other two candidate defects did not show up here:
  - The reset accepting a password that breaks FR-01 was not exercised: every `newPassword` in this batch meets FR-01.
  - The login response carrying `password` / `reset_token`: no test of this batch asserts on the login body beyond `token`.

### 5. Not verified, and points for the student
- **Not verified: A-065 against a 6-digit OTP** – the setup OTP was the 4-digit '3170', so the guesses '003171'…'003181' (`report.json`) could never match it. The case passed (all 11 guesses got 400), but against a defective OTP, not the 6-digit one it assumes.
- **Not verified: the 10^-6 collision of A-053 / A-055** – it did not occur in this run. By decision 8 there is no automatic retry.
- **A precondition test I added beyond design §6** (agent judgement, for the student to confirm): `A-063 precondition: register user2 body.id exists`. The case body needs `<id of user2>` from that response ([API] §1.1 l. 21: `"id"`). It passed with `id` 13.
- The dev run used `-r cli,json` as instructed, so there is no HTML report.
