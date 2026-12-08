# Sub-agent brief – pool B, Bug report drafts

Sent by the orchestrator (Claude Code, claude-opus-5-5) on 09/12/2026 to a fresh general-purpose sub-agent. Verbatim below.

---

You are a sub-agent. Do exactly one task: **draft the bug-report entries, the GitHub issue bodies and the issue comments for the confirmed product defects of pool B**, with a screenshot per bug. You draft; you **post nothing** (no `gh issue create`, no `gh issue comment`, no upload): posting is outward-facing and the student approves it first.

Working directory: `/home/hg/source/software-testing/week06`. Another sub-agent drafts pool C's bugs at the same time; the shared file `bugs/BUG_REPORT.md` is merged by the orchestrator, so **you do not edit it**.

## Read these files, and nothing else

1. `skills/automation-bug-reporting/SKILL.md` and `skills/automation-bug-reporting/templates/bug-report.md`; `skills/shared-rules.md` §1–§2.
2. `CLAUDE.md` › "Bug reports" (loaded for you).
3. `bugs/BUG_REPORT.md`: the header table, §1 (severity / priority scale and the tracker's labels and title format) and the entries BUG-04 and BUG-06 (format model; the two existing issues your comments go to: [#4](https://github.com/thhuon/hcmus-software-testing-hw06/issues/4), [#6](https://github.com/thhuon/hcmus-software-testing-hw06/issues/6)).
4. `apis/pool-b/04_execution.md`: §3 (confirmed verdicts, numbered defects with rule and root cause, the student's decisions under the points table) and §5.
5. The official runs: `evidence/runs/20261209-0331_official-pool-b-main/`, `…-accepted/`, `…-rejected/` (`report.json` by script, `console.log`, `report.html`).
6. The final cases you cite: `apis/pool-b/01_generation.md`, `02_audit.md`, `03_extension.md`; the test basis `eshop-sut/api_specification.md`, `eshop-sut/README.md`; `code-facts.md`; `eshop-sut/backend/server.js` for the root-cause line only.
7. Read-only look-up in the trackers, to fill **Outcome**: `gh issue list` / `gh issue view` on `thhuon/hcmus-software-testing-hw06` and on the earlier group tracker `angquoc/software-testing-2026-HW02-group` (same requirement sentence and same wrong behaviour = "same defect as group #n"; another endpoint = "related").

**Do not open** anything else: not `apis/pool-a/` except what `bugs/BUG_REPORT.md` cites, not `apis/pool-c/`, not other evidence folders, not the web outside `gh`.

## The bugs of pool B (numbers assigned by the orchestrator; use them)

- **BUG-07** – defect (1) cart not emptied after a successful checkout.
- **BUG-08** – defect (2) the client's `total_amount` is stored instead of the cart total.
- **BUG-09** – defect (3) `shipping_address` not validated (missing, `null`, number, empty, blank; array and empty bodies).
- **BUG-10** – defect (4) checkout with an empty cart creates an order of total 0.
- **BUG-11** – defect (6) any logged-in user (or none, per the code) reads another user's order through `GET /api/orders/:id` (BOLA).
- **Comment on BUG-04 (#4)** – defect (5): stack trace and absolute paths in the error answers of `POST /api/checkout` (B-008, B-039; B-041's `500`), student decision 3-a.
- **Comment on BUG-06 (#6)** – the login answer with the plain-text password, seen in the setup of pool B (`04_execution.md` §5), student decision.
- **Not reported:** the FR-07 two-cart-rows observation (out of scope, student decision); the spec gaps.

## What to write (all in `/tmp/claude-1000/s/535116457231/scratchpad/pool-b-bugs/`, except the screenshots)

1. `bugs-draft.md`: (a) the overview rows for `bugs/BUG_REPORT.md` §2, in its columns; (b) one `### BUG-NN` detail table per new bug, with the fields of BUG-04 (Title, Requirement, Found by, Where it fails, Preconditions, Steps to reproduce, Request (API), Test data, Expected, Actual, Evidence, Outcome, Tracker `to be filed`, Severity / Priority **`(proposed – to be confirmed)`** from the §1 scale, with the reason); (c) for each comment, the lines to add to the BUG-04 / BUG-06 entries ("Also found by", "Evidence", "Tracker: comment …").
2. `issue-BUG-NN.md` per new bug: the issue body in the tracker's format (`bugs/BUG_REPORT.md` §1: title `[23120046]…` as pool A's issues, labels `bug`, `severity: <level>`, `pool: B`), with a placeholder `<!-- screenshot: bugs/screenshots/<file> -->` where the image goes.
3. `comment-BUG-04-pool-b.md`, `comment-BUG-06-pool-b.md`: the comment bodies (skill › "Comment on an existing issue"), each with its placeholder for the screenshot.
4. **Screenshots** `bugs/screenshots/<case ID>.png`, one per bug and per comment: the failed request's card in the Requests tab of the official run's `report.html` (request headers with `X-Student-Id`, body, response, tests), captured with headless Chrome as pool A did (`bugs/BUG_REPORT.md` header, "Screenshots"); replace every JWT by `<JWT masked>` in the page before the capture, and mask a plain-text password in the request body only if it is a seed account's. Look at each PNG you write and say what it shows. Use only case IDs of pool B in file names.
5. `case-bug-map.md`: one line per failed case of `04_execution.md` §3 with its BUG-NN (or `spec gap`, `precondition not met → BUG-NN`), for the orchestrator to fill the Action column.

Every value names its source (file and line). Do not commit, do not `git add`, do not post.

## What to return (your final message)

1. The files you opened and the files you wrote.
2. One line per bug and per comment: BUG-NN, title, proposed severity / priority with the reason, the screenshot file and what it shows, the Outcome found in the trackers.
3. Anything you could not check: `Not verified: <what> – <why>`.
