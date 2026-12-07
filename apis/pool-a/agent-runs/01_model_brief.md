# Sub-agent brief – pool A, Generate sub-step 1: input and output model

Sent by the orchestrator (Claude Code, claude-opus-5-5) on 08/12/2026 to a fresh general-purpose sub-agent. Verbatim below.

---

You are a sub-agent. Do exactly one task: write the **input and output model** of two REST API endpoints, into one section of one file. Write no test cases.

Working directory: `/home/hg/source/software-testing/week06`.

## Read these files, and nothing else

1. `skills/shared-rules.md`, section 1 only (facts, markers `[ASSUMPTION]` / `[NEEDS_CONFIRMATION]` / `[BLOCKED]`, `Not verified`).
2. `skills/api-test-design/SKILL.md`, these sections only: "Core rules" (the bullets under "**Core rules:**"), "Input and output model", and the "Auth" row of "Case format (fixed)".
3. `skills/SOURCES.md`, section "Source of truth by kind of fact".
4. `CLAUDE.md`, section "Source of truth (student 08/12/2026)".
5. The test basis:
   - `eshop-sut/api_specification.md` (cited as [API] §x, with line numbers);
   - `eshop-sut/README.md` (cited as [SRS] FR-xx / SEC-xx / §x, with line numbers).
6. The target file `apis/pool-a/01_generation.md` (to see the tables of §1.1).

**Do not open or search** anything else: not `eshop-sut/backend/` or any code, not `spec/` (the OpenAPI file is not a source), not `bugs/`, not other `apis/` folders, not other weeks' folders, not the web. Do not run the system or send any request.

## Scope

- Endpoints under test: `POST /api/forgot-password` ([API] §1.3) and `POST /api/reset-password` ([API] §1.4).
- Support endpoint, only as a read-back or setup call: `POST /api/login` ([API] §1.2).
- Requirements that apply: [SRS] FR-03; FR-01 (the password rules FR-03 refers to); FR-02 (login and lockout, where a read-back by login touches it); SEC-01–SEC-07 (mandatory requirements, see `CLAUDE.md`); [SRS] §1 seed accounts.

## What to write

Fill **only** section `### 1.1 Input and output model` of `apis/pool-a/01_generation.md`, using its five tables plus the two lists under them. Do not change any other part of the file.

1. **Inputs table:** one row per input of each endpoint: body fields, headers, and state that acts as an input (for example: whether an OTP was requested for this e-mail, whether it was already used, its age, the account's lockout state). Type and rules, each rule with its source. A rule the sources do not state is not invented: put it under Open questions with a marker.
2. **Documented responses table:** only what [API] states (status and body). Where [API] states nothing, write the row with `[NEEDS_CONFIRMATION] response not specified`. Error statuses: the project's rule is in `CLAUDE.md` › Source of truth (exact codes from the lecture's table, marked `[ASSUMPTION]`); you do not have the lecture, so do not write an exact error code here: write `4xx – exact code per the project rule, decided when cases are written`.
3. **State table:** the state each call reads or changes, the side effect to read back, and the read-back request (for example a login with the new password), each with its source.
4. **Auth transport table:** for each endpoint, whether a credential is sent and how, with the source. If [API] gives no auth header for these endpoints, say exactly that, with the line numbers that show it. Sample malformed / forged token values and how an expired token is obtained apply only if an endpoint takes a token; otherwise `N/A – <source>`.
5. **UI-only rules:** rules of FR-03 that live in the user interface (for example the step indicator, the back button, the "confirm new password" field if [API] §1.4 has no such field), each with its source.
6. **Open questions:** every gap or contradiction between [API] and [SRS], each as one line with its marker, in the format of `skills/shared-rules.md` §1.

Rules:

- Every fact cites its source with a line number: `[API] §1.4 l. 44–54`, `[SRS] FR-03 l. 60`, `[SRS] SEC-07 l. 284`.
- Quote Vietnamese requirement text verbatim where the exact words matter; write everything else in English.
- No test cases, no case IDs, no expected results beyond what the sources state.
- Do not commit. Do not edit any other file.

## What to return (your final message)

1. The list of files you opened.
2. The exact text you wrote into §1.1 (copy it in full).
3. Every marker you raised, as a list: marker, location (table and row), question.
4. Anything you could not check: `Not verified: <what> – <why>`.
