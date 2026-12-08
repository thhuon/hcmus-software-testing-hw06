# Run evidence: 20261209-0337_official-pool-c-delete

| Item | Value |
| --- | --- |
| Run by | human |
| Started / ended | 2026-12-09T03:37:48+07:00 / 2026-12-09T03:37:53+07:00 |
| Hostname | hg |
| Command | see [command.txt](command.txt) |
| Exit code | 1 |

## Files

| File | Size (bytes) |
| --- | ---: |
| [command.txt](command.txt) | 496 |
| [console.log](console.log) | 39221 |
| [environment.txt](environment.txt) | 232 |
| [exit_code.txt](exit_code.txt) | 2 |
| [report.html](report.html) | 1263221 |
| [report.json](report.json) | 2455496 |

## Results

**Official run of pool C (delete)** by the student (`run by: human`, [environment.txt](environment.txt); hostname `hg`, base URL `http://localhost:3000`), started on a fresh backend by `scripts/with_backend.sh` (lock and start lines in the student's terminal screenshot `evidence/x-student-id/pool-c-newman-console-x-student-id.png`). No `ECONNREFUSED` in [console.log](console.log); every request has its `X-Student-Id: 23120046` line. Every case has the same result and the same first failure as the agent's full dev run [`../20261209-0327_dev-pool-c-full-delete/`](../20261209-0327_dev-pool-c-full-delete/) (compared on `results.md`).

**Counts** (from [results.md](results.md), built from [report.json](report.json) by the orchestrator): 9 iteration(s), 63 request(s), 108 assertion(s), 14 failed. Cases: 9 executed, 0 passed, 9 failed, 0 without assertions. Exit code 1 ([exit_code.txt](exit_code.txt)). HTML report: [report.html](report.html).

**Failed (9):** C-077, C-078, C-079, C-080, C-098, C-099, C-100, C-101, C-102. **Passed (0):** none. First failures and `console.log` lines: [results.md](results.md). Verdicts (candidate product defect, specification-gap finding) are proposed in `apis/pool-c/04_execution.md` and decided by the student in the triage step.
