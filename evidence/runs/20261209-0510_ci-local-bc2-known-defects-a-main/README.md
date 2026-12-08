# Run evidence: 20261209-0510_ci-local-bc2-known-defects-a-main

| Item | Value |
| --- | --- |
| Run by | agent |
| Started / ended | 2026-12-09T05:10:44+07:00 / 2026-12-09T05:11:25+07:00 |
| Hostname | hg |
| Command | see [command.txt](command.txt) |
| Exit code | 1 |

## Files

| File | Size (bytes) |
| --- | ---: |
| [command.txt](command.txt) | 710 |
| [console.log](console.log) | 54114 |
| [environment.txt](environment.txt) | 317 |
| [exit_code.txt](exit_code.txt) | 2 |
| [report.html](report.html) | 1103157 |
| [report.json](report.json) | 3028104 |

## Results

**Purpose:** local copy of the CI job (`.github/workflows/api-tests.yml`, step named in [environment.txt](environment.txt)) after the student's decision (a) of 09/12/2026: the 8 pool C cases that read `body.price` by id are listed under known defects (178 IDs). The 20 calls ran in the workflow's order on one backend started once by `scripts/with_backend.sh` (fresh seed before the first call only), as the job does.

**Counts** (from [results.md](results.md), built from [report.json](report.json) with `--id-from assertion`): 14 executed, 0 passed, 14 failed, 0 without assertions. Newman: 1 iteration(s), 53 request(s), 92 assertion(s), 20 failed. Exit code 1 ([exit_code.txt](exit_code.txt)).

**Failures:**

| Case | First failure | `console.log` line |
| --- | --- | ---: |
| A-001 | A-001 body.resetToken matches ^[0-9]{6}$: expected '5152' to match /^[0-9]{6}$/ | 12 |
| A-011 | A-011 body.resetToken matches ^[0-9]{6}$: expected '4361' to match /^[0-9]{6}$/ | 38 |
| A-023 | A-023 status 400 (assumption): expected response to have status code 400 but got 200 | 144 |
| A-041 | A-041 precondition: reset NewPa1! rejected (4xx): expected 200 to be within 400..499 | 231 |
| A-045 | A-045 body.resetToken matches ^[0-9]{6}$: expected '8678' to match /^[0-9]{6}$/ | 343 |
| A-053 | A-053 body.resetToken matches ^(?!123456$)[0-9]{6}$: expected '1131' to match /^(?!123456$)[0-9]{6}$/ | 604 |
| A-054 | A-054 body.resetToken matches ^[0-9]{6}$: expected '9488' to match /^[0-9]{6}$/ | 630 |
| A-055 | A-055 body.resetToken matches ^[0-9]{6}$: expected '9466' to match /^[0-9]{6}$/ | 657 |
| A-066 | A-066 schema: POST /api/forgot-password success response ([API] §1.3 l. 42): expected data to satisfy schema but found following errors:  data.resetToken should match pattern "^[0-9]{6}$" | 916 |
| A-067 | A-067 body.resetToken matches ^[0-9]{6}$: expected '5686' to match /^[0-9]{6}$/ | 945 |
| A-071 | A-071 status 400 (assumption): expected response to have status code 400 but got 404 | 1028 |
| A-072 | A-072 body.message exists: message key in the body: expected false to equal true | 1047 |
| A-073 | A-073 read-back: POST /api/login → body.token exists: token key in the login body: expected false to equal true | 1111 |
| A-075 | A-075 status 400 (assumption): expected response to have status code 400 but got 500 | 1189 |

**Passed:** none.

**Not run (skipped by the collection, as designed):** 20 cases of the other group, 100 `'skip', <ID>, 'known-defects'` lines in [console.log](console.log): A-012, A-020, A-034, A-040, A-042, A-044, A-046, A-047, A-048, A-049, A-050, A-060, A-061, A-062, A-063, A-064, A-065, A-068, A-070, A-074.

**Group check:** every executed case is in `knownDefectCases`.

**Not verified:** the same run on the GitHub runner: it runs only after the orchestrator pushes.
