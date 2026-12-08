# Sub-agent run – pool C, Requests, batch R2

Brief: [26_requests-R2_brief.md](26_requests-R2_brief.md). Model: claude-opus-5-5. Started 02:40 09/12/2026, finished 02:44 09/12/2026 (from the sub-agent transcript).
Written by `extract_subagent_run.py`: the commands and the report are copied from the transcript, not retyped.

## Tool calls of the sub-agent

1. `Read: /home/hg/source/software-testing/week06/apis/pool-c/agent-runs/26_requests-R2_brief.md`
2. `Bash: cd /home/hg/source/software-testing/week06; grep -n '^#' skills/shared-rules.md | head -50; wc -l skills/shared-rules.md skills/api-test-automation/SKILL.md postman/COLLECTION_DESIGN.md code-facts.md `
3. `Bash: cd /home/hg/source/software-testing/week06; sed -n 1,96p skills/shared-rules.md; sed -n 114,119p skills/shared-rules.md`
4. `Bash: cd /home/hg/source/software-testing/week06; grep -n '^#\|Core rules\|^\*\*' skills/api-test-automation/SKILL.md`
5. `Bash: cd /home/hg/source/software-testing/week06; sed -n 36,43p skills/api-test-automation/SKILL.md; sed -n 58,169p skills/api-test-automation/SKILL.md`
6. `Bash: cd /home/hg/source/software-testing/week06; grep -n '^#' postman/COLLECTION_DESIGN.md`
7. `Bash: cd /home/hg/source/software-testing/week06; sed -n 1,455p postman/COLLECTION_DESIGN.md`
8. `Read: /home/hg/.claude/projects/-home-hg-source-software-testing/87a5de8a-ca6c-478c-b71d-78bfc51e9117/tool-results/bx3zwyhqm.txt`
9. `Bash: cd /home/hg/source/software-testing/week06; sed -n 898,908p postman/COLLECTION_DESIGN.md; echo =====; sed -n 909,1375p postman/COLLECTION_DESIGN.md > /tmp/claude-1000/s/535116457231/scratchpad/design1`
10. `Read: /tmp/claude-1000/s/535116457231/scratchpad/design10.md`
11. `Bash: cd /home/hg/source/software-testing/week06; cat code-facts.md; cat postman/environments/local.postman_environment.json; grep -n '^#\|^\*\*' CLAUDE.md | head -40`
12. `Bash: cd /home/hg/source/software-testing/week06; mkdir -p /tmp/claude-1000/s/535116457231/scratchpad/pool-c; python3 - <<'EOF'`
13. `Bash: cd /home/hg/source/software-testing/week06; python3 - <<'EOF'`
14. `Bash: cd /home/hg/source/software-testing/week06; python3 - <<'EOF'`
15. `Bash: cd /home/hg/source/software-testing/week06; python3 - <<'EOF'`
16. `Bash: cd /home/hg/source/software-testing/week06; grep -n '^#' apis/pool-c/01_generation.md`
17. `Bash: cd /home/hg/source/software-testing/week06; sed -n 16,72p apis/pool-c/01_generation.md; sed -n 369,481p apis/pool-c/01_generation.md`
18. `Read: /home/hg/.claude/projects/-home-hg-source-software-testing/87a5de8a-ca6c-478c-b71d-78bfc51e9117/tool-results/bzixays8w.txt`
19. `Read: /home/hg/.claude/projects/-home-hg-source-software-testing/87a5de8a-ca6c-478c-b71d-78bfc51e9117/tool-results/bzixays8w.txt`
20. `Bash: cd /home/hg/source/software-testing/week06; grep -n '^#' apis/pool-c/02_audit.md; grep -n 'C-03[6-9]\|C-04[0-9]\|C-05[0-9]\|C-06[0-5]' apis/pool-c/02_audit.md | cut -c1-600`
21. `Bash: cd /home/hg/source/software-testing/week06; sed -n 84p apis/pool-c/02_audit.md; sed -n 55p apis/pool-c/02_audit.md | cut -c600-; sed -n 73p apis/pool-c/02_audit.md | cut -c900-; sed -n 1,15p apis/pool`
22. `Bash: cd /home/hg/source/software-testing/week06; cut -c1-400 apis/pool-c/03_extension.md`
23. `Bash: cd /home/hg/source/software-testing/week06; python3 - <<'EOF'`
24. `Bash: cd /home/hg/source/software-testing/week06; python3 scripts/collection_pool.py --help 2>&1 | head -20; scripts/with_backend.sh --help 2>&1 | head -10; git status --short | head -20`
25. `Write: /tmp/claude-1000/s/535116457231/scratchpad/pool-c/build_r2.py`
26. `Bash: cd /home/hg/source/software-testing/week06; python3 /tmp/claude-1000/s/535116457231/scratchpad/pool-c/build_r2.py`
27. `Bash: cd /home/hg/source/software-testing/week06; python3 - <<'EOF'`
28. `Bash: cd /home/hg/source/software-testing/week06; python3 scripts/collection_pool.py put c /tmp/claude-1000/s/535116457231/scratchpad/pool-c/fragment.json && python3 scripts/collection_pool.py show c | head`
29. `Bash: cd /home/hg/source/software-testing/week06; python3 - <<'EOF'`
30. `Bash: cd /home/hg/source/software-testing/week06; RUN=evidence/runs/$(date +%Y%m%d-%H%M)_dev-pool-c-R2; echo $RUN; ls -d $RUN 2>/dev/null && echo EXISTS; scripts/with_backend.sh -- \`
31. `Bash: cd /home/hg/source/software-testing/week06; RUN=$(cat /tmp/claude-1000/s/535116457231/scratchpad/pool-c/run1_dir); python3 skills/api-test-automation/scripts/newman_results.py $RUN/report.json --conso`
32. `Bash: cd /home/hg/source/software-testing/week06; RUN=$(cat /tmp/claude-1000/s/535116457231/scratchpad/pool-c/run1_dir); L=$RUN/console.log; grep -c "X-Student-Id: 23120046" $L; grep -n "X-Student-Id" $L | `
33. `Bash: cd /home/hg/source/software-testing/week06; RUN=$(cat /tmp/claude-1000/s/535116457231/scratchpad/pool-c/run1_dir); L=$RUN/console.log; echo "X-Student-Id lines: $(grep -c "'X-Student-Id:', '23120046'"`
34. `Bash: cd /home/hg/source/software-testing/week06; RUN=$(cat /tmp/claude-1000/s/535116457231/scratchpad/pool-c/run1_dir); cat $RUN/README.md; cat $RUN/command.txt; grep -n "Pool C setup categories\|C-001 POS`
35. `Bash: cd /home/hg/source/software-testing/week06; RUN=$(cat /tmp/claude-1000/s/535116457231/scratchpad/pool-c/run1_dir); python3 - "$RUN" <<'EOF'`
36. `Bash: cd /home/hg/source/software-testing/week06; git status --short; git diff --stat`

## Final report (verbatim)

---

## Pool C batch R2 report: requests for the PUT folder (`FR-15 Domain – PUT`)

All 13 cases are written and the dev run ran. It exited with code 1: 22 of 29 cases passed, 7 failed. None of the failures is a test defect, so no fix round was made. Six R2 cases fail on `body.price` only, and only where the setup product's id is even. C-029 from batch R1 fails as before.

### 1. Files opened and files written

**Opened, as the brief allows:**
- `skills/shared-rules.md` §1, §2 and the end of §3.
- `skills/api-test-automation/SKILL.md`, the sections the brief names.
- `postman/COLLECTION_DESIGN.md`: header and §1–§8, the pre-run results, §9.11 and all of §10.
- `CLAUDE.md`, `code-facts.md` and `postman/environments/local.postman_environment.json`.
- The pool C and pool A probe collections: request names only.
- From the collection: the collection-level script, the Pool C folder and the `c…` variables, printed by a script.
- `apis/pool-c/01_generation.md` (`## 0`, §1.3.d–f), `apis/pool-c/02_audit.md` (§1 rows C-036..C-065, §2) and `apis/pool-c/03_extension.md`.
- Usage text only: `collection_pool.py --help`.

**A mistake to note:** I ran `scripts/with_backend.sh --help` to see its usage. The script does not take that flag. It took the lock, started a fresh backend, tried to run `--help` as the command (exit 127) and stopped the backend. No request was sent and no other session's run was affected.

**Written:**
- `/tmp/claude-1000/s/535116457231/scratchpad/pool-c/build_r2.py`, `current_folder.json` and `fragment.json`.
- `postman/HW06_EShop_API.postman_collection.json`, only through `python3 scripts/collection_pool.py put c …`.
- `/home/hg/source/software-testing/week06/evidence/runs/20261209-0242_dev-pool-c-R2/`: the wrapper's files, plus `results.md` and the `## Results` section of `README.md`.
- No data file: R2 has no data-driven folder.

Nothing was committed or staged.

### 2. Requests added, per case

`FR-15 Main` › `FR-15 Domain – PUT` now sits right after `FR-15 Domain – POST`, and `FR-15 Setup` is still the first sub-folder. It holds 57 requests.

**What every case has:**
- `<ID> setup create`: admin token and the default valid body, named `HW06-C <ID> setup <run id>`. Its pre-request clears `cSetupId`, `cSetup2Id`, `cNewId` and `cLongName`. Test: `<ID> precondition: setup create status 2xx`.
- `<ID> setup find id`: `GET ?search=<setup name>`. Test: `<ID> precondition: setup find id → body length == 1`. Then it stores `cSetupId`.
- The case request: `PUT {{baseUrl}}/api/products/{{cSetupId}}` with the body as the case writes it. Test: `<ID> status 2xx`.
- `<ID> read-back`: `GET /api/products/{{cSetupId}}`, no token. One test per Expected line, named `<ID> read-back: GET /api/products/:id → body.<field> == <value> (assumption)`. Each test first checks that the body is an object, then compares with `eql`.

**Per case:**
- **C-036:** also `setup create 2` and `setup find id 2` (stores `cSetup2Id`). `read-back 1` has 5 tests; `read-back 2`, by the setup2 id, checks `body.name == "HW06-C C-036 setup2 <run id>"`.
- **C-041:** name `"X"`.
- **C-042 and C-044:** the name is `cLongName`, built in the case request's pre-request (padded with `x` for C-042, `ệ` for C-044), with the guard `<ID> precondition: name has exactly 255 characters`.
- **C-045:** also `setup create 2`. The PUT sends the setup2 name. There is no `find id 2`, because this case never reads by the setup2 id (§10.1, "only where a case reads by `<setup2 id>`").
- **C-046:** price 1.
- **C-049:** price 0.5.
- **C-058:** description `""`.
- **C-059:** description `null`; the description is not read back.
- **C-061:** imageUrl `""`.
- **C-062:** imageUrl `"not a url"`.
- **C-063:** imageUrl `null`; the imageUrl is not read back.
- **C-065:** the body carries `"id": 999999`. `read-back 1` checks the 5 fields by id. `read-back 2` searches by name and checks `none body[*].id == 999999 (assumption)` (design decision 10). §10.5 does not list C-065 among the cases with several read-backs, but its lines use two URLs, so it follows the numbering rule.

**Changes to batch R1, as the brief asked:**
- The `no internal detail` pattern list in C-007 and C-029 is now exactly the brief's block.
- Every `FR-15 setup` is now `Pool C setup`: 9 places in the folder (3 request names, 6 test names) and 7 variable descriptions. The folder keeps the name `FR-15 Setup`.

**Static check:**
- The collection parses after `put`, and all 13 scope IDs are present.
- Every test name starts with its case ID.
- No test sits inside an `if` and none is always true.
- No `FR-15 setup` or `internalPatterns` is left.
- Tests per case: C-036 11; C-042, C-044, C-045 and C-065 9; C-059 and C-063 7; the others 8.

### 3. Run evidence (raw)

Folder `evidence/runs/20261209-0242_dev-pool-c-R2/`, exit code 1. Copied from `results.md`:

```
Run of `HW06 EShop API` started 2026-12-09T02:43:00+07:00: 1 iteration(s), 92 request(s), 184 assertion(s), 8 failed.
| C-029 | C-029 POST description wrong type (number)<br>C-029 read-back | 200 | 2 / 3 | Fail | C-029 status 400 (assumption): expected response to have status code 400 but got 200 | 242 |
| C-042 | C-042 setup create<br>C-042 setup find id<br>C-042 PUT name length 255 (max)<br>C-042 read-back | 200 | 1 / 9 | Fail | C-042 read-back: GET /api/products/:id → body.price == 100000 (assumption): expected '100000' to deeply equal 100000 | 458 |
| C-045 | C-045 setup create<br>C-045 setup find id<br>C-045 setup create 2<br>C-045 PUT name same as an existing product<br>C-045 read-back | 200 | 1 / 9 | Fail | C-045 read-back: GET /api/products/:id → body.price == 100000 (assumption): expected '100000' to deeply equal 100000 | 534 |
| C-046 | C-046 setup create<br>C-046 setup find id<br>C-046 PUT price 1 (smallest valid)<br>C-046 read-back | 200 | 1 / 8 | Fail | C-046 read-back: GET /api/products/:id → body.price == 1 (assumption): expected '1' to deeply equal 1 | 579 |
| C-058 | C-058 setup create<br>C-058 setup find id<br>C-058 PUT description empty string<br>C-058 read-back | 200 | 1 / 8 | Fail | C-058 read-back: GET /api/products/:id → body.price == 100000 (assumption): expected '100000' to deeply equal 100000 | 653 |
| C-061 | C-061 setup create<br>C-061 setup find id<br>C-061 PUT imageUrl empty string<br>C-061 read-back | 200 | 1 / 8 | Fail | C-061 read-back: GET /api/products/:id → body.price == 100000 (assumption): expected '100000' to deeply equal 100000 | 726 |
| C-063 | C-063 setup create<br>C-063 setup find id<br>C-063 PUT imageUrl null<br>C-063 read-back | 200 | 1 / 7 | Fail | C-063 read-back: GET /api/products/:id → body.price == 100000 (assumption): expected '100000' to deeply equal 100000 | 800 |

Cases: 29 executed, 22 passed, 7 failed, 0 without assertions.
Requests without a case ID (setup, helpers): 3, 0 failed.
```

- **Run order:** `FR-15 Setup` ran first (`console.log` l. 5–41).
- **Header:** 92 `'X-Student-Id:', '23120046'` lines for 92 requests.
- **R2 alone:** 13 cases, 7 passed (C-036, C-041, C-044, C-049, C-059, C-062, C-065), 6 failed.

### 4. Triage (proposed; the student decides)

- **C-042, C-045, C-046, C-058, C-061, C-063: candidate product defect.**
  - Each fails only `body.price`: the read-back returns the price as a string ('100000' or '1'), while the PUT sent a JSON number and the final case expects that number. Every other field passes.
  - The setup product ids of the failing cases are all even (26, 28, 30, 32, 34, 36). The cases that pass have odd ids (23, 25, 27, 31, 33, 35, 37), read from the PUT URLs in `report.json`.
  - This matches the `code-facts.md` row for `GET /api/products/:id` (`server.js` l. 163).
  - Evidence: `console.log` l. 491, 574, 611, 685, 758, 832, and failures 3–8 at l. 914–939.
  - The test names end with `(assumption)` because of the field-name flag. The field `price` is present, so it is the value's type that differs, not the field name. The student may still read it as a specification-gap finding.
- **C-029 (batch R1): unchanged.** It still gets 200 instead of 400, and the product is stored (l. 248, 258). It stays a known candidate product defect or specification-gap finding. `C-029 no internal detail` passes with the new pattern list (l. 249), and C-007 passes too. Nothing else in batch R1 changed: all its other cases pass.
- **Test defects:** none, so no fix round.

### 5. Not verified

- **Pass or fail by id parity:** whether one of these PUT cases passes depends on whether its setup product's id is even, and that depends on how many products were created earlier in the run. A full main run, or a different `--folder` selection, can move a case between pass and fail – only this one run was made.
- **No HTML report:** `report.html` was not produced, because the brief's command uses `-r cli,json`.
- **C-066..C-070:** not automated, as §10.6 says.
- **Design note, not a change:** §10.5's list of cases with several read-backs leaves out C-065, which has two URLs. I followed the numbering rule (`read-back 1`, `read-back 2`); the list in the design could add C-065.
