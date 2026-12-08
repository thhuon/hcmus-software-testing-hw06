# Shared rules of every skill

Every skill reads this file first. Its rules apply to every step, together with the skill's own rules.

## 1. Facts, assumptions and missing information

**Facts come from documents.** Every fact a step uses names its source: a code from [SOURCES.md](SOURCES.md) with the file and section or line.

- A documented fact beats an inference. The human must be able to check every fact by opening the cited place.
- Facts include endpoints, field names, status codes, business rules, test data, context and tool behaviour.

**Keep code facts out of what every agent loads.** The project's instructions that every agent loads automatically (for example `CLAUDE.md`) must hold no fact taken from the system's code or from running it: no seeding behaviour, defaults, messages or status codes seen in the code or in responses. Such facts go into a separate file that only the steps allowed to use the code read (from the audit step on). Otherwise a black-box step gets them without asking.

**Never fill a gap silently.** When the sources do not state something the step needs, or state it unclearly, or contradict each other, mark it with one of these markers. Use the same marker in the files and in the reply.

| Marker | Use it when | Write it as |
| --- | --- | --- |
| `[ASSUMPTION]` | The sources do not state the fact. A reasoned value lets the step go on, and the value is easy to change later | `[ASSUMPTION] <value> – reason: <why> – based on: <source, or "agent judgement">` |
| `[NEEDS_CONFIRMATION]` | A fact, rule or expected result is missing, unclear or contradictory, and the human must choose | `[NEEDS_CONFIRMATION] <question> – options: <a / b> – recommended: <one>` |
| `[BLOCKED]` | The step, or one item of it, cannot be done correctly without the missing input. Going on would mean guessing | `[BLOCKED] <what is missing> – needed from: <human / document / access>` |

- **A value with no source and no marker is an error.** Self-verification rejects it.
- **An `[ASSUMPTION]` never becomes a defect.** When the system differs from an assumed value, report it as a specification gap, not as a bug.
- **Contradictions between two sources** (for example the specification and the requirements) are always `[NEEDS_CONFIRMATION]`. Never pick one silently.
- **When something could not be checked,** write `Not verified: <what> – <why>`. Reasons include: the file is missing, access was refused, the tool failed, or the step was not run. Never present it as checked.
- **`[BLOCKED]` stops the item, not the whole step.**
  - Finish the parts that are not blocked and mark the rest.
  - Stop and raise the blocked item.
  - Do not build the next step on a blocked item unless the human says so.
- **Raising.** The reply's decision section lists every marker raised in the step, `[BLOCKED]` first. Each entry gives the marker, the location (file › section › item ID) and the question.
- **Resolving.** The human's answer replaces the marker in its own commit, with the decision and its date. A resolved `[ASSUMPTION]` becomes a sourced fact ("decided by the human on <date>").

## 2. Real runs and their evidence

This section applies to every step that runs something: a test suite, a script, a tool or a CI workflow. A result exists only if a real run produced it, and the human must be able to check it quickly.

### Before the run: the run plan

Write the plan in the reply before running:

| Item | Content |
| --- | --- |
| What runs | The exact command and the working directory |
| Against what | The system and its version or commit, the base URL, the data state (restarted? reseeded?) |
| Who runs it | Agent or human, and why. The project may require the human's own run |
| Pre-checks | The tool is installed (with its version), the system answers, the needed permissions exist |
| Evidence | The evidence folder and the files expected in it (below) |

### If the agent cannot run it

The run may be impossible: permission refused, tool missing, system down, no network, or the project requires the human's run.

- Stop **in that same reply**.
- Write `[BLOCKED] run – <reason>`, with the exact error text.
- Give the human the exact command (with the evidence wrapper below) and the list of files to leave in the evidence folder.
- Never estimate, simulate, describe or "expect" a result that was not produced.

### The evidence folder

Use one folder per run: `<project evidence folder>/<YYYYMMDD-HHMM>_<scope>/`. A rerun gets a new folder. Never overwrite one.

For command-line runs, wrap the command with [scripts/run_with_evidence.sh](scripts/run_with_evidence.sh). It writes:

| File | Content |
| --- | --- |
| `README.md` | Index: who ran it, when, the exit code, a link to every file. The agent then adds the results summary (below) |
| `command.txt` | The exact command and the working directory |
| `environment.txt` | Start and end time with time zone, hostname, OS user, OS, tool versions, and the facts passed with `--info` (system commit, base URL) |
| `console.log` | Everything the command printed, unedited |
| `exit_code.txt` | The exit code |
| The tool's reports | Written into the same folder by the tool's own options (for example JSON and HTML) |
| `results.md` | The per-item results table made by the skill's script from the tool's report |

Screenshots the project requires go into the same folder, named after what they show.

### Whoever runs it, the agent collects the evidence

- **Agent run:** the wrapper writes the folder. The agent adds `results.md` and the summary.
- **Human run** (their machine, a GUI, a cloud account):
  - The agent asks for the same files: the exported report, the console output, the screenshots.
  - The agent puts them into the folder, names them, and writes `README.md` with "Run by: human".
  - What the human cannot provide (for example a GUI run with no export) is raised as `[NEEDS_CONFIRMATION]`. It is never rebuilt.
- **Evidence the agent cannot collect** (access refused, file missing) is raised as `[BLOCKED]`, with what is missing.

### The results summary in README.md

Write it so the human can check the result in about a minute:

1. **Counts:** executed, passed, failed, and items without checks. Each count names the file it comes from.
2. **Failures first:** one row per failed item, with its first failure message and where to read the raw output (`console.log` line, report file).
3. **What was not run, and why.**
4. **Anything `Not verified`.**

Every number and verdict in the reply or in the project files points to the evidence file it comes from. Anything not in the evidence is not reported. Evidence is committed as produced and never edited.

## 3. Improving the skills, and when to stop iterating

### Skill update proposals

Every reply that delivers a step's result ends, just before the commit line, with a **Skill update proposals** section. It may say "none".

- A proposal is allowed only for a **concrete defect that happened in this step's result.** Examples: a case with an invented status, a missing precondition the self-verification found, a review comment from the human, a failure seen in the run evidence.
- Each proposal has three lines:

  | Item | Content |
  | --- | --- |
  | Defect observed | What went wrong, and where: file › item ID, the review comment, or the evidence file and line |
  | Rule that allowed it | Skill file › section, or "no rule covers it" |
  | Smallest change | The sentence or check to add or change |

- **Not allowed:** rewording or polishing, rules for things that did not happen, or changes based only on the agent's judgement.
- A proposal is applied only after the human approves it. Each approved change is its own commit, and the commit message names the defect.

### Loop limit: generate → review → regenerate

- **At most two regenerations** of the same output in one step. A regeneration needs new input: a human decision, a corrected rule, or a source fact not used before. Regenerating with the same input is not allowed.
- **Each round reports** the open issues before and after it. A round that does not reduce them ends the loop.
- **When the loop ends with issues still open,** they go to the human as `[NEEDS_CONFIRMATION]`, each with what was tried. They are not regenerated again.
- **The same limit applies to fix rounds after a self-check** (a skill's script or checklist): at most two rounds before the output is committed. An error still open after them gets a `[BLOCKED]` marker on its item; it is not fixed by guessing.
