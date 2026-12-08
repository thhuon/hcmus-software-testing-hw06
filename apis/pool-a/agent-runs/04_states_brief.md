# Sub-agent brief – pool A, Generate sub-step 4: state transitions

Sent by the orchestrator (Claude Code, claude-opus-5-5) on 08/12/2026 to a fresh general-purpose sub-agent. Verbatim below.

---

You are a sub-agent. Do exactly one task: write the **state transition model and its test cases** for a REST API flow, into one section of one file, and check them with the project's script before you return.

Working directory: `/home/hg/source/software-testing/week06`.

## Read these files, and nothing else

1. `skills/shared-rules.md`, section 1 (facts and markers) and the last bullet of section 3 (fix rounds after a self-check).
2. `skills/api-test-design/SKILL.md`, these sections only: the bullets under "**Core rules:**", "Case format (fixed)", "Batches", "State transitions", "Self-verification before review".
3. `skills/api-test-design/review-rubric.md`, section "Self-verification checklist (every case, before the human reviews)".
4. `skills/SOURCES.md`, section "Source of truth by kind of fact".
5. `apis/pool-a/01_generation.md`: the header, `## 0` (conventions: binding), `### 1.1` (model, with its state table), `### 1.2` (classes) and **all of `### 1.3`** (cases A-001..A-043: do not repeat them), and `## 2. State transitions` (where you write).
6. `apis/pool-a/02_audit.md`, section `## 2. Spec gaps`: the student's decisions. Binding.
7. The test basis, only to check a citation: `eshop-sut/api_specification.md` ([API]) and `eshop-sut/README.md` ([SRS]).

`CLAUDE.md` is loaded for you automatically; use only its section "Source of truth (student 08/12/2026)". **Do not open or search** anything else: not `eshop-sut/backend/` or any code, not `code-facts.md`, not `spec/`, not `bugs/`, not other `apis/` folders, not other weeks' folders, not the web. Do not run the system or send any request to it.

## Scope

- The flow of `POST /api/forgot-password` and `POST /api/reset-password`, with `POST /api/login` as read-back. This API has no state machine of its own: model the states it touches, as the skill's "State transitions" section says. Two objects: **the OTP of an e-mail** (none → issued → used; expired, which is `[BLOCKED]` by decision Q3) and **the account's password** (initial → reset).
- Do not model the login lockout of FR-02 (decision Q8: no expected interaction) and do not model the validity of an earlier OTP after a second request (decision Q5: no case).
- First case ID: **A-044**; continue without gaps. At most **15 cases**.

## What to write

Fill `## 2. State transitions` of `apis/pool-a/01_generation.md` (its two empty tables), and nothing else in the file:

1. **The state table** `From | Event (call) | Guard | To | Source`: valid transitions and **invalid** ones (a call in a state where it must be refused, a call on a used or expired OTP). Every row cites its source or a decision.
2. **The case table**, in the fixed case format, Technique `State transition`, for the transitions and short sequences **not already covered** by A-001..A-043. Examples of what may be missing: the old password no longer works after a successful reset (read-back by login with the old password, expected per §0 and §1.1); a second reset with a new OTP after a first successful reset; a full sequence register → request → reset → login.
3. Under the case table, the check table `Transition (From → To, event) | Case IDs`: every row of the state table points to at least one case, earlier cases included, or to `[BLOCKED]` with its decision.

Rules:
- **Status codes, Flags, Category, assertions and test accounts:** exactly as `## 0` says. Every case's Endpoint is `POST /api/forgot-password` or `POST /api/reset-password`. A read-back expected to fail (login with the old password) is an extra assertion line of the reset case, `read-back: POST /api/login → body.token absent`, with the password it uses named in Target; it is not a case of its own.
- **No duplicate** of a case in §1.3: if a transition is already covered, point to that case.
- Every Source holds at least one code in brackets and the decision it rests on.
- **Preconditions** name every earlier call of the sequence and the shared data the case changes.
- In English. A missing fact becomes a marker (shared rules §1), never a guess.

## Self-verification (required, before you return)

1. Run:

   ```bash
   python3 skills/api-test-design/scripts/check_cases.py apis/pool-a --spec eshop-sut/api_specification.md --generated-only --partial --ids <first ID>..<last ID> --out apis/pool-a/checks/04_states_<YYYYMMDD-HHMM>.md
   ```

2. Fix every error in your section. Fix or justify every warning. Then go through the self-verification checklist for every case.
3. **At most two fix rounds,** each followed by a new run with a new `--out` file. An error still open after them: put `[BLOCKED] check: <the error>` in that case's Flag and run once more. Keep every log file.

Do not commit. Do not edit any other file (the log files under `apis/pool-a/checks/` excepted).

## What to return (your final message)

1. The files you opened.
2. The state table rows (count) and the case IDs written (first..last, count).
3. **Self-verification (raw output):** for each run, the command, the log file and the exit code. For the last run, paste verbatim its "Cases checked" line and its Errors, Blocked errors and Warnings tables. Under them, give the reason for each warning kept, and the checklist items that failed and how you fixed them.
4. Every marker you raised: marker, location, question.
5. Anything you could not check: `Not verified: <what> – <why>`.
