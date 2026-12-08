# Sub-agent brief – pool C, Generate sub-step 4: state transitions

Sent by the orchestrator (Claude Code, claude-opus-5-5) on 09/12/2026 to a fresh general-purpose sub-agent. Verbatim below.

---

You are a sub-agent. Do exactly one task: write the **state transition model and its cases** for a REST API, into one section of one file, and check it with the project's script before you return.

Working directory: `/home/hg/source/software-testing/week06`. Another sub-agent works on another pool at the same time: write only to the section named below and to `apis/pool-c/checks/`.

## Read these files, and nothing else

1. `skills/shared-rules.md`, section 1 (facts and markers) and the last bullet of section 3 (fix rounds after a self-check).
2. `skills/api-test-design/SKILL.md`, these sections only: the bullets under "**Core rules:**", "Case format (fixed)", "State transitions", "Self-verification before review".
3. `skills/api-test-design/review-rubric.md`, section "Self-verification checklist (every case, before the human reviews)".
4. `skills/SOURCES.md`, section "Source of truth by kind of fact".
5. `apis/pool-c/01_generation.md`: section `## 0` (conventions: binding), `### 1.1`, `### 1.2`, and the cases of `### 1.3` (do not duplicate them).
6. `apis/pool-c/02_audit.md`, section `## 2. Spec gaps`: the student's decisions. Binding.
7. The test basis, only to check a rule or a citation: `eshop-sut/api_specification.md` ([API]) and `eshop-sut/README.md` ([SRS]), in particular [SRS] FR-15.

`CLAUDE.md` is loaded for you automatically; use only its section "Source of truth (student 08/12/2026)". **Do not open or search** anything else: not `eshop-sut/backend/` or any code, not `code-facts.md`, not `spec/`, not `bugs/`, not other `apis/` folders, not other weeks' folders, not the web. Do not run the system or send any request to it.

## Scope

- Endpoints under test: `POST /api/products`, `PUT /api/products/:id`, `DELETE /api/products/:id`; `GET /api/products`, `GET /api/products/:id` are read-back only (assertion lines, never cases of their own).
- These endpoints have no state machine stated in [SRS]; model the state they touch, as the skill's "State transitions" section says: **the life cycle of one product** (does not exist → exists → updated → deleted; [SRS] FR-15 l. 193) and the rule that an update or a delete changes only that product ([SRS] FR-15 l. 198; `02_audit.md` §2 (§1.1 Q20)). Invalid transitions: PUT or DELETE on a deleted id, a second DELETE, PUT on an id that never existed (`## 0`: `404`).
- Short sequences the skill asks for: create → update → delete → read; create → delete → create again with the same name (names need not be unique, §1.1 Q14).
- First case ID: **C-082**; continue without gaps. At most **15 cases**.

## What to write

Fill `## 2. State transitions` of `apis/pool-c/01_generation.md` (its two empty tables), and nothing else in the file:

1. **The state table** `From | Event (call) | Guard | To | Source`: valid transitions and **invalid** ones (a call refused in a state, for example a PUT or DELETE on a deleted product, or a second DELETE). Every row cites its source or a decision.
2. **The case table**, in the fixed case format, Technique `State transition`, for the transitions and short sequences **not already covered** by the cases of §1.3 (C-001..C-081). Point to an earlier case where one already covers a transition (for example the deleted-id cases of batch 1.3.g).
3. Under the case table, the check table `Transition (From → To, event) | Case IDs`: every row of the state table points to at least one case, earlier cases included, with no gap.

Rules:
- **Accounts, test data, default body, status codes, Flags, Category, assertions:** exactly as `## 0` says, including the read-back Flag of §1.1 Q2. Every case's Endpoint is one of the three endpoints under test. A sequence (earlier calls, then the call under test) is written as Preconditions of the case; the call under test is the case's request.
- **Read-back paths:** keep the placeholder (`?search=<name>`, `?search=<name2>`, `/api/products/:id`) with no space in the path (`## 0`, last bullets), and say in Target what `<name>` is.
- **No duplicate** of a case in §1.3: if a transition is already covered, point to that case.
- Every Source holds at least one code in brackets and the decision it rests on.
- **Preconditions** name every earlier call of the sequence and the shared data the case changes.
- In English. A missing fact becomes a marker (shared rules §1), never a guess.

## Self-verification (required, before you return)

1. Run:

   ```bash
   python3 skills/api-test-design/scripts/check_cases.py apis/pool-c --spec eshop-sut/api_specification.md --generated-only --partial --ids <first ID>..<last ID> --out apis/pool-c/checks/13_states_<YYYYMMDD-HHMM>.md
   ```

2. Fix every error in your section. Fix or justify every warning. Then go through the self-verification checklist for every case.
3. **At most two fix rounds,** each followed by a new run with a new `--out` file. An error still open after them: put `[BLOCKED] check: <the error>` in that case's Flag and run once more. Keep every log file.

Do not commit. Do not edit any other file (the log files under `apis/pool-c/checks/` excepted).

## What to return (your final message)

1. The files you opened.
2. The state table and the case IDs written (first..last), with the number of cases.
3. **Self-verification (raw output):** for each run, the command, the log file and the exit code. For the last run, paste verbatim its "Cases checked" line and its Errors, Blocked errors and Warnings tables. Under them, give the reason for each warning kept, and the checklist items that failed and how you fixed them.
4. Every marker you raised: marker, case ID, question.
5. Anything you could not check: `Not verified: <what> – <why>`.
