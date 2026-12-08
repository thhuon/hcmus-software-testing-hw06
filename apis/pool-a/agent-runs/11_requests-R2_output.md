# Sub-agent run – pool A, Requests, batch R2

Brief: [11_requests-R2_brief.md](11_requests-R2_brief.md). Model: claude-opus-5-5. Started 12:22 08/12/2026, finished 12:26 08/12/2026 (from the sub-agent transcript).
Written by `extract_subagent_run.py`: the commands and the report are copied from the transcript, not retyped.

## Tool calls of the sub-agent

1. `Bash: ls postman postman/* apis/pool-a evidence/runs skills/scripts skills/api-test-automation/scripts; wc -l skills/shared-rules.md skills/api-test-automation/SKILL.md postman/COLLECTION_DESIGN.md CLAUDE.m`
2. `Read: /home/hg/source/software-testing/week06/skills/shared-rules.md`
3. `Read: /home/hg/source/software-testing/week06/skills/api-test-automation/SKILL.md`
4. `Read: /home/hg/source/software-testing/week06/postman/COLLECTION_DESIGN.md`
5. `Read: /home/hg/source/software-testing/week06/CLAUDE.md`
6. `Read: /home/hg/source/software-testing/week06/code-facts.md`
7. `Bash: cat postman/environments/local.postman_environment.json; cat postman/probes/pool-a_prerun.postman_collection.json`
8. `Bash: python3 -c "`
9. `Bash: python3 -c "`
10. `Read: /home/hg/source/software-testing/week06/apis/pool-a/01_generation.md`
11. `Read: /home/hg/source/software-testing/week06/apis/pool-a/02_audit.md`
12. `Read: /home/hg/source/software-testing/week06/apis/pool-a/03_extension.md`
13. `Bash: grep -n '^| A-0\(12\|20\|23\|34\|40\|41\|42\) ' apis/pool-a/01_generation.md; grep -n '^#' apis/pool-a/01_generation.md | sed -n '1,40p'`
14. `Bash: python3 -c "`
15. `Write: /tmp/claude-1000/s/511220597062/scratchpad/add_r2.py`
16. `Bash: cp postman/HW06_EShop_API.postman_collection.json /tmp/claude-1000/s/511220597062/scratchpad/collection_before_R2.json && tail -c 20 postman/HW06_EShop_API.postman_collection.json | od -c | tail -3 &&`
17. `Bash: head -5 postman/HW06_EShop_API.postman_collection.json | cat -A | head -5; python3 -c "`
18. `Bash: sed -i 's/json.dump(coll, f, ensure_ascii=False, indent=1)/json.dump(coll, f, ensure_ascii=False, indent=2)/' /tmp/claude-1000/s/511220597062/scratchpad/add_r2.py && python3 /tmp/claude-1000/s/5112205`
19. `Bash: curl -s -o /dev/null -w "%{http_code}\n" http://localhost:3000/api/products; ss -ltnp 2>/dev/null | grep ':3000 ' || echo "port 3000 free"`
20. `Bash: cd /home/hg/source/software-testing/week06/eshop-sut/backend`
21. `Bash: cd /home/hg/source/software-testing/week06/evidence/runs/20261208-1224_dev-pool-a-R2 && python3 - <<'EOF'`
22. `Bash: cd /home/hg/source/software-testing/week06/evidence/runs/20261208-1224_dev-pool-a-R2 && cat results.md; echo ----; cat README.md; echo ----; cat exit_code.txt`
23. `Edit: /home/hg/source/software-testing/week06/evidence/runs/20261208-1224_dev-pool-a-R2/README.md`
24. `Bash: cd /home/hg/source/software-testing/week06/evidence/runs/20261208-1224_dev-pool-a-R2 && sed -n '77p;106p;270,281p' console.log; sed -i 's/^\*\*Counts\*\*$/### Counts/; s/^\*\*Failures first\*\* (verdi`
25. `Bash: cd /home/hg/source/software-testing/week06/evidence/runs/20261208-1224_dev-pool-a-R2 && grep -n "OTP user2 try\|OTP user1 try\|iterations\|assertions \|average response" console.log`
26. `Bash: cd /home/hg/source/software-testing/week06/evidence/runs/20261208-1224_dev-pool-a-R2 && sed -i 's/(console.log l\. 77)/(console.log l. 73)/; s/(console.log l\. 106)/(console.log l. 111)/; s/\[console.`

## Final report (verbatim)

---

## Batch R2 report: pool A, folder `FR-03 Domain – reset-password`

I added 31 requests to the collection and ran the folder once against a freshly started backend: 5 of 7 cases passed. A-023 and A-041 failed, and both look like product defects rather than test defects, so no fix round was made. No data file was needed.

### 1. Files

**Opened:**
- `skills/shared-rules.md`
- `skills/api-test-automation/SKILL.md`
- `postman/COLLECTION_DESIGN.md`
- `CLAUDE.md`
- `code-facts.md`
- `postman/environments/local.postman_environment.json`
- `postman/probes/pool-a_prerun.postman_collection.json`
- `postman/HW06_EShop_API.postman_collection.json`
- the head of `postman/data/fr03_forgot_rejections.json`, to reuse the R1 "no internal detail" patterns
- `apis/pool-a/01_generation.md`: header, `## 0`, §1.1–1.2, and the case rows I needed, found by grep
- `apis/pool-a/02_audit.md`
- `apis/pool-a/03_extension.md`
- the evidence files of my own run

I did not open `eshop-sut/api_specification.md` or `README.md`; the case rows and the design were enough.

**Written:**
- `/home/hg/source/software-testing/week06/postman/HW06_EShop_API.postman_collection.json`: the new folder is inserted after `FR-03 Domain – forgot-password` and before the data-driven folder. A script loaded the file, added the folder and saved it with the file's own 2-space format. I checked that the other folders and the collection metadata are unchanged.
- `/home/hg/source/software-testing/week06/evidence/runs/20261208-1224_dev-pool-a-R2/`: written by the wrapper, plus `results.md` and the `## Results` section of its `README.md`.
- The builder script is outside the project: `/tmp/claude-1000/s/511220597062/scratchpad/add_r2.py`.

### 2. Requests added, per case

Each case registers its own users with per-case e-mails (design §4.1 option a). The first setup request of each case clears the `a*` variables. Each OTP setup checks only "status 200" and "resetToken exists".

| Case | Setup | Case request: tests | Read-back |
| --- | --- | --- | --- |
| A-012 | register user1; OTP user1 | `A-012 reset with valid OTP` (`NewPass1!`): `status 2xx` | login `NewPass1!`, token exists |
| A-020 | register user1, user2; OTP user1; OTP user2 (asked again if equal to user1's, at most 2 tries) | `A-020 reset with user2 e-mail and user1 OTP`: `status 400 (assumption)`, `no internal detail`, `precondition: OTP user2 differs from OTP user1` | login user2 `Init456!` |
| A-023 | register user1; OTP user1 (asked again while it starts with `0`, at most 5 tries) | `A-023 reset with resetToken as a JSON number` (sent unquoted): `status 400 (assumption)`, `no internal detail`, `precondition: OTP user1 does not start with 0` | login `Init123!` |
| A-034 | register user1; OTP user1 | `A-034 reset with 8-character password` (`NewPas1!`): `status 2xx` | login `NewPas1!` |
| A-040 | register user2 | `A-040 reset user2 with OTP never issued` (`"123456"`): `status 400 (assumption)`, `no internal detail` | login user2 `Init456!` |
| A-041 | register user1; OTP user1; `A-041 setup reset NewPa1! (rejected)`, which checks the answer is any 4xx | `A-041 reset with OTP sent before only in a rejected call`: `status 2xx` | login `NewPass1!` |
| A-042 | register user1; OTP user1; `A-042 setup reset NewPass1! (2xx)`, which checks 2xx | `A-042 reset with used OTP` (`NewPass2@`): `status 400 (assumption)`, `no internal detail` | login `NewPass1!` |

A-043 is not automated (design §8).

**One choice for you to review:** the checks "OTPs differ" (A-020) and "OTP does not start with 0" (A-023) are in the case request, not in the setup request. That keeps every check outside any `if`; the `if` blocks only control the retry.

**Static check:** the JSON parses, all 7 case IDs have their requests, no test is always true, and no check sits inside an `if`.

### 3. Run evidence (raw output)

Evidence folder: `evidence/runs/20261208-1224_dev-pool-a-R2/`. Exit code: `1`. Command: `--folder "FR-03 Domain – reset-password"`, no `-d`, `-r cli,json`. The backend was started as `CLAUDE.md` says and stopped with `kill $BPID`.

From `results.md`, verbatim:

```
Run of `HW06 EShop API` started 2026-12-08T12:24:57+07:00: 1 iteration(s), 31 request(s), 44 assertion(s), 5 failed.
| A-023 | A-023 setup register user1<br>A-023 setup OTP user1<br>A-023 reset with resetToken as a JSON number<br>A-023 read-back | 200, 401 | 2 / 7 | Fail | A-023 status 400 (assumption): expected response to have status code 400 but got 200 | 94 |
| A-041 | A-041 setup register user1<br>A-041 setup OTP user1<br>A-041 setup reset NewPa1! (rejected)<br>A-041 reset with OTP sent before only in a rejected call<br>A-041 read-back | 200, 400, 401 | 3 / 6 | Fail | A-041 precondition: reset NewPa1! rejected (4xx): expected 200 to be within 400..499 | 190 |
Cases: 7 executed, 5 passed, 2 failed, 0 without assertions.
Requests without a case ID (setup, helpers): 0, 0 failed.
```

### 4. Triage (verdicts proposed; the student decides)

**A-023: candidate product defect, partly a specification gap.**
- The request matches the final case. `report.json` shows the body `"resetToken": 3545` sent as a JSON number.
- The system answered 200 `{"message":"Password reset successfully"}` (console.log l. 114–120). The expected 400 rests on an `[ASSUMPTION]`, so that part is a spec-gap finding.
- The read-back login with `Init123!` then failed with 401 (console.log l. 124–130). So the system accepted a number as the OTP and changed the password. That breaks the rule the student accepted: every field is required and a string (`02_audit.md` §2, assumption 13).

**A-041: its precondition was not met, because of a candidate product defect.**
- The setup reset with `NewPa1!` (7 characters, exactly as the case's Preconditions write it) answered 200, not a 4xx (console.log l. 207–213). That is against the 8-character minimum ([SRS] FR-01 l. 34, via FR-03 l. 58). The same class is A-033, which is in the data-driven folder, not this batch.
- The case's own failures follow from that:
  - `status 2xx` got 400 `"Invalid token or email"`, because the setup reset had already used the OTP (l. 215–221).
  - The read-back with `NewPass1!` got 401, because the password is now `NewPa1!` (l. 223–229).

**Test defects:** none.

**Same 4-digit OTPs as in R1:** every step-1 call in this run returned a 4-digit `resetToken` (for example `"8780"`, `"3545"`). This is the step-1 defect already seen in R1. The setup checks do not look at the format, so it does not fail this batch.

The `## Results` section of the evidence `README.md` holds the counts with their sources, the failures with their `console.log` lines, the cases not run and the unchecked items.

### 5. Not verified

- Not verified: the retry loops of A-020 (a second OTP for user2) and A-023 (a new OTP while it starts with `0`) – no retry was needed in this run (console.log l. 73 and l. 111 show 1 try each).
- Not verified: A-041's own class (an OTP sent before only in a rejected call stays valid) – its precondition was not met, so this run did not test it.
- Not verified: anything in `eshop-sut/api_specification.md` or `README.md` – not opened, because the final cases and the design gave every request detail.

Nothing was committed.
