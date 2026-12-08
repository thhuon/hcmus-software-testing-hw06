# Run evidence: 20261208-1228_dev-pool-a-R3

| Item | Value |
| --- | --- |
| Run by | agent |
| Started / ended | 2026-12-08T12:28:41+07:00 / 2026-12-08T12:28:50+07:00 |
| Hostname | hg |
| Command | see [command.txt](command.txt) |
| Exit code | 1 |

## Files

| File | Size (bytes) |
| --- | ---: |
| [command.txt](command.txt) | 370 |
| [console.log](console.log) | 60157 |
| [environment.txt](environment.txt) | 260 |
| [exit_code.txt](exit_code.txt) | 2 |
| [report.json](report.json) | 1483303 |

## Results

Dev run of batch R3 (agent run, not an official run): design folder 11 `FR-03 Reset-password rejections (data-driven)` with `postman/data/fr03_reset_rejections.json`, 29 rows: A-013..A-019, A-021, A-022, A-024..A-033, A-035..A-039, A-056..A-059, A-069. Backend started fresh before the run (`node server.js` in `eshop-sut/backend`, it reseeds on start) and stopped by its PID after it. Per-case table: [results.md](results.md) (made by `newman_results.py --id-from assertion` from [report.json](report.json)).

**Counts** (from [results.md](results.md), counts lines; Newman summary table in [console.log](console.log) l. 1174–1192):

- Cases: 29 executed, 18 passed, 11 failed, 0 without assertions.
- Iterations: 29; requests: 116, 0 request errors; assertions: 174, of which 21 failed. Every setup precondition (`register user1 status 200`, `OTP user1 status 200`, `OTP user1 resetToken exists`) passed: none is in the failure list (console.log l. 1194–1299).

**Failures** (proposed triage; the verdict is the student's):

| Case | Failed test(s) | Message | console.log line | Proposed verdict |
| --- | --- | --- | --- | --- |
| A-014 | `A-014 no internal detail` | internal detail patterns found: expected [ 'stack-frame line', …(3) ] to deeply equal [] | l. 75 (iteration l. 44; detail l. 1196) | Candidate product defect ([OWASP-API] API8): the malformed-JSON answer is a `text/html` page with a `SyntaxError` stack trace and absolute paths (response body in report.json, execution of iteration 2). Same behaviour as A-003 in `20261208-1137_dev-pool-a-R1-folder10`. `A-014 status 400 (assumption)` and the read-back passed |
| A-029 | `A-029 status 400 (assumption)`; `A-029 read-back: POST /api/login → body.token exists` | expected … status code 400 but got 200; read-back login with `Init123!` got 401 | l. 595, 604 (iteration l. 566; detail l. 1201, 1206) | Candidate product defect: the reset with no `newPassword` was accepted (`{"message":"Password reset successfully"}`) and the unchanged password `Init123!` no longer logs in, so the password was changed ([SRS] FR-03 l. 58, 60). The status part alone would be a spec-gap finding (`[ASSUMPTION]` 400), but the read-back rests on [SRS], not on the assumption |
| A-030 | status 400 (assumption); read-back | got 200; read-back 401 | l. 635, 644 (iteration l. 606; detail l. 1211, 1216) | Candidate product defect, as A-029 (`newPassword: null` accepted) |
| A-031 | status 400 (assumption); read-back | got 200; read-back 401 | l. 675, 684 (iteration l. 646; detail l. 1221, 1226) | Candidate product defect, as A-029 (`newPassword` as a number accepted) |
| A-032 | status 400 (assumption); read-back | got 200; read-back 401 | l. 715, 724 (iteration l. 686; detail l. 1231, 1236) | Candidate product defect, as A-029 (empty `newPassword` accepted; [SRS] FR-01 l. 34) |
| A-033 | status 400 (assumption); read-back | got 200; read-back 401 | l. 756, 765 (iteration l. 726; detail l. 1241, 1246) | Candidate product defect: 7-character `NewPa1!` accepted ([SRS] FR-01 l. 34 "Tối thiểu 8 ký tự", via FR-03 l. 58) |
| A-035 | status 400 (assumption); read-back | got 200; read-back 401 | l. 797, 806 (iteration l. 767; detail l. 1251, 1256) | Candidate product defect: `newpass1!` (no uppercase) accepted ([SRS] FR-01 l. 34) |
| A-036 | status 400 (assumption); read-back | got 200; read-back 401 | l. 838, 847 (iteration l. 808; detail l. 1261, 1266) | Candidate product defect: `NEWPASS1!` (no lowercase) accepted ([SRS] FR-01 l. 34) |
| A-037 | status 400 (assumption); read-back | got 200; read-back 401 | l. 879, 888 (iteration l. 849; detail l. 1271, 1276) | Candidate product defect: `NewPassw!` (no digit) accepted ([SRS] FR-01 l. 34) |
| A-038 | status 400 (assumption); read-back | got 200; read-back 401 | l. 920, 929 (iteration l. 890; detail l. 1281, 1286) | Candidate product defect: `NewPass12` (no symbol) accepted ([SRS] FR-01 l. 34) |
| A-039 | status 400 (assumption); read-back | got 200; read-back 401 | l. 961, 970 (iteration l. 931; detail l. 1291, 1296) | Candidate product defect: `NewPass1#` (symbol outside the FR-01 list) accepted ([SRS] FR-01 l. 34; decision Q9) |

No failure was triaged as a test defect: the request bodies in report.json match the cases' Request data (with the per-case e-mail rule of design §4.1), so no fix round was run.

**Not run:** none of the 29 rows.

**Not verified:**

- The `Console line` column of results.md says `8` for every case; the lines above were found with `grep -n` in console.log.
- Every one of the 29 OTPs returned by the setup step had 4 digits (report.json, responses of `FR-03 reset rejections setup OTP user1`; console.log shows them as `OTP from setup:`), the candidate step-1 defect already seen in R1 and R2. As the cases say, the values of A-025..A-028 were derived from the OTP actually returned, so A-025 sent 3 digits, A-026 5 digits, A-027 4 characters and A-028 4 digits. Their passes therefore do not exercise the boundary values 5 and 7 digits or a 6-character value the cases target; that is checked only once step 1 returns 6-digit OTPs.
- Observation outside this batch's assertions: the login response of the read-back carries `user.password` in plain text (report.json, any `FR-03 reset rejections read-back` response). No test of this batch checks it.
