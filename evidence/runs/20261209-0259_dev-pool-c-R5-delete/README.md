# Run evidence: 20261209-0259_dev-pool-c-R5-delete

| Item | Value |
| --- | --- |
| Run by | agent |
| Started / ended | 2026-12-09T02:59:12+07:00 / 2026-12-09T02:59:17+07:00 |
| Hostname | hg |
| Command | see [command.txt](command.txt) |
| Exit code | 1 |

## Files

| File | Size (bytes) |
| --- | ---: |
| [command.txt](command.txt) | 392 |
| [console.log](console.log) | 38771 |
| [environment.txt](environment.txt) | 267 |
| [exit_code.txt](exit_code.txt) | 2 |
| [report.json](report.json) | 2414986 |

## Results

Dev run of pool C batch R5 (data folder `FR-15 DELETE rejections (data-driven)` with `FR-15 Setup`, `-d postman/data/fr15_delete_rejections.json`, 9 iterations), run by the agent; not an official run. Results by case ID from the assertion names (`newman_results.py --id-from assertion`).

**Counts** ([results.md](results.md), from [report.json](report.json); Newman summary in [console.log](console.log)):

- 9 cases (data rows) executed, 0 passed, 9 failed, 0 without assertions.
- 9 iterations, 63 requests (0 failed requests), 108 assertions, 14 failed. Exit code 1 ([exit_code.txt](exit_code.txt)).
- 27 setup requests without a case ID (`Pool C setup …`, 3 per iteration), 0 failed. `FR-15 Setup` ran first in every iteration (`console.log` l. 7, 84, 161, …); 63 `X-Student-Id:` lines for 63 requests.
- Every row's precondition tests pass, including `precondition: Authorization sent as the auth column says` (l. 69, 377, …): the credential sent is the one of the row (in `report.json`: none for C-098, `not-a-jwt` for C-099, the user payload with `role` `admin` and the user signature for C-100, the admin payload with an `exp` in the past for C-101, the user token for C-102).

**Failures** (proposed triage; the verdict is the student's):

| Case | Failed tests | Where | Proposed triage |
| --- | --- | --- | --- |
| C-098 (no token) | status 401 (got 200, `{"message":"Product deleted"}`); read-back: the setup product is gone (`[]`) | `console.log` l. 373–388 | **Candidate product defect**: a DELETE with no `Authorization` header deletes the product ([SRS] FR-12 l. 177–178; SEC-02 l. 279). The read-back failure does not rest on the assumed status |
| C-099 (malformed token) | status 401 (got 200); read-back: product gone | l. 450–465 | **Candidate product defect**, as C-098 |
| C-100 (forged token) | status 401 (got 200); read-back: product gone | l. 527–542 | **Candidate product defect**, as C-098 (SEC-03 l. 280) |
| C-101 (expired admin token) | status 401 (got 200); read-back: product gone | l. 604–619 | **Candidate product defect**, as C-098 |
| C-102 (non-admin token) | status 403 (got 200); read-back: product gone | l. 681–696 | **Candidate product defect**: a user without `role = 'admin'` deletes a product ([SRS] FR-12 l. 179; SEC-03 l. 280) |
| C-077 (path id `0`) | status 400 (got 200, `{"message":"Product deleted"}`) | l. 65–70 | Specification-gap finding: only the assumed status fails; `no internal detail` and the read-back (setup product still found, l. 80) pass |
| C-078 (path id `1.5`) | status 400 (got 200) | l. 142–147 | Specification-gap finding, as C-077 |
| C-079 (path id `abc`) | status 400 (got 200) | l. 219–224 | Specification-gap finding, as C-077 |
| C-080 (id `999999999`) | status 404 (got 200) | l. 296–301 | Specification-gap finding, as C-077 |

**Not run:** nothing; every row ran its four requests.

**Not verified:**

- `Not verified: whether the DELETE route checks a token at all – the code was not opened (brief of this batch); the evidence is the read-back of each row.`
- `Not verified: the official run – this is an agent dev run.`
