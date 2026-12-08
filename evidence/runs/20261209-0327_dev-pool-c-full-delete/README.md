# Run evidence: 20261209-0327_dev-pool-c-full-delete

| Item | Value |
| --- | --- |
| Run by | agent |
| Started / ended | 2026-12-09T03:27:15+07:00 / 2026-12-09T03:27:20+07:00 |
| Hostname | hg |
| Command | see [command.txt](command.txt) |
| Exit code | 1 |

## Files

| File | Size (bytes) |
| --- | ---: |
| [command.txt](command.txt) | 496 |
| [console.log](console.log) | 38771 |
| [environment.txt](environment.txt) | 296 |
| [exit_code.txt](exit_code.txt) | 2 |
| [report.html](report.html) | 1263221 |
| [report.json](report.json) | 2455441 |

## Results

Full dev run of pool C, data folder D3 (`FR-15 Setup` + `FR-15 DELETE rejections (data-driven)`, `-d postman/data/fr15_delete_rejections.json`). Run by the agent on a fresh backend through `scripts/with_backend.sh`; not an official run.

**Counts** ([results.md](results.md), from [report.json](report.json), `--id-from assertion`): 9 iterations, 63 requests, 108 assertions, 14 failed. Cases (rows): 9 executed, 0 passed, 9 failed, 0 without assertions. 27 requests without a case ID, 0 failed. `console.log`: 63 `X-Student-Id` lines for 63 requests.

**Failures:**

- C-077, C-078, C-079 (400) and C-080 (404): got 200; only the status fails (1 / 6), the setup product is still found. Specification-gap findings, as R5.
- C-098..C-101 (401) and C-102 (403): got 200 and the product is deleted (the read-back fails too, 2 / 6). Candidate product defects (access control, [SRS] FR-12, SEC-02, SEC-03), as R5.

**Compared with the batch dev run** R5-delete (`postman/COLLECTION_DESIGN.md` §10.11): same result for every row (9 failed); same request count (63). No request of this folder was changed in this step.

**Not run:** nothing of this folder.

**Not verified:** `Not verified: whether a DELETE on 0, 1.5 or abc removed another product – the D3 rows have no full-list read-back (postman/REQUEST_REVIEW.md Pool C finding 5).`
