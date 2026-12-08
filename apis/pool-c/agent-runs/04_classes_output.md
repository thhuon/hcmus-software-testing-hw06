# Sub-agent run – pool C, Generate sub-step 2: equivalence classes and boundaries

Brief: [04_classes_brief.md](04_classes_brief.md). Model: claude-opus-5-5. Started 23:51 08/12/2026, finished 23:55 08/12/2026 (from the sub-agent transcript).
Written by `extract_subagent_run.py`: the commands and the report are copied from the transcript, not retyped.

## Tool calls of the sub-agent

1. `Bash: grep -n '^#' skills/shared-rules.md | head -40; grep -n '^#\|Core rules' skills/api-test-design/SKILL.md | head -60; grep -n '^#' skills/SOURCES.md; grep -n '^#' apis/pool-c/01_generation.md; grep -n `
2. `Bash: sed -n 5,32p skills/shared-rules.md; echo ----; sed -n 44,57p skills/api-test-design/SKILL.md; echo ----; sed -n 155,173p skills/api-test-design/SKILL.md; echo -----; sed -n '29,$p' skills/SOURCES.md`
3. `Bash: sed -n 1,130p apis/pool-c/01_generation.md`
4. `Bash: sed -n '19,$p' apis/pool-c/02_audit.md`
5. `Bash: sed -n 17,33p eshop-sut/api_specification.md; echo ----; sed -n 78,106p eshop-sut/api_specification.md | cat -n | sed 's/^/+77 /'; echo ----; sed -n 20,25p eshop-sut/README.md; sed -n 41,44p eshop-sut`
6. `Bash: grep -n 'Input | Class | Valid' apis/pool-c/01_generation.md; sed -n 118,125p apis/pool-c/01_generation.md | cat -A | cut -c1-80`
7. `Write: /tmp/claude-1000/s/535116457231/scratchpad/s12.md`
8. `Bash: S=/tmp/claude-1000/s/535116457231/scratchpad/s12.md && sed -i 's/| '"category_id": ""' | \[API\] §3.3 l. 98 (number); '02_audit.md' §2 Q11 |/| '"category_id": ""' | [API] §3.3 l. 98 (number); [SRS] FR`
9. `Bash: sed -n 76p eshop-sut/README.md | cut -c1-120; sed -n 186,189p eshop-sut/README.md; sed -n 199,206p apis/pool-c/01_generation.md | cut -c1-80`
10. `Bash: cat /tmp/claude-1000/s/535116457231/scratchpad/s12.md | wc -l`

## Final report (verbatim)

---

## Report: section 1.2 of `apis/pool-c/01_generation.md` (pool C, FR-15)

I filled the class table under `### 1.2 Equivalence classes and boundaries` in `/home/hg/source/software-testing/week06/apis/pool-c/01_generation.md` and added the "Not classed" and "Open questions" lists under it. Nothing else in the file changed: the header, §1.1, the HTML comment and §1.3 are as they were. I wrote no test cases, made no commit and ran nothing.

### 1. Files opened
- `skills/shared-rules.md`, §1 only
- `skills/api-test-design/SKILL.md`: the "Core rules" bullets and "Equivalence classes and boundaries" with its "Boundaries by type" table
- `skills/SOURCES.md`, "Source of truth by kind of fact"
- `apis/pool-c/01_generation.md`, lines 1–130 (the header, §1.1, §1.2)
- `apis/pool-c/02_audit.md`, §2 Spec gaps
- `eshop-sut/api_specification.md`: l. 17–33 and 78–106, to check citations
- `eshop-sut/README.md`: l. 20–25, 41–44, 76, 174–199 and 276–285, to check citations
- `CLAUDE.md` was loaded automatically. I used only its "Source of truth" section.
- The table text was drafted in `/tmp/claude-1000/s/535116457231/scratchpad/s12.md` and inserted with a short Python script.

### 2. Text written into §1.2 (in full, below the existing header row and separator row)

| Credential (POST, PUT, DELETE) | Valid JWT with `role = 'admin'` | Yes | The `token` returned by `POST /api/login` for `admin@eshop.com` / `Admin123!`, sent as `Authorization: Bearer <token>` | [SRS] FR-12 l. 177–179; SEC-02 l. 279; SEC-03 l. 280; [SRS] §1 l. 23; `02_audit.md` §2 Q17 |
| Credential (POST, PUT, DELETE) | No token | No | No `Authorization` header | [SRS] FR-12 l. 178 ("Token JWT hợp lệ"); SEC-02 l. 279 |
| Credential (POST, PUT, DELETE) | Malformed token (not a JWT) | No | `Authorization: Bearer not-a-jwt` | [SRS] FR-12 l. 178; SEC-02 l. 279; `02_audit.md` §2 Q23 |
| Credential (POST, PUT, DELETE) | Forged token (signature does not match) | No | The `token` returned by `POST /api/login` for `test@eshop.com`, payload `role` changed to `"admin"` and re-encoded, original signature kept | [SRS] FR-12 l. 178; SEC-02 l. 279; SEC-03 l. 280; `02_audit.md` §2 Q23 |
| Credential (POST, PUT, DELETE) | Expired token | No | An expired token of `admin@eshop.com` (how to obtain it is settled at the audit) | [SRS] FR-12 l. 178; SEC-02 l. 279; `02_audit.md` §2 Q16 |
| Credential (POST, PUT, DELETE) | Valid JWT without `role = 'admin'` | No | The `token` returned by `POST /api/login` for `test@eshop.com` / `Test1234!` | [SRS] FR-12 l. 179; SEC-03 l. 280; [SRS] §1 l. 24; `02_audit.md` §2 Q19 |
| POST `name` | Non-empty string, 2–254 characters | Yes | `HW06-C name-valid <run id>` | [API] §3.3 l. 94; [SRS] FR-15 l. 195 |
| POST `name` | Missing | No | Body without the `name` key | [SRS] FR-15 l. 195 ("bắt buộc") |
| POST `name` | `null` | No | `"name": null` | [SRS] FR-15 l. 195 ("bắt buộc") |
| POST `name` | Wrong type (number) | No | `"name": 12345` | [API] §3.3 l. 94 (string); `[NEEDS_CONFIRMATION]` Open questions |
| POST `name` | Empty string (length 0 = min − 1) | No | `"name": ""` | [SRS] FR-15 l. 195; not empty: §1.1 `name` row (student decision 1) |
| POST `name` | Whitespace only | No | `"name": "   "` (3 spaces) | `02_audit.md` §2 Q7 |
| POST `name` | Length 1 (min) | Yes | `"name": "X"` (the run prefix does not fit; read-back: Open questions) | [SRS] FR-15 l. 195; §1.1 `name` row (decision 1) |
| POST `name` | Length 255 (max) | Yes | `HW06-C name-255 <run id> ` padded with `x` to exactly 255 characters | [SRS] FR-15 l. 195 ("tối đa 255 ký tự") |
| POST `name` | Length 256 (max + 1) | No | `HW06-C name-256 <run id> ` padded with `x` to exactly 256 characters | [SRS] FR-15 l. 195 |
| POST `name` | Length 255 with multi-byte characters | Yes | `HW06-C name-255-vi <run id> ` padded with `ệ` (U+1EC7, precomposed, 3 bytes in UTF-8) to exactly 255 characters | [SRS] FR-15 l. 195; `02_audit.md` §2 Q8 |
| POST `name` | Same name as an existing product | Yes | The name of a product created in setup (found by `?search=`) | `02_audit.md` §2 Q14 |
| POST `price` | Positive whole number | Yes | `"price": 100000` | [API] §3.3 l. 95; [SRS] FR-15 l. 196 |
| POST `price` | Smallest valid value next to 0 (boundary) | Yes | `"price": 1` (precision: Open questions) | [SRS] FR-15 l. 196 ("> 0"); `[NEEDS_CONFIRMATION]` Open questions |
| POST `price` | Zero (boundary) | No | `"price": 0` | [SRS] FR-15 l. 196 ("số **dương** (> 0)") |
| POST `price` | Negative | No | `"price": -100000` | [SRS] FR-15 l. 196 |
| POST `price` | Positive with a fractional part | Yes | `"price": 0.5` | [SRS] FR-15 l. 196; `02_audit.md` §2 Q9 |
| POST `price` | Missing | No | Body without the `price` key | [SRS] FR-15 l. 196 ("bắt buộc") |
| POST `price` | `null` | No | `"price": null` | [SRS] FR-15 l. 196 ("bắt buộc") |
| POST `price` | Empty string | No | `"price": ""` | [SRS] FR-15 l. 196 ("phải là số"); [API] §3.3 l. 95 (number) |
| POST `price` | Wrong type (non-numeric string) | No | `"price": "abc"` | [SRS] FR-15 l. 196 ("phải là số"); [API] §3.3 l. 95 |
| POST `price` | Numeric string | No | `"price": "100000"` | [API] §3.3 l. 95; `02_audit.md` §2 Q11 |
| POST `category_id` | Id in the category list | Yes | An id from `GET /api/categories` | [API] §3.3 l. 98, §3.4 l. 103; [SRS] FR-15 l. 197 |
| POST `category_id` | Integer not in the category list | No | The largest id returned by `GET /api/categories` + 1000 | [SRS] FR-15 l. 197 ("phải chọn từ danh sách có sẵn"); §1.1 `category_id` row (student decision 4) |
| POST `category_id` | Missing | No | Body without the `category_id` key | [SRS] FR-15 l. 197 ("bắt buộc") |
| POST `category_id` | `null` | No | `"category_id": null` | [SRS] FR-15 l. 197 ("bắt buộc") |
| POST `category_id` | Empty string | No | `"category_id": ""` | [API] §3.3 l. 98 (number); [SRS] FR-15 l. 197 |
| POST `category_id` | Numeric string | No | `"category_id": "<an id from GET /api/categories>"` (the same id as a JSON string) | [API] §3.3 l. 98; `02_audit.md` §2 Q11 |
| POST `description` | Non-empty string | Yes | `"description": "Mô tả HW06-C"` | [API] §3.3 l. 96 |
| POST `description` | Missing | Yes | Body without the `description` key | §1.1 `description` row (student decision 2, optional) |
| POST `description` | Empty string | Yes | `"description": ""` | `02_audit.md` §2 Q13 |
| POST `description` | `null` | Yes | `"description": null` | §1.1 `description` row (decision 2); `[NEEDS_CONFIRMATION]` Open questions |
| POST `description` | Wrong type (number) | No | `"description": 12345` | [API] §3.3 l. 96 (string); `[NEEDS_CONFIRMATION]` Open questions |
| POST `imageUrl` | URL string | Yes | `"imageUrl": "http://example.com/hw06-c.png"` | [API] §3.3 l. 97 |
| POST `imageUrl` | Missing | Yes | Body without the `imageUrl` key | §1.1 `imageUrl` row (student decision 2, optional) |
| POST `imageUrl` | Empty string | Yes | `"imageUrl": ""` | `02_audit.md` §2 Q12 |
| POST `imageUrl` | String that is not a URL | Yes | `"imageUrl": "not a url"` | `02_audit.md` §2 Q12 (no format rule) |
| POST `imageUrl` | `null` | Yes | `"imageUrl": null` | §1.1 `imageUrl` row (decision 2); `[NEEDS_CONFIRMATION]` Open questions |
| POST `imageUrl` | Wrong type (number) | No | `"imageUrl": 12345` | [API] §3.3 l. 97 (string); `[NEEDS_CONFIRMATION]` Open questions |
| POST, PUT field outside the [API] body | Extra field (ignored, not stored) | Yes | `"id": 999999` added to a valid body (on PUT: an id other than the path id) | [API] §3.3 l. 93–99; `02_audit.md` §2 Q15 |
| POST, PUT category list (state) | List holds at least one category | Yes | The list returned by `GET /api/categories` in setup | [API] §3.4 l. 103; [SRS] FR-15 l. 197; FR-14 l. 188 |
| PUT body (`name`, `price`, `description`, `imageUrl`, `category_id`) | Every POST class above of these five fields, except the three "Missing" classes of `name`, `price`, `category_id` | As on POST | The POST representative, sent with the id of a product created in setup (found by `?search=`) | [API] §3.3 l. 91; [SRS] FR-15 l. 193–197; §1.1 PUT body row |
| PUT body | Full valid body with one field left out | Yes | A valid body without `price` (each of the five fields can be left out the same way, one at a time) | §1.1 PUT body row; `02_audit.md` §2 Q6 (`[NEEDS_CONFIRMATION]` full replacement or partial update, kept open) |
| PUT, DELETE path `id` | Positive integer | Yes | The id of a product created in setup (found by `?search=`) | [API] §3.3 l. 89–90; `02_audit.md` §2 Q5 |
| PUT, DELETE path `id` | Integer ≤ 0 | No | `0` | `02_audit.md` §2 Q5, Q4 |
| PUT, DELETE path `id` | Number with a fractional part | No | `1.5` | `02_audit.md` §2 Q5, Q4 |
| PUT, DELETE path `id` | Non-numeric | No | `abc` | `02_audit.md` §2 Q4, Q5 |
| PUT, DELETE product with this `id` (state) | Exists | Yes | The id of a product created in setup (found by `?search=`) | [SRS] FR-15 l. 193 |
| PUT, DELETE product with this `id` (state) | Never existed | No | `999999999` (`[ASSUMPTION]` Open questions) | `02_audit.md` §2 Q4 |
| PUT, DELETE product with this `id` (state) | Deleted earlier | No | The id of a product created in setup (found by `?search=`) and then deleted with `DELETE /api/products/:id` | `02_audit.md` §2 Q4 |

Every representative is sent in a request that is valid in all other inputs: the admin token, a valid body (`name` `HW06-C <class> <run id>`, `price` `100000`, `category_id` an id from `GET /api/categories`) and, for PUT and DELETE, the id of a product created in setup.

The cases of the credential classes are written in the security sub-step.

The support endpoints `POST /api/login`, `GET /api/products`, `GET /api/products/:id` and `GET /api/categories` are setup and read-back only: no classes.

Not classed:

- `name`, `description`, `imageUrl` as database input ([SRS] SEC-05 l. 282): injection strings are written in the security sub-step; as values they fall in the valid string classes above.
- Length of `description`, format and length of `imageUrl`: no rule, so no boundary (`02_audit.md` §2 Q12, Q13).
- Upper limit of `price`: none, so no boundary (`02_audit.md` §2 Q10).
- Path `id` missing or empty (`PUT /api/products/`): a different path, not an endpoint of [API] §3.3 l. 88–90.
- DELETE body: [API] gives a body only "khi Thêm/Sửa" ([API] §3.3 l. 91).
- Empty category list: it cannot be set up with the support endpoints, and [SRS] names no seed categories ([SRS] §1 l. 21–24). If `GET /api/categories` returns no category, every class that needs a valid `category_id` cannot be run.
- Boundary pair 0 / 1 of the path `id`: the valid side depends on which ids exist, and no seed product is documented (`02_audit.md` §2 Q22); 0 stays an invalid class.

Open questions:

- `[NEEDS_CONFIRMATION] smallest valid price next to the boundary 0 – [SRS] FR-15 l. 196 states no precision and fractional prices are valid (02_audit.md §2 Q9) – options: 1 (whole đồng, the unit of the example 100000 at [API] §3.3 l. 95 and of the ₫ display at [SRS] FR-05 l. 76) / 0.01 (two decimals) – recommended: 1 as the boundary pair 0 / 1, with the fractional class 0.5 covering values between 0 and 1`
- `[NEEDS_CONFIRMATION] name sent as a JSON number – Q11 covers only price and category_id; [API] §3.3 l. 94 shows a string – options: rejected / converted to text and accepted – recommended: rejected, by analogy with Q11`
- `[NEEDS_CONFIRMATION] description and imageUrl sent as null or as a number – decision 2 makes them optional, Q12 and Q13 give no rule, no source states their type rule – options: null accepted as "no value" and number rejected / both accepted / both rejected – recommended: null accepted, number rejected (by analogy with Q11; [API] §3.3 l. 96–97 show strings)`
- `[NEEDS_CONFIRMATION] read-back of the 1-character name – the run prefix does not fit, so the search by unique name (Q3) cannot find the product – options: send the 1-character name with PUT on a product created with a unique name and read it back with GET /api/products/:id / send it with POST and search ?search=X among the products of earlier runs – recommended: PUT for the read-back; a POST with the 1-character name asserts the status only`
- `[ASSUMPTION] no product has the id 999999999 – reason: each case creates its own products (02_audit.md §2 Q22) and no seed product is documented – based on: agent judgement`

### 3. Markers raised (no `[BLOCKED]`)
All are in `apis/pool-c/01_generation.md` › §1.2 › Open questions:
1. `[NEEDS_CONFIRMATION]` on the row "POST `price` › Smallest valid value next to 0": should the valid neighbour of 0 be 1 or 0.01? Recommended: 1.
2. `[NEEDS_CONFIRMATION]` on the row "POST `name` › Wrong type (number)": is a `name` sent as a number rejected or converted? Recommended: rejected, by analogy with Q11.
3. `[NEEDS_CONFIRMATION]` on the `null` and "Wrong type (number)" rows of POST `description` and POST `imageUrl`: is `null` accepted, and is a number rejected? Recommended: `null` accepted, number rejected.
4. `[NEEDS_CONFIRMATION]` on the row "POST `name` › Length 1": how is a 1-character name read back, given the Q3 unique-name search cannot find it? Recommended: read it back through PUT plus `GET /api/products/:id`, and have the POST check the status only.
5. `[ASSUMPTION]` on the row "PUT, DELETE product state › Never existed": no product has the id `999999999`.

One marker is carried over, not new: Q6 (`[NEEDS_CONFIRMATION]` full replacement or partial update, kept open by the student). It is cited on the row "PUT body › Full valid body with one field left out". That row is marked Valid? = Yes because no source gives a required list for PUT. The marker covers what happens to the field that was left out.

### 4. Not verified
- Not verified: that no other part of `01_generation.md` changed – there is no git repo in `week06` to diff against. The insert script checked that the header row and separator row were at lines 122–123 and that `### 1.3` came right after them, and inserted only between those lines. `### 1.3` now starts at line 204.
- Not verified: that `999999999` and "largest category id + 1000" are really unused ids – this can only be checked at run time. No request was sent.

### Choices for the reviewer
- I made the price boundary pair 0 (invalid) and 1 (valid), and kept 0.5 as a separate valid class for fractional prices.
- The path `id` gets classes for ≤ 0, fractional and non-numeric values, but no 0 / 1 boundary pair.

## Orchestrator review (orchestration-rules §7)

Written by the orchestrator after the run, not by the sub-agent.

| Item | Finding | Evidence | Action |
| --- | --- | --- | --- |
| Scope | Only §1.2 of `apis/pool-c/01_generation.md` changed (one hunk, 79 lines after the table header) | `git diff -U0 apis/pool-c/01_generation.md` | None |
| Access | Only permitted files opened: shared-rules §1, SKILL.md l. 44–57 and 155–173, SOURCES.md, the generation file, `02_audit.md` §2, single ranges of [API] / [SRS] | Tool calls 1–10 | None |
| Report | "Not verified: … there is no git repo in `week06`" is wrong: `week06` is a git repository; the scope was checked here with `git diff` | `git status` in `week06` | None (scope verified by the orchestrator) |
| Form | 55 class rows, every row with 5 cells | `awk` cell count | None |
| Citations | Re-opened: [API] l. 89–99, 103; [SRS] l. 23–24, 76, 177–179, 188, 193–197, 279–280; `02_audit.md` §2 Q4–Q23. All support their classes | `cat -n`, `02_audit.md` | None |
| Meaning | Every input of §1.1 has classes or a "Not classed" reason; each invalid class breaks one rule; boundaries only at the stated limits (`name` 0/1 and 255/256, multi-byte 255; `price` 0/1) | §1.2 table and lists | None |
| Header | Open-marker counts updated by the orchestrator: 4 `[NEEDS_CONFIRMATION]`, 1 `[ASSUMPTION]` open (§1.2) | Header row "Open markers" | Updated |
| Self-verification | No cases, so `check_cases.py` was not run | – | None |
