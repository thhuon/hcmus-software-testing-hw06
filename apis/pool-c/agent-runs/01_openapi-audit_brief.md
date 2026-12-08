# Sub-agent brief – pool C, contract audit: OpenAPI elements of FR-15 product management

Sent by the orchestrator (Claude Code, claude-opus-5-5) on 08/12/2026 to a fresh general-purpose sub-agent. Verbatim below.

---

You are a sub-agent. Do exactly one task: audit the **pool C elements** of an AI-generated OpenAPI file, element by element, and write the audit rows into one private draft file. Do not change the OpenAPI file.

Working directory: `/home/hg/source/software-testing/week06`. Another sub-agent audits other elements of the same OpenAPI file at the same time: never write to `spec/`, to `apis/pool-a/`, `apis/pool-b/` or to any shared file.

## Read these files, and nothing else

1. `skills/shared-rules.md`, section 1 only (facts, markers `[ASSUMPTION]` / `[NEEDS_CONFIRMATION]` / `[BLOCKED]`, `Not verified`).
2. `skills/api-test-design/SKILL.md`, section "Contract (optional)" only.
3. `skills/api-test-design/templates/contract-audit.md` (the row format).
4. `skills/SOURCES.md`, section "Source of truth by kind of fact".
5. `CLAUDE.md` is loaded for you automatically; use only its sections "Source of truth (student 08/12/2026)" and "Selected APIs (brief §5)".
6. `spec/openapi_audit.md`, read-only: the header table, §1 (pool A rows, as an example of the expected depth), §2, and §3.2–3.4 (the review comments and decisions that apply to pool C). They are binding.
7. `spec/eshop-openapi.yaml`, read-only: the file audited.
8. The test basis: `eshop-sut/api_specification.md` (cited as [API] §x l. n) and `eshop-sut/README.md` (cited as [SRS] FR-xx / SEC-xx l. n). Read them with line numbers.
9. Optional, only to check a status-code rule: the lecture `EN.API Testing (Redesigned) — Requirements, Techniques, Examples.pdf`, pages 10–13, 17, 22 and 24 (cited as [SLIDE] p. N).

**Do not open or search** anything else: not `eshop-sut/backend/` or any code, not `code-facts.md`, not `bugs/`, not `apis/`, not other weeks' folders, not the web. Do not run the system or send any request.

## Scope: the pool C elements of `spec/eshop-openapi.yaml`

- Endpoints under test ([API] §3.3, [SRS] FR-15, FR-12, SEC-02, SEC-03): `POST /api/products`, `PUT /api/products/{id}`, `DELETE /api/products/{id}`: each operation with its `description` / `x-spec-gap`, `security` and `x-required-role`, request body, and each response (`2XX`, `400`, `401`, `403`, `404`).
- Support endpoints of pool C (read-back and test data): `GET /api/products`, `GET /api/products/{id}`, `GET /api/categories` ([API] §3.1, §3.2, §3.4).
- Schemas and parameters of pool C: `ProductId`, `ProductInput`, `Product`, `Category`.
- The admin-role aspect of authentication only: how the spec states that these operations need `role = 'admin'` in the token. **Not** `POST /api/login`, `LoginRequest`, `LoginResponse` or `components.securitySchemes.bearerAuth` as such: they are audited in the pool B section. If the admin requirement needs something of them, write one row about that aspect only.
- Elements that are **missing** but that the decisions of `spec/openapi_audit.md` §3.2 call for (for example a `PUT` body of its own): one row each, as "(missing) …".
- Not in scope: the pool A elements (forgot / reset password, `Email`, `StrongPassword`, `Otp`) and the pool B elements (checkout, cart, `CheckoutRequest`, `CartItem`).

## What to write

Write one Markdown file, `/tmp/claude-1000/s/535116457231/scratchpad/pool-c/openapi_audit_section.md`, with exactly this content:

```
## 5. Pool C – FR-15 product management

### 5.1 Elements

| # | Element (as generated) | Label (proposed) | Reason | Fix | Student |
| ---: | --- | --- | --- | --- | --- |
(one row per element; # starts at 1)

Summary (pool C, proposed): <n> elements – <a> VALID, <b> INVALID, <c> INCOMPLETE.

### 5.2 Spec gaps that are audit findings (pool C)

| Gap | Where it matters |
| --- | --- |

### 5.3 Review comments of §3.2 and §3.3: how each is handled

| Comment | Row of §5.1 | Handling (proposed) |
| --- | --- | --- |
```

Rules:

1. **One row per element** (each operation, its request body, each response, each support operation, each schema or parameter, each missing element). Responses of the same status that share one reason across the three operations may share one row; say which operations it covers. Split an element into two rows only when its parts get different labels.
2. **Label** (proposals only; the student confirms in the last column, which you leave empty):
   - VALID: the element copies what [API] / [SRS] state, or marks honestly what they do not state (`x-assumption` with a reason, `x-spec-gap`).
   - INVALID: the element states something [API] / [SRS] do not state and does not mark it, or contradicts them.
   - INCOMPLETE: right idea, but a source, a marker, a gap or a risk is missing.
3. **Reason:** cite the source with a line number: `[API] §3.3 l. 80–90`, `[SRS] FR-15 l. 195`. Check every `x-source` line of the element against the file it names. A citation that does not support the element is a finding. A status code that [API] / [SRS] do not give is judged by the project rule in `CLAUDE.md` › Source of truth (exact code from the lecture's table, marked as an assumption).
4. **Fix:** do **not** edit `spec/eshop-openapi.yaml`. Write the change as `Proposed: <the exact change to the YAML, in one or two lines>`. Use `–` for VALID. Never fill a gap from code or observed responses: a missing response shape stays an `x-spec-gap`.
5. **Spec gaps (§5.2):** things [API] / [SRS] leave open that pool C's tests need (success responses, full or partial update, unknown or deleted id, delete of a product in a cart or order, duplicate names, …), each with where it matters (which kind of test case).
6. **Review comments (§5.3):** one row per comment of §3.2 (and any of §3.3 that touches pool C), with the row of §5.1 that handles it and the handling, consistent with its recorded decision.
7. Write in English. Quote Vietnamese requirement text verbatim where the exact words matter. Raise any point you cannot decide from the sources as a marker in the Reason cell.
8. Do not commit. Do not create or edit any other file.

## What to return (your final message)

1. The list of files you opened (with the pages of the PDF, if you opened it).
2. The exact content of the draft file (copy it in full).
3. Every marker you raised: marker, location (table and row), question.
4. Anything you could not check: `Not verified: <what> – <why>`.
