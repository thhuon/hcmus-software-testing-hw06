# Sub-agent run – pool A, Automation: collection design

Brief: [10_collection-design_brief.md](10_collection-design_brief.md). Model: claude-opus-5-5. Started 11:13 08/12/2026, finished 11:21 08/12/2026 (from the sub-agent transcript).
Written by `extract_subagent_run.py`: the commands and the report are copied from the transcript, not retyped.

## Tool calls of the sub-agent

1. `Bash: wc -l skills/shared-rules.md skills/api-test-automation/SKILL.md skills/api-test-automation/templates/collection-design.md CLAUDE.md code-facts.md postman/environments/local.postman_environment.json a`
2. `Bash: cat -n skills/shared-rules.md | sed -n 1,80p`
3. `Bash: cat -n skills/api-test-automation/SKILL.md`
4. `Bash: cat -n skills/api-test-automation/templates/collection-design.md; cat -n code-facts.md; cat postman/environments/local.postman_environment.json`
5. `Bash: cat -n CLAUDE.md`
6. `Bash: cat -n apis/pool-a/01_generation.md | sed -n 1,200p`
7. `Read: /home/hg/source/software-testing/week06/apis/pool-a/01_generation.md`
8. `Read: /home/hg/source/software-testing/week06/apis/pool-a/01_generation.md`
9. `Read: /home/hg/source/software-testing/week06/apis/pool-a/01_generation.md`
10. `Bash: cat apis/pool-a/02_audit.md`
11. `Bash: grep -n "Correction\|^## \|^### " apis/pool-a/02_audit.md | head -40; awk -F'|' 'NF>4 && $5 ~ /[A-Za-z]/ && $2 ~ /A-0/ {print $2 "|" $3 "|" $5}' apis/pool-a/02_audit.md`
12. `Bash: sed -n 85,124p apis/pool-a/02_audit.md`
13. `Bash: cat apis/pool-a/03_extension.md`
14. `Bash: sed -n 1,56p eshop-sut/api_specification.md; echo ----; sed -n 14,62p eshop-sut/README.md`
15. `Bash: cat apis/pool-a/01_generation.md apis/pool-a/03_extension.md | awk -F' \\| ' '/^\| A-0[0-9][0-9] \| POST/ {id=$1; sub(/^\| /,"",id); print id " | " $9 " | " $12}' | sed 's/\(.\{160\}\).*/\1/'`
16. `Bash: ls postman/data postman/environments; ls postman/COLLECTION_DESIGN.md 2>&1`
17. `Write: /home/hg/source/software-testing/week06/postman/COLLECTION_DESIGN.md`
18. `Edit: /home/hg/source/software-testing/week06/postman/COLLECTION_DESIGN.md`
19. `Bash: sed -n '/^## Decisions needed/,/^## Not verified/p' postman/COLLECTION_DESIGN.md | head -n -1; wc -l postman/COLLECTION_DESIGN.md`

## Final report (verbatim)

---

I wrote `/home/hg/source/software-testing/week06/postman/COLLECTION_DESIGN.md` (428 lines), the design of the Postman collection for pool A, with a one-line placeholder for pools B and C. It is a proposal only: nothing was run or sent, no other file was changed, and nothing was committed. The 10 decisions it raises are all still open, and the design assumes the recommended answer to each.

## 1. Files opened

- `skills/shared-rules.md`, lines 1–80 (all of §1 and the run-plan, blocked-run, evidence-folder and agent-collects parts of §2; the rest of §2 was not read)
- `skills/api-test-automation/SKILL.md` and `skills/api-test-automation/templates/collection-design.md`
- `CLAUDE.md`, `code-facts.md`, `postman/environments/local.postman_environment.json`
- `apis/pool-a/01_generation.md`, lines 1–455 (header, `## 0`, §1.1–§1.2 and every case table; §5 Coverage was not read)
- `apis/pool-a/02_audit.md` (all of it, including the corrections and the §2 decisions) and `apis/pool-a/03_extension.md`
- `eshop-sut/api_specification.md` lines 1–56 ([API] §1.1–1.4) and `eshop-sut/README.md` lines 14–62 ([SRS] §1, FR-01..FR-03)
- I also listed `postman/` and `postman/data/` (the data folder is empty; the design file did not exist).

## 2. Summary of the design

**Counts.** 75 final cases: 74 automated (34 as single requests, 40 as data-file rows) and 1 not automated (A-043).

**Folders and run order.** The top folder is "Pool A – FR-03 Forgot password and reset". Sub-folders follow the sub-steps of the case files, and every name starts with `FR-03` so `--folder` cannot match a folder of pool B or C. The order is:
1. Setup (pools B and C only; pool A needs no setup).
2. FR-03 Domain – forgot-password: A-001, A-011.
3. FR-03 Domain – reset-password: A-012, A-020, A-023, A-034, A-040, A-041, A-042.
4. FR-03 State transitions: A-044..A-050.
5. FR-03 Security: A-053..A-055, A-060..A-065.
6. FR-03 Schema and errors: A-066..A-068.
7. FR-03 Added cases: A-070, A-071, A-072, A-074.
8. FR-03 Lockout (slow): A-073.
9. FR-03 No Content-Type: A-075.
10. Forgot-password rejections (data-driven): 11 rows.
11. Reset-password rejections (data-driven): 29 rows.

Each case runs as a block: its setup requests, the case request, then its read-backs. The design has a table of these blocks for all 34 single cases.

There are three Newman runs per official run: a main run (folders 2–9) and one run per data file. They have to be separate because Newman repeats every selected request once per row of the `-d` file. The backend is restarted before each official run (a start reseeds the data, `code-facts.md`). The design also lists the order constraints the cases state, which only matter if the fixed accounts are kept.

**Isolation.**
- **(a) Recommended:** every case and data row registers its own user1 / user2 as `fr03.<role>.<case id>.<Date.now()>@example.com`. Roles, names and passwords stay as in `## 0`. Values that are not an account's e-mail stay as written: the unregistered e-mail and the injection strings. A-009 and A-071 derive their value from the case's own e-mail. I argue that no class changes, because the e-mails in §1.2 are only examples of their class and each state class comes from the case's own setup. The execution file must state this rule once.
- **(b):** the fixed accounts, a strict order and at least 11 backend restarts, which means 10 or more Newman runs.
- **(c):** fixed accounts with each password change undone by another reset. A reset defect then breaks every later case, and an issued OTP cannot be undone.

**Variables.**
- Environment: `baseUrl`, `studentId`, and the empty tokens for pools B and C.
- Collection, initial values from `## 0`: the names and passwords of user1 and user2, and the unregistered e-mail. These are kept out of the committed environment.
- Collection, set by scripts: the case's e-mails, the OTPs (`aOtp`, `aOtp2`, `aOtpUser2`), user2's id for A-063, the A-065 guess counter, the retry counter, and the A-073 lock time. Each case's first setup request clears them so no value leaks into the next case.
- Local: the data-driven body and the values derived from the OTP.
- Data: `caseId`, `title`, `body`, `expectedStatus`, `statusAssumption`.

**Collection script.** It upserts `X-Student-Id` and logs it with the resolved URL. Setup steps stay visible requests partly because a `pm.sendRequest` call would not get the header.

**Data-driven folders.** Both use JSON data files in `postman/data/`:
- `fr03_forgot_rejections.json`: A-002..A-010, A-051, A-052. A-010 expects 404.
- `fr03_reset_rejections.json`: A-013..A-019, A-021, A-022, A-024..A-033, A-035..A-039, A-056..A-059, A-069. These rows include the user1 read-back.

**Not automated or at risk.**
- A-043 is not automated: `[BLOCKED]`, the OTP lifetime is not stated.
- A-073 is written only after a pre-run. The pre-run's console timestamps must show that a script wait of at least 35 s completes in Newman 6.2.3, and that the OTP request and the reset go out within 30 s of the 3rd failed login.
- A-075 is written only after a pre-run. It must show that the request leaves with its body and no `Content-Type` line. The proposed check sends it to a local listener and compares the request headers in Newman's report. Two candidate ways to drop the header: `protocolProfileBehavior.disabledSystemHeaders`, or removing it in a pre-request script.
- If either pre-run fails, that case is not automated and the execution file gives the reason.
- Smaller risks to check in the review run: A-023, A-065 and A-020 depend on a `setNextRequest` loop, and A-002 / A-013 depend on an empty raw body going out with no body.

## 3. Decisions needed (copied in full)

## Decisions needed

Every item below is open. The design above assumes the recommendation of each one.

1. **Test data isolation** (§4.1)
   - *Issue:* the cases change user1's password and OTP. Read-back logins with a wrong password count towards the FR-02 lock ([SRS] FR-02 l. 41–42; `## 0`: at most 2 consecutive failures). A registered e-mail cannot be registered again ([SRS] FR-01 l. 33). With the fixed e-mails of `## 0`, the cases depend on each other's leftovers.
   - *Why the student decides:* option (a) replaces the e-mails written in the cases' Request data with per-case e-mails. The cases are the student's audited data, and the skill makes the test data strategy the human's decision (skill › Overview, "Who decides").
   - *Options:*
     - (a) every case and data row registers its own user1 / user2, with the e-mail `fr03.<role>.<case id>.<timestamp>@example.com`. Roles, names and passwords are kept. No class changes, but the execution file states the e-mail rule.
     - (b) the fixed accounts of `## 0`, a strict order, and at least 11 backend restarts. That means 10 or more Newman runs, driven by a script.
     - (c) fixed accounts, each password change undone by another reset. A reset defect then cascades, and an issued OTP cannot be undone.
   - *Recommendation:* (a).

2. **Run order and Newman runs** (§1)
   - *Issue:* Newman applies a `-d` data file to every request of the run, so the data-driven folders cannot run in the same run as the other folders.
   - *Why the student decides:* the run order is the human's decision (skill › Overview), and the official runs are the student's own evidence (brief §11, `CLAUDE.md` › Postman / Newman).
   - *Options:*
     - (a) per official run: restart the backend, then run the main run (folders 2–9 by `--folder`, A-073 near the end), then the two data runs. Each run gets its own evidence folder.
     - (b) one Newman run per folder.
     - (c) no data-driven folders (see item 3), so a single run.
   - *Recommendation:* (a). Under isolation option (b) the order becomes the strict list of §1 instead.

3. **Data-driven folders** (§5)
   - *Issue:* 40 cases (11 forgot-password rejections and 29 reset-password rejections) share one request each and differ only in body and expected status. The skill moves such groups into a data file. The cost is the separate Newman runs of item 2.
   - *Why the student decides:* it changes the structure of the collection, the number of evidence folders and what the CI step runs.
   - *Options:*
     - (a) both data folders;
     - (b) only the reset-password one (29 rows), with the forgot-password rejections as single requests;
     - (c) none: 74 single requests in one run.
   - *Recommendation:* (a). It follows the skill rule, and `CLAUDE.md` already plans `postman/data/` for data-driven runs.

4. **Setup steps and their checks** (§3, §6, §7.2)
   - *Issue:* each case needs 1–5 setup calls (register, OTP, a rejected or successful reset, failed logins). They can be visible requests named `<ID> setup …`, each with a `<ID> precondition: …` test, or hidden `pm.sendRequest` calls in the case's pre-request script.
   - *Why the student decides:* precondition tests appear in the report under the case's ID. A step-1 defect would then fail about 50 cases at "precondition", and triage must read those failures as "precondition not met", not as failures of the case.
   - *Options:*
     - (a) visible setup requests with precondition tests;
     - (b) visible setup requests without tests;
     - (c) `pm.sendRequest`, which also misses `X-Student-Id` unless the header is added by hand (§3).
   - *Recommendation:* (a).

5. **Scope of the `(assumption)` suffix** (§7.1)
   - *Issue:* the skill says that the test name of an `[ASSUMPTION]` case ends with `(assumption)`. For 54 cases the flag covers one test (the status, or one body or header line), while their other tests (`no internal detail`, the read-back) rest on [SRS] / decisions.
   - *Why the student decides:* in triage, `(assumption)` tells the reader that a failure is a spec-gap finding, not a bug (`CLAUDE.md` › Source of truth, decision 1).
   - *Options:*
     - (a) only the tests that the flag covers, for example `A-002 status 400 (assumption)`;
     - (b) every test of a flagged case.
   - *Recommendation:* (a). Option (b) would label a failed read-back as a spec gap.

6. **A-073 (lockout): wait mechanism and pre-run** (§8)
   - *Issue:* the case needs actions within 30 s and a wait of at least 30 s before its read-back.
   - *Why the student decides:* a pre-run is a real run against the system (shared rules §2). The fallback is to leave one of the student's own added cases unautomated.
   - *Options:*
     - (a) a `setTimeout` (35 s from the 3rd failed login) in the read-back's pre-request script, after a pre-run that shows the timing;
     - (b) `--delay-request` for a separate run of that folder;
     - (c) not automated, run by hand.
   - *Recommendation:* (a). The margin of 5 s and the wrong password `Wrong123!` are agent judgement. `Not verified`, §8.

7. **A-075 (no `Content-Type`): mechanism and pre-run** (§8)
   - *Issue:* Postman / Newman may add `Content-Type` to a raw body by itself.
   - *Why the student decides:* the pre-run needs a local listener outside the system under test, and the fallback leaves an added case unautomated.
   - *Options:*
     - (a) `protocolProfileBehavior.disabledSystemHeaders`;
     - (b) removing the header in a pre-request script;
     - (c) not automated, sent by hand with another client and recorded in the execution file.
   - *Recommendation:* try (a), then (b), in the pre-run; (c) only if both still send the header. `Not verified`, §8.

8. **Retries for random OTP values** (§7.2, §8)
   - *Issue:* the OTP is random ([SRS] FR-03 l. 51).
     - A-023 needs an OTP that does not start with `0` (1 run in 10 fails the first try).
     - A-020 needs user2's OTP to differ from user1's.
     - A-053 and A-055 say "send the case once more" on a 10^-6 match.
   - *Why the student decides:* an automatic retry of a case request could hide a defect that keeps returning the same value.
   - *Options:*
     - (a) automatic retry in setup only (A-023: at most 5 tries; A-020: at most 2), and no retry of a case request. A-053 or A-055 then fail on a match, and triage reruns them once.
     - (b) automatic retry of A-053 / A-055 too.
     - (c) no automatic retry at all.
   - *Recommendation:* (a).

9. **The `no internal detail` check** (§6)
   - *Issue:* the cases name the check but no pattern. The proposed list (stack-frame line, `node_modules`, absolute path, `SQLITE`, `Error:` with a stack) is agent judgement and was written without looking at any response.
   - *Why the student decides:* the pattern decides when 40+ cases fail.
   - *Options:*
     - (a) the list as proposed;
     - (b) the student adds or removes patterns.
   - *Recommendation:* (a), reviewed in the step that reviews the requests.

10. **Values the cases leave to the automation** (§2, §6, §7.2)
    - *Issue:* the agent chose these values:
      - the per-case e-mail pattern (item 1);
      - the test names `read-back 1` / `read-back 2`;
      - a precondition "rejected" checked as any `4xx` code;
      - the schema of A-066 left open to other properties;
      - the folder names prefixed `FR-03`;
      - JSON data files instead of CSV.
    - *Why the student decides:* each one shows in the report or in the collection that is handed in.
    - *Options:*
      - (a) accept them as listed;
      - (b) change any of them.
    - *Recommendation:* (a).

## 4. Not verified

- Not verified: Newman 6.2.3 waits for a 35 s `setTimeout` in a pre-request script without a script timeout (A-073) – nothing was run in this step.
- Not verified: whether Newman 6.2.3 adds a `Content-Type` header to a raw body, and whether `disabledSystemHeaders` or `pm.request.headers.remove` removes it (A-075) – nothing was run.
- Not verified: `pm.execution.setNextRequest` works in Newman 6.2.3 (the A-023, A-020 and A-065 loops; fallback `postman.setNextRequest`) – not run.
- Not verified: an empty raw `{{aBody}}` goes out with no body bytes (A-002, A-013) – not run.
- Not verified: `newman --folder` selects a nested sub-folder by name, and several `--folder` options run in collection order – not run. Under isolation option (a) the order does not change the results.
- Not verified: how `skills/api-test-automation/scripts/newman_results.py` groups the requests named `<ID> setup …` and the tests named `<ID> precondition: …` – the script was outside the files allowed for this step.
- Not verified: `pm.response.to.have.jsonSchema` in Newman 6.2.3 (A-066) – not run.
- Not verified: the rest of `skills/shared-rules.md` §2 after line 80, and `01_generation.md` §5 Coverage – not read in this step.
- Not verified: the reference "brief §11" in decision 2 is taken from `CLAUDE.md`; the brief itself was outside the files allowed for this step.
- Count of cases with an `[ASSUMPTION]` flag (54 automated, plus A-043): I counted it from the Flag columns after the audit corrections; nobody else has checked it.
