# Run evidence: 20261209-0258_dev-pool-c-R5-injection

| Item | Value |
| --- | --- |
| Run by | agent |
| Started / ended | 2026-12-09T02:58:51+07:00 / 2026-12-09T02:58:55+07:00 |
| Hostname | hg |
| Command | see [command.txt](command.txt) |
| Exit code | 1 |

## Files

| File | Size (bytes) |
| --- | ---: |
| [command.txt](command.txt) | 350 |
| [console.log](console.log) | 17102 |
| [environment.txt](environment.txt) | 267 |
| [exit_code.txt](exit_code.txt) | 2 |
| [report.json](report.json) | 2126355 |

## Results

Dev run of pool C batch R5 (folder `FR-15 Security – injection (last)` with `FR-15 Setup`), run by the agent; not an official run.

**Counts** ([results.md](results.md), from [report.json](report.json); Newman summary in [console.log](console.log) l. 326–338; failures l. 347–360):

- 7 cases executed, 4 passed (C-103, C-112, C-104, C-106), 3 failed (C-105, C-113, C-114), 0 without assertions.
- 36 requests (0 failed requests), 47 assertions, 3 failed. Exit code 1 ([exit_code.txt](exit_code.txt)).
- 3 setup requests without a case ID (`Pool C setup …`), 0 failed. `FR-15 Setup` ran first (`console.log` l. 5–43); 36 `X-Student-Id:` lines for 36 requests.

**Failures** (proposed triage; the verdict is the student's):

| Case | First failure | Where | Proposed triage |
| --- | --- | --- | --- |
| C-105 | `read-back: GET /api/products/:id → body.price == 100000 (assumption)`: expected `'100000'` to deeply equal `100000` | `console.log` l. 154–161 (read-back 1, `GET /api/products/10`); read-back 2 l. 163–170 | Candidate product defect: the PUT itself and the name read-back pass; the edited product has an even id (10) and its price comes back as a string, as in batch R2 (`code-facts.md`, row `GET /api/products/:id`, `server.js` l. 163). Read-back 2 (id 11, the second product) passes both name and price: the injection did not reprice other products. Request and assertion match the final case |
| C-113 | `status 400 (assumption)`: got `200` (`{"message":"Product updated"}`, `report.json`) | `console.log` l. 240–247 | Specification-gap finding: only the assumed status fails. `no internal detail` passes, both setup products are read back unchanged and no product has the name sent (read-back 1–3, l. 249–271). 200 is not even a 4xx (decision §1.1 Q4) |
| C-114 | `status 400 (assumption)`: got `200` (`{"message":"Product deleted"}`, `report.json`) | `console.log` l. 298–305 | Specification-gap finding: only the assumed status fails. `no internal detail` passes and both setup products are still found (read-back 1–2, l. 307–323). The success message for a call that deleted nothing is for the student to judge |

**Not run:** nothing; every request of the folder ran.

**Not verified:**

- `Not verified: why the backend answers 200 for the path "<id> OR 1=1" – the code was not opened (brief of this batch); the read-backs show no product changed or deleted.`
- `Not verified: the official run – this is an agent dev run; the student's official run uses the main-run command (--folder "FR-15 Setup" --folder "FR-15 Main").`
