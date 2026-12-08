# Sub-agent brief – pool C, Generate sub-step 1: input and output model

Sent by the orchestrator (Claude Code, claude-opus-5-5) on 08/12/2026 to a fresh general-purpose sub-agent. Verbatim below.

---

You are a sub-agent. Do exactly one task: write the **input and output model** of three REST API endpoints, into one section of one file. Write no test cases.

Working directory: `/home/hg/source/software-testing/week06`. Another sub-agent works on other files at the same time: write only to the one section named below.

## Read these files, and nothing else

1. `skills/shared-rules.md`, section 1 only (facts, markers `[ASSUMPTION]` / `[NEEDS_CONFIRMATION]` / `[BLOCKED]`, `Not verified`).
2. `skills/api-test-design/SKILL.md`, these sections only: "Core rules" (the bullets under "**Core rules:**"), "Input and output model", and the "Auth" row of "Case format (fixed)".
3. `skills/SOURCES.md`, section "Source of truth by kind of fact".
4. `CLAUDE.md` is loaded for you automatically; use only its section "Source of truth (student 08/12/2026)".
5. The test basis:
   - `eshop-sut/api_specification.md` (cited as [API] §x l. n);
   - `eshop-sut/README.md` (cited as [SRS] FR-xx / SEC-xx / §x l. n).
   Read them with line numbers.
6. The target file `apis/pool-c/01_generation.md` (to see the tables of §1.1).

**Do not open or search** anything else: not `eshop-sut/backend/` or any code, not `code-facts.md`, not `spec/` (the OpenAPI file and its audit are not sources), not `bugs/`, not other `apis/` folders, not other weeks' folders, not the web. Do not run the system or send any request.

## Scope

- Endpoints under test: `POST /api/products`, `PUT /api/products/:id`, `DELETE /api/products/:id` ([API] §3.3).
- Support endpoints, only as setup or read-back calls: `POST /api/login` ([API] §1.2, to get an admin or a user token), `GET /api/products` ([API] §3.1), `GET /api/products/:id` ([API] §3.2), `GET /api/categories` ([API] §3.4, the valid values of `category_id`).
- Requirements that apply: [SRS] FR-15; FR-12 (access control of the data-changing product APIs); FR-14 (categories); FR-05 and FR-06 (what a read-back shows); SEC-01–SEC-07 (mandatory requirements, see `CLAUDE.md`); [SRS] §1 seed accounts.

## Decisions of the student (08/12/2026) that are binding

They come from the student's review of an earlier audit; you do not need to open it.

1. `name`: "bắt buộc" is read as **not empty** (by analogy with [SRS] FR-14 l. 189 and FR-16 l. 208).
2. `description` and `imageUrl` are **optional**: [SRS] FR-15 l. 195–197 lists only name, price and category as required.
3. `PUT /api/products/:id`: whether it is a full replacement or a partial update is **not stated**. Keep it as an open question; do not give PUT a required list.
4. A `category_id` that is not in `GET /api/categories` is invalid input; its status is an exact code chosen later (see rule 2 below).

## What to write

Fill **only** section `### 1.1 Input and output model` of `apis/pool-c/01_generation.md`, using its four tables plus the two lists under them. Do not change any other part of the file, the header included.

1. **Inputs table:** one row per input of each endpoint under test: the path `id`, the body fields of POST and PUT, the credential, and state that acts as an input (for example: whether the product with this id exists or was already deleted, whether the `category_id` is in the category list, the role in the caller's token). Type and rules, each rule with its source. A rule the sources do not state is not invented: put it under Open questions with a marker.
2. **Documented responses table:** only what [API] states (status and body). Where [API] states nothing, write the row with `[NEEDS_CONFIRMATION] response not specified`. Error statuses: the project's rule is in `CLAUDE.md` › Source of truth (exact codes from the lecture's table, marked `[ASSUMPTION]`); you do not have the lecture, so do not write an exact error code here: write `4xx – exact code per the project rule, decided when cases are written`.
3. **State table:** the state each call reads or changes (the product list, the product itself, other products – [SRS] FR-15 l. 198), the side effect to read back, and the read-back request, each with its source.
4. **Auth transport table:** for each endpoint under test, how the credential is sent, with the source. [API] §3.3 shows no header, while [SRS] FR-12 requires a valid JWT with `role = 'admin'`: say exactly that, with the line numbers, and write the transport as `[ASSUMPTION]` based on the sections that do state it. Give sample values for a malformed and a forged token, and how an expired token is obtained (`[NEEDS_CONFIRMATION]` if the sources do not say). Name the accounts that give an admin token and a non-admin token ([SRS] §1).
5. **UI-only rules:** rules of FR-15 / FR-12 / FR-05 / FR-06 that live in the user interface, each with its source.
6. **Open questions:** every gap or contradiction between [API] and [SRS], each as one line with its marker, in the format of `skills/shared-rules.md` §1. Do not raise again the points the student has decided above; cite the decision instead.

Rules:

- Every fact cites its source with a line number: `[API] §3.3 l. 87–100`, `[SRS] FR-15 l. 195`, `[SRS] SEC-03 l. 280`.
- Quote Vietnamese requirement text verbatim where the exact words matter; write everything else in English.
- No test cases, no case IDs, no expected results beyond what the sources and the decisions state.
- Do not commit. Do not edit any other file.

## What to return (your final message)

1. The list of files you opened.
2. The exact text you wrote into §1.1 (copy it in full).
3. Every marker you raised, as a list: marker, location (table and row), question.
4. Anything you could not check: `Not verified: <what> – <why>`.
