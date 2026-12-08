# Run evidence: 20261209-0337_official-pool-c-put

| Item | Value |
| --- | --- |
| Run by | human |
| Started / ended | 2026-12-09T03:37:39+07:00 / 2026-12-09T03:37:47+07:00 |
| Hostname | hg |
| Command | see [command.txt](command.txt) |
| Exit code | 1 |

## Files

| File | Size (bytes) |
| --- | ---: |
| [command.txt](command.txt) | 484 |
| [console.log](console.log) | 123036 |
| [environment.txt](environment.txt) | 232 |
| [exit_code.txt](exit_code.txt) | 2 |
| [report.html](report.html) | 3950113 |
| [report.json](report.json) | 4769363 |

## Results

**Official run of pool C (put)** by the student (`run by: human`, [environment.txt](environment.txt); hostname `hg`, base URL `http://localhost:3000`), started on a fresh backend by `scripts/with_backend.sh` (lock and start lines in the student's terminal screenshot `evidence/x-student-id/pool-c-newman-console-x-student-id.png`). No `ECONNREFUSED` in [console.log](console.log); every request has its `X-Student-Id: 23120046` line. Every case has the same result and the same first failure as the agent's full dev run [`../20261209-0326_dev-pool-c-full-put/`](../20261209-0326_dev-pool-c-full-put/) (compared on `results.md`).

**Counts** (from [results.md](results.md), built from [report.json](report.json) by the orchestrator): 27 iteration(s), 189 request(s), 351 assertion(s), 52 failed. Cases: 27 executed, 0 passed, 27 failed, 0 without assertions. Exit code 1 ([exit_code.txt](exit_code.txt)). HTML report: [report.html](report.html).

**Failed (27):** C-037, C-038, C-039, C-040, C-043, C-047, C-048, C-050, C-051, C-052, C-053, C-054, C-055, C-056, C-057, C-060, C-064, C-093, C-094, C-095, C-096, C-097, C-120, C-121, C-122, C-123, C-128. **Passed (0):** none. First failures and `console.log` lines: [results.md](results.md). Verdicts (candidate product defect, specification-gap finding) are proposed in `apis/pool-c/04_execution.md` and decided by the student in the triage step.
