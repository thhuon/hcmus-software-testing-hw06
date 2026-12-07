# Testing skills – API testing

Claude Code skills (Agent Skills format: one folder per skill, `SKILL.md` with `name` / `description` frontmatter). One skill per testing topic; each skill holds the whole technique as named steps, run one step per prompt. The skills hold no project values, so they can be reused on other APIs and projects.

| Topic | Skill | Steps | Supporting files |
| --- | --- | --- | --- |
| API test design with an AI | [api-testing](api-testing/SKILL.md) | Contract (optional) → Generate (input / output model → domain partitions → state transitions → security → schema and errors) → Audit → Extend → Test case workbook | `templates/` (generation, audit, extension, contract audit), `scripts/build_test_cases_xlsx.py` |
| API test automation | [api-test-automation](api-test-automation/SKILL.md) | Collection design → Requests of one API → Review the requests → Run → CI pipeline → Tool features | `templates/collection-design.md`, `templates/api-tests.yml`, `scripts/newman_results.py` |
| Defect reporting for automated tests | [automation-bug-reporting](automation-bug-reporting/SKILL.md) | Match and write the entry → Send | `templates/bug-report.md`, `scripts/upload_attachments.js` |
| Version control | [git-commit-conventions](git-commit-conventions/SKILL.md) | Which repository → split work into commits → message format → commit and push | – |

Reused from earlier work: automation-bug-reporting (from the automation-testing homework, extended with API evidence), git-commit-conventions (unchanged), logging-ai-prompts (prompt log from the session transcript, kept with the earlier skills).

## Using the skills in a project

Install by symlink, either per project in `<project>/.claude/skills/<name>` or for every project in `~/.claude/skills/<name>`, pointing to the skill folder. Each skill reads its "Project context" from the project's `CLAUDE.md`; a value that is missing is asked once, and the agent proposes adding it to `CLAUDE.md`.

Knowledge sources and their codes: [SOURCES.md](SOURCES.md).

Every skill has a `review-rubric.md`: one table per step, criteria numbered 1, 2, 3 …, each M (must) or S (should) with how to check it. Scoring, the gate and the process criteria shared by all skills are in [review-rubric-shared.md](review-rubric-shared.md).

## Shared rules of every skill

- **One technique step per prompt.** Each step's input is the reviewed and committed output of the previous step. No single prompt generates and runs a whole suite.
- **The specification is the oracle.** Expected results come from the specification and requirements. The code explains behaviour but never becomes the expected result; a gap in the specification is a finding, not something to fill from the running system.
- **The human decides** every audit label, expected result left open by the specification, severity, "why the AI missed it" and tracker action. The agent writes proposals marked `(proposed)`.
- **No fabricated evidence.** Runs, reports, console screenshots and diagrams the assignment marks as the tester's own come from the tester's machine and hand.
- **Commits** follow git-commit-conventions.
