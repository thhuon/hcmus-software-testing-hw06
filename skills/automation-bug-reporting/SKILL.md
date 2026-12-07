---
name: automation-bug-reporting
description: Use when an automated test (UI script or API request) fails because of a product defect confirmed in failure triage, and the defect must be reported. Covers checking whether the issue tracker or an earlier test round already has the bug, adding the automation evidence as a comment on that existing issue (also when the behaviour now differs from the earlier report), or writing a new bug-report entry and GitHub issue with the evidence of the failed run. For a UI test the evidence is the screenshot; for an API test it is the request, the response and a screenshot of the run report.
---

# Automation Bug Reporting

**Topic:** Defect reporting for automated tests, when the tracker may already hold bugs from earlier test rounds.

**Read first:** [../shared-rules.md](../shared-rules.md). It holds the rules every step follows: facts and missing information, real runs and their evidence, skill updates.

**Sources:** [REQ], [TRACKER], [PROJECT]. The codes are explained in `../SOURCES.md`.

**Input:** the failure triage of the automation step: test-automation for UI scripts, api-test-automation for API requests. Only failures the human confirmed as **product defects** come here.

## Overview

An automated test often re-finds a defect that an earlier round already filed.

- A second issue for it splits the history and inflates the count.
- Saying nothing loses the new evidence: where it fails, which data row, the value the assertion received.

This skill first matches every confirmed product failure against the tracker. Then it either **comments on the existing issue** or **files a new one**.

**Core rule:** one defect means one `BUG-NN` entry in the bug report, and exactly one tracker action: a comment on the existing issue, or a new issue. The evidence must be visible in it. Commenting and filing are outward-facing: the human sees the text and says yes first.

| Outcome | When | Tracker action |
| --- | --- | --- |
| **Confirmed** | Same requirement sentence and same wrong behaviour as an existing issue | Comment: the automation evidence, "still reproduces" |
| **Changed** | Same requirement sentence, but the behaviour differs from the issue (another message, another status, fixed for some inputs, now passes) | Comment: what differs, with the evidence |
| **New** | No existing issue breaks the same requirement sentence in the same way | New issue in the tracker's template, with the project's label for this round |

A bug reported earlier whose test **now passes** also gets a "Changed" comment (the defect may be fixed). It has no failure, but it keeps its row in the bug report.

## Project context (read first)

Take these from the project's `CLAUDE.md` or its task description:

- The issue repository, its README / issue template / labels, and the `gh` account.
- The earlier bug reports whose issues may match (file and issue numbers).
- The words or the label that mark this round (a tag in comments, an extra label on new issues).
- The bug-report file, the reporter line, the requirement document, the system's URLs.
- The commit format and the AI-use log.

**Without a project layout,** use `bugs/BUG_REPORT.md` (copy [templates/bug-report.md](templates/bug-report.md)) and `bugs/screenshots/`.

**Before the first action:**

- check that the right account is active: `gh auth status`;
- check that issues are enabled: `gh repo view <owner/repo> --json hasIssuesEnabled`;
- list the labels: `gh label list --repo <owner/repo>`;
- read the tracker's README and `.github/ISSUE_TEMPLATE/`.

## Step 1 – match and write the entry (one prompt per defect or per small group)

1. **Inputs from the run:**
   - **UI test:** the spec and test title, the data row, the browsers where it fails, the assertion's expected and received values (from the HTML report or the JSON results), and the failure screenshot.
   - **API test:**
     - the case ID and request name, and the data row if any;
     - the request: method, URL, the headers that matter, the body. Mask tokens and passwords.
     - the response: status, and the relevant part of the body;
     - the failed assertion's expected and received values from the Newman report;
     - a screenshot of the report or of the response, taken from the run. A `curl` command that reproduces the call may be added. It is optional.

   All of these come from the run's evidence folder ([../shared-rules.md](../shared-rules.md) §2). Cite the file and line, for example `console.log` line 12 or `report.json`. If a piece is missing from the evidence, raise `[NEEDS_CONFIRMATION]` and do not rebuild it.

   Copy the screenshot to `bugs/screenshots/<case ID>[_<browser>].png`.
2. **Match.** Search the earlier bug report and the tracker:

   ```bash
   gh issue list --repo <owner/repo> --state all --search "<requirement ID> <keyword> in:title,body" --limit 50
   ```

   A match needs the **same requirement sentence and the same wrong behaviour**. The same feature is not enough. List the candidates you rejected, and why.
3. **Write BUG-NN** in the bug report, with the next free number.
   - Overview row: `BUG-NN | Requirement | Title | Found by | Where it fails | Outcome | Tracker link | Severity / Priority`.
   - Detail block:
     - The requirement quoted verbatim, with `file:line`. Expected comes from it.
     - **Actual = the value received and the evidence.** Do not guess the cause.
     - Steps in plain words, so a person can reproduce the bug without the test code. For an API test, give the call (method, URL, body) after the stated preconditions.
     - Severity / Priority: for a match, take the existing issue's. For a new bug, propose them from the tracker's scale, marked `(proposed – to be confirmed)`.
4. **Write the link back** in the triage table of the automation step (the `Bug` column).
5. **Show the tracker text** (comment or issue body, below) in the reply. Do not send it yet.

### Comment on an existing issue

```markdown
**<round tag> – automated re-test** (<Confirmed | Changed>)

- **Test:** `<spec › test title>` or `<case ID> <request name>` · data row `<id>`
- **Where:** <browsers with ✗ / ✓> or <base URL, system commit>
- **Request:** `<METHOD> <path>` · body `<body, secrets masked>`            (API tests)
- **Assertion:** expected `<value quoted from the requirement>` – received `<value>`
- **Evidence:** `<evidence folder>` (run <ISO timestamp>, run by <agent / human>, system commit `<hash>`; `console.log` line <n>)
- **Difference from this issue:** <none – same behaviour | what differs>
- **Screenshot:** <image>

Reporter: <reporter line>
```

### New issue

Follow the tracker's template field by field (`### <label>` headings when filing with `gh`) and its title format.

- "Found by" = the test or the case ID, plus the technique of the case if the tracker labels by technique.
- Add the round's label when the project names one.

## Step 2 – send (only after the human says yes)

1. **Make the screenshot visible in the tracker.** `gh` cannot upload images. Two ways:
   - The human drags the image into the issue or comment in the browser.
   - Or run the script:

     ```bash
     node scripts/upload_attachments.js <owner/repo> <map.json> <out.json>
     ```

     A Chrome window opens and the human logs in. The script drops each image into the comment box of an issue and reads back the returned `<img … user-attachments …>` markup. Nothing is posted. The script header explains the details.
     - Paste the markup into the body.
     - Map keys `<issue>#<label>` upload several images through one issue. An image for a new issue is uploaded through any existing issue of the repository.
     - Delete the browser profile afterwards.
2. **Send:**

   ```bash
   gh issue comment <n> --repo <owner/repo> --body-file <tmp file>            # Confirmed / Changed
   gh issue create --repo <owner/repo> --title "<title>" --body-file <tmp file> \
     --label "<labels>" --assignee @me                                         # New
   ```

   - Use only existing labels.
   - A `502` does not tell whether it was posted: list the issue or its comments before retrying.
   - Delete the temporary body file.
3. **Write the comment URL or the issue number** into the bug report and the triage table.
4. **Proof for the submission,** when the project asks: a screenshot of the tracker filtered to this round (by label or search), and of each issue.

## Every reply has exactly this shape

1. The bug ID, the test and the outcome (Confirmed / Changed / New), in one line.
2. The entry (Step 1) with the tracker text, or the links sent (Step 2).
3. **To confirm:** the match decision (with the rejected candidates), the severity / priority of a new bug, and "send it?". Each in 2–4 bullets with a recommendation.
4. **AI self-review:**
   - fix what can be fixed first;
   - score the process criteria of [../review-rubric-shared.md](../review-rubric-shared.md) and the step's table of [review-rubric.md](review-rubric.md);
   - end with `Gate: passed` or `Gate: blocked by <criterion>`.
5. **Skill update proposals** ([../shared-rules.md](../shared-rules.md) §3), or "none".
6. The **suggested commit** and the **next step**. Then stop.

## Commits and AI-use log

- **One commit per bug entry,** and one more for the link after sending. Use the project's message format, or git-commit-conventions.
- **AI-use log:** if the project keeps an AI audit log or a prompt log, add one entry per bug in the same turn.

## Integrity

| Excuse | Reality |
| --- | --- |
| "Same feature, close enough – comment on that issue" | A match needs the same requirement sentence and the same wrong behaviour. Otherwise it is a new bug. |
| "File a new issue anyway, more bugs look better" | A defect already in the tracker gets a comment. Duplicates are closed as duplicates and count for nothing. |
| "The test now passes, nothing to report" | A bug reported earlier that no longer reproduces gets a "Changed" comment: the team needs to know. |
| "Explain the cause from the source code" | Actual is the received value and the evidence. The cause is not part of the report. |
| "The spec is silent, but the behaviour looks wrong" | Without a requirement sentence it is a spec gap, not a bug. It goes back to the audit. |
| "The human is busy, post all the comments now" | Comments and issues are public and carry the human's name. They approve the text first. |
| "No screenshot, the assertion text is enough" | Every comment and issue carries its screenshot from the failed run. |
| "Paste the token so the developer can reproduce it" | Mask tokens and passwords. The steps say how to get a token. |
