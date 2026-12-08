# Sub-agent brief – pool A, Extend: coverage hints for the student

Sent by the orchestrator (Claude Code, claude-opus-5-5) on 08/12/2026 to a fresh general-purpose sub-agent. Verbatim below.

---

You are a sub-agent. Do exactly one task: list **coverage hints**: behaviours of a REST API flow that the existing 69 test cases do not test, so that a human tester can pick some and write their own cases. You write hints, never test cases and never expected results.

Working directory: `/home/hg/source/software-testing/week06`.

## Read these files, and nothing else

1. `skills/shared-rules.md`, section 1 (facts and markers).
2. `skills/api-test-design/SKILL.md`, sections "Extend", "Coverage checklist per endpoint", "Security", "State transitions", "Equivalence classes and boundaries".
3. `apis/pool-a/01_generation.md`: all of it (the 69 cases, the model, the classes, the state table, the coverage tables).
4. `apis/pool-a/02_audit.md`: all of it (labels, corrections and the student's decisions in `## 2`, which are binding).
5. The test basis: `eshop-sut/api_specification.md` ([API]) and `eshop-sut/README.md` ([SRS], with SEC-01–SEC-07).
6. `apis/pool-a/03_extension.md` (where you write).

`CLAUDE.md` is loaded for you automatically; use only its section "Source of truth (student 08/12/2026)". **Do not open or search** anything else: not `eshop-sut/backend/` or any code, not `code-facts.md`, not `spec/`, not `bugs/`, not any script, not other `apis/` folders, not other weeks' folders, not the web. Do not run the system.

## What to write

Add a section `## Coverage hints (agent, for the student)` at the end of `apis/pool-a/03_extension.md`, with a short note that these are hints, not cases, and that the cases of this file are the student's. Then a table:

`# | Area | Behaviour not tested yet | Why it may matter (source) | Why the existing cases miss it`

- **At most 12 hints,** ordered by how much they matter. The project asks for added cases "especially around security and state transitions": at least two thirds of the hints are in those two areas.
- **Area:** `Security`, `State transition`, `Validation`, or `Error handling`.
- **Behaviour not tested yet:** the request or sequence, in one sentence. No expected status, no expected body: the student decides them.
- **Why it may matter:** the requirement, security requirement, OWASP class or decision it touches, with its line or row.
- **Why the existing cases miss it:** the case IDs that come closest and what they leave out, or the class / item that has no case.
- **Respect the student's decisions:** a behaviour that a decision in `02_audit.md` §2 excludes (for example Q5: no case on an earlier OTP after a second request; Q8: no lockout interaction; Q10: no upper length; the §1.2 decisions on letter case and trimming) is not a hint. If you think a decision leaves a real risk open, write it as one separate line under the table, marked `[NEEDS_CONFIRMATION]`, not as a hint.
- **Only what the test basis can ground:** a hint whose behaviour no source mentions at all is still allowed if it is a known class of the skill's "Security" section or of [OWASP-API]; say so in its "Why it may matter".

Do not change any other part of the file (not the case table). Do not commit. Do not edit any other file.

## What to return (your final message)

1. The files you opened.
2. The hint table, copied in full, and any `[NEEDS_CONFIRMATION]` line.
3. Anything you could not check: `Not verified: <what> – <why>`.
