# Run evidence: 20261209-0326_dev-pool-c-full-main

| Item | Value |
| --- | --- |
| Run by | agent |
| Started / ended | 2026-12-09T03:26:23+07:00 / 2026-12-09T03:26:33+07:00 |
| Hostname | hg |
| Command | see [command.txt](command.txt) |
| Exit code | 1 |

## Files

| File | Size (bytes) |
| --- | ---: |
| [command.txt](command.txt) | 417 |
| [console.log](console.log) | 116051 |
| [environment.txt](environment.txt) | 294 |
| [exit_code.txt](exit_code.txt) | 2 |
| [report.html](report.html) | 4850211 |
| [report.json](report.json) | 8266952 |

## Results

Full dev run of pool C, main folders (`FR-15 Setup` + `FR-15 Main`), after the request-review change of C-071..C-074 (the full-list `read-back 2` now checks `none body[*].name == "HW06-C <ID> <run id>"`). Run by the agent on a fresh backend through `scripts/with_backend.sh`; not an official run.

**Counts** ([results.md](results.md), from [report.json](report.json)): 1 iteration, 239 requests, 387 assertions, 31 failed. Cases: 63 executed, 39 passed, 24 failed, 0 without assertions. 3 requests without a case ID (`Pool C setup …`), 0 failed. `console.log`: 239 `X-Student-Id` lines for 239 requests; `FR-15 Setup` runs first (l. 5).

**Failures** (first failure from `results.md`; `console.log` line where the case starts). Every one is the same as in its batch dev run (`postman/COLLECTION_DESIGN.md` §10.11); proposed triage, the verdict is the student's:

| Case(s) | First failure | console.log | Proposed triage |
| --- | --- | ---: | --- |
| C-029, C-129 | status 400 (assumption): got 200, description of the wrong type stored | 242, 1794 | candidate product defect or specification-gap finding (as R1, R4) |
| C-042, C-045, C-046, C-058, C-061, C-063 | `body.price == <n> (assumption)`: `'100000'` / `'1'` (string) against the number | 458, 534, 579, 653, 726, 800 | candidate product defect; setup ids 26, 28, 30, 32, 34, 36 are even (`report.json`), the passing price-by-id cases have odd ids (23, 25, 27, 31, 33, 35, 37), the same split as R2 |
| C-071, C-072, C-073 | status 400 (assumption): got 200 | 883, 925, 967 | specification-gap finding; the new `read-back 2` test passes (l. 923, 965, 1007): the name sent is in no item of the full list |
| C-074 | status 404 (assumption): got 200 | 1009 | specification-gap finding; the new `read-back 2` test passes (l. 1049) |
| C-075, C-081, C-086, C-087 | status 404 (assumption): got 200 | 1051, 1153, 1416, 1477 | specification-gap finding (as R3) |
| C-083 | status 400 (assumption): got 200; read-back shows price `'0'` and the C-083 name / description of the refused PUT | 1259 (failures l. 1299–1301) | candidate product defect (as R3) |
| C-118 | status 400 (assumption): got 200 | 1684 | candidate product defect (as R4) |
| C-119, C-124 | status 400 (assumption): got 500 with an HTML stack (`no internal detail` fails too) | 1693, 1710 | candidate product defect (internal detail) and specification-gap point (as R4) |
| C-133 | status 404 (assumption): got 200 | 1848 | specification-gap finding (as R4) |
| C-105 | `body.price == 100000 (assumption)` in `C-105 read-back 1` (id 74, even); `read-back 2` (id 75, odd) passes | 1954 (failure l. 2003) | candidate product defect, as R5 (id 10 failed, 11 passed) |
| C-113, C-114 | status 400 (assumption): got 200, nothing else changed | 2048, 2115 | specification-gap finding (as R5) |

**Compared with the batch dev runs** (§10.11 R2, R3, R4, R5-injection): every case has the same result (pass or fail) as in its batch. The only change inside a case: C-071..C-074 now fail 1 of 6 assertions (the status) instead of also failing the full-list read-back, because the test now checks the name sent (decision of 09/12/2026, `apis/pool-c/02_audit.md` §2, last row). The id parity of the price-by-id cases is the same as in the batches for every case (C-082 odd 47, C-083 even 48, C-105 even 74 / odd 75).

**Not run:** C-066..C-070 (not automated, `[NEEDS_CONFIRMATION]` §1.1 Q6); the data-driven rows (their own runs).

**Not verified:** `Not verified: whether PUT /api/products/1.5 (C-072) or /0 changed a product other than the case's – only seed id 1's price (30000000) was looked at in the full list of read-back 2 (report.json); the other columns of the other rows were not compared.`
