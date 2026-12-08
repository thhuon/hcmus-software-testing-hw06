# Run evidence: 20261209-0244_dev-pool-b-R2

| Item | Value |
| --- | --- |
| Run by | agent |
| Started / ended | 2026-12-09T02:44:04+07:00 / 2026-12-09T02:44:10+07:00 |
| Hostname | hg |
| Command | see [command.txt](command.txt) |
| Exit code | 1 |

## Files

| File | Size (bytes) |
| --- | ---: |
| [command.txt](command.txt) | 431 |
| [console.log](console.log) | 61613 |
| [environment.txt](environment.txt) | 267 |
| [exit_code.txt](exit_code.txt) | 2 |
| [report.json](report.json) | 3720665 |

## Results

Dev run (agent) of pool B, batch R2 (folders `FR-08 State transitions`, `FR-08 Security – auth matrix`) plus the batch R1 folder `FR-08 Domain – cart, owner, default address` rerun with the new `no internal detail` pattern list (brief of R2, item 3). Fresh backend started by `scripts/with_backend.sh` (re-seeded), system commit `85af3ba`, `http://localhost:3000`. Round 1 after the test defect of `../20261209-0243_dev-pool-b-R2/` (B-028 control token).

**Counts** ([results.md](results.md), first and last lines; [report.json](report.json)): 118 requests, 209 assertions, 20 failed; 17 cases executed, 3 passed, 14 failed, 0 without assertions; 3 setup requests without a case ID (`Pool B setup …`), 0 failed. 118 `X-Student-Id` lines in [console.log](console.log) for 118 requests. `FR-08 Setup` ran first (console.log l. 5; then l. 43, 475, 780).

**Failures** (first failure from [results.md](results.md); every failed assertion in console.log l. 1262–1358). Verdicts are proposals for the student's triage; the requests and assertions match the final cases, so none was changed:

| Case | Failed assertions | console.log (case start / failure) | Proposed verdict |
| --- | --- | --- | --- |
| B-015 (R1) | status 400 (assumption): got 200; read-back orders length == 0: got 1 | 44 / 1262, 1267 | Candidate product defect (an order is created from an empty cart); the status alone would be a spec-gap finding. Unchanged from R1 |
| B-016..B-019 (R1) | read-back cart length == 0: got 2, 2, 1, 1 | 93, 167, 241, 306 / 1272–1288 | Candidate product defect: the cart is not emptied after checkout ([SRS] FR-08 l. 108). Unchanged from R1 |
| B-020 (R1) | status 400 (assumption): got 200; read-back orders length == 0: got 1 | 408 / 1292, 1297 | Candidate product defect (checkout without `shipping_address` accepted). Unchanged from R1 |
| B-021 | status 400 (assumption): got 200; orders length == 1: got 2; cart length == 0: got 1 | 476 / 1302, 1307, 1312 | Candidate product defect: the second checkout on the cart the first one should have emptied creates a second order (the cart was not emptied, same root as B-016..B-019) |
| B-022 | precondition: checkout without `shipping_address` refused (4xx): got 200; orders length == 1: got 2; cart length == 0: got 1 | 549 / 1317, 1322, 1327 | Candidate product defect: the setup refusal does not happen (same behaviour as B-020), so the case's precondition is not met; plus the cart not emptied |
| B-023 | cart length == 0: got 2 | 621 / 1332 | Candidate product defect (cart not emptied); both `some total_amount` checks and the 2-order count passed |
| B-024 | cart length == 0: got 1 | 708 / 1337 | Candidate product defect (cart not emptied); the refusal without `Authorization` was 401 and the order checks passed |
| B-026 | status 401 (assumption): got 403 | 840 / 1342 | Specification-gap finding (assumed code; read-backs and `no internal detail` passed) |
| B-027 | status 401 (assumption): got 403 | 899 / 1347 | Specification-gap finding (as B-026) |
| B-028 | status 401 (assumption): got 403 | 965 / 1352 | Specification-gap finding (as B-026); control token accepted (2xx), payload id == buyer id, `exp` in the past (l. 1014–1016) |
| B-031 | read-back cart (admin token) length == 0: got 1 | 1161 / 1357 | Candidate product defect (the admin cart is not emptied; same root as B-016..B-019); the order checks passed |

Passed: B-025 (401, l. 781), B-029 (401, l. 1043), B-030 (401, l. 1102).

**Not run:** the loop branch of B-031 (`B-031 setup admin cart 1 x P1 (only when the total equals an earlier admin order total)`): the fresh admin had no earlier order (console.log l. 1180 `[]`), so `B-031 setup admin cart read` jumped to the checkout, as designed.

**Not verified:** the B-031 loop branch on a used backend (not run, above). B-029's header reaches a Node HTTP server as `Bearer` without the space (`COLLECTION_DESIGN.md` §9.10 P1); B-029 passed, so this does not change a result.

