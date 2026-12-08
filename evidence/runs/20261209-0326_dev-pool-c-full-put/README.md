# Run evidence: 20261209-0326_dev-pool-c-full-put

| Item | Value |
| --- | --- |
| Run by | agent |
| Started / ended | 2026-12-09T03:26:55+07:00 / 2026-12-09T03:27:04+07:00 |
| Hostname | hg |
| Command | see [command.txt](command.txt) |
| Exit code | 1 |

## Files

| File | Size (bytes) |
| --- | ---: |
| [command.txt](command.txt) | 484 |
| [console.log](console.log) | 121446 |
| [environment.txt](environment.txt) | 293 |
| [exit_code.txt](exit_code.txt) | 2 |
| [report.html](report.html) | 3950113 |
| [report.json](report.json) | 4769315 |

## Results

Full dev run of pool C, data folder D2 (`FR-15 Setup` + `FR-15 PUT rejections (data-driven)`, `-d postman/data/fr15_put_rejections.json`). Run by the agent on a fresh backend through `scripts/with_backend.sh`; not an official run.

**Counts** ([results.md](results.md), from [report.json](report.json), `--id-from assertion`): 27 iterations, 189 requests, 351 assertions, 52 failed. Cases (rows): 27 executed, 0 passed, 27 failed, 0 without assertions. 81 requests without a case ID, 0 failed. `console.log`: 189 `X-Student-Id` lines for 189 requests.

**Failures:**

- C-037..C-040, C-043, C-047, C-048, C-050..C-057, C-060, C-064, C-121, C-123, C-128: status 400 (assumption), got 200; 2 of 7 fail (status and the by-id read-back: the setup product was changed). Candidate product defects, as R7.
- C-093..C-096 (401) and C-097 (403): got 200 and the product is renamed; 2 of 7 fail. Candidate product defects (access control), as R7.
- C-120, C-122: 400 with an HTML `SyntaxError` stack: only `no internal detail` fails (1 / 7). Candidate product defect (internal detail), as R7.

**Compared with the batch dev run** R7 (`postman/COLLECTION_DESIGN.md` §10.11): same result for every row (27 failed); same request count (189). No request of this folder was changed in this step.

**Not run:** nothing of this folder.

**Not verified:** `Not verified: the stored values of each row – only the results.md rows were read for this summary.`
