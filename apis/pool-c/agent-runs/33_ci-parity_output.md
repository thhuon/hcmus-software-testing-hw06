# Sub-agent run – pools B and C, CI: the id-parity gate cases

Brief: [33_ci-parity_brief.md](33_ci-parity_brief.md). Model: claude-opus-5-5. Started 05:09 09/12/2026, finished 05:13 09/12/2026 (from the sub-agent transcript).
Written by `extract_subagent_run.py`: the commands and the report are copied from the transcript, not retyped.

## Tool calls of the sub-agent

1. `Read: /home/hg/source/software-testing/week06/apis/pool-c/agent-runs/33_ci-parity_brief.md`
2. `Bash: cd /home/hg/source/software-testing/week06; cat apis/pool-b/agent-runs/21_ci-bc_brief.md; echo ======; cat apis/pool-b/agent-runs/21_ci-bc_output.md`
3. `Bash: cd /home/hg/source/software-testing/week06; cat .github/workflows/api-tests.yml; echo =====; cat postman/environments/ci.postman_environment.json; echo ====; cat ci/CI_REPORT.md; echo ====; awk '/^## `
4. `Bash: cd /home/hg/source/software-testing/week06; cat postman/environments/ci.postman_environment.json; echo ====; cat ci/CI_REPORT.md; echo ====; awk '/^## 2/,/^## 3/' skills/shared-rules.md`
5. `Bash: cd /home/hg/source/software-testing/week06; ls /tmp/claude-1000/s/535116457231/scratchpad/ci/; cat /tmp/claude-1000/s/535116457231/scratchpad/ci/gen.py; echo ====; head -30 /tmp/claude-1000/s/53511645`
6. `Bash: cd /home/hg/source/software-testing/week06; cat /tmp/claude-1000/s/535116457231/scratchpad/ci/check.py; echo =====; cat /tmp/claude-1000/s/535116457231/scratchpad/ci/readme.py; git log --oneline -3; g`
7. `Bash: cd /home/hg/source/software-testing/week06; python3 - <<'EOF'`
8. `Bash: cd /home/hg/source/software-testing/week06; S=/tmp/claude-1000/s/535116457231/scratchpad/ci; sed -e 's/ci-local-bc-/ci-local-bc2-/' -e 's#scratchpad/ci/summary.txt#scratchpad/ci/summary2.txt#' -e 's#s`
9. `Bash: cd /home/hg/source/software-testing/week06; S=/tmp/claude-1000/s/535116457231/scratchpad/ci; scripts/with_backend.sh -- bash $S/run_ci_copy2.sh > $S/outer2.log 2>&1; echo "outer exit $?"; tail -5 $S/o`
10. `Bash: cd /home/hg/source/software-testing/week06; S=/tmp/claude-1000/s/535116457231/scratchpad/ci; sed -e "s#20261209-04\[45\]?_ci-local-bc-\*#20261209-05??_ci-local-bc2-*#" -e "s/'-bc-gate-'/'-bc2-gate-'/"`
11. `Bash: cd /home/hg/source/software-testing/week06; D=evidence/runs/20261209-0511_ci-local-bc2-known-defects-c-main; for c in C-036 C-041 C-044 C-049 C-059 C-062 C-065 C-082 C-042 C-045 C-046 C-058 C-061 C-06`
12. `Bash: cd /home/hg/source/software-testing/week06; D=evidence/runs/20261209-0511_ci-local-bc2-known-defects-c-main; grep -n -E "^(→ )?C-0(36|41|44|49|59|62|65|82|42|45|46|58|61|63)|^→ C-105|GET http://localh`
13. `Bash: cd /home/hg/source/software-testing/week06; D=evidence/runs/20261209-0511_ci-local-bc2-known-defects-c-main; python3 - "$D/console.log" <<'EOF'`
14. `Bash: cd /home/hg/source/software-testing/week06; D=evidence/runs/20261209-0511_ci-local-bc2-known-defects-c-main; sed -n 318,360p $D/console.log | cut -c1-160`
15. `Bash: cd /home/hg/source/software-testing/week06; S=/tmp/claude-1000/s/535116457231/scratchpad/ci; cat > $S/readme2.py <<'EOF'`
16. `Bash: cd /home/hg/source/software-testing/week06; python3 - <<'EOF'`
17. `Bash: cd /home/hg/source/software-testing/week06; grep -n -E 'Step names start|^- \*\*Gate:\*\*|^- \*\*Known defects:\*\*|Where the list comes from|Same backend for both' ci/CI_REPORT.md | cut -c1-120`
18. `Read: /home/hg/source/software-testing/week06/ci/CI_REPORT.md`
19. `Bash: cd /home/hg/source/software-testing/week06; python3 - <<'EOF'`
20. `Bash: cd /home/hg/source/software-testing/week06; awk '/^## 1/,/^## 2/' ci/CI_REPORT.md | grep -n -E '\b(82|170|89|39)\b' | cut -c1-200; grep -n -E '\b(82|170|89)\b|parity|open point' .github/workflows/api-`

## Final report (verbatim)

---

I applied the student's decision (a), and the new local copy of the CI job has a clean gate: 0 failed cases in every gate call, with A 39, B 4 and C 31 executed. Nothing is committed or pushed.

## 1. Files opened and changed

**Opened (all on the brief's list):**
- `apis/pool-b/agent-runs/21_ci-bc_brief.md` and `21_ci-bc_output.md`
- `.github/workflows/api-tests.yml`, `postman/environments/ci.postman_environment.json`, `ci/CI_REPORT.md`
- `skills/shared-rules.md` §2 (`CLAUDE.md` was already loaded)
- The previous local-check folder `evidence/runs/20261209-0450_ci-local-bc-gate-c-main/` (`README.md`, `results.md`)
- The scratchpad scripts `gen.py`, `run_ci_copy.sh`, `check.py`, `readme.py`
- To fill the evidence READMEs I also read the new run's `console.log` (product ids of the price read-back cases).

**Changed:**
- `postman/environments/ci.postman_environment.json`: only the `knownDefectCases` value. I added C-036, C-041, C-044, C-049, C-059, C-062, C-065 and C-082, so it now holds 178 IDs (A 35, B 46, C 97), sorted, comma-separated, no spaces.
- `ci/CI_REPORT.md` §1 only:
  - The step-names sentence now records the pool A rename the student accepted (report folders unchanged).
  - Gate count: 74 (A 39, B 4, C 31).
  - Known-defects count: 178 (A 35, B 46, C 97), described as the 170 triage IDs plus the 8.
  - "Where the list comes from" now says 170 triage IDs plus 8.
  - New bullet "Difference from the triage tables", before "How a group is selected". It has every point the brief asked for: the 8 IDs, the pass on odd ids in the official run, BUG-15 with the #15 link, the even ids 22/24/26/28/32 from the previous local check, the student's decision of 09/12/2026, and the cases that may pass or fail with the parity under `continue-on-error`. It also cites the new local check.
  - The "Same backend" bullet no longer says "open point"; it points to the new gate result.
- `.github/workflows/api-tests.yml`: no change from me. No step needed one; it still holds the previous sub-agent's uncommitted changes.
- 20 new evidence folders `evidence/runs/20261209-05??_ci-local-bc2-*`. I wrote their `README.md` Results sections with a script, then fixed my own wrong slice in the Counts line of those 20 READMEs before reporting. The raw run files are untouched.
- New scratchpad scripts in `/tmp/claude-1000/s/535116457231/scratchpad/ci/`: `gen2.py`, `run_ci_copy2.sh`, `check2.py` and `readme2.py`. `run_ci_copy2.sh` is identical to `run_ci_copy.sh` apart from the folder names and the summary file.

## 2. Local run, per call

All 20 calls ran through one `scripts/with_backend.sh -- bash /tmp/claude-1000/s/535116457231/scratchpad/ci/run_ci_copy2.sh`, which exited 0. Each call has its own folder under `evidence/runs/`.

| Folder | Exit | Run line (`results.md`) | Counts line |
| --- | --- | --- | --- |
| 20261209-0509_ci-local-bc2-gate-a-main | 0 | 1 iteration(s), 109 request(s), 144 assertion(s), 0 failed | 20 executed, 20 passed, 0 failed |
| 20261209-0510_ci-local-bc2-gate-a-forgot-data | 0 | 11 iteration(s), 2 request(s), 4 assertion(s), 0 failed | 1 executed, 1 passed, 0 failed |
| 20261209-0510_ci-local-bc2-gate-a-reset-data | 0 | 29 iteration(s), 72 request(s), 108 assertion(s), 0 failed | 18 executed, 18 passed, 0 failed |
| 20261209-0510_ci-local-bc2-gate-b-main | 0 | 1 iteration(s), 27 request(s), 47 assertion(s), 0 failed | 4 executed, 4 passed, 0 failed |
| 20261209-0510_ci-local-bc2-gate-b-accepted | 0 | 12 iteration(s), 0 request(s), 0 assertion(s), 0 failed | 0 executed |
| 20261209-0510_ci-local-bc2-gate-b-rejected | 0 | 9 iteration(s), 0 request(s), 0 assertion(s), 0 failed | 0 executed |
| 20261209-0510_ci-local-bc2-gate-c-main | 0 | 1 iteration(s), 90 request(s), 158 assertion(s), 0 failed | 31 executed, 31 passed, 0 failed |
| 20261209-0510_ci-local-bc2-gate-c-post | 0 | 29 iteration(s), 0 request(s), 0 assertion(s), 0 failed | 0 executed |
| 20261209-0510_ci-local-bc2-gate-c-put | 0 | 27 iteration(s), 0 request(s), 0 assertion(s), 0 failed | 0 executed |
| 20261209-0510_ci-local-bc2-gate-c-delete | 0 | 9 iteration(s), 0 request(s), 0 assertion(s), 0 failed | 0 executed |
| 20261209-0510_ci-local-bc2-known-defects-a-main | 1 | 1 iteration(s), 53 request(s), 92 assertion(s), 20 failed | 14 executed, 0 passed, 14 failed |
| 20261209-0511_ci-local-bc2-known-defects-a-forgot-data | 1 | 11 iteration(s), 20 request(s), 40 assertion(s), 10 failed | 10 executed, 0 passed, 10 failed |
| 20261209-0511_ci-local-bc2-known-defects-a-reset-data | 1 | 29 iteration(s), 44 request(s), 66 assertion(s), 21 failed | 11 executed, 0 passed, 11 failed |
| 20261209-0511_ci-local-bc2-known-defects-b-main | 1 | 1 iteration(s), 191 request(s), 343 assertion(s), 45 failed | 25 executed, 0 passed, 25 failed |
| 20261209-0511_ci-local-bc2-known-defects-b-accepted | 1 | 12 iteration(s), 108 request(s), 216 assertion(s), 20 failed | 12 executed, 0 passed, 12 failed |
| 20261209-0511_ci-local-bc2-known-defects-b-rejected | 1 | 9 iteration(s), 81 request(s), 153 assertion(s), 16 failed | 9 executed, 0 passed, 9 failed |
| 20261209-0511_ci-local-bc2-known-defects-c-main | 1 | 1 iteration(s), 152 request(s), 235 assertion(s), 31 failed | 32 executed, 8 passed, 24 failed |
| 20261209-0512_ci-local-bc2-known-defects-c-post | 1 | 29 iteration(s), 145 request(s), 319 assertion(s), 55 failed | 29 executed, 0 passed, 29 failed |
| 20261209-0512_ci-local-bc2-known-defects-c-put | 1 | 27 iteration(s), 189 request(s), 351 assertion(s), 52 failed | 27 executed, 0 passed, 27 failed |
| 20261209-0512_ci-local-bc2-known-defects-c-delete | 1 | 9 iteration(s), 63 request(s), 108 assertion(s), 14 failed | 9 executed, 0 passed, 9 failed |

## 3. Checks

- **Every gate call has 0 failed cases:** pass. Executed: A 39 (20 + 1 + 18), B 4, C 31.
- **Known-defects calls ran exactly the 178 listed cases:** pass. All 178 listed IDs ran, each once, and nothing outside the list ran. Each folder's README "Group check" says every executed case is in the list.
  - **Which pass:** only the 8 moved cases, all in `known-defects-c-main`. Their price read-backs got odd product ids: C-036 → 43, C-041 → 45, C-044 → 47, C-049 → 51, C-059 → 53, C-062 → 55, C-065 → 57, C-082 → 65.
  - **Which fail:** the other 170 listed cases. C-042, C-045, C-046, C-058, C-061 and C-063 failed on even ids 46, 48, 50, 52, 54 and 56, with the string price.
  - **C-105:** also failed, on the same string-price assertion. Its read-backs used ids 75 and 76; I did not pin which of them the failure belongs to.
  - **Change from the previous check:** C-045, C-046 and C-061 passed there on odd ids and fail here, as the CI report now says they may.
- **No case in both groups, none in neither:** pass. Gate 74 + known defects 178 = 252, and no ID appears in both.

## 4. Not verified

- Not verified: the run on the GitHub runner – it only runs after you push.
- Not verified: that the runner gives the same product ids as this local run – the job uses the same seed and call order, but I could not check it here. The gate no longer depends on the parity either way.
- Not verified: which of C-105's two read-backs (ids 75 and 76) the failure belongs to – it does not change any result or count.
