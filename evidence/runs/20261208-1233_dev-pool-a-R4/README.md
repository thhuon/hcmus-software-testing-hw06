# Run evidence: 20261208-1233_dev-pool-a-R4

| Item | Value |
| --- | --- |
| Run by | agent |
| Started / ended | 2026-12-08T12:33:08+07:00 / 2026-12-08T12:33:14+07:00 |
| Hostname | hg |
| Command | see [command.txt](command.txt) |
| Exit code | 1 |

## Files

| File | Size (bytes) |
| --- | ---: |
| [command.txt](command.txt) | 302 |
| [console.log](console.log) | 14968 |
| [environment.txt](environment.txt) | 260 |
| [exit_code.txt](exit_code.txt) | 2 |
| [report.json](report.json) | 594601 |

## Results

Dev run of batch R4 (agent run, not an official run): design folder 4 `FR-03 State transitions`, cases A-044..A-050, no data file. Backend started fresh before the run (`node server.js` in `eshop-sut/backend`, it reseeds on start) and stopped by its PID after it. Per-case table: [results.md](results.md) (made by `newman_results.py --console` from [report.json](report.json); not data-driven, so no `--id-from assertion`).

**Counts** (from [results.md](results.md), counts lines; Newman summary table in [console.log](console.log) l. 349–366):

- Cases: 7 executed, 6 passed, 1 failed, 0 without assertions.
- Requests: 41, 0 request errors; assertions: 54, of which 1 failed (console.log l. 360). Every setup precondition passed (register, OTP status 200 and `resetToken` present, setup reset `2xx`, setup reset rejected `4xx`): none is in the failure list (console.log l. 369–374).

**Failures** (proposed triage; the verdict is the student's):

| Case | Failed test | Message | console.log line | Proposed verdict |
| --- | --- | --- | --- | --- |
| A-045 | `A-045 body.resetToken matches ^[0-9]{6}$` | expected '1020' to match /^[0-9]{6}$/ | l. 80 (case starts l. 47; detail l. 371–374) | Candidate product defect: the new OTP issued after a successful reset has 4 digits, against [SRS] FR-03 l. 51 ("6 chữ số ngẫu nhiên") and SEC-07 l. 284 (minimum 6 digits). The same 4-digit OTP defect already seen in R1–R3. `A-045 status 200`, `body.message` and the read-back with `NewPass1!` passed (l. 78, 79, 88). The request matches the case (body `{"email": <user1 e-mail>}`, report.json), so no fix round was run |

**Not run:** none of the 7 cases.

**Not verified:**

- Every OTP returned in this run had 4 digits (report.json, responses of the `setup OTP` requests and of A-045's case request). A-050's wrong OTP is derived from the OTP actually returned, as the case says, so it sent the 4-digit `4167` for the OTP `4166` (console.log l. 327; report.json): the case's class "a wrong 6-digit `resetToken`" is exercised only once step 1 returns 6-digit OTPs. Likewise A-049's rejected call sent a 4-digit OTP of user1.
- The pass of A-044 and A-046 read-back 1 (`body.token absent`) rests on the login answering 401 with no `token` (console.log l. 36, 137); no status is asserted, as the design says.

