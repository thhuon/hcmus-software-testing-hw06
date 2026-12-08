# AI Critique – HW06-AI (200–300 words)

| Student name | Student ID | Exercise |
| --- | --- | --- |
| HỒ THÙY HƯƠNG | 23120046 | HW06-AI |

<!-- One paragraph of 200–300 words that answers all 3 questions (brief §10); each point refers to a specific artifact (Artifact #n in AI-02, an audit row in apis/pool-x/02_audit.md, a missed case in 03_extension.md):
     1. Where did the AI get something wrong, biased, or incomplete?
     2. Why did it fail to catch the issue?
     3. What principle have you learned about collaborating with AI during this assignment? -->

<!-- Status: drafted by the agent on 09/12/2026 from AI-02 and the audit files (brief: generator/agent-runs/02_critique_brief.md); the student reviews and rewrites it in their own words (CLAUDE.md › Orchestration). -->

Drafted by a sub-agent (claude-opus-5-5) on 09/12/2026 from AI-02 §3, the three audit and extension files, HW06_Report §4–§6, §9, §11 and postman/COLLECTION_DESIGN.md §9.11, §10.11. Word count of the paragraph: 289 (wc -w).
The AI's cases were weakest where the test basis was silent. Neither the API specification nor the SRS states an error code, so every rejection code came from the lecture's table as an assumption, and 28 failures rested only on that guess: ten pool A cases got 404 instead of 400 (Artifact #18), B-026..B-028 got 403 instead of 401 and fifteen pool C cases got 200 (HW06_Report §5.4, §6.4). Several read-backs could not show their class: B-031's admin check passed even if no order was created, and C-071..C-073 read back a product the request never named (02_audit.md of pools B and C). The AI also kept to plain sample values: wrong types only as strings or numbers, addresses only in ASCII, so I added a Vietnamese address, a boolean, 1e20 and a line break as B-042, B-044, B-045, B-048 and C-127..C-131 (03_extension.md). Only my case A-073 found BUG-05; the AI could not, because my own decision Q8 told it not to model the lockout. The review had the same blind spot. The audit sub-agents labelled 0 of 234 cases INVALID, and the read-back line they added to C-071..C-073, like the one in C-074, checked a description that the setup product also carries, so it always failed; the orchestrator missed it too, and a request sub-agent caught it at run time (Artifact #46). The reviewer was another AI reading the same black-box text, and neither knew the running system: checkout never empties the cart (BUG-07), so B-021, B-023 and B-046 never reached their class. My principle: an AI output is a draft whose every value needs a named source, and a second AI review is not an independent check; a run against the real system and my own cases are.

## Evidence (for the review; not part of the 200–300 words)

| Claim | Artifact | File and line |
| --- | --- | --- |
| Neither [API] nor [SRS] states an error code; every rejection code is from [SLIDE] p. 24, marked `[ASSUMPTION]` | Generation of pools A, B, C | `HW06_Report.md` l. 40, 95, 160 |
| A case that fails only on an assumed code is a specification-gap finding, not a bug | Pool A audit decision on the §0 status mapping | `apis/pool-a/02_audit.md` l. 116 |
| Ten pool A cases got 404 instead of the assumed 400 | Artifact #18 | `AI-02_AI_Audit_Report.md` l. 74; `HW06_Report.md` l. 74 |
| B-026..B-028 got 403 instead of the assumed 401 | Artifact #47; audit rows B-026..B-028 | `HW06_Report.md` l. 133; `AI-02_AI_Audit_Report.md` l. 103 |
| Fifteen pool C cases got 200 where 400 / 404 is assumed (10 + 3 + 15 = 28 status-only failures) | Artifact #48 | `HW06_Report.md` l. 200 |
| B-031's admin read-back could not fail (seed admin may already hold orders) | Audit row B-031 (INCOMPLETE) | `apis/pool-b/02_audit.md` l. 50 |
| C-071..C-073 read back only the setup product, which the call does not name | Audit rows C-071..C-073 (INCOMPLETE) | `apis/pool-c/02_audit.md` l. 90–92 |
| AI used only ASCII sample strings; student added a Vietnamese address | Missed case B-042 ("Model limitation") | `apis/pool-b/03_extension.md` l. 9 |
| Wrong type tested only as the string "abc"; student added `true` and `1e20` | Missed cases B-044, B-045 | `apis/pool-b/03_extension.md` l. 11–12 |
| Line break inside an address not tried | Missed case B-048 | `apis/pool-b/03_extension.md` l. 15 |
| Boolean types and a line break in `name` not tried on pool C | Missed cases C-127..C-131 | `apis/pool-c/03_extension.md` l. 11–15 |
| Only the student's case A-073 found BUG-05 | Missed case A-073; BUG-05 | `HW06_Report.md` l. 63, 83, 259 |
| The AI missed A-073 because decision Q8 told it not to model the lockout | "Why the AI missed it" of A-073; decision Q8 | `apis/pool-a/03_extension.md` l. 12; `apis/pool-a/02_audit.md` l. 101 |
| 0 of 234 AI cases labelled INVALID | Test summary (audits of Artifacts #12, #37, #38) | `HW06_Report.md` l. 281 |
| The full-list read-back line of C-071..C-073 (audit correction) and C-074 (original) checked a description the setup product also carries, so it failed whatever the system did | Request batch R3, pool C | `postman/COLLECTION_DESIGN.md` l. 1385 |
| The orchestrator had reviewed that audit and missed the conflict; the request sub-agent found it | Artifact #46 | `AI-02_AI_Audit_Report.md` l. 102 (column 4); fix chosen by the student: `apis/pool-c/02_audit.md` l. 194, `postman/COLLECTION_DESIGN.md` l. 1393 |
| The audit sub-agents read no code (same black-box basis as the generator) | Artifact #37 | `AI-02_AI_Audit_Report.md` l. 93 (column 4); test basis per pool: `HW06_Report.md` l. 37, 92, 157 |
| Checkout never empties the cart (BUG-07), so B-021, B-023, B-046 did not reach their class | BUG-07 | `HW06_Report.md` l. 132, 139; `postman/COLLECTION_DESIGN.md` l. 915 |

Notes for the student:

- "28 failures rested only on that guess" counts status-only spec-gap findings: pool A 10 (A-072's spec gap is the error key, not the status, so it is left out), pool B 3, pool C 15. B-041's `500` against the assumed `400` is left out because it also shows BUG-04.
- "Several read-backs could not show their class" uses B-031 and C-071..C-073; other audit rows of the same kind are C-066 and C-084 (`apis/pool-c/02_audit.md` l. 85, 103).
- Not used for lack of words: the collection-level slips of the request sub-agents (shorter `no internal detail` pattern lists, setup request names counted as cases, the `crypto-js` name clash that left B-028's token empty; `postman/COLLECTION_DESIGN.md` l. 902, 903, 908), and BUG-06 found outside every case (`HW06_Report.md` l. 84).
