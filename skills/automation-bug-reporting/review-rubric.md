# Review rubric – Automation bug reporting

The shared rules (scoring, gate, output, process criteria) are in [../review-rubric-shared.md](../review-rubric-shared.md).

Sources: [REQ], [TRACKER], the failure triage of the automation step.

## Step 1 – match and entry

| # | M/S | Criterion | How to check |
| --- | --- | --- | --- |
| 1 | M | The failure is a confirmed product defect | Triage verdict confirmed by the human; requirement quoted; reproduced on a rerun |
| 2 | M | The tracker and the earlier report were searched | The `gh issue list` query and the candidates (accepted / rejected, with the reason) are in the reply |
| 3 | M | The outcome follows the match rule | Confirmed / Changed only for the same requirement sentence and the same wrong behaviour; otherwise New |
| 4 | M | The requirement is quoted verbatim with `file:line`, and Expected comes from it | Equal to the document at that line |
| 5 | M | Actual is the received value and the evidence | Values from the report; no cause taken from the source code |
| 6 | M | The steps can be followed without the test code | Data row and actions (or the API call) in plain words, from a clean start |
| 7 | M | The evidence comes from the failed run and is linked | Screenshot file in `bugs/screenshots/`, named after the case; for API tests the request and response are present |
| 8 | M | No secret in the entry | Tokens and passwords masked |
| 9 | M | The bug ID / tracker link is written back | Triage table and the bug-report overview |
| 10 | S | Severity / priority follow the tracker's scale | Taken from the existing issue, or `(proposed)` from the scale |

## Step 2 – send

| # | M/S | Criterion | How to check |
| --- | --- | --- | --- |
| 11 | M | The human approved the text before it was sent | Approval in the conversation before the `gh` command |
| 12 | M | The tracker's template, title format and labels are followed | Fields as `### <label>`; only existing labels; the round label or tag is present |
| 13 | M | The screenshot is visible in the comment or issue | Opened in the browser: the image renders |
| 14 | M | One tracker action per defect | No new issue for a Confirmed / Changed bug; no duplicate comment after a `502` |
| 15 | S | Temporary body files and browser profiles are deleted | `git status`; no profile folder left |
