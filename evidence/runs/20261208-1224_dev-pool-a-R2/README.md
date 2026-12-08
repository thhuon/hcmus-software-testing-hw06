# Run evidence: 20261208-1224_dev-pool-a-R2

| Item | Value |
| --- | --- |
| Run by | agent |
| Started / ended | 2026-12-08T12:24:53+07:00 / 2026-12-08T12:24:58+07:00 |
| Hostname | hg |
| Command | see [command.txt](command.txt) |
| Exit code | 1 |

## Files

| File | Size (bytes) |
| --- | ---: |
| [command.txt](command.txt) | 311 |
| [console.log](console.log) | 15617 |
| [environment.txt](environment.txt) | 260 |
| [exit_code.txt](exit_code.txt) | 2 |
| [report.json](report.json) | 690546 |

## Results

Dev run of batch R2 (agent run, not an official run): folder `FR-03 Domain – reset-password` only, no data file. Per-case table: [results.md](results.md) (made by `newman_results.py` from `report.json`).

### Counts

- Cases: 7 executed, 5 passed, 2 failed, 0 without assertions ([results.md](results.md), counts line).
- Requests: 31 executed, 0 failed; assertions: 44 executed, 5 failed ([console.log](console.log) l. 274–286, Newman summary; [results.md](results.md), run line).
- Exit code 1 ([exit_code.txt](exit_code.txt)): assertions failed.

### Failures first (verdicts proposed by the agent; the verdict is the student's)

| Case | Failed assertion (first message) | Raw output | Proposed verdict |
| --- | --- | --- | --- |
| A-023 | `A-023 status 400 (assumption)`: expected 400, got 200 | [console.log](console.log) l. 114–120, l. 295–298 | Candidate product defect, with a specification-gap part. The request matches the final case: body `"resetToken": 3545` as a JSON number (`report.json`, execution `A-023 reset with resetToken as a JSON number`). The status 400 rests on an `[ASSUMPTION]` (spec-gap finding), but the system also accepted the number and changed the password, which breaks the decided rule "every field is required and a string" (`02_audit.md` §2, assumption 13 accepted by the student) |
| A-023 | `A-023 read-back: POST /api/login → body.token exists`: login with `Init123!` answered 401, no `token` | [console.log](console.log) l. 124–130, l. 300–303 | Same finding: the password was changed by the wrong-type reset ([SRS] FR-03 l. 58, 60) |
| A-041 | `A-041 precondition: reset NewPa1! rejected (4xx)`: expected 4xx, got 200 | [console.log](console.log) l. 207–213, l. 305–308 | Precondition not met because of a candidate product defect: the setup reset with the 7-character `NewPa1!` (as written in the case's Preconditions) was accepted, against "Tối thiểu 8 ký tự" ([SRS] FR-01 l. 34 via FR-03 l. 58). The same class is case A-033 (data-driven folder 11, not in this batch) |
| A-041 | `A-041 status 2xx`: got 400 | [console.log](console.log) l. 215–221, l. 310–313 | Consequence of the failed precondition: the OTP was used by the accepted setup reset, so the case's own reset was refused. Not a result of A-041's own class |
| A-041 | `A-041 read-back: POST /api/login → body.token exists`: login with `NewPass1!` answered 401 | [console.log](console.log) l. 223–229, l. 315–318 | Consequence of the failed precondition (the password is `NewPa1!`) |

No test defect found: every request body in `report.json` matches the final case (per-case e-mails per `COLLECTION_DESIGN.md` §4.1 option a). No fix round was made.

### Other observations (not failures of this batch)

- Every step-1 call returned a 4-digit `resetToken` (for example `"8780"`, `"3545"`, `"3711"` in `report.json`). The setup precondition checks only status 200 and the presence of `resetToken` (`COLLECTION_DESIGN.md` §6, student 08/12/2026), so this does not fail this batch. It is the candidate product defect of step 1 already seen in batch R1 (`evidence/runs/20261208-1222_dev-pool-a-R1-folder2-rerun/`).
- The setup retries ran once each and did not loop: A-020 user2 OTP not equal to user1's (console.log l. 73), A-023 OTP not starting with `0` (console.log l. 111).

**Not run:** A-043 (not automated, `COLLECTION_DESIGN.md` §8). All 7 automated cases of the folder ran.

### Not verified

- `Not verified: the retry loops of A-020 (second user2 OTP) and A-023 (new OTP while it starts with 0) – no retry was triggered in this run.`
- `Not verified: A-041's own class (an OTP sent before only in a rejected call stays valid) – its precondition was not met, so the case request did not test it.`
