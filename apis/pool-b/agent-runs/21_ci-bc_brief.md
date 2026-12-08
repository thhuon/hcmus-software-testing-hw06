# Sub-agent brief – pools B and C, CI workflow and known-defect list

Sent by the orchestrator (Claude Code, claude-opus-5-5) on 09/12/2026 to a fresh general-purpose sub-agent. Verbatim below. The same brief is saved as `apis/pool-c/agent-runs/32_ci-bc_brief.md` (one sub-agent for both pools: the workflow and the CI environment are shared files).

---

You are a sub-agent. Do exactly one task: **add pools B and C to the CI pipeline** (gate and known-defects groups), check it with a local run that copies the job, and update the CI report's configuration section. You do not commit or push: the orchestrator does, and that push starts the real GitHub Actions run.

Working directory: `/home/hg/source/software-testing/week06`. No other sub-agent runs now.

## Read these files, and nothing else

1. `CLAUDE.md` › "CI/CD (brief §6)" and "Parallel sessions" (loaded for you); `skills/api-test-automation/SKILL.md` › "CI pipeline"; `skills/shared-rules.md` §2.
2. `.github/workflows/api-tests.yml`, `postman/environments/ci.postman_environment.json`, `ci/CI_REPORT.md`, and `apis/pool-a/agent-runs/13_ci-workflow_brief.md` (how pool A's part was built).
3. The collection-level pre-request script of `postman/HW06_EShop_API.postman_collection.json` (read with a script; do not print the folders): it skips by `ciGroup` and `knownDefectCases`.
4. The confirmed triage: `apis/pool-b/04_execution.md` and `apis/pool-c/04_execution.md` (§1 results, §3 verdicts); the official runs' `command.txt` in `evidence/runs/20261209-0331_official-pool-b-*/` and `evidence/runs/20261209-0337_official-pool-c-*/` (the folders and data files of each call).
5. `postman/COLLECTION_DESIGN.md` §9.11 and §10.11 (the id-parity note of pool C, batch R2 row).

**Do not open** anything else (not the code, not `bugs/`, not other evidence folders). Do not change the collection, the case files or the execution files.

## What to change

1. **`knownDefectCases`** (CI environment): add every case of pools B and C that failed in the official runs (every row of §3 of the two execution files, whatever its verdict: product defect, precondition not met, spec gap). Keep pool A's IDs. Sorted, comma-separated, no space.
2. **Workflow:** after pool A's steps of each group, add pool B's three calls and pool C's four calls, with the folders and data files of the official runs (`command.txt`), in the same style: `--env-var "ciGroup=gate"` / `"ciGroup=known-defects"`, `if: ${{ !cancelled() && steps.wait-api.outcome == 'success' }}`, `continue-on-error: true` on known-defects only, reports in `reports/ci/<group>-pool-<b|c>-<run>/`. Step names start with the group and the pool (`Gate – pool B main folders` …). Keep the order: all gate steps (A, B, C), then all known-defects steps (A, B, C). Update the header comment. One backend for the whole job, as now.
3. **`ci/CI_REPORT.md` §1:** update the counts (gate / known-defects per pool and in total), the list of calls and report folders, the "Where the list comes from" sentence (now three triage tables), and anything else §1 says about pool A only. Do not touch §2–§4.

## Local check (required): copy the job

Run every Newman call of the new workflow, in the workflow's order, against **one** backend started once, as the job does: one `scripts/with_backend.sh -- bash <your script>` call. Your script (in `/tmp/claude-1000/s/535116457231/scratchpad/ci/`) runs each call through `skills/scripts/run_with_evidence.sh evidence/runs/<YYYYMMDD-HHMM>_ci-local-bc-<group>-<pool>-<run> --run-by agent --info "purpose=local copy of the CI job" …` with `-e postman/environments/ci.postman_environment.json --env-var "ciGroup=…"`, then `newman_results.py --id-from assertion`. Call `scripts/with_backend.sh` only this way (any argument starts a backend).

Then check, citing `results.md` / `console.log`:
- every **gate** call: 0 failed cases; the cases executed are exactly the passing cases of the official runs (pool A 39, pool B 4, pool C 39);
- every **known-defects** call: the cases executed are exactly the listed ones; say which of them fail and which pass;
- no case runs in both groups, none in neither.

**If a gate case fails:** do not change any assertion, request or case. Find why in `console.log` / `report.json`. Expected risk: pool C's read-back by id returns the price as a string for an **even** id (BUG-15, `COLLECTION_DESIGN.md` §10.11 R2 row), and skipping the known-defect cases changes how many products exist before each gate case, so a case that passed on an odd id in the official run may get an even id here. Report each failing gate case with its setup id and the reason, and propose options for the student (for example: (a) list the cases whose pass depends on the id parity under known-defects, with BUG-15 as the reason; (b) another option you find). Do not apply an option yourself.

## What to return (your final message)

1. The files you opened and the files you changed.
2. The diff summary: IDs added to `knownDefectCases` (count per pool), steps added.
3. **Local run evidence (raw):** per call, the evidence folder, the exit code, and the run line and counts line of `results.md`; the gate failures if any, with their first failure line.
4. The checks above, each with pass / finding.
5. `Not verified: <what> – <why>`.
