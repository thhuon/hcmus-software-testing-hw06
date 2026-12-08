# Run evidence: 20261208-1132_prerun-pool-a-2

| Item | Value |
| --- | --- |
| Run by | agent |
| Started / ended | 2026-12-08T11:33:02+07:00 / 2026-12-08T11:33:05+07:00 |
| Hostname | hg |
| Command | see [command.txt](command.txt) |
| Exit code | 0 |

## Files

| File | Size (bytes) |
| --- | ---: |
| [command.txt](command.txt) | 250 |
| [console.log](console.log) | 2799 |
| [environment.txt](environment.txt) | 321 |
| [exit_code.txt](exit_code.txt) | 2 |
| [report.json](report.json) | 20958 |

## Results

Pre-run 2 (agent run), target: the local echo listener, not the system under test.

| Counts (from `results.md`) | |
| --- | --- |
| Probes executed | 1 (P6), exit code 0 |
| Passed | 1 |

P6 shows that `--folder "FR-03 Inner folder"` selects a folder nested in another folder (`console.log` l. 8).
