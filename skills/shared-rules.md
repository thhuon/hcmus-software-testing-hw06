# Shared rules of every skill

Every skill reads this file first. Its rules apply to every step, together with the skill's own rules.

## 1. Facts, assumptions and missing information

**Facts come from documents.** Every fact a step uses names its source: a code from [SOURCES.md](SOURCES.md) with the file and section or line.

- A documented fact beats an inference. The human must be able to check every fact by opening the cited place.
- Facts include endpoints, field names, status codes, business rules, test data, context and tool behaviour.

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
