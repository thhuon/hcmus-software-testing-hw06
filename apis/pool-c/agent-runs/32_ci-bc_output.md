# Sub-agent run – pools B and C, CI workflow and known-defect list

Brief: [32_ci-bc_brief.md](32_ci-bc_brief.md). Model: claude-opus-5-5. Started 04:48 09/12/2026, finished 04:54 09/12/2026 (from the sub-agent transcript).
Written by `extract_subagent_run.py`: the commands and the report are copied from the transcript, not retyped.

## Tool calls of the sub-agent

1. `Read: /home/hg/source/software-testing/week06/apis/pool-b/agent-runs/21_ci-bc_brief.md`
2. `Bash: awk '/^## CI pipeline/,/^## [^C]/' skills/api-test-automation/SKILL.md | head -80; echo ======; awk '/^## 2/,/^## 3/' skills/shared-rules.md`
3. `Bash: cat .github/workflows/api-tests.yml; echo =====; cat postman/environments/ci.postman_environment.json`
4. `Bash: cat ci/CI_REPORT.md; echo =====; cat apis/pool-a/agent-runs/13_ci-workflow_brief.md`
5. `Bash: python3 -c "`
6. `Bash: for p in b c; do echo "##### POOL $p"; awk '/^## 1/,/^## 2/' apis/pool-$p/04_execution.md; echo "----- §3"; awk '/^## 3/,/^## 4/' apis/pool-$p/04_execution.md; done`
7. `Bash: for p in b c; do echo "##### POOL $p"; grep -n '^##' apis/pool-$p/04_execution.md; done`
8. `Bash: cat > /tmp/claude-1000/s/535116457231/scratchpad/ids.py <<'EOF'`
9. `Bash: grep -n '^| C-06[6-9] \|^| C-070 ' apis/pool-c/04_execution.md | cut -c1-300; sed -n 17,24p apis/pool-c/04_execution.md | cut -c1-600; sed -n 169,190p apis/pool-c/04_execution.md | cut -c1-500`
10. `Bash: for d in evidence/runs/20261209-0331_official-pool-b-* evidence/runs/20261209-0337_official-pool-c-*; do echo "== $d"; cat $d/command.txt; echo; head -5 $d/results.md; done`
11. `Bash: grep -n '^#' postman/COLLECTION_DESIGN.md | sed -n '1,200p' | grep -n '9\.\|10\.' ; for f in postman/data/fr08_*.json postman/data/fr15_*.json; do python3 -c "import json,sys;d=json.load(open(sys.argv`
12. `Bash: sed -n 898,916p postman/COLLECTION_DESIGN.md; echo ====; sed -n 1377,1420p postman/COLLECTION_DESIGN.md`
13. `Bash: cat > /tmp/claude-1000/s/535116457231/scratchpad/env.py <<'EOF'`
14. `Bash: cat > /tmp/claude-1000/s/535116457231/scratchpad/wf.py <<'EOF'`
15. `Bash: cat > /tmp/claude-1000/s/535116457231/scratchpad/cmp.py <<'EOF'`
16. `Bash: sed -n 1,30p skills/scripts/run_with_evidence.sh | grep -n '^#'; sed -n 1,25p scripts/with_backend.sh | grep '^#'; ls skills/api-test-automation/scripts/`
17. `Bash: mkdir -p /tmp/claude-1000/s/535116457231/scratchpad/ci && cd /home/hg/source/software-testing/week06 && cat > /tmp/claude-1000/s/535116457231/scratchpad/ci/gen.py <<'EOF'`
18. `Bash: scripts/with_backend.sh -- bash /tmp/claude-1000/s/535116457231/scratchpad/ci/run_ci_copy.sh > /tmp/claude-1000/s/535116457231/scratchpad/ci/outer.log 2>&1; echo "outer exit $?"; tail -5 /tmp/claude-1`
19. `Bash: cat > /tmp/claude-1000/s/535116457231/scratchpad/ci/check.py <<'EOF'`
20. `Bash: for D in evidence/runs/20261209-0450_ci-local-bc-gate-c-main evidence/runs/20261209-0451_ci-local-bc-known-defects-c-main; do echo "== $D"; grep -n 'X-Student-Id: .* GET http://localhost:3000/api/prod`
21. `Bash: D=evidence/runs/20261209-0450_ci-local-bc-gate-c-main; grep -n -E 'GET http://localhost:3000/api/products/(22|24|26|28|32)\b' $D/console.log; grep -n -E '^ +[0-9]+\. +AssertionError' $D/console.log; g`
22. `Bash: for D in evidence/runs/20261209-0450_ci-local-bc-gate-c-main evidence/runs/20261209-0450_ci-local-bc-gate-b-accepted; do grep -m2 -n "skip" $D/console.log; grep -c "skip" $D/console.log; grep -n -A12 `
23. `Bash: python3 - <<'EOF'`
24. `Bash: cat > /tmp/claude-1000/s/535116457231/scratchpad/rep.py <<'EOF'`
25. `Bash: awk '/^## 1/,/^## 2/' ci/CI_REPORT.md | grep -n -i -E 'three|six|\b39\b|\b35\b|pool a|A-0' | cut -c1-200; git status --short`
26. `Bash: for d in evidence/runs/20261209-04[45]?_ci-local-bc-*; do echo "$(basename $d) exit=$(cat $d/exit_code.txt)"; grep -E '^(Run of|Cases|[0-9]+ case|\*\*|Counts|Executed)' $d/results.md | head -3; done 2`
27. `Bash: cat evidence/runs/20261209-0450_ci-local-bc-gate-c-main/README.md; ls evidence/runs/20261208-1415_ci-local-* -d 2>/dev/null | head -2; tail -15 $(ls -d evidence/runs/20261208-1415_ci-local-* | head -1`
28. `Bash: cat > /tmp/claude-1000/s/535116457231/scratchpad/ci/readme.py <<'EOF'`
29. `Bash: python3 - <<'EOF'`
30. `Bash: git diff .github/workflows/api-tests.yml | head -60`

## Final report (verbatim)

---

Pools B and C are in the CI workflow and the list is updated. The local copy of the job found one problem: **5 pool C gate cases fail** (C-036, C-041, C-049, C-062, C-082). The cause is the id-parity risk the brief predicted (BUG-15). I did not apply any fix; the options are in section 4.

## 1. Files opened and files changed

**Opened (all from the brief's list):**
- `CLAUDE.md` (loaded), `skills/api-test-automation/SKILL.md` › "CI pipeline", `skills/shared-rules.md` §2.
- `.github/workflows/api-tests.yml`, `postman/environments/ci.postman_environment.json`, `ci/CI_REPORT.md`, `apis/pool-a/agent-runs/13_ci-workflow_brief.md`.
- The collection-level pre-request script and the top-level folder names, read with a script. I also used a script to check that every workflow `--folder` name exists in the collection.
- `apis/pool-b/04_execution.md` and `apis/pool-c/04_execution.md` §1 and §3, parsed by script.
- `command.txt` and the first lines of `results.md` of the 7 official run folders, and the official pool C main `report.json` (to list which cases check `body.price`).
- `postman/COLLECTION_DESIGN.md` §9.11 and §10.11.

**Outside the list (small, no value changed because of them):**
- The top-level keys of the 5 B/C data files, to confirm each row has `caseId`.
- The usage comment lines of `skills/scripts/run_with_evidence.sh` and `scripts/with_backend.sh`.
- Pool C `04_execution.md` §2 (C-066..C-070) and a few rows of its §4 id-parity table, which a grep returned.
- The README of one pool A local-check folder, as a format model.

**Changed (nothing committed or pushed):**
- `postman/environments/ci.postman_environment.json`: `knownDefectCases` only.
- `.github/workflows/api-tests.yml`
- `ci/CI_REPORT.md`: the header table rows "Test command" and "Report artifact", and §1. §2–§4 are untouched.
- 20 new evidence folders `evidence/runs/20261209-04{49..52}_ci-local-bc-*/`. Their `README.md` Results sections are written by the agent (shared rules §2).

The collection, the case files and the execution files are unchanged. My scripts are in `/tmp/claude-1000/s/535116457231/scratchpad/ci/` (`gen.py` builds `run_ci_copy.sh` from the workflow YAML).

## 2. Diff summary

**`knownDefectCases`:** 35 → 170 IDs, sorted, comma-separated with no spaces. Pool A's 35 are unchanged.
- **Pool B, 46 added:** all §3 rows; every failed case of the official runs. B-025, B-029, B-030 and B-047 stay in the gate.
- **Pool C, 89 added:** all §3 rows. The 39 passing cases stay in the gate; C-066..C-070 are not automated.
- A script checked that §3 equals the set of failed cases for both pools: no case missing, none extra, no duplicates.

**Workflow:** 14 steps added.
- **Gate:** 7 steps after pool A's gate steps (pool B main / accepted / rejected, pool C main / post / put / delete).
- **Known defects:** the same 7 steps after pool A's known-defects steps, each with `continue-on-error: true`.
- **All steps:** `if: ${{ !cancelled() && steps.wait-api.outcome == 'success' }}` and `--env-var "ciGroup=…"`. Reports go to `reports/ci/<group>-pool-<b|c>-<run>/`.
- **Header comment:** updated.
- **Pool A step names:** renamed to "Gate – pool A …" / "Known defects – pool A …" so every step name starts with the group and the pool. Their report folders are unchanged. Revert this if you want pool A untouched.
- **Checks:** a script compared the `--folder`/`-d` lists of all 14 new steps with the official `command.txt` files (all match), and the YAML parses.

**CI_REPORT §1:**
- Counts: gate 82 (A 39 / B 4 / C 39); known defects 170 (A 35 / B 46 / C 89). C-066..C-070 are noted as not in CI.
- A table of the 10 calls per group with their folders, data files and report folders.
- "Where the list comes from" now cites the three §3 tables.
- New: the B/C setup behaviour in gate data-driven calls (see section 4).
- The "Same backend" bullet now states the pool C id dependency and the open point.

## 3. Local run evidence (raw)

All 20 calls ran in the workflow's order through one `scripts/with_backend.sh -- bash run_ci_copy.sh` (one backend; outer exit 0).

| Folder | Exit | Run line (`results.md`) | Counts line |
| --- | --- | --- | --- |
| 0449_ci-local-bc-gate-a-main | 0 | 1 iteration(s), 109 request(s), 144 assertion(s), 0 failed | 20 executed, 20 passed, 0 failed |
| 0449_…-gate-a-forgot-data | 0 | 11 iteration(s), 2 request(s), 4 assertion(s), 0 failed | 1 executed, 1 passed, 0 failed |
| 0449_…-gate-a-reset-data | 0 | 29 iteration(s), 72 request(s), 108 assertion(s), 0 failed | 18 executed, 18 passed, 0 failed |
| 0449_…-gate-b-main | 0 | 1 iteration(s), 27 request(s), 47 assertion(s), 0 failed | 4 executed, 4 passed, 0 failed |
| 0450_…-gate-b-accepted | 0 | 12 iteration(s), 0 request(s), 0 assertion(s), 0 failed | 0 executed |
| 0450_…-gate-b-rejected | 0 | 9 iteration(s), 0 request(s), 0 assertion(s), 0 failed | 0 executed |
| **0450_…-gate-c-main** | **1** | 1 iteration(s), 127 request(s), 227 assertion(s), **5 failed** | 39 executed, 34 passed, **5 failed** |
| 0450_…-gate-c-post | 0 | 29 iteration(s), 0 request(s), 0 assertion(s), 0 failed | 0 executed |
| 0450_…-gate-c-put | 0 | 27 iteration(s), 0 request(s), 0 assertion(s), 0 failed | 0 executed |
| 0450_…-gate-c-delete | 0 | 9 iteration(s), 0 request(s), 0 assertion(s), 0 failed | 0 executed |
| 0450_…-known-defects-a-main | 1 | 1 iteration(s), 53 request(s), 92 assertion(s), 20 failed | 14 executed, 0 passed, 14 failed |
| 0451_…-known-defects-a-forgot-data | 1 | 11 iteration(s), 20 request(s), 40 assertion(s), 10 failed | 10 / 0 / 10 |
| 0451_…-known-defects-a-reset-data | 1 | 29 iteration(s), 44 request(s), 66 assertion(s), 21 failed | 11 / 0 / 11 |
| 0451_…-known-defects-b-main | 1 | 1 iteration(s), 191 request(s), 343 assertion(s), 45 failed | 25 / 0 / 25 |
| 0451_…-known-defects-b-accepted | 1 | 12 iteration(s), 108 request(s), 216 assertion(s), 20 failed | 12 / 0 / 12 |
| 0451_…-known-defects-b-rejected | 1 | 9 iteration(s), 81 request(s), 153 assertion(s), 16 failed | 9 / 0 / 9 |
| 0451_…-known-defects-c-main | 1 | 1 iteration(s), 115 request(s), 166 assertion(s), 28 failed | 24 executed, **3 passed**, 21 failed |
| 0451_…-known-defects-c-post | 1 | 29 iteration(s), 145 request(s), 319 assertion(s), 55 failed | 29 / 0 / 29 |
| 0451_…-known-defects-c-put | 1 | 27 iteration(s), 189 request(s), 351 assertion(s), 52 failed | 27 / 0 / 27 |
| 0452_…-known-defects-c-delete | 1 | 9 iteration(s), 63 request(s), 108 assertion(s), 14 failed | 9 / 0 / 9 |

**Gate failures** (`20261209-0450_ci-local-bc-gate-c-main`; failure lines 2029–2049 of `console.log`). In each case only the read-back price assertion fails, on an even id; the same case got an odd id in the official run (pool C `04_execution.md` §4).

| Case | Product id (`console.log` line) | Official run id | First failure |
| --- | --- | --- | --- |
| C-036 | 22 (l. 403) | 23 | `C-036 read-back: GET /api/products/:id → body.price == 100000 (assumption): expected '100000' to deeply equal 100000` |
| C-041 | 24 (l. 448) | 25 | same message as C-036 |
| C-049 | 26 (l. 617) | 31 | `body.price == 0.5 … expected '0.5' to deeply equal 0.5` |
| C-062 | 28 (l. 748) | 35 | `body.price == 100000 … expected '100000'` |
| C-082 | 32 (l. 1161) | 47 | same |

**Cause:** the read-back by id returns the price as a string for an even id (BUG-15). The 24 skipped known-defect cases of `FR-15 Main` no longer create their products, so the gate cases' setup products get different ids than in the official run.

## 4. Checks

- **Gate, 0 failed cases:** finding.
  - Pools A and B: pass (A 39/39, B 4/4).
  - Pool C: 34/39; the 5 failures above.
- **Gate, executed cases = the official runs' passing cases:** pass. A 39, B 4, C 39 executed. A script checked that no executed gate ID is in `knownDefectCases`, and gate plus known-defects covers all 252 automated cases.
- **Known defects, executed = exactly the listed cases:** pass. 170 executed (A 35, B 46, C 89); every listed ID ran once, none outside the list.
  - 167 fail.
  - **C-045, C-046, C-061 pass:** their products got odd ids (53, 55, 57). In the official run they failed only on the even-id string price.
  - All other listed cases fail. That includes C-042, C-058 and C-063 (ids 52, 56, 58), C-083 and C-105.
- **No case in both groups, none in neither:** pass. The intersection is empty and the union is 252 = A 74 + B 50 + C 128.
- **Gate data-driven calls of pools B and C send no request:** this is how the existing skip script behaves, not a failure. The setup requests of `FR-08 Setup` / `FR-15 Setup` take the row's `caseId` and are skipped, so the call exits 0 with "0 request(s)". The 108 skip lines in `gate-b-accepted/console.log` show it. This is documented in CI_REPORT §1.

**Options for the student (the gate failure; none applied):**
- **(a) Recommended:** move every pool C gate case whose result depends on the id parity into `knownDefectCases`, with BUG-15 as the reason.
  - That is the 8 gate cases that assert `body.price` on `GET /api/products/:id` (from `report.json` of the official and local main runs): C-036, C-041, C-044, C-049, C-059, C-062, C-065, C-082. C-044, C-059 and C-065 passed here on odd ids (25, 27, 29), but would shift once the other five are skipped.
  - Result: gate pool C 31, known defects pool C 97. Gate cases would no longer depend on parity.
  - Cost: in the known-defects group, these and C-042/C-045/C-046/C-058/C-061/C-063/C-105 pass or fail depending on parity. This is harmless under `continue-on-error`, but it must be stated in CI_REPORT. It also drifts slightly from the rule "list = §3 rows", so it needs a note.
- **(b)** Move only the 5 cases that failed. Not recommended: skipping them shifts the ids of later gate cases (C-044, C-059, C-065 …), which may then fail. Each change of the list would need a new local check.
- **(c)** Make the setup of the price read-back cases independent of parity, for example by creating products until the id is odd.
  - This is a collection and case change; only the student can decide it.
  - It hides BUG-15 inside those cases. BUG-15 stays covered by C-042, C-058, C-063 and C-105 only if their parity is fixed the other way.
- **(d)** Keep the failures in the gate and accept a red job. This conflicts with the "all passing" sample run.

## 5. Not verified

- Not verified: the run on the GitHub runner (`npm ci` of `sqlite3`, the artifact upload, step names in the UI) – it runs only after the orchestrator pushes.
- Not verified: option (a) – the brief says not to apply an option. I made no run with the 8 IDs moved, so its gate result is unknown. A rerun of the whole job copy is needed after the student's decision.
- Not verified: whether pool B cases depend on any id count – none failed here, but only one ordering was run.
- Not verified: the runner gives the same product ids as the local backend – the job uses the same seed and the same call order, so it is expected to, but this is not checked.
