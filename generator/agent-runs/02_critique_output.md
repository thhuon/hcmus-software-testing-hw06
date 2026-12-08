# Sub-agent run – AI Critique draft

Brief: [02_critique_brief.md](02_critique_brief.md). Model: claude-opus-5-5. Started 06:20 09/12/2026, finished 06:22 09/12/2026 (from the sub-agent transcript).
Written by `extract_subagent_run.py`: the commands and the report are copied from the transcript, not retyped.

## Tool calls of the sub-agent

1. `Read: /home/hg/source/software-testing/week06/generator/agent-runs/02_critique_brief.md`
2. `Bash: cd /home/hg/source/software-testing/week06; grep -n "^#" "2026.HW06.API Testing_En.md" | head -50; echo; cat AI_Critique.md; echo; wc -l AI-02_AI_Audit_Report.md apis/pool-*/02_audit.md apis/pool-*/03`
3. `Bash: cd /home/hg/source/software-testing/week06; sed -n 111,130p "2026.HW06.API Testing_En.md"; echo ----; grep -n "^#" AI-02_AI_Audit_Report.md`
4. `Bash: cd /home/hg/source/software-testing/week06; awk '/^## 3/{f=1} /^## 4/{f=0} f' AI-02_AI_Audit_Report.md | nl -ba -v1 | head -0; grep -n "" AI-02_AI_Audit_Report.md | awk -F: '$1>=1' | sed -n '1,166p'`
5. `Bash: cd /home/hg/source/software-testing/week06; sed -n 50,66p AI-02_AI_Audit_Report.md | cut -c1-600; echo; awk 'NR>=66 && NR<=120 {print NR": "substr($0,1,250)}' AI-02_AI_Audit_Report.md`
6. `Bash: cd /home/hg/source/software-testing/week06; for n in 68 93 94; do echo "=== LINE $n"; sed -n ${n}p AI-02_AI_Audit_Report.md | sed 's/<br>/\n/g'; done`
7. `Bash: cd /home/hg/source/software-testing/week06; for n in 69 95 96 74; do echo "=== LINE $n"; sed -n ${n}p AI-02_AI_Audit_Report.md | sed 's/<br>/\n/g'; done`
8. `Bash: cd /home/hg/source/software-testing/week06; for n in 101 102 103 104; do echo "=== LINE $n"; sed -n ${n}p AI-02_AI_Audit_Report.md | sed 's/<br>/\n/g'; done`
9. `Bash: cd /home/hg/source/software-testing/week06; grep -n "^#" apis/pool-*/02_audit.md; echo; grep -n "INCOMPLETE\|INVALID" apis/pool-a/02_audit.md | cut -c1-400`
10. `Bash: cd /home/hg/source/software-testing/week06; sed -n 1,15p apis/pool-a/02_audit.md; sed -n 90,125p apis/pool-a/02_audit.md | cut -c1-500`
11. `Bash: cd /home/hg/source/software-testing/week06; sed -n 1,15p apis/pool-b/02_audit.md; grep -n "| INCOMPLETE" apis/pool-b/02_audit.md | cut -c1-450; echo; sed -n 62,102p apis/pool-b/02_audit.md | cut -c1-4`
12. `Bash: cd /home/hg/source/software-testing/week06; sed -n 1,15p apis/pool-c/02_audit.md; grep -n "| INCOMPLETE" apis/pool-c/02_audit.md | cut -c1-450; echo; grep -n "C-071\|C-074\|C-077\|C-084" apis/pool-c/0`
13. `Bash: cd /home/hg/source/software-testing/week06; for p in a b c; do echo "=== POOL $p"; grep -n "^|\|^#" apis/pool-$p/03_extension.md | cut -c1-200 | head -5; done`
14. `Bash: cd /home/hg/source/software-testing/week06; for p in a b c; do echo "=== POOL $p"; awk -F'|' 'NR>=9 && /^\| [ABC]-/ {print NR": "$2" | "$6" || WHY: "$(NF-1)}' apis/pool-$p/03_extension.md | cut -c1-70`
15. `Bash: cd /home/hg/source/software-testing/week06; grep -n "^#" HW06_Report.md`
16. `Bash: cd /home/hg/source/software-testing/week06; sed -n 31,215p HW06_Report.md | cut -c1-900`
17. `Bash: cd /home/hg/source/software-testing/week06; sed -n 253,284p HW06_Report.md | cut -c1-900`
18. `Bash: cd /home/hg/source/software-testing/week06; grep -n "^#" postman/COLLECTION_DESIGN.md | grep -n "9\.1[01]\|10\.1[012]\|^.*## 1[01]\|## 9\b"`
19. `Bash: cd /home/hg/source/software-testing/week06; sed -n 898,916p postman/COLLECTION_DESIGN.md | cat -n | sed 's/^/L+897 /' | cut -c1-1200; echo =====; sed -n 1377,1393p postman/COLLECTION_DESIGN.md | cut -`
20. `Bash: cd /home/hg/source/software-testing/week06; grep -n "status code mapping of \'generation\' §0\|Q8 – FR-02 lockout" apis/pool-a/02_audit.md | cut -c1-80; grep -n "^| B-031\|^| B-019\|^| B-033\|^| B-034`
21. `Bash: cd /home/hg/source/software-testing/week06; grep -n "^| R3 | 4297cbd\|R1 sub-agents wrote their own\|^- \*\*Setup request names\|^| R2 | 4bed5ae" postman/COLLECTION_DESIGN.md | cut -c1-60; grep -n "^|`
22. `Bash: mkdir -p /tmp/claude-1000/s/535116457231/scratchpad/critique; cat > /tmp/claude-1000/s/535116457231/scratchpad/critique/para.txt <<'EOF'`
23. `Bash: cd /tmp/claude-1000/s/535116457231/scratchpad/critique; sed -i 's/My case A-073 found BUG-05, which no AI case reached\./Only my case A-073 found BUG-05./; s/the orchestrator reviewed it and missed it`
24. `Bash: cd /tmp/claude-1000/s/535116457231/scratchpad/critique; sed -i 's/Only my case A-073 found BUG-05\./Only my case A-073 found BUG-05; the AI could not, because my own decision Q8 told it not to model t`
25. `Bash: cd /tmp/claude-1000/s/535116457231/scratchpad/critique; sed -i 's/so the line failed whatever the system did;/so it always failed;/; s/the orchestrator missed it too, and a request sub-agent saw it on`
26. `Bash: cd /home/hg/source/software-testing/week06; grep -n "Test basis given to the AI\|^| A – FR-03 | 6\|^| \[BUG-07\]" HW06_Report.md | cut -c1-60; grep -n "Request review decisions and full dev run" postm`
27. `Bash: cd /tmp/claude-1000/s/535116457231/scratchpad/critique; { echo "# AI Critique – draft for the student to rewrite"; echo; echo "Drafted by a sub-agent (claude-opus-5-5) on 09/12/2026 from AI-02 §3, the`

## Final report (verbatim)

---

I wrote the AI Critique draft to /tmp/claude-1000/s/535116457231/scratchpad/critique/critique-draft.md. No repository file was changed and nothing was committed. I read only the files the brief allows.

**Paragraph (289 words, counted with `wc -w`)**

The AI's cases were weakest where the test basis was silent. Neither the API specification nor the SRS states an error code, so every rejection code came from the lecture's table as an assumption, and 28 failures rested only on that guess: ten pool A cases got 404 instead of 400 (Artifact #18), B-026..B-028 got 403 instead of 401 and fifteen pool C cases got 200 (HW06_Report §5.4, §6.4). Several read-backs could not show their class: B-031's admin check passed even if no order was created, and C-071..C-073 read back a product the request never named (02_audit.md of pools B and C). The AI also kept to plain sample values: wrong types only as strings or numbers, addresses only in ASCII, so I added a Vietnamese address, a boolean, 1e20 and a line break as B-042, B-044, B-045, B-048 and C-127..C-131 (03_extension.md). Only my case A-073 found BUG-05; the AI could not, because my own decision Q8 told it not to model the lockout. The review had the same blind spot. The audit sub-agents labelled 0 of 234 cases INVALID, and the read-back line they added to C-071..C-073, like the one in C-074, checked a description that the setup product also carries, so it always failed; the orchestrator missed it too, and a request sub-agent caught it at run time (Artifact #46). The reviewer was another AI reading the same black-box text, and neither knew the running system: checkout never empties the cart (BUG-07), so B-021, B-023 and B-046 never reached their class. My principle: an AI output is a draft whose every value needs a named source, and a second AI review is not an independent check; a run against the real system and my own cases are.

**Evidence**

| Claim | Artifact | File and line |
| --- | --- | --- |
| Neither [API] nor [SRS] states an error code; every rejection code is from [SLIDE] p. 24, marked `[ASSUMPTION]` | Generation of pools A, B, C | `HW06_Report.md` l. 40, 95, 160 |
| A case that fails only on an assumed code is a specification-gap finding, not a bug | Pool A audit decision on the §0 status mapping | `apis/pool-a/02_audit.md` l. 116 |
| Ten pool A cases got 404 instead of the assumed 400 | Artifact #18 | `AI-02_AI_Audit_Report.md` l. 74; `HW06_Report.md` l. 74 |
| B-026..B-028 got 403 instead of the assumed 401 | Artifact #47; audit rows B-026..B-028 | `HW06_Report.md` l. 133; `AI-02_AI_Audit_Report.md` l. 103 |
| Fifteen pool C cases got 200 where 400 / 404 is assumed (10 + 3 + 15 = 28 status-only failures) | Artifact #48 | `HW06_Report.md` l. 200 |
| B-031's admin read-back could not fail (the seed admin may already hold orders) | Audit row B-031 (INCOMPLETE) | `apis/pool-b/02_audit.md` l. 50 |
| C-071..C-073 read back only the setup product, which the call does not name | Audit rows C-071..C-073 (INCOMPLETE) | `apis/pool-c/02_audit.md` l. 90–92 |
| The AI used only ASCII sample strings; the student added a Vietnamese address | Missed case B-042 ("Model limitation") | `apis/pool-b/03_extension.md` l. 9 |
| The wrong type was tested only as the string "abc"; the student added `true` and `1e20` | Missed cases B-044, B-045 | `apis/pool-b/03_extension.md` l. 11–12 |
| A line break inside an address was not tried | Missed case B-048 | `apis/pool-b/03_extension.md` l. 15 |
| Boolean types and a line break in `name` were not tried in pool C | Missed cases C-127..C-131 | `apis/pool-c/03_extension.md` l. 11–15 |
| Only the student's case A-073 found BUG-05 | Missed case A-073; BUG-05 | `HW06_Report.md` l. 63, 83, 259 |
| The AI missed A-073 because decision Q8 told it not to model the lockout | "Why the AI missed it" of A-073; decision Q8 | `apis/pool-a/03_extension.md` l. 12; `apis/pool-a/02_audit.md` l. 101 |
| 0 of 234 AI cases labelled INVALID | Test summary (audits of Artifacts #12, #37, #38) | `HW06_Report.md` l. 281 |
| The full-list read-back line of C-071..C-073 (audit correction) and C-074 (original line) checked a description the setup product also carries, so it failed whatever the system did | Request batch R3, pool C | `postman/COLLECTION_DESIGN.md` l. 1385 |
| The orchestrator had reviewed that audit and missed the conflict; the request sub-agent found it | Artifact #46 | `AI-02_AI_Audit_Report.md` l. 102 (column 4); the student's fix: `apis/pool-c/02_audit.md` l. 194, `postman/COLLECTION_DESIGN.md` l. 1393 |
| The audit sub-agents read no code (same black-box basis as the generator) | Artifact #37 | `AI-02_AI_Audit_Report.md` l. 93 (column 4); test basis per pool: `HW06_Report.md` l. 37, 92, 157 |
| Checkout never empties the cart (BUG-07), so B-021, B-023, B-046 did not reach their class | BUG-07 | `HW06_Report.md` l. 132, 139; `postman/COLLECTION_DESIGN.md` l. 915 |

**Notes in the draft file for the student**

- **What "28" counts:** only the failures where the status code alone differs from the assumed one: pool A 10, pool B 3, pool C 15.
  - A-072 is left out. It is a specification gap, but about the error key, not the status.
  - B-041 is left out. Its `500` against the assumed `400` also shows BUG-04.
- **Other read-backs of the same kind:** C-066 and C-084 (`apis/pool-c/02_audit.md` l. 85, 103) could also illustrate "read-backs could not show their class".
- **Left out to stay under 300 words:**
  - Mistakes the request sub-agents made in the shared Postman collection (`postman/COLLECTION_DESIGN.md` l. 902, 903, 908):
    - their own shorter `no internal detail` pattern lists;
    - setup request names that `newman_results.py` counted as cases;
    - a `crypto-js` name clash that left B-028's token empty.
  - BUG-06, which no test case found (`HW06_Report.md` l. 84).
