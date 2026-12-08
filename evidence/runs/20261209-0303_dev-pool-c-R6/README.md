# Run evidence: 20261209-0303_dev-pool-c-R6

| Item | Value |
| --- | --- |
| Run by | agent |
| Started / ended | 2026-12-09T03:03:48+07:00 / 2026-12-09T03:03:56+07:00 |
| Hostname | hg |
| Command | see [command.txt](command.txt) |
| Exit code | 1 |

## Files

| File | Size (bytes) |
| --- | ---: |
| [command.txt](command.txt) | 381 |
| [console.log](console.log) | 112788 |
| [environment.txt](environment.txt) | 267 |
| [exit_code.txt](exit_code.txt) | 2 |
| [report.json](report.json) | 6002851 |

## Results

Dev run (agent run, not an official run) of pool C batch R6: `FR-15 Setup` + `FR-15 POST rejections (data-driven)` with `-d postman/data/fr15_post_rejections.json` (29 rows). Per-case table: [results.md](results.md) (`newman_results.py --id-from assertion`).

**Counts**

- 29 iterations, 145 requests, 319 assertions, 55 failed (`console.log` l. 1895–1903; `results.md` run line).
- Cases: 29 executed, 0 passed, 29 failed, 0 without assertions (`results.md` counts line).
- Requests without a case ID (the `FR-15 Setup` requests): 87, 0 failed (`results.md`).
- `FR-15 Setup` ran first in each of the 29 iterations (`console.log` l. 7, 43, 71, 107 …; 29 `FR-15 Setup` and 29 D1 folder headers); 145 `X-Student-Id:` lines for 145 requests.
- Every precondition test passed (body markers resolved; `Authorization` sent as the `auth` column says).

**Failures first** (proposed triage; the verdicts are the student's)

| Case(s) | What failed | `console.log` line | Evidence in `report.json` | Proposed verdict |
| --- | --- | --- | --- | --- |
| C-002..C-006, C-009, C-013, C-014, C-016..C-025, C-034, C-127, C-130 (21 rows) | status 400 (assumption): got 200 `{"message":"Product created","id":<n>}`; read-back: the product with the description sent is in the list | 58/67, 122/131, 187/196, 252/261, 317/326, 386/395, 451/460, 516/525, 580/589, 645/654, 710/719, 775/784, 840/849, 905/914, 970/979, 1035/1044, 1100/1109, 1165/1174, 1230/1239, 1816/1825, 1881/1890 | Stored rows (ids 6–24, 31, 32) hold the invalid values: `name` null / `"12345"` / `""` / `"   "` / 256 characters; `price` 0, -100000, null, `""`, `"abc"`, `1` (from `true`); `category_id` 1003 (not in the list), null, `""`; `imageUrl` `"12345"`, `"1"` (from `true`) | Candidate product defect: the system stores a product that [SRS] FR-15 l. 195–197 / [API] §3.3 l. 94–98 reject (the read-back does not rest on the assumed code). The 200 against the assumed 400 is a specification-gap point on top |
| C-088, C-089, C-090, C-091 (401), C-092 (403) | status: got 200 `Product created`; read-back: the product is stored | 1295/1304, 1360/1369, 1425/1434, 1490/1499, 1555/1564 | No `Authorization` header (C-088), `Bearer not-a-jwt`, forged, expired and user token each create a product (ids 25–29) | Candidate product defect (access control, [SRS] FR-12 l. 177–179, SEC-02, SEC-03), as the DELETE matrix of batch R5 |
| C-115, C-117 | only `no internal detail`: 400 with an HTML `SyntaxError` page and a body-parser stack with absolute paths under `node_modules` | 1621, 1752 | iterations 25 and 27, case request response body | Candidate product defect (internal detail, [OWASP-API] API8); status 400 and read-back pass |
| C-116 | only status 400 (assumption): got 200 `Product created`, id 30 | 1685 | Read-back passes (no product with the description), but the list holds a new row id 30 with every field null | Candidate product defect (a product with none of the required fields is created, [SRS] FR-15 l. 195–197); the status is a specification-gap point |

No failure was triaged as a test defect or an environment failure: no fix round was needed.

**Not run:** none (29 of 29 rows ran).

**Not verified**

- `Not verified: the stored-row values above beyond what the read-back list of report.json shows – no other request was sent.`
