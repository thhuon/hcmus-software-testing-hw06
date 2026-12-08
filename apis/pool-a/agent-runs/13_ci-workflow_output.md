# Sub-agent run – Pool A, CI workflow: draft and local check

Brief: [13_ci-workflow_brief.md](13_ci-workflow_brief.md). Model: claude-opus-5-5. Started 14:12 08/12/2026, finished 14:20 08/12/2026 (from the sub-agent transcript).
Written by `extract_subagent_run.py`: the commands and the report are copied from the transcript, not retyped.

## Tool calls of the sub-agent

1. `Read: /home/hg/source/software-testing/week06/apis/pool-a/agent-runs/13_ci-workflow_brief.md`
2. `Bash: cd /home/hg/source/software-testing/week06; sed -n '1,200p' skills/shared-rules.md | head -150; echo ----; grep -n "Core rules\|Run and triage\|CI pipeline\|^## \|^### " skills/api-test-automation/SKI`
3. `Bash: cd /home/hg/source/software-testing/week06; grep -n "Core rules" skills/api-test-automation/SKILL.md; grep -n "^## \|^### " skills/api-test-automation/SKILL.md`
4. `Bash: cd /home/hg/source/software-testing/week06; sed -n '36,43p;128,189p' skills/api-test-automation/SKILL.md; echo -----; cat skills/api-test-automation/templates/api-tests.yml`
5. `Bash: cd /home/hg/source/software-testing/week06; cat apis/pool-a/04_execution.md`
6. `Bash: cd /home/hg/source/software-testing/week06; cat postman/COLLECTION_DESIGN.md; ls postman postman/data postman/environments; cat package.json; cat postman/environments/local.postman_environment.json`
7. `Bash: cd /home/hg/source/software-testing/week06; grep -n "^#\|data-driven\|caseId\|iteration" postman/COLLECTION_DESIGN.md | head -80`
8. `Bash: cd /home/hg/source/software-testing/week06; sed -n '19,55p;104,116p;176,236p' postman/COLLECTION_DESIGN.md`
9. `Bash: cd /home/hg/source/software-testing/week06; ls evidence/runs/ | head -50; for d in evidence/runs/20261208-1357_official-pool-a-*; do echo "== $d"; ls $d; cat $d/command.txt; head -5 $d/results.md; don`
10. `Bash: mkdir -p /tmp/claude-1000/s/511220597062/scratchpad; cat > /tmp/claude-1000/s/511220597062/scratchpad/inspect.py <<'EOF'`
11. `Bash: cd /home/hg/source/software-testing/week06; python3 -c "`
12. `Bash: cd /home/hg/source/software-testing/week06; npx newman --version; npx newman run --help | grep -n -i "env-var\|reporter\|bail\|suppress" ; grep -rn "skipRequest" node_modules/postman-runtime/lib --inc`
13. `Bash: cd /home/hg/source/software-testing/week06; grep -n "SKIP_REQUEST\|skipRequest\|shouldSkipExecution\|skip" node_modules/postman-runtime/lib/runner/extensions/event.command.js | head -40; sed -n 20,30p`
14. `Bash: cd /home/hg/source/software-testing/week06; grep -n "X-Student-Id" postman/HW06_EShop_API.postman_collection.json | head; python3 - <<'EOF'`
15. `Bash: cd /home/hg/source/software-testing/week06; S=/tmp/claude-1000/s/511220597062/scratchpad; cp postman/HW06_EShop_API.postman_collection.json $S/collection.orig.json; cat > $S/add_skip.py <<'EOF'`
16. `Bash: cd /home/hg/source/software-testing/week06; python3 - <<'EOF'`
17. `Bash: cd /home/hg/source/software-testing/week06; curl -s -o /dev/null -w "%{http_code}\n" http://localhost:3000/api/products; ss -ltnp 2>/dev/null | grep ':3000' ; grep -n "mkdir\|mkdirp" node_modules/newm`
18. `Bash: ps -o pid,ppid,lstart,cmd -p 616353; readlink /proc/616353/cwd`
19. `Bash: mkdir -p /home/hg/source/software-testing/week06/.github/workflows`
20. `Write: /home/hg/source/software-testing/week06/.github/workflows/api-tests.yml`
21. `Bash: cd /home/hg/source/software-testing/week06; python3 -c "import yaml,sys; d=yaml.safe_load(open(sys.argv[1])); print('parsed OK'); [print(repr(s.get('name')), '| if:', s.get('if'), '| coe:', s.get('con`
22. `Edit: /home/hg/source/software-testing/week06/.github/workflows/api-tests.yml`
23. `Bash: cd /home/hg/source/software-testing/week06; sed -n 1,60p skills/scripts/run_with_evidence.sh | grep -n "usage\|Usage\|--info\|--run-by\|--version-cmd" | head; date +%Y%m%d-%H%M; ps -o pid,lstart,cmd -`
24. `Bash: cat > /tmp/claude-1000/s/511220597062/scratchpad/runs.sh <<'EOF'`
25. `Bash: cd /home/hg/source/software-testing/week06; for d in evidence/runs/20261208-1415_ci-local-gate-*; do echo "=== $d exit=$(cat $d/exit_code.txt)"; cat $d/results.md | head -3; grep -A3 "^| Case\|^Execut`
26. `Bash: cd /home/hg/source/software-testing/week06; d=evidence/runs/20261208-1415_ci-local-gate-main; grep -n "A-073\|A-075" $d/console.log | head -20; grep -n "total run duration\|Start\|End" $d/console.log `
27. `Bash: cd /home/hg/source/software-testing/week06; python3 - <<'EOF'`
28. `Bash: S=/tmp/claude-1000/s/511220597062/scratchpad; curl -s -o /dev/null -w "%{http_code}\n" http://localhost:3000/api/products; TS=$(date +%Y%m%d-%H%M); for r in main forgot-data reset-data; do $S/runs.sh `
29. `Bash: S=/tmp/claude-1000/s/511220597062/scratchpad; TS=$(date +%Y%m%d-%H%M); $S/runs.sh $TS none main 2>&1 | tail -2; ls /home/hg/source/software-testing/week06/evidence/runs | grep ci-local`
30. `Bash: cat > /tmp/claude-1000/s/511220597062/scratchpad/verify.py <<'EOF'`
31. `Bash: cd /home/hg/source/software-testing/week06; DIR=evidence/runs/$(date +%Y%m%d-%H%M)_ci-local-unknown-group-forgot-data; skills/scripts/run_with_evidence.sh "$DIR" --run-by agent --info "base URL=http:/`
32. `Bash: cd /home/hg/source/software-testing/week06; cat evidence/runs/20261208-1415_ci-local-gate-main/README.md; echo ======; sed -n '/## Results/,$p' evidence/runs/20261208-1357_official-pool-a-forgot-data/`
33. `Bash: cat > /tmp/claude-1000/s/511220597062/scratchpad/readme.py <<'EOF'`
34. `Bash: cd /home/hg/source/software-testing/week06/evidence/runs; sed -i 's/\*\* 1 cases \(.*\)in 'knownDefectCases'/** 1 case \1in 'knownDefectCases'/' 20261208-1415_ci-local-*/README.md; grep -h "Not run" 2`
35. `Bash: cd /home/hg/source/software-testing/week06/evidence/runs; python3 - <<'EOF'`
36. `Bash: cd /home/hg/source/software-testing/week06/evidence/runs/20261208-1417_ci-local-unknown-group-forgot-data; grep -n "A-0" results.md | cut -c1-60 | head -3; python3 - <<'EOF'`
37. `Bash: cd /home/hg/source/software-testing/week06/evidence/runs; python3 - <<'EOF'`
38. `Bash: cd /home/hg/source/software-testing/week06; python3 - <<'EOF'`
39. `Bash: cd /home/hg/source/software-testing/week06; python3 - <<'EOF'`
40. `Bash: cd /home/hg/source/software-testing/week06; python3 - <<'EOF'`
41. `Bash: cd /home/hg/source/software-testing/week06; python3 -c "import yaml,sys; yaml.safe_load(open(sys.argv[1])); print('YAML OK')" .github/workflows/api-tests.yml; git check-ignore -v .github/workflows/api`
42. `Bash: cat /home/hg/source/software-testing/week06/.github/workflows/api-tests.yml | sed -n 1,60p | head -5; ps -o pid,cmd -p 616353 | tail -1; du -sh /home/hg/source/software-testing/week06/evidence/runs/20`

## Final report (verbatim)

---

## Report: pool A CI workflow, draft and local check

I did not commit, push or call `gh`. Everything below is uncommitted in `/home/hg/source/software-testing/week06`.

**The backend was not restarted between groups (deviation from the brief).** Port 3000 was already in use by a backend I did not start: PID 616353, `node server.js` running in `eshop-sut/backend`, started 08/12/2026 13:56:50. That is the time of the student's official run, and the process is still up. The project rule is to stop only the process you started, and a parallel session might be using it, so I did not kill it. All local runs went against that backend. Every evidence folder records this with `--info "backend=not restarted by the agent: …"` and explains it in the README Results section. The cases register their own accounts (`postman/COLLECTION_DESIGN.md` §1, isolation option a), and every result matched the official run.

### 1. Files changed or created

- `postman/HW06_EShop_API.postman_collection.json`: I added the skip logic to the collection-level pre-request script. The four existing lines (the `X-Student-Id` upsert and the `console.log`) stay first and unchanged.
  - A script check against a copy of the original confirms that every folder, request, URL, body, header, request script and test is unchanged (`a['item']==b['item']` → True). `info` and `variable` are unchanged, and the only change in the collection `event` is 22 added exec lines.
  - `git diff` is empty for both data files and for `local.postman_environment.json`.
  - The file is written in its original format (`json.dumps(indent=2, ensure_ascii=False)` plus a newline).
- `postman/environments/ci.postman_environment.json` (new):
  - `baseUrl` `http://localhost:3000`, `studentId` `23120046`, `userToken` and `adminToken` empty.
  - `knownDefectCases` holds the 35 IDs from the §3 table of `04_execution.md`, in ID order: `A-001,A-002,A-003,A-004,A-005,A-006,A-007,A-008,A-009,A-011,A-014,A-023,A-029,A-030,A-031,A-032,A-033,A-035,A-036,A-037,A-038,A-039,A-041,A-045,A-051,A-052,A-053,A-054,A-055,A-066,A-067,A-071,A-072,A-073,A-075`.
  - The list was extracted by script and equals the §1 "Fail" set exactly. There is no `ciGroup` in the file.
- `.github/workflows/api-tests.yml` (new): the workflow below. The YAML parser loaded it without error (`YAML OK`).
- `ci/CI_REPORT.md`: I filled the header rows Trigger, Test command and Report artifact, and §1 with bullets on:
  - the steps;
  - the two groups and where the list comes from (§3, the student's decision of 08/12/2026);
  - how a case moves between groups;
  - the "one failing case" sample commit.

  §2 and §3 are untouched.
- 8 evidence folders under `evidence/runs/`, each README with its Results section written: `20261208-1415_ci-local-{gate,known-defects}-{main,forgot-data,reset-data}`, `20261208-1416_ci-local-no-group-main`, and `20261208-1417_ci-local-unknown-group-forgot-data` (an extra negative check of my unknown-group guard).

The new collection-level pre-request script, verbatim (lines 5–26 of `exec`; lines 1–4 are the existing ones):

```javascript

// CI groups (ci/CI_REPORT.md §1): ciGroup = gate runs only the cases NOT in knownDefectCases, ciGroup = known-defects runs only the cases in it.
// ciGroup empty or not set (local and official runs): nothing is skipped. A skipped request runs neither its own scripts nor its tests.
{
    const ciGroup = pm.variables.get('ciGroup') || '';
    if (ciGroup) {
        if (ciGroup !== 'gate' && ciGroup !== 'known-defects') {
            throw new Error('Unknown ciGroup "' + ciGroup + '": use gate or known-defects');
        }
        const knownDefects = (pm.variables.get('knownDefectCases') || '').split(',').map(id => id.trim()).filter(Boolean);
        // case ID: request name prefix (A-001 …); shared requests of the data-driven folders: the data row's caseId
        const nameMatch = /^([A-Z]-\d{3})\b/.exec(pm.info.requestName);
        const caseId = nameMatch ? nameMatch[1] : pm.iterationData.get('caseId');
        if (caseId) {
            const listed = knownDefects.includes(caseId);
            if ((ciGroup === 'gate' && listed) || (ciGroup === 'known-defects' && !listed)) {
                console.log('skip', caseId, ciGroup);
                pm.execution.skipRequest();
            }
        }
    }
}
```

- The data key is `caseId`; I checked it in both data files.
- `--env-var` exists in `npx newman run --help` (Newman 6.2.3, postman-runtime 7.39.1).
- The unknown-`ciGroup` guard is my own addition, not in the brief. It makes a typo fail loudly instead of running every case in the gate.

### 2. The workflow, verbatim

```yaml
# API tests of the EShop backend with Newman (ci/CI_REPORT.md §1).
# Two groups of cases (student decision of 08/12/2026, CLAUDE.md › CI/CD):
# - gate: the cases that pass on the current system; these steps decide the job result;
# - known-defects: the cases listed in knownDefectCases (postman/environments/ci.postman_environment.json),
#   whose failure is a confirmed product defect or a specification-gap finding; continue-on-error.
# The collection-level pre-request script skips the requests of the other group (ciGroup). No assertion is weakened.
name: API tests

on:
  push:
    paths:
      - "postman/**"
      - ".github/workflows/**"
      - "package.json"
      - "package-lock.json"
  workflow_dispatch:

permissions:
  contents: read

env:
  COLLECTION: postman/HW06_EShop_API.postman_collection.json
  CI_ENVIRONMENT: postman/environments/ci.postman_environment.json

jobs:
  api-tests:
    runs-on: ubuntu-latest
    timeout-minutes: 20
    steps:
      - name: Check out the tests
        uses: actions/checkout@v4

      - name: Check out the system under test
        uses: actions/checkout@v4
        with:
          repository: ttbhanh/eshop-sut
          ref: 85af3ba
          path: sut

      - name: Set up Node 22
        uses: actions/setup-node@v4
        with:
          node-version: "22.22.1"

      - name: Install the test tools
        run: npm ci   # Newman 6.2.3 and newman-reporter-htmlextra 1.23.1 from package-lock.json

      - name: Install the system under test
        working-directory: sut/backend
        run: npm ci

      - name: Start the system under test
        working-directory: sut/backend
        run: nohup node server.js > "$RUNNER_TEMP/sut.log" 2>&1 &

      - name: Wait for the API
        id: wait-api
        run: |
          for i in $(seq 1 30); do
            curl -sf -o /dev/null "http://localhost:3000/api/products" && exit 0
            sleep 1
          done
          echo "The API did not start"; cat "$RUNNER_TEMP/sut.log"; exit 1

      # Gate group. Every gate step runs once the API answers, even when an earlier gate step failed
      # (!cancelled() instead of the default success()). A failed gate step has no continue-on-error,
      # so the job still ends red.
      - name: Gate – main folders
        if: ${{ !cancelled() && steps.wait-api.outcome == 'success' }}
        run: >-
          npx newman run "$COLLECTION" -e "$CI_ENVIRONMENT" --env-var "ciGroup=gate"
          --folder "FR-03 Domain – forgot-password"
          --folder "FR-03 Domain – reset-password"
          --folder "FR-03 State transitions"
          --folder "FR-03 Security"
          --folder "FR-03 Schema and errors"
          --folder "FR-03 Added cases"
          --folder "FR-03 Lockout (slow)"
          --folder "FR-03 No Content-Type"
          -r cli,json,htmlextra
          --reporter-json-export reports/ci/gate-main/report.json
          --reporter-htmlextra-export reports/ci/gate-main/report.html

      - name: Gate – forgot-password data rows
        if: ${{ !cancelled() && steps.wait-api.outcome == 'success' }}
        run: >-
          npx newman run "$COLLECTION" -e "$CI_ENVIRONMENT" --env-var "ciGroup=gate"
          --folder "FR-03 Forgot-password rejections (data-driven)"
          -d postman/data/fr03_forgot_rejections.json
          -r cli,json,htmlextra
          --reporter-json-export reports/ci/gate-forgot-data/report.json
          --reporter-htmlextra-export reports/ci/gate-forgot-data/report.html

      - name: Gate – reset-password data rows
        if: ${{ !cancelled() && steps.wait-api.outcome == 'success' }}
        run: >-
          npx newman run "$COLLECTION" -e "$CI_ENVIRONMENT" --env-var "ciGroup=gate"
          --folder "FR-03 Reset-password rejections (data-driven)"
          -d postman/data/fr03_reset_rejections.json
          -r cli,json,htmlextra
          --reporter-json-export reports/ci/gate-reset-data/report.json
          --reporter-htmlextra-export reports/ci/gate-reset-data/report.html

      # Known-defects group: expected to fail until the defects are fixed; reported, never deciding the job result.
      - name: Known defects – main folders
        if: ${{ !cancelled() && steps.wait-api.outcome == 'success' }}
        continue-on-error: true
        run: >-
          npx newman run "$COLLECTION" -e "$CI_ENVIRONMENT" --env-var "ciGroup=known-defects"
          --folder "FR-03 Domain – forgot-password"
          --folder "FR-03 Domain – reset-password"
          --folder "FR-03 State transitions"
          --folder "FR-03 Security"
          --folder "FR-03 Schema and errors"
          --folder "FR-03 Added cases"
          --folder "FR-03 Lockout (slow)"
          --folder "FR-03 No Content-Type"
          -r cli,json,htmlextra
          --reporter-json-export reports/ci/known-defects-main/report.json
          --reporter-htmlextra-export reports/ci/known-defects-main/report.html

      - name: Known defects – forgot-password data rows
        if: ${{ !cancelled() && steps.wait-api.outcome == 'success' }}
        continue-on-error: true
        run: >-
          npx newman run "$COLLECTION" -e "$CI_ENVIRONMENT" --env-var "ciGroup=known-defects"
          --folder "FR-03 Forgot-password rejections (data-driven)"
          -d postman/data/fr03_forgot_rejections.json
          -r cli,json,htmlextra
          --reporter-json-export reports/ci/known-defects-forgot-data/report.json
          --reporter-htmlextra-export reports/ci/known-defects-forgot-data/report.html

      - name: Known defects – reset-password data rows
        if: ${{ !cancelled() && steps.wait-api.outcome == 'success' }}
        continue-on-error: true
        run: >-
          npx newman run "$COLLECTION" -e "$CI_ENVIRONMENT" --env-var "ciGroup=known-defects"
          --folder "FR-03 Reset-password rejections (data-driven)"
          -d postman/data/fr03_reset_rejections.json
          -r cli,json,htmlextra
          --reporter-json-export reports/ci/known-defects-reset-data/report.json
          --reporter-htmlextra-export reports/ci/known-defects-reset-data/report.html

      - name: Print the backend log
        if: always()
        run: cat "$RUNNER_TEMP/sut.log" || true

      - name: Upload the reports
        if: always()
        uses: actions/upload-artifact@v4
        with:
          name: api-test-reports
          path: reports/ci/
          if-no-files-found: warn
```

**How later gate steps still run after a failure:** every gate and known-defects step has `if: ${{ !cancelled() && steps.wait-api.outcome == 'success' }}` instead of plain `always()`. Plain `always()` would also run Newman when the install or the start of the backend failed. The gate steps have no `continue-on-error`, so a failed gate step still makes the job red. There is no JUnit reporter, because nothing in the job reads its output.

### 3. Run evidence (raw output)

Every run was made through `run_with_evidence.sh` with the workflow's Newman options. `results.md` was built with `newman_results.py --id-from assertion --console`.

The tables below are copied from each `console.log`; the closing lines (data received, response time) are omitted.

**`evidence/runs/20261208-1415_ci-local-gate-main`**: exit 0
```
│              iterations │               1 │               0 │
│                requests │             109 │               0 │
│            test-scripts │             109 │               0 │
│      prerequest-scripts │             194 │               0 │
│              assertions │             144 │               0 │
│ total run duration: 2.5s                                    │
```
`Run of `HW06 EShop API` started 2026-12-08T14:15:23+07:00: 1 iteration(s), 109 request(s), 144 assertion(s), 0 failed.` Cases: 20 executed, 20 passed, 0 failed.

**`…-1415_ci-local-gate-forgot-data`**: exit 0
```
│              iterations │               11 │                0 │
│                requests │                2 │                0 │
│            test-scripts │                2 │                0 │
│      prerequest-scripts │               24 │                0 │
│              assertions │                4 │                0 │
│ total run duration: 279ms                                     │
```
`Run of `HW06 EShop API` started 2026-12-08T14:15:29+07:00: 11 iteration(s), 2 request(s), 4 assertion(s), 0 failed.` Cases: 1 executed (A-010), 1 passed.

**`…-1415_ci-local-gate-reset-data`**: exit 0
```
│              iterations │              29 │               0 │
│                requests │              72 │               0 │
│            test-scripts │              72 │               0 │
│      prerequest-scripts │             152 │               0 │
│              assertions │             108 │               0 │
│ total run duration: 1892ms                                  │
```
`Run of `HW06 EShop API` started 2026-12-08T14:15:32+07:00: 29 iteration(s), 72 request(s), 108 assertion(s), 0 failed.` Cases: 18 executed, 18 passed.

**Gate total: 39 executed, 39 passed, 0 failed.** No known-defect ID was executed. The skip lines name only listed IDs: 14 + 10 + 11 = 35, all tagged `'gate'`.

**`…-1415_ci-local-known-defects-main`**: exit 1
```
│              iterations │               1 │               0 │
│                requests │              53 │               0 │
│            test-scripts │              53 │               0 │
│      prerequest-scripts │             170 │               0 │
│              assertions │              92 │              20 │
│ total run duration: 36.7s                                   │
```
`Run of `HW06 EShop API` started 2026-12-08T14:15:54+07:00: 1 iteration(s), 53 request(s), 92 assertion(s), 20 failed.` Cases: 14 executed, 0 passed, 14 failed.

**`…-1415_ci-local-known-defects-forgot-data`**: exit 1
```
│              iterations │              11 │               0 │
│                requests │              20 │               0 │
│            test-scripts │              20 │               0 │
│      prerequest-scripts │              42 │               0 │
│              assertions │              40 │              10 │
│ total run duration: 574ms                                   │
```
`Run of `HW06 EShop API` started 2026-12-08T14:16:34+07:00: 11 iteration(s), 20 request(s), 40 assertion(s), 10 failed.` Cases: 10 executed, 10 failed.

**`…-1415_ci-local-known-defects-reset-data`**: exit 1
```
│              iterations │              29 │               0 │
│                requests │              44 │               0 │
│            test-scripts │              44 │               0 │
│      prerequest-scripts │             138 │               0 │
│              assertions │              66 │              21 │
│ total run duration: 1569ms                                  │
```
`Run of `HW06 EShop API` started 2026-12-08T14:16:37+07:00: 29 iteration(s), 44 request(s), 66 assertion(s), 21 failed.` Cases: 11 executed, 11 failed.

**Known-defects total: 35 executed, 0 passed, 35 failed.** No gate ID was executed. A script compared these rows with the official 13:57 `results.md` rows, masking the 4-digit OTP values in the messages: every case has the same result and the same first failure.

The gate and known-defects sets do not overlap, and together they cover 74 cases, the 74 executed in the official run.

**`…-1416_ci-local-no-group-main`** (`-e local…`, no `ciGroup`): exit 1
```
│              iterations │               1 │               0 │
│                requests │             162 │               0 │
│            test-scripts │             162 │               0 │
│      prerequest-scripts │             211 │               0 │
│              assertions │             236 │              20 │
│ total run duration: 38.1s                                   │
```
`Run of `HW06 EShop API` started 2026-12-08T14:16:45+07:00: 1 iteration(s), 162 request(s), 236 assertion(s), 20 failed.` Cases: 34 executed, 20 passed, 14 failed.

This run has 0 skip lines. It has the same case set, per-case results and first failures as the official main run, and the same request and assertion counts (162 / 236 / 20).

**Extra check, `…-1417_ci-local-unknown-group-forgot-data`** (`ciGroup=gates`): exit 1. In the summary table, prerequest-scripts shows 44 executed, 22 failed. Every collection-level script failed with `Unknown ciGroup "gates": use gate or known-defects`, nothing was skipped, and the 10 assertion failures match the official run exactly (script comparison).

**Skipped requests run neither their own scripts nor their tests.** In every run:
- test-scripts equals the number of requests sent;
- prerequest-scripts equals the number of items plus the request-level pre-request scripts of the sent requests only (checked by script against the collection: for example 162 + 32 = 194 in gate-main).

Gate-main also took 2.5 s, so A-073's own 35 s wait did not run.

In known-defects-main the item total is 153 instead of 162. A-065 (a gate case) repeats `A-065 setup wrong guess` through `setNextRequest` in its own scripts. Skipped, those scripts did not run, so the request was visited once. This is explained in that README.

### 4. What could not be checked locally

- Not verified: the runner's `npm ci` in `sut/backend`, including the `sqlite3` native binary on `ubuntu-latest` with Node 22.22.1. Why: it runs only on GitHub.
- Not verified: that `actions/setup-node` can provide exactly `22.22.1`. Why: it needs a real run.
- Not verified: that the backend started with `nohup … &` in one step stays up for the later steps, and that the 30 s wait is long enough on the runner. Why: it needs a real run.
- Not verified: that Newman creates the `reports/ci/<group>-<run>/` folders itself. Why: locally the evidence wrapper had already created the folders. The source suggests it does (`node_modules/newman/lib/run/export-file.js` l. 96 `mkdirp(path.dir)`).
- Not verified: the artifact upload, the `if: always()` / `!cancelled()` behaviour, and that the job ends red when a gate step fails. Why: these need a real run (the gate-failure case only with the "one failing" sample).
- Not verified: the known-defects group running right after the gate group on the same backend without a restart, as the CI job does. Why: locally I could not restart the backend at all (see the top), so the order effect was not isolated. Each case registers its own accounts.
- Not verified: local runs from a fresh seed, as the brief asked. Why: the backend on port 3000 was not mine to stop.

### 5. Open points for the orchestrator

1. **Backend PID 616353** (node server.js in `eshop-sut/backend`, since 13:56:50) is still running. Decide whether it is an orphan of the official run that should be stopped. If you want local checks from a fresh seed, rerun after stopping it; the 8 evidence folders say they were not restarted.
2. **`postman/COLLECTION_DESIGN.md` §3** still shows only the old 4-line collection script. I did not edit it because it was outside my brief. It should be updated, or point to `ci/CI_REPORT.md` §1.
3. **Unknown-`ciGroup` guard**: added on my own judgement. Keep it or drop it.
4. **Evidence size**: the 8 new evidence folders add about 19 MB (mostly the roughly 2 MB `report.html` files). Decide whether all of them are committed. The unknown-group folder is an extra check the brief did not ask for.
5. **AI-02 row and prompt-log entry** for this step are not written; they are yours per the project rules.
