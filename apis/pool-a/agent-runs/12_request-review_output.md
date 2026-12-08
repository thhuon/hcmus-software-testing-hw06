# Sub-agent run – pool A, Review the requests

Brief: [12_request-review_brief.md](12_request-review_brief.md). Model: claude-opus-5-5. Started 13:02 08/12/2026, finished 13:10 08/12/2026 (from the sub-agent transcript).
Written by `extract_subagent_run.py`: the commands and the report are copied from the transcript, not retyped.

## Tool calls of the sub-agent

1. `Bash: cd /home/hg/source/software-testing/week06; grep -n "^#" skills/shared-rules.md | head -30; grep -n "^#\|Core rules\|Requests of one API\|From the case format\|Review the requests" skills/api-test-aut`
2. `Bash: cd /home/hg/source/software-testing/week06; sed -n 5,32p skills/shared-rules.md; echo ======; sed -n 36,43p skills/api-test-automation/SKILL.md; echo ====; sed -n 83,127p skills/api-test-automation/SK`
3. `Bash: cd /home/hg/source/software-testing/week06; cat postman/COLLECTION_DESIGN.md`
4. `Read: /home/hg/.claude/projects/-home-hg-source-software-testing/f82f3eda-8b77-4a61-b859-58a3aeee1932/tool-results/b0huwoznf.txt`
5. `Bash: cd /home/hg/source/software-testing/week06; sed -n 1,200p apis/pool-a/01_generation.md`
6. `Bash: cd /home/hg/source/software-testing/week06; sed -n 200,575p apis/pool-a/01_generation.md`
7. `Bash: cd /home/hg/source/software-testing/week06; cat apis/pool-a/02_audit.md apis/pool-a/03_extension.md`
8. `Read: /home/hg/.claude/projects/-home-hg-source-software-testing/f82f3eda-8b77-4a61-b859-58a3aeee1932/tool-results/bi0e3zn2m.txt`
9. `Bash: mkdir -p /tmp/claude-1000/s/511220597062/scratchpad; cd /tmp/claude-1000/s/511220597062/scratchpad; cat > cases.py <<'EOF'`
10. `Bash: cd /tmp/claude-1000/s/511220597062/scratchpad; python3 -c "`
11. `Bash: cd /tmp/claude-1000/s/511220597062/scratchpad; cat > final.py <<'EOF'`
12. `Bash: cd /tmp/claude-1000/s/511220597062/scratchpad; python3 - <<'EOF'`
13. `Read: /home/hg/.claude/projects/-home-hg-source-software-testing/f82f3eda-8b77-4a61-b859-58a3aeee1932/tool-results/bpb9uonhx.txt`
14. `Bash: cd /tmp/claude-1000/s/511220597062/scratchpad; python3 - <<'EOF'`
15. `Bash: cd /tmp/claude-1000/s/511220597062/scratchpad; P=/home/hg/source/software-testing/week06/postman; ls -la $P $P/data; cat > dump.py <<'EOF'`
16. `Bash: cd /tmp/claude-1000/s/511220597062/scratchpad; cat > dump2.py <<'EOF'`
17. `Read: /tmp/claude-1000/s/511220597062/scratchpad/requests.txt`
18. `Bash: cd /tmp/claude-1000/s/511220597062/scratchpad; cat > condensed.py <<'EOF'`
19. `Read: /tmp/claude-1000/s/511220597062/scratchpad/cond.txt`
20. `Read: /tmp/claude-1000/s/511220597062/scratchpad/cond.txt`
21. `Read: /tmp/claude-1000/s/511220597062/scratchpad/cond.txt`
22. `Bash: cd /home/hg/source/software-testing/week06/postman/data; python3 -c "`
23. `Bash: cd /tmp/claude-1000/s/511220597062/scratchpad; cat > check.py <<'EOF'`
24. `Bash: cd /tmp/claude-1000/s/511220597062/scratchpad; cat > check3.py <<'EOF'`
25. `Bash: cd /tmp/claude-1000/s/511220597062/scratchpad; cat > check4.py <<'EOF'`
26. `Bash: cd /home/hg/source/software-testing/week06/evidence/runs; for d in 20261208-1222_dev-pool-a-R1-folder2-rerun 20261208-1137_dev-pool-a-R1-folder10 20261208-1224_dev-pool-a-R2; do echo "================`
27. `Bash: cd /home/hg/source/software-testing/week06/evidence/runs; for d in 20261208-1228_dev-pool-a-R3 20261208-1233_dev-pool-a-R4; do echo "=================== $d"; echo "--- README"; sed -n '/## Results/,$p`
28. `Bash: cd /home/hg/source/software-testing/week06/evidence/runs; for d in 20261208-1236_dev-pool-a-R5 20261208-1250_dev-pool-a-R6-fix1; do echo "=================== $d"; echo "--- README"; sed -n '/## Result`
29. `Bash: cd /tmp/claude-1000/s/511220597062/scratchpad; python3 - <<'EOF'`
30. `Bash: cd /tmp/claude-1000/s/511220597062/scratchpad; python3 -c "`
31. `Bash: cd /tmp/claude-1000/s/511220597062/scratchpad; grep -n -A6 "######## FR-03 forgot rejections setup register user1\|######## FR-03 reset rejections setup register user1" requests.txt | grep -v "^--$" |`
32. `Bash: cd /tmp/claude-1000/s/511220597062/scratchpad; python3 - <<'EOF'`
33. `Bash: ls /home/hg/source/software-testing/week06/postman/REQUEST_REVIEW.md 2>&1; cd /tmp/claude-1000/s/511220597062/scratchpad; grep -n "A-055\|A-060 read-back\|A-063 read-back" cond.txt | head -20`
34. `Write: /home/hg/source/software-testing/week06/postman/REQUEST_REVIEW.md`
35. `Bash: cd /tmp/claude-1000/s/511220597062/scratchpad; python3 -c "`
36. `Edit: /home/hg/source/software-testing/week06/postman/REQUEST_REVIEW.md`
37. `Edit: /home/hg/source/software-testing/week06/postman/REQUEST_REVIEW.md`
38. `Edit: /home/hg/source/software-testing/week06/postman/REQUEST_REVIEW.md`
39. `Bash: sed -n '/^### Summary/,/^### Cases whose/p' /home/hg/source/software-testing/week06/postman/REQUEST_REVIEW.md`
40. `Edit: /home/hg/source/software-testing/week06/postman/REQUEST_REVIEW.md`

## Final report (verbatim)

---

## Review of the pool A requests: no request defects

I wrote `/home/hg/source/software-testing/week06/postman/REQUEST_REVIEW.md` with a section `## Pool A – FR-03`. Every request does what its case says. The review found 5 design points for the student and 8 notes, 5 of which are classes the dev runs could not test. I changed no other file, ran no Newman and did not start the system. Nothing is committed.

## 1. Files opened and scripts run

**Opened (all within the brief):**
- `skills/shared-rules.md` §1
- `skills/api-test-automation/SKILL.md`: Core rules, Requests of one API, From the case format to a request, Review the requests
- `skills/api-test-automation/review-rubric.md`
- `postman/COLLECTION_DESIGN.md` (all)
- the collection JSON and both data files
- `apis/pool-a/01_generation.md`, `02_audit.md`, `03_extension.md`
- `README.md` and `results.md` of the 7 dev runs you named

`CLAUDE.md` was loaded automatically.

**Scripts**, all in `/tmp/claude-1000/s/511220597062/scratchpad/`:
- `cases.py` parses the case tables (75 IDs) and the audit corrections.
- `final.py` applies the corrections and writes `final.json`.
- `dump.py`, `dump2.py` and `condensed.py` dump the collection tree, scripts, headers and bodies to `requests.txt` and `cond.txt`.
- `check.py` covers checks 1, 2, 5, 7 and 8: count, names, `if` blocks, tests without an assertion, headers, variable reset per case, and the OTP setup precondition names.
- `check3.py` builds the expected test names from each final case (status plus each line, with `(assumption)` per flag) and compares them with the collection, data rows included.
- `check4.py` compares request bodies and data rows with the cases' Request data, the status code in each status test, and each row's `expectedStatus` and `statusAssumption` against the case.
- Inline Python counts the tests per folder against the dev-run assertion counts, finds the Targets that depend on the OTP digit count, and counts the cases with `no internal detail` (49).

## 2. Tables, as written in the file

### Summary of the checks

| # | Check | Result | How it was checked |
| --- | --- | --- | --- |
| 1 | Count | Pass. 34 cases have their own requests, plus 11 + 29 data rows = 74 automated. A-043 is not automated (`[BLOCKED]`, design §8). 74 + 1 = 75 final cases, with no missing and no extra case ID | A script parsed the case tables of `01_generation.md` and `03_extension.md` (75 IDs) and compared them with the `A-NNN` prefixes of the request names and the `caseId` of both data files. No overlap and no duplicate rows |
| 2 | Names | Pass, with 1 design point (finding 3). Every single-case request starts with its case ID. The 6 data-folder requests start with `FR-03 …`, which the design allows (§1 "Request naming"). All 237 `pm.test` names start with `A-NNN` or `${caseId}` followed by a space, and each ID matches the ID of its request | A script listed every request name and extracted every `pm.test` name (237 calls, 237 names parsed, including the dynamic `'A-065 precondition: wrong guess ' + k + …`) |
| 3 | Assertions against the final case | Findings 1, 4, 5 and 7. Every other case has exactly one test per line of its Expected status and Expected assertions, with the case's value. Every status test uses the code in its name. Each request body equals the case's Request data under the placeholder rules of design §2 and §4.1. All 40 data rows match their case: body, `expectedStatus` and assertion lines | A script built the expected test names from each final case (`<ID> status <code>`, then `<ID> <line>` per line, with `(assumption)` added per flag) and compared them with the tests of the case's requests, or with the data folder's tests filled in per row. Other scripts compared the bodies (whitespace removed) and the code in each status test. All read-back passwords were compared by hand with each case's Target |
| 4 | `(assumption)` | Pass. The suffix is on the 49 status tests of the §0 status flag, which includes the 40 data rows through `statusAssumption: true`. It is also on the body or header tests named by a flag: A-054, A-055, A-064 (2), A-065, A-066 and A-074. It is on no other test, and on no precondition test. A-055 splits its line so that no test joins two sources; finding 1 covers what that split costs | The same script added `(assumption)` only where the case's Flag names the status or that line. Only A-055 differed |
| 5 | No test always true, no `pm.test` inside an `if` | Pass, with 1 note (finding 2). Every `if` block in the scripts was extracted: none holds a `pm.test`. They only hold `setNextRequest` or `console.log` calls (A-020, A-023, A-050, A-065, both data folders). Every test body holds a `pm.expect` or `pm.response.to`. The `&&` inside tests (`json && json.message`) does not skip the `expect` | A script read the block after each `if (…)` and the body of each `pm.test` callback |
| 6 | State | Pass, with 1 design point (finding 6). Every case with a `read-back:` line has its read-back request or requests, with the password named in its Target. A-071 and A-075 have no read-back line and get none. The first request of each case and data row clears all `a*` collection variables and creates new per-case e-mails (`Date.now()`). Each setup sends exactly the steps of the case's Preconditions, so no case reads another case's leftovers | A script checked that each case's first request unsets the variables and sets the e-mail. The setup lists were compared by hand with the Preconditions (full text) and with design §7.2 |
| 7 | Header | Pass. The collection pre-request script runs `pm.request.headers.upsert({ key: 'X-Student-Id', value: pm.variables.get('studentId') })` and then `console.log` of the header with `pm.variables.replaceIn(pm.request.url.toString())`. No request has an `X-Student-Id` header or a script that touches it. No request or folder has its own auth or events | A script dumped the collection events, every request's headers and auth, and every script that mentions `X-Student-Id` (the only one is the collection script) |
| 8 | Design rules | Pass. All 32 OTP setup requests test only `precondition: … status 200` and `precondition: … resetToken exists`. A-073's setup adds `OTP user1 sent within 30 s of the 3rd failed login`, a timing precondition from the case, not an OTP format check. `setNextRequest` appears only in setup requests: `A-020 setup OTP user2` (at most 2 tries), `A-023 setup OTP user1` (at most 5 tries) and the `A-065 setup wrong guess` loop. A-073's read-back waits with `setTimeout` until `aLockedAt` + 35 s. A-075 has no headers, `protocolProfileBehavior.disabledSystemHeaders: {content-type: true}`, and a raw body with `options.raw.language = json` | A script listed the precondition test names of each `setup` request to `/api/forgot-password`. The `setNextRequest` lines and the `ppb` and body options of A-075 were found with `grep` on the script dump |

**Static test counts against the dev runs.** The tests per folder equal the assertion counts of the dev runs: 12, 44, 54, 55, 4 per forgot row and 6 per reset row. The Security folder is the one exception: 71 tests with the 9 extra runs of the A-065 loop, against 70 in R5. The difference is the A-055 split (finding 1), which came after R5, so no dev run has run it.

### Findings

| # | Case | Check | Finding | Evidence (request or test name, line of the case table) | Proposed fix | Kind |
| --- | --- | --- | --- | --- | --- | --- |
| 1 | A-055 | 3, 4 | The case has one line, `body.resetToken matches ^(?!<OTP of user1>$)[0-9]{6}$`, but no test carries that name. The request splits the line into two tests: the 6-digit format, which rests on [SRS] FR-03 l. 51 and has no suffix, and the difference from user1's OTP, which rests on the case's `[ASSUMPTION]` and has the suffix. The split is right for check 4, because it keeps two sources apart. It breaks the skill rule "One `pm.test` per line, named `<ID> <the line>`". The split has not run yet: R5 ran one test, `A-055 body.resetToken matches ^(?!<OTP of user1>$)[0-9]{6}$ (assumption)`, which failed on the format part (R5 `README.md`, Failures row A-055) | Request `A-055 forgot-password user2 OTP differs from user1 OTP`. Tests `A-055 body.resetToken matches ^[0-9]{6}$` and `A-055 body.resetToken differs from the OTP of user1 (assumption)`, with the script comment "joins two checks with different sources: they are two tests". Case row `01_generation.md` l. 409 | (a) Keep the split, and add an audit correction for A-055 that writes the line as two lines, `body.resetToken matches ^[0-9]{6}$` and `body.resetToken != <OTP of user1>`, with the Flag on the second only. The case then matches its tests. (b) Go back to one test named as the line, which joins two sources. Recommended: (a), agent judgement | design point |
| 2 | A-055 | 5 | When the response has no `resetToken`, `differs from the OTP of user1` compares the string `'undefined'` with the OTP and passes. It is not always true, and the format test fails in that situation, so the case still fails. But the test reports a pass for a check it could not make | Test `A-055 body.resetToken differs from the OTP of user1 (assumption)`: `pm.expect(String(token)).to.not.equal(otpUser1)`. Case row `01_generation.md` l. 409 | `pm.expect(json, 'response body').to.have.property('resetToken').that.does.not.equal(otpUser1)` (agent judgement) | note |
| 3 | A-060, A-063 | 2 | The two read-backs of each case have the same test name. Each name is the case's line, but `results.md` shows only the test name under "First failure". A failed user2 check (user2's password unchanged, the security point of both cases) then reads the same as a failed user1 check, until someone opens `report.json` | Requests `A-060 read-back 1` (user1, `Pass1!'--`) and `A-060 read-back 2` (user2, `Init456!`), both with the test `A-060 read-back: POST /api/login → body.token exists`. Requests `A-063 read-back 1` (user2) and `A-063 read-back 2` (user1), both with `A-063 read-back: POST /api/login → body.token exists`. Case rows `01_generation.md` l. 414 and l. 417, audit correction `02_audit.md` l. 82 | Put the request's number into the test name: `A-063 read-back 1: POST /api/login → body.token exists`, as design §1 already does for the request names. A-044 and A-046 need no change, because their two lines differ (`absent` / `exists`) | design point |
| 4 | All 49 automated cases with `no internal detail` | 3 | Decision 9 leaves the pattern list to this review. Three gaps, all agent judgement (no response or code was read): (i) `/SQLITE/` is case-sensitive, so an error named `SqliteError` or `sqlite3` is not caught; (ii) no pattern catches an SQL statement echoed in an error, which is the leak the injection cases A-051, A-056 and A-058 probe for; (iii) the stack-frame pattern needs `(…)`, so an anonymous frame `at /path/file.js:10:5` is caught only when the path starts with one of the listed roots | The `patterns` object in every request with a `… no internal detail` test, for example `A-020 reset with user2 e-mail and user1 OTP`, `FR-03 forgot rejections case request` and `FR-03 reset rejections case request`. Case rows: the line `no internal detail` (`## 0` "Forgot-password rejection" / "Reset rejection", `01_generation.md` l. 52, 54) | Decision 9 option (b): `'SQLITE': /sqlite/i`; add `'SQL statement': /\b(SELECT\|INSERT\|UPDATE\|DELETE)\b[\s\S]{0,200}\b(FROM\|INTO\|SET\|WHERE)\b/i`; widen the stack frame to `/\bat\s+(?:\S+\s+\()?\/?[^\s()]+:\d+:\d+/`. The list is the student's choice; after a change, rerun the data folders, since all 40 rows use it | design point |
| 5 | A-002, A-013 | 3 | "No body" is sent as 0 body bytes, but with the shared `Content-Type: application/json` header of the data-folder request. The case says only "request sent with an empty body". A-075 shows that the header changes what the system does with the request (R6-fix1: no `Content-Type` gave 500, `req.body` undefined), so the choice decides which branch A-002 and A-013 reach. R1-folder10 `README.md` already lists this as not verified | Requests `FR-03 forgot rejections case request` (row A-002, `body: ""`) and `FR-03 reset rejections case request` (row A-013, `body: ""`), header `Content-Type: application/json`. Case rows `01_generation.md` l. 220 and l. 253 | (a) Keep it, and state in the execution file that "no body" means 0 bytes with the JSON `Content-Type`, the API's normal contract ([API] §1.3 l. 36, §1.4 l. 46). (b) Send no header for these two rows; this needs their own requests, and the class then overlaps with A-075. Recommended: (a), agent judgement | design point |
| 6 | A-073 | 6 | The Preconditions say "3 consecutive `POST /api/login` … so the account is locked for 30 s". The three precondition tests check only `body.token absent`, which passes whether the account is locked or not. If the 3rd failure did not lock the account, A-073 would pass without reaching its class. In R6-fix1 the lock did happen: the 3rd login answered 403 "locked" (`README.md`, Failures row A-073) | Requests `A-073 setup failed login 1..3`, tests `A-073 precondition: failed login N body.token absent`. Case row `03_extension.md` l. 12 | (a) Leave it, and write in the execution file that the lock follows from [SRS] FR-02 l. 42 and is not checked. (b) Add a login with the right password `Init123!` before the OTP request, with the precondition `body.token absent` ("locked"). That call may extend the lock, and how long the lock lasts is already in question (finding 13). Recommended: (a), agent judgement | design point |
| 7 | A-001, A-011, A-045, A-053, A-054, A-055, A-066, A-067 | 3 | Each `body.resetToken matches …` test asserts `to.be.a('string')` before the pattern, which is slightly more than the line says. The type agrees with design §6 and A-066's schema (`resetToken`: string, `02_audit.md` §2 row 13), and without it chai's `match` would accept the JSON number `123456` | Tests `A-001 body.resetToken matches ^[0-9]{6}$` (request `A-001 forgot-password user1`) and the same test in the seven other requests. Case rows `01_generation.md` l. 219, 229, 376, 407, 408, 409, 448, 449 | No change proposed: the extra check states what "matches" means for a JSON value. If the student wants the line and the test to be identical, write the line as `body.resetToken is a string matching ^[0-9]{6}$` in the audit | note |

### Cases whose class the dev runs could not test

Every step-1 call in the dev runs returned a 4-digit `resetToken`, the candidate step-1 defect.

| # | Case | Check | Finding | Evidence (request or test name, line of the case table) | Proposed fix | Kind |
| --- | --- | --- | --- | --- | --- | --- |
| 8 | A-025, A-026, A-027, A-028 | 3 | Derived from a 4-digit OTP, A-025 sent 3 digits, A-026 5 digits, A-027 4 characters and A-028 4 digits. Their passes cover neither the boundary values 5 and 7 nor the 6-character and 6-digit wrong-OTP classes | R3 `README.md`, "Not verified" item 2. Request `FR-03 reset rejections case request` (markers `<OTP_5>`, `<OTP_7>`, `<OTP_ALPHA>`, `<OTP_WRONG>`). Case rows `01_generation.md` l. 284–287 | Mark the four passes in the execution file as "class not reached while step 1 returns 4-digit OTPs", and rerun them once step 1 returns 6 digits. A precondition test on the OTP length for only these rows would need a data column or its own request, because a `pm.test` inside an `if` is not allowed. That is a design point for the student | note |
| 9 | A-050 | 3 | The wrong OTP was `4167` for the OTP `4166`, not the "wrong 6-digit `resetToken`" of the Target | R4 `README.md`, "Not verified" item 1. Request `A-050 setup reset with wrong OTP (rejected)`. Case row `01_generation.md` l. 381 | As finding 8 | note |
| 10 | A-065 | 3 | The guesses are 6-digit strings, (OTP + k) mod 1000000 padded, sent against a 4-digit OTP. They could never equal it, so the probe was not one against "the same" 6-digit OTP | R5 `README.md`, "Not verified" item 1. Requests `A-065 setup wrong guess` and `A-065 11th wrong OTP guess`. Case row `01_generation.md` l. 419 | As finding 8 | note |
| 11 | A-012 and every other reset with the issued OTP | 3 | The valid class "the issued OTP: string of exactly 6 digits (boundary value 6)" (`01_generation.md` l. 167) was always represented by a 4-digit OTP. The valid resets passed, but none of them sent a 6-digit OTP. The other resets are A-034, A-041, A-044..A-050, A-060, A-061, A-063, A-064, A-068, A-070, A-073 and A-074 | R2 `README.md`, "Other observations" item 1 ("Every step-1 call returned a 4-digit `resetToken`"). R4 `README.md`, "Not verified" item 1. R5 and R6-fix1 show 4-digit OTPs in the cases they name. Request `A-012 reset with valid OTP`. Case row `01_generation.md` l. 252 | As finding 8 | note |
| 12 | A-041 | 6 | The setup reset with the 7-character `NewPa1!` was accepted and used the OTP. The precondition "rejected" failed, so the case request never tested "an OTP sent before only in a rejected call stays valid" | R2 `README.md`, Failures rows A-041 and "Not verified" item 2. Request `A-041 setup reset NewPa1! (rejected)`, test `A-041 precondition: reset NewPa1! rejected (4xx)`. Case row `01_generation.md` l. 337 | Nothing to change in the request: the precondition test did its job. Its class is tested only when the system rejects `NewPa1!` (same class as A-033) | note |
| 13 | A-073 | 6 | The read-back at 35 s could not log in, because the account was still locked. So the run cannot tell whether the reset during the lock changed the password, which is the case's class | R6-fix1 `README.md`, Failures row A-073 and "Not verified" items 2–3. Request `A-073 read-back`, test `A-073 read-back: POST /api/login → body.token exists`. Case row `03_extension.md` l. 12 | Nothing to change in the request: the 35 s wait follows decision 6 and [SRS] FR-02 l. 42. The triage of the longer lock is the student's | note |

## 3. Not verified

- `Not verified: the retry loops of A-020 (second user2 OTP) and A-023 (new OTP while it starts with 0) – no dev run triggered a retry (R2 README.md, "Not verified").`
- `Not verified: the two A-055 tests as split now – no dev run since the split (R5 ran the combined test).`
- `Not verified: whether the proposed patterns of finding 4 give false positives on real responses – nothing was run for this review, and no response was read to build them.`
- `Not verified: what in the collection changed after the last dev run (file time 13:01, R6-fix1 at 12:50), other than the A-055 split – there is no earlier copy to compare. The per-folder test counts match every run except that one change.`
- `Not verified: pre-run P1 itself (raw language json for A-075) – the probe collection and its evidence were outside the allowed files. I relied on the brief and on the R6-fix1 README, which says the language json setting is P1's configuration.`
