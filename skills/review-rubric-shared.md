# Review rubrics – shared rules

Every skill has a `review-rubric.md` with its own criteria. This file holds what all of them share. The agent scores the rubric after every step; the human uses the same files to review the agent's work.

## Scoring

| Score | Meaning |
| --- | --- |
| 2 | Met; the evidence is concrete: a file and line or section, a command and its output, a measured value with its unit, a requirement or criterion by name, a commit hash |
| 1 | Partly met; say what is missing |
| 0 | Missing or wrong |
| N/A | Does not apply here; give the reason |

## Gate

A step is reported as done only when every **M** (must) criterion of the step scores 2, or scores 1 / 0 only because it waits for a human decision or input listed in the reply. **S** (should) criteria below 2 are reported, not blocking.

## Output at the end of every reply

1. Fix what can be fixed from the files, then score.
2. Table `| Criterion | Score | Evidence | Action |` with the process criteria below and the criteria of the step's table in the skill rubric. Name each criterion by its short text (e.g. "Only the current step was done"), not by a bare number or code.
3. `Gate: passed` or `Gate: blocked by <criterion name>`.

**Names, not codes:** in replies, files and logs, refer to steps, criteria and requirements by their name ("Shot list", "the official Load run"), never by short codes such as V2, P3 or L1 — the human reading the reply or the file must understand it without a legend.

Reviewing a finished file (the human asks for a review instead of a step): score every criterion of the steps already done and report; do not edit unless asked.

## Process criteria (every step of every testing skill)

| M/S | Criterion | How to check |
| --- | --- | --- |
| M | Only the current step was done | Only that step's file section changed (plus summary counts that depend on it and the AI-use log entry) |
| M | The previous step is committed before this one starts | `git status --short` of the working folder was clean, or the reply stopped with the commit commands |
| M | The human's corrections from the last reply are applied | Every requested change is in the file, as its own commit; nothing rejected is still there |
| M | Human-only content is left to the human | Verdicts and severities only as `(proposed)`; no result, observation, quote, score, screenshot or "why the AI missed it" the human did not give |
| M | Every fact is sourced or marked | Each endpoint, field, status, rule and data value cites a source, or carries `[ASSUMPTION]`, `[NEEDS_CONFIRMATION]` or `[BLOCKED]` ([shared-rules.md](shared-rules.md) §1). Anything not checked is written as `Not verified: <what> – <why>` |
| M | No code fact in always-loaded instructions | The project's always-loaded instructions hold no fact taken from the code or from runs; such facts are in the file read only from the audit step on ([shared-rules.md](shared-rules.md) §1) |
| M | Every marker is raised | The reply's decision section lists every marker of the step, `[BLOCKED]` first, with its location |
| M | Skill update proposals come from concrete defects | Section present (or "none"). Each proposal names the defect (file › item, review comment or evidence line) and the smallest change. No rewording, no speculative rules |
| M | The loop limit is respected | At most two regenerations per step, each with new input. Open issues before and after each round are reported |
| S | Open points are questions | Each "Decisions needed" item: the issue, why the human decides, the options, a recommendation |
| M | Commit and log follow the project rules | One commit per step (git-commit-conventions); AI-use log entry in the same turn if the project keeps one |
