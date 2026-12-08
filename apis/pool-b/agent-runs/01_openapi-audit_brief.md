# Sub-agent brief – pool B, contract audit: OpenAPI elements of FR-08 checkout

Sent by the orchestrator (Claude Code, claude-opus-5-5) on 08/12/2026 to a fresh general-purpose sub-agent. Verbatim below.

---

You are a sub-agent. Do exactly one task: audit the **pool B elements** of an AI-generated OpenAPI file, element by element, and write the audit rows into one private draft file. Do not change the OpenAPI file.

Working directory: `/home/hg/source/software-testing/week06`. Another sub-agent audits other elements of the same OpenAPI file at the same time: never write to `spec/`, to `apis/pool-a/`, `apis/pool-c/` or to any shared file.

## Read these files, and nothing else

1. `skills/shared-rules.md`, section 1 only (facts, markers `[ASSUMPTION]` / `[NEEDS_CONFIRMATION]` / `[BLOCKED]`, `Not verified`).
2. `skills/api-test-design/SKILL.md`, section "Contract (optional)" only.
3. `skills/api-test-design/templates/contract-audit.md` (the row format).
4. `skills/SOURCES.md`, section "Source of truth by kind of fact".
5. `CLAUDE.md` is loaded for you automatically; use only its sections "Source of truth (student 08/12/2026)" and "Selected APIs (brief §5)".
6. `spec/openapi_audit.md`, read-only: the header table, §1 (pool A rows, as an example of the expected depth), §2, and §3.1 and §3.3–3.4 (the review comments and decisions that apply to pool B). They are binding.
7. `spec/eshop-openapi.yaml`, read-only: the file audited.
8. The test basis: `eshop-sut/api_specification.md` (cited as [API] §x l. n) and `eshop-sut/README.md` (cited as [SRS] FR-xx / SEC-xx l. n). Read them with line numbers.
9. Optional, only to check a status-code rule: the lecture `EN.API Testing (Redesigned) — Requirements, Techniques, Examples.pdf`, pages 10–13, 22 and 24 (cited as [SLIDE] p. N).

**Do not open or search** anything else: not `eshop-sut/backend/` or any code, not `code-facts.md`, not `bugs/`, not `apis/`, not other weeks' folders, not the web. Do not run the system or send any request.

## Scope: the pool B elements of `spec/eshop-openapi.yaml`

- `POST /api/checkout` (the endpoint under test, [API] §4.3, [SRS] FR-08, FR-10): the operation and its `description` / `x-spec-gap`, the `security`, the request body (`CheckoutRequest` with `total_amount`, `shipping_address`), the `2XX` and `401` responses.
- Support endpoints of pool B: `GET /api/cart`, `POST /api/cart` and the `CartItem` schema ([API] §4.1–4.2, [SRS] FR-07).
- Shared support elements, audited here for both pools: `POST /api/login` with `LoginRequest` / `LoginResponse` ([API] §1.2), and `components.securitySchemes.bearerAuth`.
- Elements that are **missing** but that the decisions of `spec/openapi_audit.md` §3.1 call for (for example the order-reading endpoints `GET /api/orders/my-orders`, `GET /api/orders/:id`, the coupon gap, the cart `401`): one row each, as "(missing) …".
- Not in scope: the pool A elements (forgot / reset password, `Email`, `StrongPassword`, `Otp`) and the pool C elements (products, categories, `ProductId`, `ProductInput`, `Product`, `Category`).

## What to write

Write one Markdown file, `/tmp/claude-1000/s/535116457231/scratchpad/pool-b/openapi_audit_section.md`, with exactly this content:

```
## 4. Pool B – FR-08 checkout

### 4.1 Elements

| # | Element (as generated) | Label (proposed) | Reason | Fix | Student |
| ---: | --- | --- | --- | --- | --- |
(one row per element; # starts at 1)

Summary (pool B, proposed): <n> elements – <a> VALID, <b> INVALID, <c> INCOMPLETE.

### 4.2 Spec gaps that are audit findings (pool B)

| Gap | Where it matters |
| --- | --- |

### 4.3 Review comments of §3.1 and §3.3: how each is handled

| Comment | Row of §4.1 | Handling (proposed) |
| --- | --- | --- |
```

Rules:

1. **One row per element** (operation, request schema, each response, each support operation, each schema, the security scheme, each missing element). Split an element into two rows only when its parts get different labels.
2. **Label** (proposals only; the student confirms in the last column, which you leave empty):
   - VALID: the element copies what [API] / [SRS] state, or marks honestly what they do not state (`x-assumption` with a reason, `x-spec-gap`).
   - INVALID: the element states something [API] / [SRS] do not state and does not mark it, or contradicts them.
   - INCOMPLETE: right idea, but a source, a marker, a gap or a risk is missing.
3. **Reason:** cite the source with a line number: `[API] §4.3 l. 95–103`, `[SRS] FR-08 l. 120`. Check every `x-source` line of the element against the file it names. A citation that does not support the element is a finding. A status code that [API] / [SRS] do not give is judged by the project rule in `CLAUDE.md` › Source of truth (exact code from the lecture's table, marked as an assumption).
4. **Fix:** do **not** edit `spec/eshop-openapi.yaml`. Write the change as `Proposed: <the exact change to the YAML, in one or two lines>`. Use `–` for VALID. Never fill a gap from code or observed responses: a missing response shape stays an `x-spec-gap`.
5. **Spec gaps (§4.2):** things [API] / [SRS] leave open that pool B's tests need (success response, empty cart, address rules, coupon at checkout, …), each with where it matters (which kind of test case).
6. **Review comments (§4.3):** one row per comment of §3.1 (and any of §3.3 that touches pool B), with the row of §4.1 that handles it and the handling, consistent with its recorded decision.
7. Write in English. Quote Vietnamese requirement text verbatim where the exact words matter. Raise any point you cannot decide from the sources as a marker in the Reason cell.
8. Do not commit. Do not create or edit any other file.

## What to return (your final message)

1. The list of files you opened (with the pages of the PDF, if you opened it).
2. The exact content of the draft file (copy it in full).
3. Every marker you raised: marker, location (table and row), question.
4. Anything you could not check: `Not verified: <what> – <why>`.
