# Sub-agent run – pool B, Generate sub-step 2: equivalence classes and boundaries

Brief: [04_classes_brief.md](04_classes_brief.md). Model: claude-opus-5-5. Started 23:51 08/12/2026, finished 23:55 08/12/2026 (from the sub-agent transcript).
Written by `extract_subagent_run.py`: the commands and the report are copied from the transcript, not retyped.

## Tool calls of the sub-agent

1. `Bash: grep -n '^#' skills/shared-rules.md | head -40; grep -n '^#\|Core rules' skills/api-test-design/SKILL.md | head -60; grep -n '^#' skills/SOURCES.md; grep -n '^#' apis/pool-b/01_generation.md apis/pool`
2. `Bash: sed -n 5,32p skills/shared-rules.md; echo ----; sed -n 44,57p skills/api-test-design/SKILL.md; echo ----; sed -n 155,173p skills/api-test-design/SKILL.md; echo ----; sed -n '29,$p' skills/SOURCES.md`
3. `Bash: sed -n 1,118p apis/pool-b/01_generation.md; echo ----; sed -n '19,$p' apis/pool-b/02_audit.md`
4. `Bash: ls; grep -n '^#' CLAUDE.md 2>/dev/null; echo ----; sed -n 1,40p eshop-sut/api_specification.md | cat -n | sed -n 8,40p; echo; awk 'NR>=78 && NR<=147 {print NR": "$0}' eshop-sut/api_specification.md`
5. `Bash: sed -n 27,41p CLAUDE.md; echo ----; awk '(NR>=18 && NR<=28) || (NR>=30 && NR<=45) || (NR>=60 && NR<=66) || (NR>=84 && NR<=110) || (NR>=276 && NR<=285) {print NR": "$0}' eshop-sut/README.md`
6. `Bash: awk '(NR>=62 && NR<=76) {print NR": "$0}' eshop-sut/api_specification.md; awk '(NR>=140 && NR<=158) {print NR": "$0}' eshop-sut/README.md`
7. `Edit: /home/hg/source/software-testing/week06/apis/pool-b/01_generation.md`
8. `Bash: python3 - <<'EOF'`
9. `Bash: python3 - <<'EOF'`

## Final report (verbatim)

---

## 1. Files opened

- `skills/shared-rules.md` §1 (lines 5–32)
- `skills/api-test-design/SKILL.md`: "Core rules" (l. 44–57) and "Equivalence classes and boundaries" (l. 155–173)
- `skills/SOURCES.md` "Source of truth by kind of fact" (l. 29–end)
- `apis/pool-b/01_generation.md` l. 1–118 (header, §1.1, §1.2, the §1.3 skeleton)
- `apis/pool-b/02_audit.md` §2 Spec gaps (l. 19–end)
- `CLAUDE.md` "Source of truth (student 08/12/2026)" (l. 27–41). The whole file was later injected automatically. I used only that section.
- `eshop-sut/api_specification.md`: l. 8–40, 62–76 and 78–147, to check citations
- `eshop-sut/README.md`: l. 18–28, 30–45, 60–66, 84–110, 140–158 and 276–285, to check citations

I did not open the backend, `code-facts.md`, `spec/`, `bugs/`, other `apis/` folders or the web. I did not run the system, commit, or edit any other file or the header.

## 2. Text written into §1.2 of `/home/hg/source/software-testing/week06/apis/pool-b/01_generation.md`

This is the whole section after the comment line:

| Input | Class | Valid? | Representative | Source |
| --- | --- | --- | --- | --- |
| Credential (`Authorization` header) | No `Authorization` header | No | The request sent without the header | [SRS] FR-08 l. 104; SEC-02 l. 279; [API] §4 l. 112 |
| Credential | Malformed token | No | `Authorization: Bearer not-a-jwt` | [SRS] SEC-02 l. 279; `02_audit.md` §2 Q18 |
| Credential | Forged token (signature changed) | No | The `token` returned by `POST /api/login` for the buyer, with one character of its third dot-separated part changed | [SRS] SEC-02 l. 279; `02_audit.md` §2 Q18 |
| Credential | Expired token | No | An expired token of the buyer; how to obtain it is settled at the audit | [SRS] SEC-02 l. 279; `02_audit.md` §2 Q11 |
| Credential | Valid user token | Yes | The `token` returned by `POST /api/login` for the buyer | [API] §1.2 l. 32; [SRS] FR-02 l. 43; FR-08 l. 104; `02_audit.md` §2 Q12 |
| Credential | Valid admin token | Yes | The `token` returned by `POST /api/login` for `admin@eshop.com` / `Admin123!` | [SRS] §1 l. 23; `02_audit.md` §2 Q12 |
| Body format | JSON object | Yes | `{"total_amount": 200000, "shipping_address": "123 Le Loi, TP.HCM"}` | [API] §4.3 l. 131–137 |
| Body format | Not valid JSON | No | `{"total_amount": 200000, "shipping_address": "123 Le Loi, TP.HCM"` (closing brace missing; the fields themselves are valid) | [API] §4.3 l. 131 ("Body (JSON)") |
| `total_amount` | Equal to the recomputed cart total; the stored total is the recomputed one | Yes | For a cart of 2 × P1: 2 × the catalogue price of P1 read with `GET /api/products/:id` | [API] §4.3 l. 134; [SRS] FR-08 l. 107; `02_audit.md` §2 Q14 |
| `total_amount` | Different from the recomputed total; ignored: the stored total is still the recomputed one | Yes | `1` | [SRS] FR-08 l. 107; `02_audit.md` §2 Q1 |
| `total_amount` | Missing; ignored: the stored total is still the recomputed one | Yes | `{"shipping_address": "123 Le Loi, TP.HCM"}` | `02_audit.md` §2 Q2 |
| `total_amount` | `null`; ignored: the stored total is still the recomputed one | Yes | `"total_amount": null` | `02_audit.md` §2 Q2 |
| `total_amount` | Wrong type (non-numeric string); ignored: the stored total is still the recomputed one | Yes | `"total_amount": "abc"` | `02_audit.md` §2 Q2 |
| `total_amount` | Zero; ignored: the stored total is still the recomputed one | Yes | `0` | `02_audit.md` §2 Q2 |
| `total_amount` | Negative; ignored: the stored total is still the recomputed one | Yes | `-200000` | `02_audit.md` §2 Q2 |
| `shipping_address` | Non-empty string | Yes | `"123 Le Loi, TP.HCM"` | [API] §4.3 l. 135; `02_audit.md` §2 Q7 |
| `shipping_address` | Non-empty string holding SQL metacharacters; handled as data | Yes | `"123 Le Loi' OR '1'='1"` | [SRS] SEC-05 l. 282; `02_audit.md` §2 Q7 |
| `shipping_address` | Missing | No | `{"total_amount": 200000}` | `02_audit.md` §2 Q7 |
| `shipping_address` | `null` | No | `"shipping_address": null` | `02_audit.md` §2 Q7 |
| `shipping_address` | Wrong type (number) | No | `"shipping_address": 123` | `02_audit.md` §2 Q7 |
| `shipping_address` | Empty string | No | `""` | `02_audit.md` §2 Q7 |
| `shipping_address` | Whitespace only | No (recommended option of Open question 3) | `"   "` (three spaces) | `02_audit.md` §2 Q7; Open question 3 |
| Other body fields | None besides `total_amount` and `shipping_address` | Yes | `{"total_amount": 200000, "shipping_address": "123 Le Loi, TP.HCM"}` | [API] §4.3 l. 133–136 |
| Other body fields | An extra field not in [API] §4.3 (mass assignment); ignored: the new order still starts in `pending` | Yes (recommended option of Open question 2) | `"status": "delivered"` added to the valid body | [API] §4.3 l. 133–136; [SRS] FR-10 l. 143–156; `02_audit.md` §2 Q13; Open question 2 |
| Cart empty or not | Empty | No | Setup: the buyer makes no `POST /api/cart` call | `02_audit.md` §2 Q3; [SRS] FR-08 l. 106 |
| Cart empty or not | Not empty | Yes | Setup: any cart of the "Cart items" rows, for example 2 × P1 | [SRS] FR-08 l. 105; `02_audit.md` §2 Q3 |
| Cart items | One item | Yes | Setup: one `POST /api/cart` with `{"id": <P1>, "name": <P1's name>, "price": <catalogue price of P1>, "quantity": 2}` | [API] §4.2 l. 117–127; [SRS] FR-08 l. 105, l. 107; `02_audit.md` §2 Q14 |
| Cart items | Several items (different products) | Yes | Setup: two `POST /api/cart` calls, P1 with `"quantity": 1` and P2 with `"quantity": 3`, each with its catalogue price | [SRS] FR-07 l. 95, l. 99; `02_audit.md` §2 Q14 |
| Cart items | The same product added twice | Yes | Setup: two `POST /api/cart` calls for P1 with `"quantity": 1` each; the cart holds one row with quantity 2 | [SRS] FR-07 l. 96; `02_audit.md` §2 Q14 |
| Cart items | Client `price` different from the catalogue price; the stored total uses the catalogue price | Yes | Setup: one `POST /api/cart` with `{"id": <P1>, "name": <P1's name>, "price": 1, "quantity": 2}`; stored total = 2 × the catalogue price of P1, not 2 | [API] §4.2 l. 124; [SRS] FR-08 l. 107; `02_audit.md` §2 Q4 |
| Cart owner | Only the token user has a non-empty cart | Yes | Setup: the buyer's cart holds 2 × P1; no other user is set up | `02_audit.md` §2 Q15 |
| Cart owner | Another user also has a non-empty cart; checkout reads only the token user's cart | Yes | Setup: the buyer's cart holds 1 × P1; a second user (`buyerNN+1@example.com`, registered and logged in the same way) holds 3 × P2; checkout uses the buyer's token | `02_audit.md` §2 Q15, Q17; [SRS] FR-11 l. 166 |
| Default shipping address (profile) | Not set | Yes | The buyer as registered: `POST /api/register` takes no address ([API] §1.1 l. 15–18), and setup makes no `PUT /api/users/me` call | [SRS] FR-04 l. 64; `02_audit.md` §2 Q7 |
| Default shipping address (profile) | Set; never used in place of the body field (no fallback) | Yes | Setup: `PUT /api/users/me` with `{"name": "Buyer One", "shipping_address": "1 Nguyen Hue, TP.HCM", "phone": "0912345678"}`; checked with the body `shipping_address` missing | [SRS] FR-04 l. 64–65; [API] §2.2 l. 65–73; `02_audit.md` §2 Q7 |

Names used in the table: **buyer** = a fresh user registered in setup for each case with `POST /api/register` (e-mail `buyerNN@example.com`, a password that meets [SRS] FR-01 l. 34), then logged in (`02_audit.md` §2 Q9, Q17). **P1**, **P2** = the `id` of the first and the second product returned by `GET /api/products` ([API] §3.1 l. 81); their catalogue prices are read with `GET /api/products/:id` ([API] §3.2 l. 85) (Open question 4).

The credential classes are listed here; their cases are written in the security sub-step (§3).

The support endpoints (`POST /api/login`, `POST /api/register`, `GET` / `POST /api/cart`, `GET /api/orders/my-orders`, `GET /api/orders/:id`, and `PUT /api/users/me`, `GET /api/products`, `GET /api/products/:id` used in setup) are setup and read-back only: no classes for them.

No boundary rows: no source or decision states a range for `total_amount` (every value is ignored, `02_audit.md` §2 Q2) or a length for `shipping_address` (`02_audit.md` §2 Q7).

Not classed:

- Coupon code: no field in [API] §4.3 l. 133–136; no coupon in the checkout cases (`02_audit.md` §2 Q6).
- Invalid cart items (quantity 0, negative or not an integer; unknown product `id`): pool B builds valid carts only; the cart endpoint's validation stays with FR-07 (`02_audit.md` §2 Q5).
- Cart item `name`: no checkout rule reads it (the total is catalogue price × quantity, `02_audit.md` §2 Q4, Q14); setup sends the catalogue name.

Open questions:

1. `[NEEDS_CONFIRMATION]` Two more credential classes break the transport rule `Authorization: Bearer <token>` ([API] §4 l. 112; [SRS] FR-02 l. 43) but are not among the six credential classes of the brief: an empty token (`Authorization: Bearer` followed by one space and nothing else) and the buyer's valid token without the `Bearer` scheme (`Authorization: <token>`) – options: a) add both to the security sub-step's auth matrix / b) leave them out – recommended: a (both are cheap and sourced).
2. `[NEEDS_CONFIRMATION]` What does checkout do with a body field that [API] §4.3 l. 133–136 does not list (`"status": "delivered"`)? No source says – options: a) accepted, the field is ignored: the new order still starts in `pending` (Q13) and belongs to the token user (Q15) / b) rejected with 4xx and no order created – recommended: a (same treatment as the client `total_amount`, Q1; no source states a rejection). The table's Valid? follows a.
3. `[NEEDS_CONFIRMATION]` Is a whitespace-only `shipping_address` (`"   "`) empty? Q7 says "required non-empty string"; whether spaces are trimmed is not stated – options: a) treated as empty: rejected like `""` / b) a non-empty string: accepted – recommended: a (agent judgement: a blank address cannot be delivered). The table's Valid? follows a.
4. `[ASSUMPTION]` P1 and P2 are taken from `GET /api/products` and their catalogue prices from `GET /api/products/:id`, reading the fields `name` and `price` of the product body ([API] §3.3 l. 94–95) and an id field that the product body does not name; the catalogue holds at least two products, otherwise setup adds them as admin with `POST /api/products` ([API] §3.3 l. 88) – reason: [API] §3.1–3.2 give no response shape and [SRS] §1 lists no seed products; the field names are confirmed at the audit, like Q9 – based on: [API] §3.1 l. 81, §3.2 l. 85, §3.3 l. 88–99.
5. `[ASSUMPTION]` The cases of the `shipping_address` class with SQL metacharacters are written in the security sub-step with the credential cases – reason: the class tests a security requirement – based on: [SRS] SEC-05 l. 282; agent judgement.

## 3. Markers raised

All are in `apis/pool-b/01_generation.md` › §1.2 › Open questions. None is `[BLOCKED]`.

1. `[NEEDS_CONFIRMATION]`, Open question 1: should the security sub-step's auth matrix add two more credential classes, an empty token (`Bearer` and a space) and a valid token sent without the `Bearer` scheme? Recommended: a, add both.
2. `[NEEDS_CONFIRMATION]`, Open question 2, also cited in the "Other body fields / extra field" row: is an undocumented body field (`"status": "delivered"`) ignored or rejected? Recommended: a, ignored, and the order still starts in `pending`.
3. `[NEEDS_CONFIRMATION]`, Open question 3, also cited in the "`shipping_address` / Whitespace only" row: is `"   "` empty, i.e. are spaces trimmed? Recommended: a, treated as empty and rejected.
4. `[ASSUMPTION]`, Open question 4: P1 and P2 come from `GET /api/products` and `GET /api/products/:id`, using the field names of the §3.3 product body. The id field name and the response shape are confirmed at the audit. If the catalogue has fewer than two products, setup adds them with the admin `POST /api/products`.
5. `[ASSUMPTION]`, Open question 5: the cases for the SEC-05 class of `shipping_address` (SQL metacharacters) go in the security sub-step.

## 4. Not verified

- Not verified: the exact rendering of the new §1.2 in the Markdown linter – why: I only saw the IDE diagnostics after the first edit. I then fixed the MD038 warning for the `Bearer ` code span. The other two warnings it showed (MD033 on the `<endpoint>` / `<inputs>` placeholder) are in the existing §1.3 skeleton, which I did not touch.
- Not verified: that the catalogue holds at least two products and that product prices differ from the representative value `1` – why: no seed product data is documented, and I was not allowed to run the system. Open question 4 covers this.
- Not verified: whether the rows that follow the recommended options of Open questions 2 and 3 have the right Valid? value – why: that depends on the student's decision.

My own changes: I put the "Names used in the table" paragraph under the table (I first wrote it above the table, then moved it). I also kept the support-endpoint line and the boundary line as plain lines under the table, not as lists. Only the two allowed lists ("Not classed" and "Open questions") are lists.

## Orchestrator review (orchestration-rules §7)

Written by the orchestrator after the run, not by the sub-agent.

| Item | Finding | Evidence | Action |
| --- | --- | --- | --- |
| Scope | Only §1.2 of `apis/pool-b/01_generation.md` changed (one hunk, inserted after the table header at l. 105) | `git diff -U0`; `grep -n '^### 1.2\|^### 1.3'` | None |
| Access | Only permitted files opened: shared-rules §1, SKILL.md l. 44–57 and 155–173, SOURCES.md, the generation file, `02_audit.md` §2, `CLAUDE.md` l. 27–41, single ranges of [API] / [SRS] | Tool calls 1–9 | None |
| Form | 34 class rows, every row with 5 cells | `awk` cell count | None |
| Citations | Re-opened: [API] l. 15–18, 65–73, 112, 117–137; [SRS] l. 23, 34, 43, 64–65, 95–99, 104–108, 143–156, 166, 279, 282; `02_audit.md` §2 Q1–Q18. All support their classes | `cat -n`, `02_audit.md` | None |
| Meaning | Every input of §1.1 has classes or a "Not classed" reason; ignored `total_amount` values are valid classes, as the decisions say; no invented boundary | §1.2 table and lists | None |
| Default address "Set" | Its representative sends the body without `shipping_address`, i.e. it combines the "set" state with the invalid "missing" class on purpose, to observe the no-fallback rule (Q7) | §1.2 row "Default shipping address (profile) › Set" | Raised with the student (the case sub-step writes it as one case with that purpose in its Target) |
| Header | Open-marker counts updated by the orchestrator: 3 `[NEEDS_CONFIRMATION]`, 2 `[ASSUMPTION]` open (§1.2) | Header row "Open markers" | Updated |
| Self-verification | No cases, so `check_cases.py` was not run | – | None |
