# Pool C – FR-15 Product management: audit of the AI-generated cases

<!-- Audit step of api-test-design. One row per AI case of the generation file, which stays unchanged.
     Labels and gap decisions stay "(proposed)" until the human confirms them.
     Correction: "Field: new value" pairs separated by <br>; field = a column of the fixed case format (Endpoint … Flag); changed words in **bold**.
     A case that cannot be made valid: "Dropped: <reason>". -->

| Label | Count |
| --- | ---: |
| VALID | 0 |
| INVALID | 0 |
| INCOMPLETE | 0 |

## 1. Cases

| ID | Label | Reason | Correction |
| --- | --- | --- | --- |

## 2. Spec gaps

The open questions of §1.1 are numbered Q1–Q23 in the order of the list.

| Gap | Cases | Decision (expected result used) | Decided by | Reason |
| --- | --- | --- | --- | --- |
| §1.1 Q1 – success status of POST, PUT, DELETE not specified ([API] §3.3 l. 87–100) | all successful cases | Assert the `2xx` class only (option a) | Student, 08/12/2026 | `skills/SOURCES.md`: success status not given → `2xx` + marker |
| §1.1 Q2 – response shape of POST, PUT, DELETE and of the read-backs not specified ([API] §3.1–3.4) | all read-back cases | The read-back checks the field names of the request body ([API] §3.3 l. 94–98) with the values sent, each such check flagged `[ASSUMPTION]` (option b) | Student, 08/12/2026 | Same approach as the pool B read-back decision (`spec/openapi_audit.md` §4.4 decision 3) |
| §1.1 Q3 – how a case gets the id of the product it created | all cases on an existing product | Search `GET /api/products?search=<unique name>` ([API] §3.1 l. 82) (option b) | Student, 08/12/2026 | Does not depend on the unspecified POST response |
| §1.1 Q4 – PUT / DELETE on an id that never existed, was deleted, or is not numeric | not-found cases | `4xx`; exact code per the project rule (`[ASSUMPTION]`, [SLIDE] p. 24) (option a) | Student, 08/12/2026 | Neither [API] §3.3 nor [SRS] FR-15 states it |
| §1.1 Q5 – `[ASSUMPTION]` path id is a positive integer | id cases | Accepted | Student, 08/12/2026 | Numeric ids in the [API] examples (l. 21, l. 98) |
| §1.1 Q6 – PUT full replacement or partial update (kept open, `spec/openapi_audit.md` §5.4 decision 3) | PUT cases | PUT cases send the full body; a case that leaves a field out on purpose keeps this `[NEEDS_CONFIRMATION]` in its Flag | Student, 08/12/2026 | [API] §3.3 l. 91 gives one body for "Thêm/Sửa" |
| §1.1 Q7 – a name of only spaces | name cases | Counts as empty: `4xx` (option a) | Student, 08/12/2026 | By analogy with "không được để trống" ([SRS] FR-14 l. 189) |
| §1.1 Q8 – `[ASSUMPTION]` the 255 limit counts characters | name boundary cases | Accepted | Student, 08/12/2026 | [SRS] FR-15 l. 195 "ký tự" |
| §1.1 Q9 – price with a fractional part | price cases | Accepted as valid (option a) | Student, 08/12/2026 | FR-15 l. 196 states no integer rule |
| §1.1 Q10 – `[ASSUMPTION]` price has no upper limit | – | Accepted | Student, 08/12/2026 | FR-15 l. 196 states only the lower bound |
| §1.1 Q11 – `price` / `category_id` sent as JSON strings | type cases | Rejected: `4xx` (option a) | Student, 08/12/2026 | [API] §3.3 l. 95, 98 show JSON numbers |
| §1.1 Q12 – `[ASSUMPTION]` `imageUrl` has no format or length rule | – | Accepted | Student, 08/12/2026 | [SRS] FR-15 gives none |
| §1.1 Q13 – `[ASSUMPTION]` `description` has no length rule | – | Accepted | Student, 08/12/2026 | [SRS] FR-15 gives none |
| §1.1 Q14 – `[ASSUMPTION]` product names need not be unique | – | Accepted | Student, 08/12/2026 | FR-15 l. 195 states no uniqueness |
| §1.1 Q15 – body fields not in [API] §3.3 (e.g. `id`) | mass-assignment cases | Ignored and not stored; the case says so in its Target (option a) | Student, 08/12/2026 | No source; property-level rule of the skill (API3) |
| §1.1 Q16 – how to obtain an expired token | expired-token cases | The cases are written with Auth "expired token" and flagged; how to get the token is settled at the audit, when the code may be read (option a) | Student, 08/12/2026 | No token lifetime in [API] / [SRS] |
| §1.1 Q17 – `[ASSUMPTION]` `Authorization: Bearer <token>` on POST, PUT, DELETE | auth matrix | Accepted | Student, 08/12/2026 | [SRS] FR-02 l. 43; [API] l. 59, 112, 167, 173 |
| §1.1 Q18 – `[ASSUMPTION]` the read-back GETs need no token | read-back cases | Accepted | Student, 08/12/2026 | [API] §3.1–3.4 show no header; FR-12 l. 177 |
| §1.1 Q19 – `[ASSUMPTION]` `test@eshop.com` is not an admin | role cases | Accepted | Student, 08/12/2026 | [SRS] §1 l. 24 "User test" |
| §1.1 Q20 – `[ASSUMPTION]` other products stay unchanged on DELETE | delete cases | Accepted | Student, 08/12/2026 | FR-15 l. 198 states it for "Sửa" |
| §1.1 Q21 – `[ASSUMPTION]` a rejected POST, PUT or DELETE changes no data | negative cases | Accepted | Student, 08/12/2026 | Agent judgement |
| §1.1 Q22 – `[ASSUMPTION]` each case creates its own product in setup | all cases | Accepted | Student, 08/12/2026 | [SRS] §1 lists no seed products |
| §1.1 Q23 – `[ASSUMPTION]` malformed token `Bearer not-a-jwt`; forged token = the non-admin token with `role` changed to `"admin"`, signature kept | auth matrix | Accepted | Student, 08/12/2026 | No sample in the sources; SEC-03 l. 280 |
| §1.2 Q1 – smallest valid price next to the boundary 0 | price boundary cases | `1` (whole đồng): boundary pair 0 / 1; the class `0.5` covers values between 0 and 1 (option a) | Student, 09/12/2026 | [API] §3.3 l. 95; [SRS] FR-05 l. 76 |
| §1.2 Q2 – `name` sent as a JSON number | name type case | Rejected: `4xx` (option a) | Student, 09/12/2026 | Same answer as Q11 |
| §1.2 Q3 – `description`, `imageUrl` sent as `null` or as a number | description and imageUrl cases | `null` accepted as "no value"; a number rejected with `4xx` | Student, 09/12/2026 | [API] §3.3 l. 96–97 show strings; Q11 |
| §1.2 Q4 – read-back of the 1-character name | 1-character name cases | PUT the 1-character name on a product created with a unique name and read it back with `GET /api/products/:id`; the POST case with a 1-character name asserts the status only | Student, 09/12/2026 | Q3 search by unique name cannot find a 1-character name |
| §1.2 Q5 – `[ASSUMPTION]` no product has the id `999999999` | not-found cases | Accepted | Student, 09/12/2026 | No seed product is documented; Q22 |
| §1.3 C-035, C-065 – read-back of a product `id` | C-035, C-065 | Keep `none body[*].id == 999999` (the only check that the extra field is not stored); the `[NEEDS_CONFIRMATION]` is removed by the audit correction | Student, 09/12/2026 | [OWASP-API] API3; §1.1 Q15 |
| §1.3 C-066 – the values sent equal the setup product's values | C-066 | Audit correction: send `"description": "HW06-C C-066 desc2 <run id>"` and read it back | Student, 09/12/2026 | Otherwise the read-back cannot show that the PUT was applied |
| §2 C-086, C-087 – may a deleted id be given to a new product | C-086, C-087 | Never reused: a call on the deleted id gets `404`, the new product is untouched | Student, 09/12/2026 | §1.1 Q4 treats a deleted id as not found |
| §3 C-091, C-096, C-101 – how to obtain an expired token | C-091, C-096, C-101 | As pool B: a token signed with the backend key and an `exp` in the past (`code-facts.md`, JWT row); Expected status unchanged (`401`) | Student, 09/12/2026 | §1.1 Q16; the code is read for the precondition only |
| §3 C-107, C-108 – may the API refuse or change HTML / script in `name`, `description` | C-107, C-108 | Accepted and stored as sent: `2xx` | Student, 09/12/2026 | [SRS] SEC-04 l. 281 |
| §4 C-119, C-124 – a JSON body sent without `Content-Type: application/json` | C-119, C-124 | Refused: `400` per `## 0` (`[ASSUMPTION]`, [SLIDE] p. 24) | Student, 09/12/2026 | [API] §3.3 l. 91 "Body … (JSON)" |
| §4 C-121..C-123 – a PUT body that is not a JSON object | C-121, C-122, C-123 | Refused: `400` per `## 0` (`[ASSUMPTION]`, [SLIDE] p. 24); the product is unchanged | Student, 09/12/2026 | [API] §3.3 l. 91–99 documents one JSON object |
