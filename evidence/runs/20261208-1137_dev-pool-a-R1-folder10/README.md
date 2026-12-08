# Run evidence: 20261208-1137_dev-pool-a-R1-folder10

| Item | Value |
| --- | --- |
| Run by | agent |
| Started / ended | 2026-12-08T11:37:15+07:00 / 2026-12-08T11:37:18+07:00 |
| Hostname | hg |
| Command | see [command.txt](command.txt) |
| Exit code | 1 |

## Files

| File | Size (bytes) |
| --- | ---: |
| [command.txt](command.txt) | 381 |
| [console.log](console.log) | 18799 |
| [environment.txt](environment.txt) | 292 |
| [exit_code.txt](exit_code.txt) | 2 |
| [report.json](report.json) | 349508 |

## Results

Dev run of batch R1 (agent run, not an official run): design folder 10 `FR-03 Forgot-password rejections (data-driven)` with `postman/data/fr03_forgot_rejections.json`, 11 rows: A-002..A-010, A-051, A-052. Same backend start as `20261208-1137_dev-pool-a-R1-folder2` (fresh start before that run; stopped by its PID after this one). Per-case table: [results.md](results.md) (made by `newman_results.py --id-from assertion` from [report.json](report.json)).

**Counts** (from [results.md](results.md), counts lines; Newman summary table in [console.log](console.log) l. 249–268):

- Cases: 11 executed, 1 passed (A-010), 10 failed, 0 without assertions.
- Iterations: 11; requests: 22, 0 request errors; assertions: 44, of which 10 failed. Every `precondition: register user1 status 200` passed.

**Failures** (proposed triage; the verdict is the student's):

| Case | Failed test | Message | console.log line | Proposed verdict |
| --- | --- | --- | --- | --- |
| A-003 | `A-003 no internal detail` | internal detail patterns found: expected [ 'stack-frame line', …(3) ] to deeply equal [] | l. 48 (iteration l. 27; detail l. 276) | Candidate product defect ([OWASP-API] API8): the malformed-JSON answer is a `text/html` page with a `SyntaxError` stack trace and absolute paths under `node_modules` (response body in report.json, execution of iteration 2). The status test (`400 (assumption)`) passed |
| A-002 | `A-002 status 400 (assumption)` | expected response to have status code 400 but got 404 | l. 23 (iteration l. 5; detail l. 271) | Specification-gap finding: the expected 400 rests on the `## 0` `[ASSUMPTION]` ([SLIDE] p. 24) |
| A-004 | `A-004 status 400 (assumption)` | expected … 400 but got 404 | l. 68 (iteration l. 50; detail l. 281) | Specification-gap finding, as A-002 |
| A-005 | `A-005 status 400 (assumption)` | expected … 400 but got 404 | l. 90 (iteration l. 72; detail l. 286) | Specification-gap finding, as A-002 |
| A-006 | `A-006 status 400 (assumption)` | expected … 400 but got 404 | l. 112 (iteration l. 94; detail l. 291) | Specification-gap finding, as A-002 |
| A-007 | `A-007 status 400 (assumption)` | expected … 400 but got 404 | l. 134 (iteration l. 116; detail l. 296) | Specification-gap finding, as A-002 |
| A-008 | `A-008 status 400 (assumption)` | expected … 400 but got 404 | l. 156 (iteration l. 138; detail l. 301) | Specification-gap finding, as A-002 |
| A-009 | `A-009 status 400 (assumption)` | expected … 400 but got 404 | l. 179 (iteration l. 160; detail l. 306) | Specification-gap finding, as A-002 |
| A-051 | `A-051 status 400 (assumption)` | expected … 400 but got 404 | l. 223 (iteration l. 205; detail l. 311) | Specification-gap finding, as A-002 |
| A-052 | `A-052 status 400 (assumption)` | expected … 400 but got 404 | l. 245 (iteration l. 227; detail l. 316) | Specification-gap finding, as A-002 |

For the nine status failures, `body.resetToken absent` and `no internal detail` passed (console.log, the two lines after each failure).

**Not run:** none of the 11 rows.

**Not verified:**

- The `Console line` column of results.md says "not found" for every case; the lines above were found with `grep -n` in console.log.
- A-002 sends an empty body with the request's explicit `Content-Type: application/json` header (the one shared request of the data folder, design §5, §6). Whether the case means "no body and no header" is not stated in the case.
