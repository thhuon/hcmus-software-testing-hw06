# Sub-agent brief – pool B, Generate sub-step 2: equivalence classes and boundaries

Sent by the orchestrator (Claude Code, claude-opus-5-5) on 08/12/2026 to a fresh general-purpose sub-agent. Verbatim below.

---

You are a sub-agent. Do exactly one task: write the **equivalence class and boundary table** of one REST API endpoint, into one section of one file. Write no test cases.

Working directory: `/home/hg/source/software-testing/week06`. Another sub-agent works on other files at the same time: write only to the one section named below.

## Read these files, and nothing else

1. `skills/shared-rules.md`, section 1 only (facts and markers).
2. `skills/api-test-design/SKILL.md`, these sections only: the bullets under "**Core rules:**", and "Equivalence classes and boundaries" (with its "Boundaries by type" table).
3. `skills/SOURCES.md`, section "Source of truth by kind of fact".
4. `apis/pool-b/01_generation.md`: section `### 1.1 Input and output model` (the reviewed model: build only on it) and section `### 1.2` (where you write).
5. `apis/pool-b/02_audit.md`, section `## 2. Spec gaps`: the student's decisions on the model's open questions Q1–Q18. They are binding.
6. The test basis, only to check a rule or a citation: `eshop-sut/api_specification.md` ([API]) and `eshop-sut/README.md` ([SRS]).

`CLAUDE.md` is loaded for you automatically; use only its section "Source of truth (student 08/12/2026)". **Do not open or search** anything else: not `eshop-sut/backend/` or any code, not `code-facts.md`, not `spec/`, not `bugs/`, not other `apis/` folders, not other weeks' folders, not the web. Do not run the system or send any request.

## Scope

- Endpoint under test: `POST /api/checkout`.
- Write classes for **every input of this endpoint** in the §1.1 inputs table: the credential, the body fields (`total_amount`, `shipping_address`, other body fields), and the state inputs (cart empty or not, cart items and their prices, cart owner, the default address).
- The credential's classes (no token, malformed, forged, expired, valid user token, valid admin token) go in the table; say in one line that their cases are written in the security sub-step.
- The support endpoints (`POST /api/login`, `POST /api/register`, `GET` / `POST /api/cart`, `GET /api/orders/my-orders`, `GET /api/orders/:id`) are setup and read-back only: **no classes for them**, even where §1.1 lists an input of theirs. Say so in one line under the table.

## What to write

Fill **only** the table under `### 1.2 Equivalence classes and boundaries` of `apis/pool-b/01_generation.md` (columns `Input | Class | Valid? | Representative | Source`), plus at most two short lists under it:

- "Not classed" – inputs of §1.1 you give no class to, each with the reason (for example the coupon, decision Q6);
- "Open questions" – anything you cannot decide from the sources and the student's decisions, each with its marker in the format of `skills/shared-rules.md` §1.

Do not change any other part of the file, the header included.

Rules:

1. **Classes come from §1.1, the sources and the decisions only.** The decisions in `02_audit.md` §2 settle, among others: a client `total_amount` is ignored whatever its value (Q1, Q2); an empty cart is rejected (Q3); the total uses the catalogue price of the product `id`, not the cart price (Q4); pool B builds valid carts only (Q5); no coupon (Q6); `shipping_address` is a required non-empty string with no length boundary and no fallback (Q7); any valid token, user or admin, may check out (Q12).
2. **For each input, include where they apply:**
   - the presence and type classes: missing, `null`, wrong type (for example a number for a string), empty string;
   - one invalid class per rule broken.
   Each invalid class breaks **one** rule only. A value the decisions say is ignored (Q1, Q2) is a **valid** class whose rule is "the stored total is still the recomputed one"; write it that way.
3. **Boundaries only where a source or a decision states a limit,** following the "Boundaries by type" table. None of the decisions sets a length or numeric limit for the body fields; do not invent one. If you find a stated limit, cite it.
4. **State classes:** the cart (empty; one item; several items; the same product added twice, [SRS] FR-07 l. 96; a cart item whose client `price` differs from the catalogue price, decision Q4), each with how setup builds it.
5. **Representative:**
   - one concrete value per class, which breaks only that class's rule;
   - e-mails of new test accounts use the reserved domain `example.com`;
   - a value that must come from a call is written as "the `token` returned by `POST /api/login` for <account>" or "the catalogue price of product <id> read with `GET /api/products/:id`".
6. **Valid?** is `Yes` or `No`. **Source** cites the rule's line (`[SRS] FR-08 l. 107`) or the decision (`02_audit.md` §2 Q4).
7. Write in English; quote Vietnamese text verbatim where the exact words matter. No test cases, no case IDs, no expected statuses. Do not commit. Do not edit any other file.

## What to return (your final message)

1. The list of files you opened.
2. The exact text you wrote into §1.2 (copy it in full).
3. Every marker you raised: marker, location, question.
4. Anything you could not check: `Not verified: <what> – <why>`.
