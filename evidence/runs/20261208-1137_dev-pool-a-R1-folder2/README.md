# Run evidence: 20261208-1137_dev-pool-a-R1-folder2

| Item | Value |
| --- | --- |
| Run by | agent |
| Started / ended | 2026-12-08T11:37:12+07:00 / 2026-12-08T11:37:15+07:00 |
| Hostname | hg |
| Command | see [command.txt](command.txt) |
| Exit code | 1 |

## Files

| File | Size (bytes) |
| --- | ---: |
| [command.txt](command.txt) | 320 |
| [console.log](console.log) | 7226 |
| [environment.txt](environment.txt) | 278 |
| [exit_code.txt](exit_code.txt) | 2 |
| [report.json](report.json) | 147115 |

## Results

Dev run of batch R1 (agent run, not an official run): design folder 2 `FR-03 Domain – forgot-password`, cases A-001 and A-011. Backend started fresh from `eshop-sut/backend` (commit `85af3ba`) before this run and stopped by its PID after the folder 10 run (`20261208-1137_dev-pool-a-R1-folder10`). Per-case table: [results.md](results.md) (made by `newman_results.py` from [report.json](report.json)).

**Counts** (from [results.md](results.md), counts lines; Newman summary table in [console.log](console.log) l. 67–86):

- Cases: 2 executed, 0 passed, 2 failed, 0 without assertions.
- Requests: 7 executed, 0 request errors; assertions: 12, of which 3 failed.

**Failures** (proposed triage; the verdict is the student's):

| Case | Failed test | Message | console.log line | Proposed verdict |
| --- | --- | --- | --- | --- |
| A-001 | `A-001 body.resetToken matches ^[0-9]{6}$` | expected '7154' to match /^[0-9]{6}$/ | l. 22 (case starts l. 6; failure detail l. 89) | Candidate product defect: the request matches the final case, and the OTP has 4 digits where [SRS] FR-03 l. 51 says "6 chữ số ngẫu nhiên" and SEC-07 l. 284 "tối thiểu 6 chữ số". Not an `[ASSUMPTION]` value |
| A-011 | `A-011 precondition: OTP user1 resetToken matches ^[0-9]{6}$` | expected '6456' to match /^[0-9]{6}$/ | l. 47 (case starts l. 32; detail l. 94) | Same defect, seen in the setup OTP request (precondition) |
| A-011 | `A-011 body.resetToken matches ^[0-9]{6}$` | expected '9256' to match /^[0-9]{6}$/ | l. 57 (detail l. 99) | Same candidate product defect as A-001 |

The other checks of both cases passed: status 200, `body.message`, the read-back login with `Init123!` (console.log l. 20–21, 30, 55–56, 65).

**Not run:** none of the batch's folder 2 cases.

**Not verified:**

- The `Console line` column of results.md says "not found" for both cases; the lines above were found with `grep -n` in console.log.
- Not verified: whether the OTP length is always 4 – only 3 OTPs were seen in this run.
