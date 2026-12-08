# Run evidence: 20261209-0331_official-pool-b-main

| Item | Value |
| --- | --- |
| Run by | human |
| Started / ended | 2026-12-09T03:31:43+07:00 / 2026-12-09T03:31:52+07:00 |
| Hostname | hg |
| Command | see [command.txt](command.txt) |
| Exit code | 1 |

## Files

| File | Size (bytes) |
| --- | ---: |
| [command.txt](command.txt) | 673 |
| [console.log](console.log) | 118213 |
| [environment.txt](environment.txt) | 232 |
| [exit_code.txt](exit_code.txt) | 2 |
| [report.html](report.html) | 4178796 |
| [report.json](report.json) | 7664146 |

## Results

**Official run of pool B (main)** by the student (`run by: human`, [environment.txt](environment.txt); hostname `hg`, base URL `http://localhost:3000`), started on a fresh backend by `scripts/with_backend.sh` (lock and start lines in the student's terminal screenshot `evidence/x-student-id/pool-b-newman-console-x-student-id.png`). No `ECONNREFUSED` in [console.log](console.log); every request has its `X-Student-Id: 23120046` line. Every case has the same result and the same first failure as the agent's full dev run [`../20261209-0326_dev-pool-b-full-main/`](../20261209-0326_dev-pool-b-full-main/) (compared on `results.md`).

**Counts** (from [results.md](results.md), built from [report.json](report.json) by the orchestrator): 1 iteration(s), 215 request(s), 384 assertion(s), 45 failed. Cases: 29 executed, 4 passed, 25 failed, 0 without assertions. Exit code 1 ([exit_code.txt](exit_code.txt)). HTML report: [report.html](report.html).

**Failed (25):** B-015, B-016, B-017, B-018, B-019, B-020, B-021, B-022, B-023, B-024, B-026, B-027, B-028, B-031, B-032, B-033, B-034, B-035, B-036, B-041, B-043, B-046, B-048, B-049, B-050. **Passed (4):** B-025, B-029, B-030, B-047. First failures and `console.log` lines: [results.md](results.md). Verdicts (candidate product defect, specification-gap finding, precondition not met) are proposed in `apis/pool-b/04_execution.md` and decided by the student in the triage step.
