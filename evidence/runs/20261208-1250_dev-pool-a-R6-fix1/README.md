# Run evidence: 20261208-1250_dev-pool-a-R6-fix1

| Item | Value |
| --- | --- |
| Run by | agent |
| Started / ended | 2026-12-08T12:50:48+07:00 / 2026-12-08T12:51:28+07:00 |
| Hostname | hg |
| Command | see [command.txt](command.txt) |
| Exit code | 1 |

## Files

| File | Size (bytes) |
| --- | ---: |
| [command.txt](command.txt) | 404 |
| [console.log](console.log) | 19816 |
| [environment.txt](environment.txt) | 302 |
| [exit_code.txt](exit_code.txt) | 2 |
| [report.json](report.json) | 886997 |

## Results

Dev run of batch R6 after fix round 1 (agent run, not an official run): the same four folders in one run, no data file, backend started fresh before the run (`kill` of its PID after). Change since [`../20261208-1249_dev-pool-a-R6/`](../20261208-1249_dev-pool-a-R6/): A-075's raw body has `options.raw.language = json`, the configuration of pre-run P1. No other request or assertion changed.

**Counts** (from [results.md](results.md), built from [report.json](report.json)): 9 cases executed, 3 passed, 6 failed, 0 without assertions; 33 requests, 55 assertions, 9 failed (run line of `results.md`). Exit code 1 ([exit_code.txt](exit_code.txt)).

**Failures first** (proposed verdicts; the verdict is the student's):

| Case | First failure | Evidence | Proposed verdict |
| --- | --- | --- | --- |
| A-066 | `A-066 schema: POST /api/forgot-password success response ([API] §1.3 l. 42)`: `data.resetToken should match pattern "^[0-9]{6}$"`; also `A-066 body.resetToken matches ^[0-9]{6}$`: expected '3669' | `console.log` l. 14, 335–344 | Candidate product defect: 4-digit OTP, against [SRS] FR-03 l. 51 "6 chữ số" (same defect as R1–R5). Both failed tests have this one cause. `A-066 header Content-Type == application/json (assumption)`, `body is object` and `body.message` passed |
| A-067 | `A-067 body.resetToken matches ^[0-9]{6}$`: expected '5973' | `console.log` l. 43, 346–349 | Candidate product defect: 4-digit OTP (as above). The unknown field `note` was ignored: status 200, `body.message` and the read-back passed |
| A-071 | `A-071 status 400 (assumption)`: got 404; `A-071 body.message exists`: false (body `{"error":"User not found"}`, `report.json`) | `console.log` l. 136–141, 351–359 | Status: specification-gap finding (the 400 rests on the `[ASSUMPTION]` of the case). `body.message exists`: specification-gap finding (proposed): no document gives an error body ([API] §1.3 documents only the success body); the system answers with an `error` key. `body.resetToken absent` and `no internal detail` passed |
| A-072 | `A-072 body.message exists`: false (body `{"error":"Invalid token or email"}`, `report.json`) | `console.log` l. 164–169, 361–364 | Specification-gap finding (proposed), same reason as A-071's `body.message`. Status 400 (assumption), `no internal detail` and the read-back with `Init123!` passed |
| A-073 | `A-073 read-back: POST /api/login → body.token exists`: false; the login answered 403 `{"error":"Tài khoản đã bị khóa. Vui lòng thử lại sau."}` (`report.json`) | `console.log` l. 241–291, 366–369 | Candidate product defect (proposed): the account is still locked 35027 ms after the 3rd failed login (`console.log` l. 248, 288–289), against the 30 s lock of [SRS] FR-02 l. 42. The preconditions held: 3 failed logins without token, the 3rd answered 403 "locked" (l. 246); OTP sent 15 ms and reset sent 50 ms after it (l. 262, 274); the reset answered 2xx. The wait follows design decision 6 (3rd failed login + 30 s + 5 s) |
| A-075 | `A-075 status 400 (assumption)`: got 500; `A-075 no internal detail`: found `stack-frame line`, `node_modules`, `absolute file path`, `Error: followed by a stack` (HTML error page with `TypeError: Cannot destructure property 'email' of 'req.body' as it is undefined` and the stack, `report.json`) | `console.log` l. 303–308, 371–379 | `no internal detail`: candidate product defect (proposed): the error answer exposes a stack trace with absolute paths ([OWASP-API] API8, the case's source). Status: the 400 rests on the `[ASSUMPTION]`, so the code itself is a specification-gap finding; a 5xx for a client request is named for the student. `body.resetToken absent` passed |

**Passed:** A-068, A-070, A-074 (`results.md`).

**Not run:** none of the batch's 9 cases.

**Not verified:**

- `report.json` lists `Content-Type: application/json` among the request headers of A-075, but that header was not sent: the backend did not parse the body (`req.body` undefined), and the header check [`../20261208-1251_dev-pool-a-R6-A075-header-check/listener.log`](../20261208-1251_dev-pool-a-R6-A075-header-check/listener.log) shows the same request with no `Content-Type` and a 54-byte body. So `report.json` request headers are not the wire headers for a disabled system header.
- A-073: whether the reset changed the password to `NewPass1!`. The read-back could not log in because of the lock, so the case's read-back cannot tell.
- A-073: how long the lock lasts. One login at 35 s was made; no later login was sent (that would be a new case, not this one).
- The random 10^-6 OTP collision cases are not in this batch.
