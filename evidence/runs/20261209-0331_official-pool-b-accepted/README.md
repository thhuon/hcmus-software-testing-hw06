# Run evidence: 20261209-0331_official-pool-b-accepted

| Item | Value |
| --- | --- |
| Run by | human |
| Started / ended | 2026-12-09T03:31:53+07:00 / 2026-12-09T03:31:58+07:00 |
| Hostname | hg |
| Command | see [command.txt](command.txt) |
| Exit code | 1 |

## Files

| File | Size (bytes) |
| --- | ---: |
| [command.txt](command.txt) | 496 |
| [console.log](console.log) | 62055 |
| [environment.txt](environment.txt) | 232 |
| [exit_code.txt](exit_code.txt) | 2 |
| [report.html](report.html) | 2110044 |
| [report.json](report.json) | 3112466 |

## Results

**Official run of pool B (accepted)** by the student (`run by: human`, [environment.txt](environment.txt); hostname `hg`, base URL `http://localhost:3000`), started on a fresh backend by `scripts/with_backend.sh` (lock and start lines in the student's terminal screenshot `evidence/x-student-id/pool-b-newman-console-x-student-id.png`). No `ECONNREFUSED` in [console.log](console.log); every request has its `X-Student-Id: 23120046` line. Every case has the same result and the same first failure as the agent's full dev run [`../20261209-0327_dev-pool-b-full-accepted/`](../20261209-0327_dev-pool-b-full-accepted/) (compared on `results.md`).

**Counts** (from [results.md](results.md), built from [report.json](report.json) by the orchestrator): 12 iteration(s), 108 request(s), 216 assertion(s), 20 failed. Cases: 12 executed, 0 passed, 12 failed, 0 without assertions. Exit code 1 ([exit_code.txt](exit_code.txt)). HTML report: [report.html](report.html).

**Failed (12):** B-001, B-002, B-003, B-004, B-005, B-006, B-007, B-014, B-037, B-042, B-044, B-045. **Passed (0):** none. First failures and `console.log` lines: [results.md](results.md). Verdicts (candidate product defect, specification-gap finding, precondition not met) are proposed in `apis/pool-b/04_execution.md` and decided by the student in the triage step.
