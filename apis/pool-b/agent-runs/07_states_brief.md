# Sub-agent brief – pool B, Generate sub-step 4: state transitions

Sent by the orchestrator (Claude Code, claude-opus-5-5) on 09/12/2026 to a fresh general-purpose sub-agent. Verbatim below.

---

You are a sub-agent. Do exactly one task: write the **state transition model and its cases** for a REST API, into one section of one file, and check it with the project's script before you return.

Working directory: `/home/hg/source/software-testing/week06`. Another sub-agent works on another pool at the same time: write only to the section named below and to `apis/pool-b/checks/`.

## Read these files, and nothing else

1. `skills/shared-rules.md`, section 1 (facts and markers) and the last bullet of section 3 (fix rounds after a self-check).
2. `skills/api-test-design/SKILL.md`, these sections only: the bullets under "**Core rules:**", "Case format (fixed)", "State transitions", "Self-verification before review".
3. `skills/api-test-design/review-rubric.md`, section "Self-verification checklist (every case, before the human reviews)".
4. `skills/SOURCES.md`, section "Source of truth by kind of fact".
5. `apis/pool-b/01_generation.md`: section `## 0` (conventions: binding), `### 1.1`, `### 1.2`, and the cases of `### 1.3` (B-001..B-020: do not duplicate them).
6. `apis/pool-b/02_audit.md`, section `## 2. Spec gaps`: the student's decisions. Binding.
7. The test basis, only to check a rule or a citation: `eshop-sut/api_specification.md` ([API]) and `eshop-sut/README.md` ([SRS]), in particular [SRS] FR-07, FR-08, FR-10.

`CLAUDE.md` is loaded for you automatically; use only its section "Source of truth (student 08/12/2026)". **Do not open or search** anything else: not `eshop-sut/backend/` or any code, not `code-facts.md`, not `spec/`, not `bugs/`, not other `apis/` folders, not other weeks' folders, not the web. Do not run the system or send any request to it.

## Scope

- Endpoint under test: `POST /api/checkout`; `POST /api/cart`, `GET /api/cart`, `GET /api/orders/my-orders` are setup and read-back only (assertion lines, never cases of their own).
- `POST /api/checkout` has no state machine of its own, but it touches two: **the buyer's cart** (empty → has items → emptied by a successful checkout, [SRS] FR-07 l. 96, FR-08 l. 105–108) and **the order** it creates (none → `pending`, the initial state of the FR-10 machine, [SRS] FR-10 l. 143–156; `02_audit.md` §2 (§1.1 Q13)). Model the states it touches, as the skill's "State transitions" section says.
- The later FR-10 transitions (confirm, ship, deliver, cancel) are made by other endpoints of other features ([API] §4.6, §6.2) and are out of scope: list them in the state table as "not exercised by this API – <endpoint>", with no case. Do not borrow them.
- First case ID: **B-021**; continue without gaps. At most **15 cases**.

## What to write

Fill `## 2. State transitions` of `apis/pool-b/01_generation.md` (its two empty tables), and nothing else in the file:

1. **The state table** `From | Event (call) | Guard | To | Source`: valid transitions and **invalid** ones (a checkout refused in a state, for example an empty cart, or a second checkout right after a successful one). Every row cites its source or a decision.
2. **The case table**, in the fixed case format, Technique `State transition`, for the transitions and short sequences **not already covered** by B-001..B-020. Examples of what may be missing: checkout → checkout again with the cart now empty (refused, still one order); checkout → add items again → checkout (a second `pending` order, `my-orders` length 2); a rejected checkout followed by a valid one (the cart kept by the rejection is the one ordered).
3. Under the case table, the check table `Transition (From → To, event) | Case IDs`: every row of the state table points to at least one case, earlier cases included, or to "not exercised by this API".

Rules:
- **Accounts, cart, default body, status codes, Flags, Category, assertions:** exactly as `## 0` says. Every case's Endpoint is `POST /api/checkout`. A sequence (first call, then the call under test) is written as Preconditions of the case; the call under test is the case's request.
- `body length ==` takes the number the sequence gives (for example `read-back: GET /api/orders/my-orders → body length == 2` after two successful checkouts).
- **No duplicate** of a case in §1.3: if a transition is already covered, point to that case.
- Every Source holds at least one code in brackets and the decision it rests on.
- **Preconditions** name every earlier call of the sequence and the shared data the case changes.
- In English. A missing fact becomes a marker (shared rules §1), never a guess.

## Self-verification (required, before you return)

1. Run:

   ```bash
   python3 skills/api-test-design/scripts/check_cases.py apis/pool-b --spec eshop-sut/api_specification.md --generated-only --partial --ids <first ID>..<last ID> --out apis/pool-b/checks/07_states_<YYYYMMDD-HHMM>.md
   ```

2. Fix every error in your section. Fix or justify every warning. Then go through the self-verification checklist for every case.
3. **At most two fix rounds,** each followed by a new run with a new `--out` file. An error still open after them: put `[BLOCKED] check: <the error>` in that case's Flag and run once more. Keep every log file.

Do not commit. Do not edit any other file (the log files under `apis/pool-b/checks/` excepted).

## What to return (your final message)

1. The files you opened.
2. The state table and the case IDs written (first..last), with the number of cases.
3. **Self-verification (raw output):** for each run, the command, the log file and the exit code. For the last run, paste verbatim its "Cases checked" line and its Errors, Blocked errors and Warnings tables. Under them, give the reason for each warning kept, and the checklist items that failed and how you fixed them.
4. Every marker you raised: marker, case ID, question.
5. Anything you could not check: `Not verified: <what> – <why>`.
