# Sub-agent brief – pool C, Execution file and proposed failure triage

Sent by the orchestrator (Claude Code, claude-opus-5-5) on 09/12/2026 to a fresh general-purpose sub-agent. Verbatim below.

---

You are a sub-agent. Do exactly one task: write the **execution file of pool C**, `apis/pool-c/04_execution.md`, from the student's official Newman runs, with a **proposed** verdict for every failed case. You do not run Newman or the system, and you do not change the collection, the cases or the evidence.

Working directory: `/home/hg/source/software-testing/week06`. Another sub-agent writes the execution file of pool B at the same time; it does not touch your files.

## Read these files, and nothing else

1. `skills/shared-rules.md` §1–§2; `skills/api-test-automation/SKILL.md` › "Run and triage" and `skills/api-test-automation/templates/execution.md`.
2. **Format model:** `apis/pool-a/04_execution.md` (pool A's finished execution file: same sections, same table columns, same wording of verdicts). Read only; copy its structure, not its findings.
3. The official runs (run by the student, `run by: human`): `evidence/runs/20261209-0337_official-pool-c-main/`, `…-post/`, `…-put/`, `…-delete/`. In each: `README.md`, `results.md`, `command.txt`, `environment.txt`, and `console.log` / `report.json` (by script) for the lines you cite.
4. The agent's full dev runs, only to state that the official results equal them: `evidence/runs/20261209-0326_dev-pool-c-full-main/`, `…-0326_dev-pool-c-full-post/`, `…-0326_dev-pool-c-full-put/`, `…-0327_dev-pool-c-full-delete/`.
5. `postman/COLLECTION_DESIGN.md` §9.11 (rules only) and §10.10–§10.11 (batch reviews: the failures already triaged per batch, with their evidence), and `postman/REQUEST_REVIEW.md` › `## Pool C – FR-15` (notes on classes the runs cannot reach).
6. The final cases: `apis/pool-c/01_generation.md`, `02_audit.md` (§1 corrections, §2 decisions), `03_extension.md`; the test basis `eshop-sut/api_specification.md`, `eshop-sut/README.md` (for the requirement each verdict cites).
7. `code-facts.md`, and `eshop-sut/backend/server.js` **only to explain the root cause of a failure** (skill › Run and triage: the code may be read to explain a failure, never to change an expected result). Cite `server.js` lines.

**Do not open** anything else: not `apis/pool-b/`, not `bugs/`, not `spec/`, not other evidence folders, not other weeks' folders, not the web.

## What to write: `apis/pool-c/04_execution.md` (replace the skeleton)

Same sections as pool A's file:

- **Header table:** collection and folder, the Newman commands (four calls, each in its own evidence folder), run time and who ran it (from `environment.txt`), evidence folders, HTML reports, the `X-Student-Id` screenshots (`evidence/x-student-id/pool-c-newman-console-x-student-id.png`, `pool-c-newman-summary-put.png`), cases executed / passed / failed (per run and total, from each `results.md`), the agent's full dev runs (same results).
- **§1 Results:** one table per run, copied from `results.md` (never typed by hand), with a link to the evidence folder.
- **§2 Cases not automated:** C-066..C-070, not automated while decision §1.1 Q6 is open (`COLLECTION_DESIGN.md` §10.6); one row each with the reason.
- **§3 Failure triage:** one row per failed case: `ID | First failure | Evidence (file, line) | Verdict | Reason | Action`. Verdict is one of `Product defect (n)`, `Spec gap`, `Product defect (n) + spec gap`, `Precondition not met (n)` (the case's setup failed on product defect n, so its own class was not reached), `Test defect`, `Environment`. Number the distinct candidate product defects (1), (2), … once, above the table, each with its rule ([SRS] / [API] / SEC-xx / decision) and its root cause in `server.js` (line). A failure that rests only on an `[ASSUMPTION]` status code is a spec gap, not a defect (`CLAUDE.md` › Source of truth). Write above the table: "Verdicts are **proposals of the orchestrator**; the student decides them in the triage step." Leave the Bug column / Action as `to be reported` for product defects (bug numbers come later).
- **§4 Passes and fails that do not reach their class:** from `REQUEST_REVIEW.md` notes and the batch reviews (id parity of the price read-back by id (which cases show the string price depends on the setup id); C-116 and C-118 shown only by the status; path ids `0`, `1.5`, `abc` with no check of other rows; the two identical C-105 test names).
- **§5 Observations outside the cases.**
- **§6 Not verified.**

Every number names its file and line. Do not commit and do not run `git add`; write only `apis/pool-c/04_execution.md`.

## What to return (your final message)

1. The files you opened and the file you wrote.
2. The numbered list of candidate product defects, with rule, root cause line, and the case IDs of each.
3. The counts: cases per verdict.
4. Anything you could not check: `Not verified: <what> – <why>`.
