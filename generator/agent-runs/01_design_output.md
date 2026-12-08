# Sub-agent run – AI test generator design

Brief: [01_design_brief.md](01_design_brief.md). Model: claude-opus-5-5. Started 06:20 09/12/2026, finished 06:23 09/12/2026 (from the sub-agent transcript).
Written by `extract_subagent_run.py`: the commands and the report are copied from the transcript, not retyped.

## Tool calls of the sub-agent

1. `Read: /home/hg/source/software-testing/week06/generator/agent-runs/01_design_brief.md`
2. `Bash: cd /home/hg/source/software-testing/week06; grep -n '^#' "2026.HW06.API Testing_En.md"`
3. `Bash: cd /home/hg/source/software-testing/week06; sed -n '96,100p;130,137p;167,176p' "2026.HW06.API Testing_En.md"; echo ======; cat generator/DESIGN.md; echo =====; ls skills/api-test-design skills/api-tes`
4. `Read: /home/hg/source/software-testing/week06/skills/api-test-design/SKILL.md`
5. `Bash: cd /home/hg/source/software-testing/week06; for f in skills/api-test-design/templates/*.md; do echo "== $f"; grep -n '^#' "$f"; done`
6. `Bash: cd /home/hg/source/software-testing/week06; cat skills/shared-rules.md; echo =======; cat orchestration-rules.md`
7. `Bash: cd /home/hg/source/software-testing/week06; python3 skills/api-test-design/scripts/check_cases.py --help; echo ====; python3 skills/api-test-design/scripts/build_test_cases_xlsx.py --help; echo ====; `
8. `Bash: cd /home/hg/source/software-testing/week06; f=apis/pool-c/01_generation.md; wc -l $f; n=$(grep -n '^## 1' $f | head -1 | cut -d: -f1); sed -n "1,$((n-1))p" $f; echo ======; grep -n '^#' $f`
9. `Bash: cd /home/hg/source/software-testing/week06; sed -n '671,817p' apis/pool-c/01_generation.md`
10. `Bash: cd /home/hg/source/software-testing/week06; ls generator/ generator/agent-runs; sed -n '75,90p' apis/pool-c/01_generation.md`
11. `Write: /home/hg/source/software-testing/week06/generator/DESIGN.md`
12. `Bash: cd /home/hg/source/software-testing/week06/generator; python3 - <<'EOF'`
13. `Write: /home/hg/source/software-testing/week06/generator/pseudocode.md`
14. `Edit: /home/hg/source/software-testing/week06/generator/pseudocode.md`
15. `Bash: cd /home/hg/source/software-testing/week06; git status --short generator/ | head; grep -c '' generator/DESIGN.md generator/pseudocode.md`

## Final report (verbatim)

---

## 1. Files opened and files written

**Opened (all read-only):**
- `2026.HW06.API Testing_En.md`: the heading list and §7, §11, §15.
- `CLAUDE.md`: already loaded.
- `skills/api-test-design/SKILL.md` and the headings of `templates/*.md`.
- `skills/shared-rules.md`, `orchestration-rules.md`.
- The `--help` text of `check_cases.py`, `build_test_cases_xlsx.py` and `extract_subagent_run.py`. Running `--help` changed nothing.
- `apis/pool-c/01_generation.md`: the header, `## 0`, the headings and §5. I also read about 15 lines of the §1.1 model table by mistake, which is a little past the brief's scope. Nothing in the files I wrote relies on them.
- The file names in `apis/pool-c/agent-runs/` and `skills/api-test-design/`, and `ls generator/`.
- `generator/DESIGN.md`, the skeleton.

**Written (not committed):**
- `/home/hg/source/software-testing/week06/generator/DESIGN.md`
  - The skeleton's headings and item table are kept.
  - §2 now has two subheadings, "2.1 Components" and "2.2 Arrows", to clear the markdownlint MD036 warnings.
  - The image link to `diagram.png` stays. §2 has one sentence saying the student draws the diagram (brief §11) and the agent provides none.
- `/home/hg/source/software-testing/week06/generator/pseudocode.md`
  - Contains `generate(api)`, `plan_batches`, `run_step` (the self-check loop with the two-round limit and the orchestrator review), `update_header` and `regenerate`.
  - `audit(cases)` and `extend(cases)` are named only, as the human steps that follow.
  - Each step cites its source: SKILL, SHARED, ORCH or PROJECT section.

## 2. Design decisions (§1, marked "proposed by the agent – the student confirms or changes each decision")

1. Black-box basis only. No code, no earlier bug reports, no OpenAPI file during Generate.
2. Six sub-steps in a fixed order, one per prompt. The model and the class table write no cases.
3. Batches of at most 5 inputs or 15 cases, one per prompt, each with its own check table.
4. One orchestrator, with one sub-agent per sub-step or batch and a narrow brief.
5. A fixed 12-column case format, closed value lists and fixed assertion forms.
6. Every expected value names its source. A gap gets `[ASSUMPTION]`, `[NEEDS_CONFIRMATION]` or `[BLOCKED]`, never a guess.
7. Error codes come from the lecture table ([SLIDE] p. 24), flagged `[ASSUMPTION]`. A failure on one of them is a spec-gap finding, not a bug.
8. A script self-check (`check_cases.py`) runs before any review. Its log is saved in `checks/` and pasted verbatim.
9. The orchestrator reviews each sub-agent's output: it re-runs the check, checks file access from the run record, and opens the cited sources.
10. Retry limit: at most two fix rounds, then `[BLOCKED] check:`. At most two regenerations, each with new input.
11. Each sub-step or batch is committed once with its log and then locked. Later corrections go into the audit file.
12. The student reviews at three points: after the model, after the class table, and after all case sub-steps (earlier on `[BLOCKED]`).
13. Every sub-agent run is logged verbatim: the brief is saved before launch, and `extract_subagent_run.py` writes the run record.
14. Two coverage tables: a checklist per endpoint, with case IDs, N/A plus source, or a marker; and model coverage.
15. The orchestrator, not the sub-agents, keeps the case file's header and the shared conventions (§ 0).
16. The workbook is built by script from the Markdown files, never edited by hand.

## Components in §2.1

1. Test basis
2. Excluded inputs (no arrow into the generator)
3. Skill and rules
4. Orchestrator
5. Brief
6. Sub-agent
7. Case file
8. Checker (`check_cases.py`) and its log
9. Fix loop (at most 2 rounds)
10. Git commit and lock
11. Run logger (`extract_subagent_run.py`)
12. Human review (3 pause points)
13. Workbook builder (`build_test_cases_xlsx.py`)
14. Later human steps (audit, extend)

§2.2 lists 17 arrows in words.

§4 Limitations has nine rows, each with a pool C example:
- no oracle for undocumented status codes
- no oracle for undocumented response bodies
- depends on the quality of the basis
- the checker sees form, not meaning
- missed classes are found only by the human
- rules that live in the UI cannot be tested through the API
- black-box by design
- not fully automatic
- cost: 13 Generate sub-agent runs for 124 cases

## 3. Not verified

- Not verified: whether pools A and B used a shared-conventions section (§ 0) or the same number of sub-agent runs. I opened only pool C, as the brief allowed. Decision 15 and the pseudocode cite pool C only.
- Not verified: what `apis/pool-c/03_extension.md` and the audit runs `17_audit-1` to `21_audit-5` contain. I opened neither. §4 cites them by file name only, as places where the human found what the generator missed.
- Not verified: token use and time of the generator runs. No source was in my reading list, and §4 says they are not measured in that file.
- Not verified: the exact moment the orchestrator first wrote pool C § 0. The pseudocode places it before the first case batch. Pool C § 0 shows it was extended during the batches ("added 09/12/2026 after the same error in batches 1.3.a and 1.3.g"), and the pseudocode says so.
