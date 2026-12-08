# Run evidence: 20261209-0308_dev-pool-c-R7

| Item | Value |
| --- | --- |
| Run by | agent |
| Started / ended | 2026-12-09T03:08:01+07:00 / 2026-12-09T03:08:09+07:00 |
| Hostname | hg |
| Command | see [command.txt](command.txt) |
| Exit code | 1 |

## Files

| File | Size (bytes) |
| --- | ---: |
| [command.txt](command.txt) | 379 |
| [console.log](console.log) | 121448 |
| [environment.txt](environment.txt) | 267 |
| [exit_code.txt](exit_code.txt) | 2 |
| [report.json](report.json) | 4754467 |

## Results

Dev run (agent run, not an official run) of pool C batch R7: `FR-15 Setup` + `FR-15 PUT rejections (data-driven)`, 27 iterations with `-d postman/data/fr15_put_rejections.json`. Results file: [results.md](results.md) (`newman_results.py --id-from assertion`).

**Counts** (from `results.md`, built from `report.json`):

- 27 iterations, 189 requests, 351 assertions, 52 failed (run line of `results.md`).
- Cases: 27 executed, 0 passed, 27 failed, 0 without assertions.
- Requests without a case ID (the `Pool C setup …` requests of `FR-15 Setup`, once per iteration): 81, 0 failed.
- `console.log`: 189 `X-Student-Id: 23120046` lines for 189 requests; `FR-15 Setup` runs first in every iteration (l. 7, 88, 170 …); exit code 1 (`exit_code.txt`).

**Failures** (proposed triage; the verdict is the student's). Every request and assertion matches the final case; no test defect was found.

| Cases | First failure (`results.md`) | Other failure | Evidence | Proposed verdict |
| --- | --- | --- | --- | --- |
| C-037..C-040, C-043, C-047, C-048, C-050..C-057, C-060, C-064, C-128 (18 body rows) | `status 400 (assumption)`: got 200 `{"message":"Product updated"}` | `read-back … body.name == "HW06-C <ID> setup <run id>" (assumption)`: the invalid values were stored (for example C-037 `name` `null`, C-047 `price` 0, C-052 `price` `"abc"`, C-054 `category_id` not in the list, C-128 `category_id` `true`) | `console.log` l. 75 / 84 (C-037), 157 / 166, 239 / 248, 321 / 330, 407 / 416, 489 / 498, 571 / 580, 653 / 662, 735 / 744, 817 / 826, 899 / 908, 981 / 990, 1063 / 1072, 1145 / 1154, 1227 / 1236, 1309 / 1318, 1391 / 1400, 2209 / 2218 (C-128); read-back bodies in `report.json` | Candidate product defect: a refused PUT is applied ([SRS] FR-15 l. 195–197; decision §1.1 Q21), as the POST rows of batch R6. The 200 against the assumed 400 alone would be a specification-gap point |
| C-093, C-094, C-095, C-096 (no, malformed, forged, expired token), C-097 (user token) | `status 401 (assumption)` / `status 403 (assumption)`: got 200 `Product updated` | read-back: the product was renamed to the name sent | `console.log` l. 1473 / 1482, 1555 / 1564, 1637 / 1646, 1719 / 1728, 1801 / 1810 | Candidate product defect (access control: [SRS] FR-12 l. 177–179, SEC-02, SEC-03), as the POST and DELETE matrices of R5 / R6 |
| C-120 (invalid JSON), C-122 (double-encoded string) | `no internal detail`: 400 with an HTML `SyntaxError` page, stack frames and absolute paths under `node_modules/body-parser` | none: status 400 and the read-back (setup name kept) pass | `console.log` l. 1884, 2049, 2462–2465, 2477; response bodies in `report.json` | Candidate product defect (internal detail, [OWASP-API] API8), as C-115 / C-117 of R6 |
| C-121 (JSON array), C-123 (no body) | `status 400 (assumption)`: got 200 `Product updated` | read-back: every field of the setup product is now `null` | `console.log` l. 1965 / 1974, 2127 / 2136; read-back bodies in `report.json` | Candidate product defect (the product is wiped; decision §4 C-121..C-123: refused, product unchanged) |

**Not run:** nothing; all 27 rows ran.

**Not verified:**

- `Not verified: the setup product's own stored values before the PUT – the design reads back only body.name, and the read-back runs after the PUT.`
- `Not verified: the HTML report – the dev-run command of the brief writes cli and json only.`

