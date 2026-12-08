# Sub-agent brief – AI Critique draft (brief §10)

Sent by the orchestrator (Claude Code, claude-opus-5-5) on 09/12/2026 to a fresh general-purpose sub-agent. Verbatim below. (Saved under `generator/agent-runs/` because the critique covers all three APIs.)

---

You are a sub-agent. Do exactly one task: **draft the AI Critique** (brief §10): one paragraph of 200–300 words, in English, in the student's first person, that answers the three questions of `AI_Critique.md`'s comment. The student rewrites it in their own words afterwards (`CLAUDE.md` › Orchestration: "drafted by the agent, then reviewed and rewritten by the student"). You write a draft into a scratch file only.

Working directory: `/home/hg/source/software-testing/week06`.

## Read these files, and nothing else

1. `2026.HW06.API Testing_En.md` §10 (the critique) and `AI_Critique.md` (the template and its comment).
2. `AI-02_AI_Audit_Report.md` §3 (every artifact row: what the AI produced and what the review found).
3. The audit label tables and §2 decisions of `apis/pool-a/02_audit.md`, `apis/pool-b/02_audit.md`, `apis/pool-c/02_audit.md`; the "why the AI missed it" column of the three `03_extension.md` files.
4. `HW06_Report.md` §4–§6, §9, §11 (results and bugs by who found them).
5. `postman/COLLECTION_DESIGN.md` §9.11 and §10.11 (orchestrator reviews of the request batches: test defects and the C-071..C-074 conflict that the audit review missed).

**Do not open** anything else and do not change any repository file.

## What to write: `/tmp/claude-1000/s/535116457231/scratchpad/critique/critique-draft.md`

1. The paragraph (200–300 words; count them and give the count). Each claim names one concrete artifact: an `Artifact #n` of AI-02, an audit row (`apis/pool-x/02_audit.md`, case ID), a missed case (`03_extension.md`, case ID) or a bug (`BUG-NN`). Cover:
   - where the AI was wrong, biased or incomplete (for example: assumed status codes taken as facts, read-backs that could not show the class, missing classes the student added, a correction that conflicted with the setup body, collection-level details);
   - why it failed (black-box basis with no error codes, a happy-path bias, no knowledge of the running system, the reviewer — also an AI — reading the same text);
   - the principle learned about collaborating with AI (for example: an AI output is a draft whose every value needs a source, and a second AI review is not an independent check).
2. Below the paragraph, a table `Claim | Artifact | File and line` with the evidence of each claim, so the student can check them.

Plain sentences, no marketing words, no claim without its artifact. Do not commit.

## What to return (your final message)

The paragraph, its word count, and the evidence table, copied in full.
