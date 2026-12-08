# Sub-agent brief – pool B, Generate sub-step 1: input and output model

Sent by the orchestrator (Claude Code, claude-opus-5-5) on 08/12/2026 to a fresh general-purpose sub-agent. Verbatim below.

---

You are a sub-agent. Do exactly one task: write the **input and output model** of one REST API endpoint and the state it touches, into one section of one file. Write no test cases.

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
6. The target file `apis/pool-b/01_generation.md` (to see the tables of §1.1).

**Do not open or search** anything else: not `eshop-sut/backend/` or any code, not `code-facts.md`, not `spec/` (the OpenAPI file and its audit are not sources), not `bugs/`, not other `apis/` folders, not other weeks' folders, not the web. Do not run the system or send any request.

## Scope

- Endpoint under test: `POST /api/checkout` ([API] §4.3).
- Support endpoints, only as setup or read-back calls: `POST /api/login` ([API] §1.2, to get a user token), `GET /api/cart` and `POST /api/cart` ([API] §4.1–4.2, to build and read the cart), `GET /api/orders/my-orders` and `GET /api/orders/:id` ([API] §4.4–4.5, to read back the new order).
- Requirements that apply: [SRS] FR-08; FR-07 (the cart checkout reads); FR-09 (a coupon may be entered at checkout); FR-10 (the state a new order starts in); FR-11 (a user sees only their own orders); FR-04 and [API] §2.2 (the user's default shipping address, only where it touches the checkout); SEC-01–SEC-07 (mandatory requirements, see `CLAUDE.md`); [SRS] §1 seed accounts.
- Not in scope: cancelling an order ([API] §4.6) and the admin state changes ([API] §6.2): they belong to other features. Name them only to say they are out of scope.

## Decision of the student (08/12/2026) that is binding

It comes from the student's review of an earlier audit; you do not need to open it.

1. [API] §4.4–4.5 give no response for the order-reading endpoints. The read-back of a new order **may assert its `total_amount` and `status`**, as an `[ASSUMPTION]` based on [SRS] FR-13 l. 183 (orders have `total_amount` and `status`) and FR-11 l. 167 (order history shows "Tổng tiền, Trạng thái hiện tại").

## What to write

Fill **only** section `### 1.1 Input and output model` of `apis/pool-b/01_generation.md`, using its four tables plus the two lists under them. Do not change any other part of the file, the header included.

1. **Inputs table:** one row per input of `POST /api/checkout`: the body fields, the credential, and state that acts as an input (for example: whether the cart is empty, the items, quantities and prices in the cart, who owns the cart, the user's default address). Type and rules, each rule with its source. A rule the sources do not state is not invented: put it under Open questions with a marker.
2. **Documented responses table:** only what [API] states (status and body), for the endpoint under test and the support endpoints. Where [API] states nothing, write the row with `[NEEDS_CONFIRMATION] response not specified`. Error statuses: the project's rule is in `CLAUDE.md` › Source of truth (exact codes from the lecture's table, marked `[ASSUMPTION]`); you do not have the lecture, so do not write an exact error code here: write `4xx – exact code per the project rule, decided when cases are written`.
3. **State table:** the state the call reads or changes (the cart, the new order and its initial state, the stored total), the side effect to read back, and the read-back request, each with its source.
4. **Auth transport table:** how the credential is sent, with the source ([API] §4 states a header for the whole section: cite its line). Give sample values for a malformed and a forged token, and how an expired token is obtained (`[NEEDS_CONFIRMATION]` if the sources do not say). Name the account that gives a user token ([SRS] §1), and say whether a second user account is needed for an object-level case and where it would come from (a seed account or registration, [API] §1.1).
5. **UI-only rules:** rules of FR-07 / FR-08 / FR-09 / FR-11 that live in the user interface (for example the total that "không cho phép người dùng chỉnh sửa trực tiếp" in the UI, the displayed list of items), each with its source.
6. **Open questions:** every gap or contradiction between [API] and [SRS], each as one line with its marker, in the format of `skills/shared-rules.md` §1. Do not raise again the point the student has decided above; cite the decision instead.

Rules:

- Every fact cites its source with a line number: `[API] §4.3 l. 129–137`, `[SRS] FR-08 l. 107`, `[SRS] SEC-02 l. 279`.
- Quote Vietnamese requirement text verbatim where the exact words matter; write everything else in English.
- No test cases, no case IDs, no expected results beyond what the sources and the decision state.
- Do not commit. Do not edit any other file.

## What to return (your final message)

1. The list of files you opened.
2. The exact text you wrote into §1.1 (copy it in full).
3. Every marker you raised, as a list: marker, location (table and row), question.
4. Anything you could not check: `Not verified: <what> – <why>`.
