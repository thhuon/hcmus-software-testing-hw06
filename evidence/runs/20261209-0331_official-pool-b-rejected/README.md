# Run evidence: 20261209-0331_official-pool-b-rejected

| Item | Value |
| --- | --- |
| Run by | human |
| Started / ended | 2026-12-09T03:31:59+07:00 / 2026-12-09T03:32:03+07:00 |
| Hostname | hg |
| Command | see [command.txt](command.txt) |
| Exit code | 1 |

## Files

| File | Size (bytes) |
| --- | ---: |
| [command.txt](command.txt) | 496 |
| [console.log](console.log) | 45772 |
| [environment.txt](environment.txt) | 232 |
| [exit_code.txt](exit_code.txt) | 2 |
| [report.html](report.html) | 1587630 |
| [report.json](report.json) | 2817374 |

## Results

**Official run of pool B (rejected)** by the student (`run by: human`, [environment.txt](environment.txt); hostname `hg`, base URL `http://localhost:3000`), started on a fresh backend by `scripts/with_backend.sh` (lock and start lines in the student's terminal screenshot `evidence/x-student-id/pool-b-newman-console-x-student-id.png`). No `ECONNREFUSED` in [console.log](console.log); every request has its `X-Student-Id: 23120046` line. Every case has the same result and the same first failure as the agent's full dev run [`../20261209-0327_dev-pool-b-full-rejected/`](../20261209-0327_dev-pool-b-full-rejected/) (compared on `results.md`).

**Counts** (from [results.md](results.md), built from [report.json](report.json) by the orchestrator): 9 iteration(s), 81 request(s), 153 assertion(s), 16 failed. Cases: 9 executed, 0 passed, 9 failed, 0 without assertions. Exit code 1 ([exit_code.txt](exit_code.txt)). HTML report: [report.html](report.html).

**Failed (9):** B-008, B-009, B-010, B-011, B-012, B-013, B-038, B-039, B-040. **Passed (0):** none. First failures and `console.log` lines: [results.md](results.md). Verdicts (candidate product defect, specification-gap finding, precondition not met) are proposed in `apis/pool-b/04_execution.md` and decided by the student in the triage step.
