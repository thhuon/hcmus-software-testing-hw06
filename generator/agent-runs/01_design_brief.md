# Sub-agent brief – AI test generator design (brief §7)

Sent by the orchestrator (Claude Code, claude-opus-5-5) on 09/12/2026 to a fresh general-purpose sub-agent. Verbatim below.

---

You are a sub-agent. Do exactly one task: **draft the design of the AI-driven API test generator** (brief §7) in `generator/DESIGN.md` and its pseudocode in `generator/pseudocode.md`. The generator is the process this homework actually used: the Agent Skill `skills/api-test-design` (its six Generate sub-steps, `CLAUDE.md` › Skills), driven by an orchestrator with one sub-agent per sub-step or batch (`orchestration-rules.md`), with self-checks by script and a human review at fixed pause points. You describe what exists; you do not invent components that were not used.

Working directory: `/home/hg/source/software-testing/week06`.

## Read these files, and nothing else

1. `2026.HW06.API Testing_En.md` §7 (Agent Skill) and §11 (the diagram must be self-drawn) and §15 (criterion 4).
2. `CLAUDE.md` (loaded for you): "Skills", "Orchestration", "Pipeline per API".
3. `skills/api-test-design/SKILL.md` and `skills/api-test-design/templates/` (file names and headings), `skills/shared-rules.md`, `orchestration-rules.md`.
4. The usage text (`--help`) of `skills/api-test-design/scripts/check_cases.py` and `build_test_cases_xlsx.py`, and of `skills/ai-session-logging/scripts/extract_subagent_run.py`; do not change them.
5. One worked example: `apis/pool-c/01_generation.md` (header, `## 0`, section headings and the §5 coverage table) and the list of `apis/pool-c/agent-runs/` file names.
6. `generator/DESIGN.md` (the skeleton you fill).

**Do not open** anything else, and do not change any file other than the two you write.

## What to write

1. **`generator/DESIGN.md`**, keeping the skeleton's headings and table:
   - Item table: input (the test basis: API specification, requirements and security list, decisions file; what is deliberately *not* given: code, earlier bug reports, OpenAPI file), output (the case file in the fixed 12-column format, the coverage table, the self-check log, the Excel workbook), diagram `diagram.png` (drawn by the student), pseudocode `pseudocode.md`, Agent Skill `skills/api-test-design/`, demo video `_TBD_` (optional, the student's).
   - §1 **Design decisions**: one row per decision (decision | why | alternative rejected | source), e.g. one sub-step per prompt with batches of ≤ 5 inputs or 15 cases, black-box basis, markers `[ASSUMPTION]` / `[NEEDS_CONFIRMATION]` / `[BLOCKED]`, fixed case format, error codes from the lecture table marked as assumptions, self-check by script before any human review, human pause points, verbatim logging of every sub-agent run, retry limit. Mark the whole section "proposed by the agent – the student confirms or changes each decision" (brief §7: the student makes the design decisions).
   - §2 **Components and data flow**: a numbered list of the components and the arrows between them, **in words only** (inputs, orchestrator, sub-agent per sub-step, skill templates, `check_cases.py`, human review, case files, workbook builder, logs), so the student can draw the diagram from it. Keep the image link to `diagram.png`. Add one sentence: the diagram is drawn by the student (brief §11); the agent provides no diagram.
   - §4 **Limitations**: what the generator cannot do (no oracle for undocumented status codes, depends on the basis quality, missed classes found only by the human, cost), each with an example case ID or file from this homework.
2. **`generator/pseudocode.md`**: readable pseudocode (not Python) of the generator: `generate(api)` with the six sub-steps, batching, the self-check loop with its retry limit, the pause points, and the outputs; plus `audit(cases)` and `extend(cases)` hooks named only as the human steps that follow. Cite the skill section each step comes from.
3. In `DESIGN.md` §3, link to `pseudocode.md` and give a 5–10 line summary.

English, plain sentences, no marketing words. Do not commit.

## What to return (your final message)

1. The files you opened and the two files you wrote.
2. The list of design decisions (one line each) and of the components of §2.
3. `Not verified: <what> – <why>`.
