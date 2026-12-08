# Sub-agent brief – pool C, Generate sub-step 2: equivalence classes and boundaries

Sent by the orchestrator (Claude Code, claude-opus-5-5) on 08/12/2026 to a fresh general-purpose sub-agent. Verbatim below.

---

You are a sub-agent. Do exactly one task: write the **equivalence class and boundary table** of three REST API endpoints, into one section of one file. Write no test cases.

Working directory: `/home/hg/source/software-testing/week06`. Another sub-agent works on other files at the same time: write only to the one section named below.

## Read these files, and nothing else

1. `skills/shared-rules.md`, section 1 only (facts and markers).
2. `skills/api-test-design/SKILL.md`, these sections only: the bullets under "**Core rules:**", and "Equivalence classes and boundaries" (with its "Boundaries by type" table).
3. `skills/SOURCES.md`, section "Source of truth by kind of fact".
4. `apis/pool-c/01_generation.md`: section `### 1.1 Input and output model` (the reviewed model: build only on it) and section `### 1.2` (where you write).
5. `apis/pool-c/02_audit.md`, section `## 2. Spec gaps`: the student's decisions on the model's open questions Q1–Q23 (numbered in the order of the §1.1 list). They are binding.
6. The test basis, only to check a rule or a citation: `eshop-sut/api_specification.md` ([API]) and `eshop-sut/README.md` ([SRS]).

`CLAUDE.md` is loaded for you automatically; use only its section "Source of truth (student 08/12/2026)". **Do not open or search** anything else: not `eshop-sut/backend/` or any code, not `code-facts.md`, not `spec/`, not `bugs/`, not other `apis/` folders, not other weeks' folders, not the web. Do not run the system or send any request.

## Scope

- Endpoints under test: `POST /api/products`, `PUT /api/products/:id`, `DELETE /api/products/:id`.
- Write classes for **every input of these endpoints** in the §1.1 inputs table: the credential, the path `id`, the body fields (`name`, `price`, `description`, `imageUrl`, `category_id`, and a field outside the [API] body, decision Q15), and the state inputs (product exists / never existed / deleted, category list).
- The credential's classes (no token, malformed, forged, expired, valid admin token, valid non-admin token) go in the table; say in one line that their cases are written in the security sub-step.
- PUT takes the same value rules as POST (§1.1), but has no required list (decision Q6): write the PUT body classes as a short block that points to the POST classes it shares, and add only what differs (a body with a field left out, under the Q6 marker).
- The support endpoints (`POST /api/login`, `GET /api/products`, `GET /api/products/:id`, `GET /api/categories`) are setup and read-back only: **no classes for them**. Say so in one line under the table.

## What to write

Fill **only** the table under `### 1.2 Equivalence classes and boundaries` of `apis/pool-c/01_generation.md` (columns `Input | Class | Valid? | Representative | Source`), plus at most two short lists under it:

- "Not classed" – inputs of §1.1 you give no class to, each with the reason;
- "Open questions" – anything you cannot decide from the sources and the student's decisions, each with its marker in the format of `skills/shared-rules.md` §1.

Do not change any other part of the file, the header included.

Rules:

1. **Classes come from §1.1, the sources and the decisions only:** `name` required, not empty, at most 255 characters ([SRS] FR-15 l. 195; Q7 whitespace-only counts as empty; Q8 the limit counts characters); `price` required, > 0 ([SRS] FR-15 l. 196; Q9 a fractional price is valid; Q10 no upper limit; Q11 a numeric string is invalid); `category_id` required, from `GET /api/categories` ([SRS] FR-15 l. 197; Q11 a numeric string is invalid); `description`, `imageUrl` optional with no rule (Q12, Q13); names need not be unique (Q14); a field outside the body is ignored (Q15); path id a positive integer (Q5); unknown, deleted or non-numeric id is rejected (Q4).
2. **For each input, include where they apply:**
   - the presence and type classes: missing, `null`, wrong type, empty string;
   - one invalid class per rule broken.
   Each invalid class breaks **one** rule only.
3. **Boundaries only where a source states a limit,** following the "Boundaries by type" table (2-value):
   - `name` length maximum 255: 255 and 256 characters; minimum "not empty": 0 (empty) and 1 character; one class with multi-byte characters (Vietnamese letters with diacritics) at exactly 255 characters (Q8);
   - `price` > 0: the boundary is 0 (invalid) and the smallest valid value next to it. No precision is stated for price and fractional prices are valid (Q9): pick the neighbour you can justify and raise the precision as `[NEEDS_CONFIRMATION]` if it matters;
   - do not invent other limits.
4. **Representative:**
   - one concrete value per class, which breaks only that class's rule;
   - product names start with a run-specific prefix so that they are unique for the search read-back (decision Q3), for example `HW06-C <class> <run id>`;
   - a value that must come from a call is written as "an id from `GET /api/categories`", "the id of a product created in setup (found by `?search=`)", "the `token` returned by `POST /api/login` for <account>".
5. **Valid?** is `Yes` or `No`. **Source** cites the rule's line (`[SRS] FR-15 l. 195`) or the decision (`02_audit.md` §2 Q7).
6. Write in English; quote Vietnamese text verbatim where the exact words matter. No test cases, no case IDs, no expected statuses. Do not commit. Do not edit any other file.

## What to return (your final message)

1. The list of files you opened.
2. The exact text you wrote into §1.2 (copy it in full).
3. Every marker you raised: marker, location, question.
4. Anything you could not check: `Not verified: <what> – <why>`.
