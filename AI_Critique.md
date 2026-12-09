# AI Critique – HW06-AI (200–300 words)

| Student name | Student ID | Exercise |
| --- | --- | --- |
| HỒ THÙY HƯƠNG | 23120046 | HW06-AI |

<!-- One paragraph of 200–300 words that answers all 3 questions (brief §10); each point refers to a specific artifact (Artifact #n in AI-02, an audit row in apis/pool-x/02_audit.md, a missed case in 03_extension.md):
     1. Where did the AI get something wrong, biased, or incomplete?
     2. Why did it fail to catch the issue?
     3. What principle have you learned about collaborating with AI during this assignment? -->

<!-- Status: drafted by the agent on 09/12/2026 from AI-02 and the audit files (brief: generator/agent-runs/02_critique_brief.md); the student reviews and rewrites it in their own words (CLAUDE.md › Orchestration). -->

The AI's cases were weakest where the test basis was silent. Neither the API specification nor the SRS states an error code, so every rejection code came from the lecture's table as an assumption, and 28 failures rested only on that guess: ten pool A cases got 404 instead of 400 (Artifact #18), B-026..B-028 got 403 instead of 401 and fifteen pool C cases got 200 (HW06_Report §5.4, §6.4). Several read-backs could not show their class: B-031's admin check passed even if no order was created, and C-071..C-073 read back a product the request never named (02_audit.md of pools B and C). The AI also kept to plain sample values: wrong types only as strings or numbers, addresses only in ASCII, so I added a Vietnamese address, a boolean, 1e20 and a line break as B-042, B-044, B-045, B-048 and C-127..C-131 (03_extension.md). Only my case A-073 found BUG-05; the AI could not, because my own decision Q8 told it not to model the lockout. The review had the same blind spot. The audit sub-agents labelled 0 of 234 cases INVALID, and the read-back line they added to C-071..C-073, like the one in C-074, checked a description that the setup product also carries, so it always failed; the orchestrator missed it too, and a request sub-agent caught it at run time (Artifact #46). The reviewer was another AI reading the same black-box text, and neither knew the running system: checkout never empties the cart (BUG-07), so B-021, B-023 and B-046 never reached their class. My principle: an AI output is a draft whose every value needs a named source, and a second AI review is not an independent check; a run against the real system and my own cases are.