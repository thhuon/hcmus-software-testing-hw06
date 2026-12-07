---
name: ai-session-logging
description: Use when a log of AI use must be filled from AI sessions, with the tool, the date and time sent and received, the prompt and the AI output verbatim. Applies to a prompt log, an AI usage log or the appendix of an AI audit report, for example "log the prompts of this session", "fill prompt_log.md", "ghi log prompt", or at the end of an AI session in a project that requires every AI interaction to be recorded. For Claude Code sessions the entries are extracted from the session transcript by a script; other tools get entries with placeholders for the human to paste.
---

# AI Session Logging

**Topic:** A verbatim record of AI use, for projects that must show every prompt and output.

**Read first:** [../shared-rules.md](../shared-rules.md). It holds the rules every step follows: facts and missing information, real runs and their evidence, skill updates.

**Sources:** [PROJECT]: the log file, its entry format, which interactions must be logged. The codes are explained in `../SOURCES.md`.

## Overview

Every prompt is logged with:

- the tool and model;
- the time it was sent and the time the output was received (to the minute, local time);
- the prompt, verbatim;
- the output, verbatim.

Claude Code already records all of this in a session transcript. `scripts/extract_prompts.py` turns it into log entries.

**The transcript is read only through the script.** Never `cat`, `grep`, `head` or `Read` a `.jsonl` transcript:

- it holds thinking blocks and tool dumps that overflow the context and can get the request blocked;
- copying by hand loses the verbatim text.

## Project context (read first)

Take these from the project's `CLAUDE.md` or its task description:

- The log file (for example `prompt_log.md`) and its entry format. The script writes the format shown under Quick reference.
- Which sessions belong to the project: its folder and dates.
- Whether the project also keeps an AI audit form whose rows point to log entries.
- The commit format.

## Claude Code sessions

1. **Find the transcript.** The project folder is the directory Claude Code was started in, with every `/` replaced by `-`:

   ```bash
   ls -t ~/.claude/projects/<start directory with / replaced by ->/*.jsonl | head -3   # newest = current session
   ```

2. **Preview what will be added.** The numbering continues from the log, and prompts already logged are skipped:

   ```bash
   python3 <skill-dir>/scripts/extract_prompts.py SESSION.jsonl --log <log file> --list
   ```

   If the listed prompts belong to another project or another date than the human means, show the list and ask which session to use.
3. **Append.** This also removes the template's empty entry:

   ```bash
   python3 <skill-dir>/scripts/extract_prompts.py SESSION.jsonl --log <log file> --write
   ```

4. **Fill the `TODO` fields of the new entries only:**
   - **Task / step:** the step names the project uses (for example "API A – generate the domain-partition cases").
   - **Purpose:** one line, taken from the prompt.
   - **Used in:** the file or section the output went into, by its current name (files may have been renamed since), or `not used`.
5. **Tell the human which entries were added.** Do not ask for screenshots of the session: the verbatim extract from the transcript is the evidence.

## Numbering across sessions

The log is shared: the human may log other sessions, and another agent may write to it at the same time.

- **A new entry takes the highest number in the log + 1.** The script does this. The prompts of one session need not be consecutive: other sessions' entries may sit between them. Never renumber or reorder existing entries.
- **Do not refer to an entry by a number that is not written yet** (for example in "Used in"). Refer to it by its time: `prompt 01:39 20/10/2026`.
- **Commit the log right after writing,** so no other session writes over the new entries.
- **Rows that wait for a prompt.** If the project's AI audit form has rows marked as waiting for a prompt (for example `prompt dd/mm HH:MM (logged later)`), replace that text with the new entry's number, its times and the prompt verbatim. Do this in the same commit as the log.

Times are shown in the machine's local time zone. Use `--tz <hours>` to set another offset. The script also handles these cases:

| Case | Behaviour |
| --- | --- |
| Turn still running (for example the one being answered) | Skipped, with a `skipped unfinished turn` note. To log it now, add `--include-incomplete`: the entry is marked `UNFINISHED`, and the next `--write` run replaces it in place with the same number |
| Prompt whose first line says not to log it ("no log", "do not log", "không ghi log", "ko cần log" …) | Skipped, with a `skipped (human asked not to log)` note. `--keep-marked` logs it anyway |
| Subagent hand-backs, task notifications, IDE / system reminders | Not prompts. Their text never appears as a prompt |
| Context compaction ("This session is being continued from a previous conversation…") | Not a prompt. The output after it is added to the turn that was running |
| Local commands that got no model output (`/fast` …) | Skipped and reported |
| Two sessions send the same first line in the same minute | Kept apart. An entry counts as already logged only when the sent minute, the first prompt line, the received minute and the first output line all match |

## Sub-agent runs

The session transcript does not hold what a sub-agent was told or what it did: the script above skips sub-agent turns. Each sub-agent run therefore gets its own record, in the folder the project names (for example `<task folder>/agent-runs/`):

1. **Before launching:** save the brief verbatim as `<NN>_<step>_brief.md`, with who sent it, when, and to which kind of agent. Launch the sub-agent with exactly that text.
2. **After it finishes:** write the run record from its transcript (the output file the harness gives at launch):

   ```bash
   python3 <skill-dir>/scripts/extract_subagent_run.py <sub-agent transcript> --out <folder>/<NN>_<step>_output.md \
     --title "<what the run did>" --brief <folder>/<NN>_<step>_brief.md
   ```

   The record holds the model, start and end time, every tool call the sub-agent made (so a reader can check which files it opened) and its final report verbatim.
3. **Link both files** from the prompt log entry of the orchestrating prompt (its "Used in" field) and from the project's AI audit log, if there is one.

Never retype a brief or a report, and never read the sub-agent transcript by hand.

## Other tools (ChatGPT, Gemini, Copilot web …)

No transcript is available. Append an entry in the same format, with `TODO` in the time, prompt and output fields, and ask the human to paste them from the chat history or an export. **Never reconstruct a prompt or an output from memory.**

## Every reply has exactly this shape

1. The entries added (numbers and times), and the skipped turns with their reason.
2. The `TODO` fields filled, and the ones left for the human.
3. **AI self-review:**
   - score [review-rubric.md](review-rubric.md), using the scoring rules of [../review-rubric-shared.md](../review-rubric-shared.md);
   - end with `Gate: passed` or `Gate: blocked by <criterion>`.
4. The commit made (or suggested). Then stop.

## Commits

- **One commit for the agent's entries,** made before the human edits anything.
- **The human's edits are a second, separate commit,** so the review shows as a diff.
- Use the project's message format, or git-commit-conventions. Messages describe the change only, with no "AI draft" or "review" labels.

## Quick reference

| Field | Source |
| --- | --- |
| Tool + model | script (`Claude Code (<model>)`; `--tool` to rename) |
| Prompt sent / Output received | script: first user line / last assistant line of the turn, local time |
| Prompt, AI output | script, verbatim; tool calls appear as `<Tool> <description>` lines |
| Task / step, Purpose, Used in | filled by the agent from the context; the human confirms |

## Common mistakes

| Mistake | Fix |
| --- | --- |
| Reading the `.jsonl` to "check" something | Use `--list`, or open the generated Markdown |
| Editing a time by hand | The script converts the times; set `--tz` if the zone is wrong |
| Summarising a long output | Keep the script's verbatim text |
| Renumbering existing entries | `--log` continues after the last real entry |
| `>>` redirect into the log | Use `--write`; `>>` keeps the empty template entry |
| A sub-agent run with no record | Save the brief before launch; write the record with `extract_subagent_run.py` after it ends |
