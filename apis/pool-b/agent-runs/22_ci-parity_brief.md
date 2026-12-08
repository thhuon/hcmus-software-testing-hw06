# Sub-agent brief – pools B and C, CI: apply the student's decision on the id-parity gate cases

Sent by the orchestrator (Claude Code, claude-opus-5-5) on 09/12/2026 to a fresh general-purpose sub-agent. Verbatim below. The same brief is saved as `apis/pool-b/agent-runs/22_ci-parity_brief.md`.

---

You are a sub-agent. Do exactly one task: **apply the student's decision (a) of 09/12/2026 on the pool C gate cases that depend on the id parity**, run the local copy of the CI job again, and record the decision in the CI report. You do not commit or push.

Working directory: `/home/hg/source/software-testing/week06`. No other sub-agent runs now.

## The student's decision (verbatim)

"Chốt chọn phương án (a) cho vấn đề 5 case gate của Pool C fail ở CI: 1. Chuyển cả 8 case gate của Pool C có đọc `body.price` theo id (C-036, C-041, C-044, C-049, C-059, C-062, C-065, C-082) sang nhóm `knownDefectCases` (ghi lý do là BUG-15), giữ nhóm gate của Pool C gồm 31 case ổn định, không phụ thuộc id chẵn/lẻ. 2. Ghi chú rõ trong `ci/CI_REPORT.md` việc danh sách lỗi đã biết trên CI khác với bảng phân loại gốc ở 8 case này. 3. Chấp nhận việc đổi tên các bước của Pool A sang "Gate – pool A …" để thống nhất mà vẫn giữ nguyên các thư mục báo cáo của Pool A."

## Read these files, and nothing else

1. `apis/pool-b/agent-runs/21_ci-bc_output.md` (the previous sub-agent's run record: what it changed and its local check) and `apis/pool-b/agent-runs/21_ci-bc_brief.md`.
2. `.github/workflows/api-tests.yml`, `postman/environments/ci.postman_environment.json`, `ci/CI_REPORT.md` (the working copies: they hold the previous sub-agent's uncommitted changes, which you keep).
3. `CLAUDE.md` › "CI/CD" (loaded for you), `skills/shared-rules.md` §2.
4. The previous local check folders `evidence/runs/20261209-04*_ci-local-bc-*/` (`results.md`, `README.md`) and its script in `/tmp/claude-1000/s/535116457231/scratchpad/ci/` (`gen.py`, `run_ci_copy.sh`): reuse them.

**Do not open** anything else, and do not change the collection, the case files or the execution files.

## What to change

1. `knownDefectCases`: add the 8 IDs above (sorted, comma-separated, no space). Result: 178 IDs (A 35, B 46, C 97).
2. `ci/CI_REPORT.md` §1 only:
   - the counts: gate 74 (A 39, B 4, C 31), known defects 178 (A 35, B 46, C 97);
   - a short paragraph "Difference from the triage tables" that names the 8 cases, says they passed in the official run on an odd setup id, that `GET /api/products/:id` returns the price as a string for an even id (BUG-15, [#15](https://github.com/thhuon/hcmus-software-testing-hw06/issues/15)), that skipping the known-defect cases in the gate changes the ids (local check: C-036, C-041, C-049, C-062, C-082 failed on even ids 22, 24, 26, 28, 32), and that the student decided on 09/12/2026 to list them under known defects so the gate does not depend on the id parity; also that, in the known-defects group, these 8 and C-042, C-045, C-046, C-058, C-061, C-063, C-105 may pass or fail with the parity, which `continue-on-error` makes harmless;
   - the pool A step rename accepted by the student (report folders unchanged), in one sentence.
3. Nothing else in the workflow, unless a step must change for the new list (it should not).

## Local check (required)

Run the whole local copy of the job again, exactly as before (one `scripts/with_backend.sh -- bash <script>` call, every call in the workflow's order, each into its own `evidence/runs/<YYYYMMDD-HHMM>_ci-local-bc2-<group>-<pool>-<run>/`, `newman_results.py --id-from assertion`). Call `scripts/with_backend.sh` only this way.

Check, citing `results.md`:
- every **gate** call: 0 failed cases; executed: A 39, B 4, C 31;
- every **known-defects** call: executed exactly the 178 listed cases; which pass;
- no case in both groups, none in neither (252 in all).
If a gate case still fails, stop: report it with its reason; do not change anything else.

## What to return (your final message)

1. The files you opened and changed.
2. Per call: evidence folder, exit code, run line and counts line of `results.md`.
3. The checks, each pass / finding.
4. `Not verified: <what> – <why>`.
