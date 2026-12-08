# Run evidence: 20261209-0337_official-pool-c-post

| Item | Value |
| --- | --- |
| Run by | human |
| Started / ended | 2026-12-09T03:37:32+07:00 / 2026-12-09T03:37:38+07:00 |
| Hostname | hg |
| Command | see [command.txt](command.txt) |
| Exit code | 1 |

## Files

| File | Size (bytes) |
| --- | ---: |
| [command.txt](command.txt) | 488 |
| [console.log](console.log) | 114468 |
| [environment.txt](environment.txt) | 232 |
| [exit_code.txt](exit_code.txt) | 2 |
| [report.html](report.html) | 3278508 |
| [report.json](report.json) | 6032780 |

## Results

**Official run of pool C (post)** by the student (`run by: human`, [environment.txt](environment.txt); hostname `hg`, base URL `http://localhost:3000`), started on a fresh backend by `scripts/with_backend.sh` (lock and start lines in the student's terminal screenshot `evidence/x-student-id/pool-c-newman-console-x-student-id.png`). No `ECONNREFUSED` in [console.log](console.log); every request has its `X-Student-Id: 23120046` line. Every case has the same result and the same first failure as the agent's full dev run [`../20261209-0326_dev-pool-c-full-post/`](../20261209-0326_dev-pool-c-full-post/) (compared on `results.md`).

**Counts** (from [results.md](results.md), built from [report.json](report.json) by the orchestrator): 29 iteration(s), 145 request(s), 319 assertion(s), 55 failed. Cases: 29 executed, 0 passed, 29 failed, 0 without assertions. Exit code 1 ([exit_code.txt](exit_code.txt)). HTML report: [report.html](report.html).

**Failed (29):** C-002, C-003, C-004, C-005, C-006, C-009, C-013, C-014, C-016, C-017, C-018, C-019, C-020, C-021, C-022, C-023, C-024, C-025, C-034, C-088, C-089, C-090, C-091, C-092, C-115, C-116, C-117, C-127, C-130. **Passed (0):** none. First failures and `console.log` lines: [results.md](results.md). Verdicts (candidate product defect, specification-gap finding) are proposed in `apis/pool-c/04_execution.md` and decided by the student in the triage step.
