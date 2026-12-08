# Run evidence: 20261209-0337_official-pool-c-main

| Item | Value |
| --- | --- |
| Run by | human |
| Started / ended | 2026-12-09T03:37:22+07:00 / 2026-12-09T03:37:31+07:00 |
| Hostname | hg |
| Command | see [command.txt](command.txt) |
| Exit code | 1 |

## Files

| File | Size (bytes) |
| --- | ---: |
| [command.txt](command.txt) | 417 |
| [console.log](console.log) | 117013 |
| [environment.txt](environment.txt) | 232 |
| [exit_code.txt](exit_code.txt) | 2 |
| [report.html](report.html) | 4850213 |
| [report.json](report.json) | 8281934 |

## Results

**Official run of pool C (main)** by the student (`run by: human`, [environment.txt](environment.txt); hostname `hg`, base URL `http://localhost:3000`), started on a fresh backend by `scripts/with_backend.sh` (lock and start lines in the student's terminal screenshot `evidence/x-student-id/pool-c-newman-console-x-student-id.png`). No `ECONNREFUSED` in [console.log](console.log); every request has its `X-Student-Id: 23120046` line. Every case has the same result and the same first failure as the agent's full dev run [`../20261209-0326_dev-pool-c-full-main/`](../20261209-0326_dev-pool-c-full-main/) (compared on `results.md`).

**Counts** (from [results.md](results.md), built from [report.json](report.json) by the orchestrator): 1 iteration(s), 239 request(s), 387 assertion(s), 31 failed. Cases: 63 executed, 39 passed, 24 failed, 0 without assertions. Exit code 1 ([exit_code.txt](exit_code.txt)). HTML report: [report.html](report.html).

**Failed (24):** C-029, C-042, C-045, C-046, C-058, C-061, C-063, C-071, C-072, C-073, C-074, C-075, C-081, C-083, C-086, C-087, C-118, C-119, C-124, C-129, C-133, C-105, C-113, C-114. **Passed (39):** C-001, C-007, C-008, C-010, C-011, C-012, C-015, C-026, C-027, C-028, C-030, C-031, C-032, C-033, C-035, C-036, C-041, C-044, C-049, C-059, C-062, C-065, C-076, C-082, C-084, C-085, C-107, C-108, C-109, C-110, C-111, C-125, C-126, C-131, C-132, C-103, C-112, C-104, C-106. First failures and `console.log` lines: [results.md](results.md). Verdicts (candidate product defect, specification-gap finding) are proposed in `apis/pool-c/04_execution.md` and decided by the student in the triage step.
