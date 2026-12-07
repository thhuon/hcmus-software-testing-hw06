# Review rubric – AI session logging

The scoring and the gate follow [../review-rubric-shared.md](../review-rubric-shared.md). Its process criteria do not apply here.

Sources: [PROJECT] (the log file and which interactions must be logged).

| # | M/S | Criterion | How to check |
| --- | --- | --- | --- |
| 1 | M | Every finished prompt of the session is logged, once | `--list` before vs. the entries added; no duplicate number, no duplicate (time, first line) |
| 2 | M | The right session | The listed prompts match the project and the dates the human means; a mismatch was asked about |
| 3 | M | Prompt and output are verbatim from the script | No paraphrase or summary; text identical to the script output |
| 4 | M | Times are local, to the minute, and sent ≤ received | Both fields `HH:MM dd/mm/yyyy` |
| 5 | M | New entries take the highest number in the log + 1; no reuse or renumbering; the template entry is removed | Numbers strictly increasing; no "Used in" names a number not yet written |
| 6 | M | Unfinished turns are not logged half-done | Skipped (note passed on), or written with `--include-incomplete`, marked `UNFINISHED`, and the human told to run the skill again after the turn |
| 7 | M | Prompts the human asked not to log are left out | Every `skipped (human asked not to log)` note is reported; nothing else was dropped |
| 8 | M | The transcript was read only through the script | No `cat` / `grep` / `Read` on the `.jsonl` |
| 9 | S | Task / step, Purpose and Used in are filled | No `TODO` left in new entries; step names match the project's files |
| 10 | S | Entries for other tools have `TODO` placeholders | No prompt or output written from memory |
| 11 | S | Commits separate the agent's entries from the human's edits | Agent commit before the human edits; messages describe the change |
| 12 | M | Every sub-agent run has a record | `<NN>_<step>_brief.md` saved before launch; `<NN>_<step>_output.md` written by `extract_subagent_run.py` (tool calls + verbatim report); both linked from the prompt log and the AI audit log |
