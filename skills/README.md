# Testing skills

These are Claude Code skills in the Agent Skills format: one folder per skill, with a `SKILL.md` that holds `name` and `description` frontmatter.

- **One skill per topic.** Each skill holds the whole technique as named steps, run one step per prompt.
- **No project values.** The skills can be reused on other APIs and projects.

| Topic | Skill | Steps | Supporting files |
| --- | --- | --- | --- |
| API test design with an AI | [api-test-design](api-test-design/SKILL.md) | Contract (optional) → Generate (input and output model → classes and boundaries → domain cases in batches → state transitions → security → schema and error responses) → Self-verification → Audit → Extend → Test case workbook | `templates/` (generation, audit, extension, contract audit), `scripts/check_cases.py` (self-verification), `scripts/build_test_cases_xlsx.py` |
| API test automation | [api-test-automation](api-test-automation/SKILL.md) | Collection design → Requests of one API → Review the requests → Run and triage → CI pipeline → Tool features | `templates/collection-design.md`, `templates/execution.md`, `templates/api-tests.yml`, `scripts/newman_results.py` |
| Defect reporting for automated tests | [automation-bug-reporting](automation-bug-reporting/SKILL.md) | Match and write the entry → Send | `templates/bug-report.md`, `scripts/upload_attachments.js` |
| Version control | [git-commit-conventions](git-commit-conventions/SKILL.md) | Which repository → Split work into commits → Message format → Commit and push | – |
| Log of AI sessions | [ai-session-logging](ai-session-logging/SKILL.md) | Find the transcript → Preview → Append → Fill the context fields; a record per sub-agent run | `scripts/extract_prompts.py`, `scripts/extract_subagent_run.py` |

## Using the skills in a project

**Install** by symlink: point `<project>/.claude/skills/<name>` (one project) or `~/.claude/skills/<name>` (every project) to the skill folder.

**Project context.** Each skill reads it from the project's `CLAUDE.md`. If a value is missing, the agent asks for it once and proposes adding it to `CLAUDE.md`.

**Sources.** The knowledge sources and their codes are in [SOURCES.md](SOURCES.md).

**Shared rules and script.** [shared-rules.md](shared-rules.md) covers facts and markers, real runs and their evidence, and skill updates. [scripts/run_with_evidence.sh](scripts/run_with_evidence.sh) keeps the evidence of any command-line run.

**Rubrics.** Every skill has a `review-rubric.md` with one table per step. Its criteria are numbered 1, 2, 3 …, each marked M (must) or S (should), with how to check it. Scoring, the gate and the process criteria shared by all skills are in [review-rubric-shared.md](review-rubric-shared.md).

## Shared rules of every skill

The full text is in [shared-rules.md](shared-rules.md), and every skill reads it first. In short:

- **One technique step per prompt.** Each step's input is the reviewed and committed output of the previous step. No single prompt generates and runs a whole suite.
- **The specification is the oracle.** Expected results come from the specification and the requirements.
  - The code explains behaviour but never becomes the expected result.
  - A gap in the specification is a finding. It is never filled from the running system.
- **The human decides** every audit label, every expected result the specification leaves open, the severity, "why the AI missed it" and every tracker action. The agent writes proposals marked `(proposed)`.
- **No fabricated evidence.**
  - The agent never writes results, reports, screenshots or diagrams it did not produce from a real run.
  - Evidence the project marks as the tester's own comes from the tester's machine and hand.
- **Every number and rule names its source** (a code from [SOURCES.md](SOURCES.md), or a file and line). Otherwise it carries a marker:
  - `[ASSUMPTION]`: no source, but a reasoned value lets the step go on;
  - `[NEEDS_CONFIRMATION]`: the human must choose;
  - `[BLOCKED]`: the step cannot go on without the missing input.
  Nothing is filled silently.
- **Commits** follow git-commit-conventions, or the project's own convention when it has one.
