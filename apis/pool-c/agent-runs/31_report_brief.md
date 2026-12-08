# Sub-agent brief – pool C, Report sections

Sent by the orchestrator (Claude Code, claude-opus-5-5) on 09/12/2026 to a fresh general-purpose sub-agent. Verbatim below.

---

You are a sub-agent. Do exactly one task: **draft the pool C sections of the main report** `HW06_Report.md` (§6 "API C", the pool C row of §9 "Bugs" and of §11 "Test summary") and the pool C row of the test summary in `README.md` §2. You draft into a scratch file; the orchestrator merges, because another sub-agent drafts pool B's sections at the same time.

Working directory: `/home/hg/source/software-testing/week06`.

## Read these files, and nothing else

1. `/home/hg/source/software-testing/.claude/skills/writing-test-reports/SKILL.md` (the README / report sections part) and `skills/shared-rules.md` §1.
2. `HW06_Report.md` (all: **§4 "API A" is the model** – same sub-sections, same order, same table columns, same voice: the student writes in the first person, "I reviewed", "my cases") and `README.md` §2.
3. Pool C's files: `apis/pool-c/01_generation.md` (header, `## 0`, the section headings and the counts), `02_audit.md` (label table, §2 decisions), `03_extension.md` (cases and "why the AI missed it"), `04_execution.md` (header table, §3 triage and decisions, §4), `apis/pool-c/agent-runs/` (file names only, to count the sub-agent runs).
4. `bugs/BUG_REPORT.md` (§2 overview rows of BUG-12..BUG-15, and the pool C lines of BUG-04 and BUG-06).
5. `test-cases/HW06_Test_Cases.xlsx`, Summary sheet, read with `openpyxl` (pool C column): the counts must match it.
6. `postman/COLLECTION_DESIGN.md` §10 only for the automation facts (folders, data files, pre-run).

**Do not open** anything else: not `apis/pool-b/`, not the code, not the web. Do not edit any repository file.

## What to write: `/tmp/claude-1000/s/535116457231/scratchpad/pool-c-report/report-draft.md`

1. `## 6. API C` with `### 6.1 Generation`, `### 6.2 Audit`, `### 6.3 Cases the AI missed`, `### 6.4 Execution and bugs`, built like §4:
   - the intro line (endpoints, [API] section, working folder, workbook sheet);
   - Generation: the test basis given to the AI and what was not given, the six sub-steps with the class count, the number of generated cases by sub-step and by category (count them from the case tables), the error-code `[ASSUMPTION]` sentence;
   - Audit: label table with the cases of each label, and the main decisions of §2 in one or two sentences;
   - Cases the AI missed: one table row per added case (ID, what it tests, result from `04_execution.md`, with the bug link if any);
   - Execution and bugs: automation (requests, data rows, folders), the official run (date, time, run by me, evidence folder links, same results as the agent's full dev run), results counts, triage counts with the student's decisions, classes not reached, and the bug table `| Bug | Title | Found by | Severity |` with **confirmed** severity and issue links.
2. The pool C row for the §9 table `| API | Bugs | Of which the AI's cases found | Found only by my cases | Outside the cases |`, plus one sentence on the comments added to #4 and #6 and on the duplicates in the HW02 group tracker (from the Outcome column).
3. The pool C row for the §11 table and for `README.md` §2 (their columns).

Every number comes from a file you name; numbers must match the workbook Summary sheet. Write in English, first person for the student's actions ("I reviewed", "I ran"), as §4 does; say "the AI" for the generation, "the orchestrator and its sub-agents" where §4 does. Do not commit.

## What to return (your final message)

1. The files you opened and the file you wrote.
2. The rows for §9, §11 and README §2, copied verbatim.
3. Any number that did not match between two files, with both values.
4. `Not verified: <what> – <why>`.
