# Run evidence: 20261209-0248_dev-pool-c-R3

| Item | Value |
| --- | --- |
| Run by | agent |
| Started / ended | 2026-12-09T02:48:09+07:00 / 2026-12-09T02:48:14+07:00 |
| Hostname | hg |
| Command | see [command.txt](command.txt) |
| Exit code | 1 |

## Files

| File | Size (bytes) |
| --- | ---: |
| [command.txt](command.txt) | 383 |
| [console.log](console.log) | 41946 |
| [environment.txt](environment.txt) | 267 |
| [exit_code.txt](exit_code.txt) | 2 |
| [report.json](report.json) | 3305354 |

## Results

Dev run of pool C batch R3 (agent run, not an official run): folders `FR-15 Setup`, `FR-15 Domain – path id and product state`, `FR-15 State transitions`, against a fresh backend started by `scripts/with_backend.sh` (system commit 85af3ba, `http://localhost:3000`). Cases: C-071..C-076, C-081, C-082..C-087.

**Counts**

- From [results.md](results.md): 13 cases executed, 4 passed (C-076, C-082, C-084, C-085), 9 failed, 0 without assertions; 3 requests without a case ID (`Pool C setup …`), 0 failed.
- From [console.log](console.log) l. 691–699 (Newman summary): 1 iteration, 78 requests (0 failed), 101 assertions, 16 failed. Exit code 1 ([exit_code.txt](exit_code.txt)).
- [console.log](console.log): 78 `X-Student-Id: 23120046` lines for 78 requests; `FR-15 Setup` ran first (l. 5–40; then `FR-15 Domain – path id and product state` from l. 41 and `FR-15 State transitions` from l. 372).

**Failures** (first failure; the case's request line and failure line in [console.log](console.log); every case request answered `200`, response bodies in [report.json](report.json)). Verdicts are proposals for the student.

| Case | Failed assertions | Evidence | Proposed verdict |
| --- | --- | --- | --- |
| C-071 | `status 400 (assumption)` (got 200); `read-back: GET /api/products → none body[*].description == "HW06-C C-071 desc <run id>" (assumption)` | `PUT …/api/products/0 [200 OK]` l. 64; failures l. 65, 82 | Status: specification-gap finding (code is an `[ASSUMPTION]`; note 200 is outside the `4xx` class of decision §1.1 Q4). Read-back 2: **case design conflict, `[NEEDS_CONFIRMATION]`**: the only product with that description is the case's own setup product (id 6, name `HW06-C C-071 setup <run id>`, report.json), because `## 0` gives the setup product the default valid body, whose description equals the one the PUT sends. The check fails whatever the system does |
| C-072 | as C-071 (path `1.5`) | l. 106; failures l. 107, 124 | as C-071 (setup product id 7) |
| C-073 | as C-071 (path `abc`) | l. 148; failures l. 149, 166 | as C-071 (setup product id 8) |
| C-074 | `status 404 (assumption)` (got 200); read-back 2 as C-071 | `PUT …/api/products/999999999 [200 OK]` l. 190; failures l. 191, 208 | as C-071 (setup product id 9) |
| C-075 | `status 404 (assumption)` (got 200) | `PUT …/api/products/10 [200 OK]` after the setup delete l. 232; l. 240–241 | Specification-gap finding (assumed code); both read-backs pass (nothing revived or stored) |
| C-081 | `status 404 (assumption)` (got 200) | second `DELETE …/api/products/13 [200 OK]` l. 350–351 | Specification-gap finding (assumed code); read-backs pass |
| C-083 | `status 400 (assumption)` (got 200); read-back `body.name` (`HW06-C C-083 <run id>`, not `… upd1 …`), `body.price` (`'0'`), `body.description` (`HW06-C C-083 desc <run id>`) | `PUT …/api/products/16 [200 OK]` l. 448–449; read-back failures l. 458–460 | **Candidate product defect**: a PUT with `price` 0 was applied, against [SRS] FR-15 l. 196 ("> 0"). The `price` check would also fail on its type: id 16 is even, and `GET /api/products/:id` returns the price as a string for even ids (`code-facts.md`, the same behaviour as batch R2) |
| C-086 | `status 404 (assumption)` (got 200) | `PUT …/api/products/21 [200 OK]` l. 613–614 | Specification-gap finding (assumed code); read-backs pass (the new product, a different id, is untouched) |
| C-087 | `status 404 (assumption)` (got 200) | `DELETE …/api/products/23 [200 OK]` l. 674–675 | Specification-gap finding (assumed code); read-back passes |

**Not run:** none of the 13 cases of the batch was left out. The other pool C folders were not selected (batch scope).

**Not verified**

- `Not verified: id-parity dependence – C-082 passes body.price on id 15 (odd); its result depends on how many products the run created before it (see COLLECTION_DESIGN.md §10.11, R2 row), so another --folder selection may move it to fail.`
- `Not verified: whether a 200 "Product updated" on PUT /api/products/0, 1.5, abc or 999999999 changed any row other than the case's setup product – read-back 1 shows the setup product unchanged and read-back 2 found the description only on the setup product; seed rows were not compared.`
