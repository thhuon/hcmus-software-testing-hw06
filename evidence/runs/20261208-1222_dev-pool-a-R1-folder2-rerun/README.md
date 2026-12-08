# Run evidence: 20261208-1222_dev-pool-a-R1-folder2-rerun

| Item | Value |
| --- | --- |
| Run by | agent |
| Started / ended | 2026-12-08T12:22:08+07:00 / 2026-12-08T12:22:13+07:00 |
| Hostname | hg |
| Command | see [command.txt](command.txt) |
| Exit code | 1 |

## Files

| File | Size (bytes) |
| --- | ---: |
| [command.txt](command.txt) | 326 |
| [console.log](console.log) | 6453 |
| [environment.txt](environment.txt) | 296 |
| [exit_code.txt](exit_code.txt) | 2 |
| [report.json](report.json) | 127657 |

## Results

Dev rerun (agent run) of folder `FR-03 Domain – forgot-password` after the change of the OTP setup precondition (commit afbff7a) and the fix of the console line lookup (commit 6c083ff).

| Counts (from `results.md`) | |
| --- | --- |
| Cases executed | 2, exit code 1 |
| Passed | 0 |
| Failed | 2: A-001, A-011 |

Failures first:

| Case | First failure | Where to read |
| --- | --- | --- |
| A-001 | `body.resetToken matches ^[0-9]{6}$`: received `'3529'` | `console.log` from l. 6 |
| A-011 | `body.resetToken matches ^[0-9]{6}$`: received `'7978'`; its setup precondition now passes | `console.log` from l. 32 |

Compared with the first run (`20261208-1137_dev-pool-a-R1-folder2/`): the 4-digit OTP is seen again, and A-011 no longer fails at its setup. Not run: none. Not verified: none.
