# Run evidence: 20261208-1236_dev-pool-a-R5

| Item | Value |
| --- | --- |
| Run by | agent |
| Started / ended | 2026-12-08T12:36:50+07:00 / 2026-12-08T12:36:56+07:00 |
| Hostname | hg |
| Command | see [command.txt](command.txt) |
| Exit code | 1 |

## Files

| File | Size (bytes) |
| --- | ---: |
| [command.txt](command.txt) | 292 |
| [console.log](console.log) | 20443 |
| [environment.txt](environment.txt) | 260 |
| [exit_code.txt](exit_code.txt) | 2 |
| [report.json](report.json) | 980223 |

## Results

Dev run of batch R5 (agent run, not an official run): folder `FR-03 Security` only, no data file, backend started fresh before the run (`kill` of its PID after).

**Counts** (from [results.md](results.md), built from [report.json](report.json)): 9 cases executed, 6 passed, 3 failed, 0 without assertions; 50 requests, 70 assertions, 3 failed (run line of `results.md`). Exit code 1 ([exit_code.txt](exit_code.txt)).

**Failures first** (proposed verdicts; the verdict is the student's):

| Case | First failure | Evidence | Proposed verdict |
| --- | --- | --- | --- |
| A-053 | `A-053 body.resetToken matches ^(?!123456$)[0-9]{6}$`: expected '4208' to match | `console.log` l. 22, 492–495 | Candidate product defect: 4-digit OTP, against [SRS] FR-03 l. 51 "6 chữ số" (same defect as R1–R4). The client value `123456` was not taken over ('4208'), so the mass-assignment part holds |
| A-054 | `A-054 body.resetToken matches ^[0-9]{6}$`: expected '5187' to match | `console.log` l. 48, 497–500 | Candidate product defect: 4-digit OTP (as above). `body.password absent (assumption)` passed |
| A-055 | `A-055 body.resetToken matches ^(?!<OTP of user1>$)[0-9]{6}$ (assumption)`: expected '8131' to match /^(?!1805$)[0-9]{6}$/ | `console.log` l. 93, 96, 502–505 | Candidate product defect: 4-digit OTP. The assumed part (user2's OTP differs from user1's) holds: '8131' differs from '1805'; the test fails on the 6-digit format, which rests on [SRS] FR-03 l. 51, not on the assumption |

**Passed:** A-060, A-061, A-062, A-063, A-064, A-065 (`results.md`). A-065 sent its 10 wrong guesses through the loop (`console.log` l. 336–444) and the 11th as the case (l. 454).

**Not run:** none of the batch's 9 cases.

**Not verified:**

- A-065's guesses are built as (OTP + k) mod 1000000 padded to 6 digits; with the 4-digit OTP '3170' they are 6-digit strings that cannot equal it, so the probe stayed "wrong guesses" but against a 4-digit OTP, not the 6-digit OTP the case assumes – the result rests on the OTP defect being present.
- The random 10^-6 collision of A-053 / A-055 was not met in this run (decision 8: no automatic retry).
