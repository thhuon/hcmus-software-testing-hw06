# Pool C – FR-15 Product management (CRUD): execution with Postman + Newman

<!-- Run and triage step of api-test-automation (brief §6.4). Every request carries X-Student-Id: 23120046 (collection pre-request script).
     Results come only from the Newman reports, through newman_results.py. Never type a result by hand and never edit a report. -->

| Item | Value |
| --- | --- |
| Collection | `postman/HW06_EShop_API.postman_collection.json`, folder `Pool C – FR-15 Product management`; environment `postman/environments/local.postman_environment.json` |
| Newman commands | Four calls, each in its own evidence folder (exact command in each `command.txt`), each with `--folder "FR-15 Setup"` first: **main** – `--folder "FR-15 Main"` (sub-folders `FR-15 Domain – POST`, `FR-15 Domain – PUT`, `FR-15 Domain – path id and product state`, `FR-15 State transitions`, `FR-15 Security – exposure and HTML`, `FR-15 Schema and errors`, `FR-15 Added cases`, `FR-15 Security – injection (last)`); **post** – `--folder "FR-15 POST rejections (data-driven)"` with `-d postman/data/fr15_post_rejections.json`; **put** – `--folder "FR-15 PUT rejections (data-driven)"` with `-d postman/data/fr15_put_rejections.json`; **delete** – `--folder "FR-15 DELETE rejections (data-driven)"` with `-d postman/data/fr15_delete_rejections.json`. All with `-r cli,json,htmlextra` |
| Run | 09/12/2026, main 03:37:22–03:37:31, post 03:37:32–03:37:38, put 03:37:39–03:37:47, delete 03:37:48–03:37:53 (+07:00), **run by the student** (`run by: human`), hostname `hg`, base URL `http://localhost:3000`, system commit `85af3ba`, Newman 6.2.3 (each `environment.txt`). Each run started on a fresh backend through `scripts/with_backend.sh` (each `README.md`): restarted before the run: yes – the first product each run created got `id` 6, right after the 5 seed products (`code-facts.md`, seed row): `C-001` in main, `C-002` in post, the `C-037` setup in put, the `C-077` setup in delete (each `report.json`) |
| Evidence folders | [main](../../evidence/runs/20261209-0337_official-pool-c-main/README.md), [post](../../evidence/runs/20261209-0337_official-pool-c-post/README.md), [put](../../evidence/runs/20261209-0337_official-pool-c-put/README.md), [delete](../../evidence/runs/20261209-0337_official-pool-c-delete/README.md) (each: README index, command, environment, `console.log`, exit code, `report.json`, `report.html`, `results.md`) |
| HTML reports | [main](../../evidence/runs/20261209-0337_official-pool-c-main/report.html), [post](../../evidence/runs/20261209-0337_official-pool-c-post/report.html), [put](../../evidence/runs/20261209-0337_official-pool-c-put/report.html), [delete](../../evidence/runs/20261209-0337_official-pool-c-delete/report.html) (htmlextra) |
| `X-Student-Id` screenshots | [pool-c-newman-console-x-student-id.png](../../evidence/x-student-id/pool-c-newman-console-x-student-id.png), the student's terminal during the official runs (lock and start lines of `scripts/with_backend.sh`, per each `README.md`); [pool-c-newman-summary-put.png](../../evidence/x-student-id/pool-c-newman-summary-put.png), the Newman summary of the put run (file name). The consoles hold one `'X-Student-Id:', '23120046'` line per request: 239, 145, 189 and 63 lines for 239, 145, 189 and 63 requests (`grep -c` on each `console.log`; request counts in the Newman summary, main l. 2172, post l. 1897, put l. 2225, delete l. 703). No `ECONNREFUSED` in any `console.log` |
| Cases executed / passed / failed | **128 / 39 / 89** (main 63 / 39 / 24, `results.md` l. 69; post 29 / 0 / 29, l. 35; put 27 / 0 / 27, l. 33; delete 9 / 0 / 9, l. 15). 5 final cases not automated (§2). 0 cases without assertions (same lines); 0 failed test or pre-request scripts (Newman summary: main l. 2174–2176, post l. 1899–1901, put l. 2227–2229, delete l. 705–707). Exit code 1 in all four runs (`exit_code.txt`) |
| Agent's full dev runs | [`20261209-0326_dev-pool-c-full-main`](../../evidence/runs/20261209-0326_dev-pool-c-full-main/README.md), [`…-0326_dev-pool-c-full-post`](../../evidence/runs/20261209-0326_dev-pool-c-full-post/README.md), [`…-0326_dev-pool-c-full-put`](../../evidence/runs/20261209-0326_dev-pool-c-full-put/README.md), [`…-0327_dev-pool-c-full-delete`](../../evidence/runs/20261209-0327_dev-pool-c-full-delete/README.md) (`run by: agent`): the same results. `diff` of each dev `results.md` with the official one, from line 2 on (line 1 is the start time), finds no difference: every case has the same requests, status codes, failed / total assertions, result, first failure and `console.log` line |

## 1. Results

Result per case, one table per run, built by script from the official run's `results.md` (case ID and result columns copied, never typed). "Automated request" is the folder and the case's own request (its setup and read-back requests are in the same folder, named with its ID); a data-driven case is a row of the data file sent through the folder's shared requests. The status codes, assertion counts, first failure and `console.log` line of each case are in the linked `results.md`. The Bug column is filled in the bug-reporting step, after the student decides the triage.

### 1.1 main – [evidence](../../evidence/runs/20261209-0337_official-pool-c-main/README.md), [`results.md`](../../evidence/runs/20261209-0337_official-pool-c-main/results.md)

| ID | Automated request | Result | Bug |
| --- | --- | --- | --- |
| C-001 | `FR-15 Domain – POST` › `C-001 POST valid product (name 2–254 characters, every field)` | Pass |  |
| C-007 | `FR-15 Domain – POST` › `C-007 POST name length 1 (min)` | Pass |  |
| C-008 | `FR-15 Domain – POST` › `C-008 POST name length 255 (max)` | Pass |  |
| C-010 | `FR-15 Domain – POST` › `C-010 POST name 255 multi-byte characters (max)` | Pass |  |
| C-011 | `FR-15 Domain – POST` › `C-011 POST name same as an existing product` | Pass |  |
| C-012 | `FR-15 Domain – POST` › `C-012 POST price 1 (smallest valid)` | Pass |  |
| C-015 | `FR-15 Domain – POST` › `C-015 POST price 0.5 (fractional)` | Pass |  |
| C-026 | `FR-15 Domain – POST` › `C-026 POST description missing` | Pass |  |
| C-027 | `FR-15 Domain – POST` › `C-027 POST description empty string` | Pass |  |
| C-028 | `FR-15 Domain – POST` › `C-028 POST description null` | Pass |  |
| C-029 | `FR-15 Domain – POST` › `C-029 POST description wrong type (number)` | Fail |  |
| C-030 | `FR-15 Domain – POST` › `C-030 POST imageUrl missing` | Pass |  |
| C-031 | `FR-15 Domain – POST` › `C-031 POST imageUrl empty string` | Pass |  |
| C-032 | `FR-15 Domain – POST` › `C-032 POST imageUrl not a URL` | Pass |  |
| C-033 | `FR-15 Domain – POST` › `C-033 POST imageUrl null` | Pass |  |
| C-035 | `FR-15 Domain – POST` › `C-035 POST extra field id ignored (mass assignment)` | Pass |  |
| C-036 | `FR-15 Domain – PUT` › `C-036 PUT valid name (2–254 characters), other product unchanged` | Pass |  |
| C-041 | `FR-15 Domain – PUT` › `C-041 PUT name length 1 (min)` | Pass |  |
| C-042 | `FR-15 Domain – PUT` › `C-042 PUT name length 255 (max)` | Fail |  |
| C-044 | `FR-15 Domain – PUT` › `C-044 PUT name 255 multi-byte characters (max)` | Pass |  |
| C-045 | `FR-15 Domain – PUT` › `C-045 PUT name same as an existing product` | Fail |  |
| C-046 | `FR-15 Domain – PUT` › `C-046 PUT price 1 (smallest valid)` | Fail |  |
| C-049 | `FR-15 Domain – PUT` › `C-049 PUT price 0.5 (fractional)` | Pass |  |
| C-058 | `FR-15 Domain – PUT` › `C-058 PUT description empty string` | Fail |  |
| C-059 | `FR-15 Domain – PUT` › `C-059 PUT description null` | Pass |  |
| C-061 | `FR-15 Domain – PUT` › `C-061 PUT imageUrl empty string` | Fail |  |
| C-062 | `FR-15 Domain – PUT` › `C-062 PUT imageUrl not a URL` | Pass |  |
| C-063 | `FR-15 Domain – PUT` › `C-063 PUT imageUrl null` | Fail |  |
| C-065 | `FR-15 Domain – PUT` › `C-065 PUT extra field id ignored (mass assignment)` | Pass |  |
| C-071 | `FR-15 Domain – path id and product state` › `C-071 PUT path id 0 (integer ≤ 0)` | Fail |  |
| C-072 | `FR-15 Domain – path id and product state` › `C-072 PUT path id 1.5 (fractional)` | Fail |  |
| C-073 | `FR-15 Domain – path id and product state` › `C-073 PUT path id abc (non-numeric)` | Fail |  |
| C-074 | `FR-15 Domain – path id and product state` › `C-074 PUT product that never existed` | Fail |  |
| C-075 | `FR-15 Domain – path id and product state` › `C-075 PUT product deleted earlier` | Fail |  |
| C-076 | `FR-15 Domain – path id and product state` › `C-076 DELETE existing product, other product stays` | Pass |  |
| C-081 | `FR-15 Domain – path id and product state` › `C-081 DELETE product deleted earlier (second delete)` | Fail |  |
| C-082 | `FR-15 State transitions` › `C-082 PUT second update (update → update)` | Pass |  |
| C-083 | `FR-15 State transitions` › `C-083 PUT refused (price 0) after an update keeps the updated values` | Fail |  |
| C-084 | `FR-15 State transitions` › `C-084 DELETE updated product, other product stays` | Pass |  |
| C-085 | `FR-15 State transitions` › `C-085 POST same name as a deleted product` | Pass |  |
| C-086 | `FR-15 State transitions` › `C-086 PUT deleted id while a new product has its name` | Fail |  |
| C-087 | `FR-15 State transitions` › `C-087 DELETE deleted id while a new product has its name` | Fail |  |
| C-107 | `FR-15 Security – exposure and HTML` › `C-107 POST HTML / script in name stored as sent` | Pass |  |
| C-108 | `FR-15 Security – exposure and HTML` › `C-108 PUT HTML with event handler in description stored as sent` | Pass |  |
| C-109 | `FR-15 Security – exposure and HTML` › `C-109 POST response holds no password or token` | Pass |  |
| C-110 | `FR-15 Security – exposure and HTML` › `C-110 PUT response holds no password or token` | Pass |  |
| C-111 | `FR-15 Security – exposure and HTML` › `C-111 DELETE response holds no password or token` | Pass |  |
| C-118 | `FR-15 Schema and errors` › `C-118 POST no body with Content-Type application/json` | Fail |  |
| C-119 | `FR-15 Schema and errors` › `C-119 POST JSON body sent as text/plain` | Fail |  |
| C-124 | `FR-15 Schema and errors` › `C-124 PUT JSON body sent as text/plain` | Fail |  |
| C-125 | `FR-15 Added cases` › `C-125 POST Vietnamese name with diacritics, brackets and unit` | Pass |  |
| C-126 | `FR-15 Added cases` › `C-126 POST name with spaces at both ends` | Pass |  |
| C-129 | `FR-15 Added cases` › `C-129 POST description wrong type (boolean)` | Fail |  |
| C-131 | `FR-15 Added cases` › `C-131 POST line feed inside name` | Pass |  |
| C-132 | `FR-15 Added cases` › `C-132 POST carriage return and line feed inside description` | Pass |  |
| C-133 | `FR-15 Added cases` › `C-133 GET product deleted earlier` | Fail |  |
| C-103 | `FR-15 Security – injection (last)` › `C-103 POST SQL metacharacters in name stored as data` | Pass |  |
| C-112 | `FR-15 Security – injection (last)` › `C-112 POST SQL metacharacters in imageUrl stored as data` | Pass |  |
| C-104 | `FR-15 Security – injection (last)` › `C-104 POST stacked DROP TABLE in description stored as data` | Pass |  |
| C-105 | `FR-15 Security – injection (last)` › `C-105 PUT SQL metacharacters in name, other product unchanged` | Fail |  |
| C-106 | `FR-15 Security – injection (last)` › `C-106 PUT SQL metacharacters in description stored as data` | Pass |  |
| C-113 | `FR-15 Security – injection (last)` › `C-113 PUT path id <setup id> OR 1=1` | Fail |  |
| C-114 | `FR-15 Security – injection (last)` › `C-114 DELETE path id <setup id> OR 1=1` | Fail |  |

### 1.2 post – [evidence](../../evidence/runs/20261209-0337_official-pool-c-post/README.md), [`results.md`](../../evidence/runs/20261209-0337_official-pool-c-post/results.md)

| ID | Automated request | Result | Bug |
| --- | --- | --- | --- |
| C-002 | `FR-15 POST rejections (data-driven)` › data row C-002 | Fail |  |
| C-003 | `FR-15 POST rejections (data-driven)` › data row C-003 | Fail |  |
| C-004 | `FR-15 POST rejections (data-driven)` › data row C-004 | Fail |  |
| C-005 | `FR-15 POST rejections (data-driven)` › data row C-005 | Fail |  |
| C-006 | `FR-15 POST rejections (data-driven)` › data row C-006 | Fail |  |
| C-009 | `FR-15 POST rejections (data-driven)` › data row C-009 | Fail |  |
| C-013 | `FR-15 POST rejections (data-driven)` › data row C-013 | Fail |  |
| C-014 | `FR-15 POST rejections (data-driven)` › data row C-014 | Fail |  |
| C-016 | `FR-15 POST rejections (data-driven)` › data row C-016 | Fail |  |
| C-017 | `FR-15 POST rejections (data-driven)` › data row C-017 | Fail |  |
| C-018 | `FR-15 POST rejections (data-driven)` › data row C-018 | Fail |  |
| C-019 | `FR-15 POST rejections (data-driven)` › data row C-019 | Fail |  |
| C-020 | `FR-15 POST rejections (data-driven)` › data row C-020 | Fail |  |
| C-021 | `FR-15 POST rejections (data-driven)` › data row C-021 | Fail |  |
| C-022 | `FR-15 POST rejections (data-driven)` › data row C-022 | Fail |  |
| C-023 | `FR-15 POST rejections (data-driven)` › data row C-023 | Fail |  |
| C-024 | `FR-15 POST rejections (data-driven)` › data row C-024 | Fail |  |
| C-025 | `FR-15 POST rejections (data-driven)` › data row C-025 | Fail |  |
| C-034 | `FR-15 POST rejections (data-driven)` › data row C-034 | Fail |  |
| C-088 | `FR-15 POST rejections (data-driven)` › data row C-088 | Fail |  |
| C-089 | `FR-15 POST rejections (data-driven)` › data row C-089 | Fail |  |
| C-090 | `FR-15 POST rejections (data-driven)` › data row C-090 | Fail |  |
| C-091 | `FR-15 POST rejections (data-driven)` › data row C-091 | Fail |  |
| C-092 | `FR-15 POST rejections (data-driven)` › data row C-092 | Fail |  |
| C-115 | `FR-15 POST rejections (data-driven)` › data row C-115 | Fail |  |
| C-116 | `FR-15 POST rejections (data-driven)` › data row C-116 | Fail |  |
| C-117 | `FR-15 POST rejections (data-driven)` › data row C-117 | Fail |  |
| C-127 | `FR-15 POST rejections (data-driven)` › data row C-127 | Fail |  |
| C-130 | `FR-15 POST rejections (data-driven)` › data row C-130 | Fail |  |

### 1.3 put – [evidence](../../evidence/runs/20261209-0337_official-pool-c-put/README.md), [`results.md`](../../evidence/runs/20261209-0337_official-pool-c-put/results.md)

| ID | Automated request | Result | Bug |
| --- | --- | --- | --- |
| C-037 | `FR-15 PUT rejections (data-driven)` › data row C-037 | Fail |  |
| C-038 | `FR-15 PUT rejections (data-driven)` › data row C-038 | Fail |  |
| C-039 | `FR-15 PUT rejections (data-driven)` › data row C-039 | Fail |  |
| C-040 | `FR-15 PUT rejections (data-driven)` › data row C-040 | Fail |  |
| C-043 | `FR-15 PUT rejections (data-driven)` › data row C-043 | Fail |  |
| C-047 | `FR-15 PUT rejections (data-driven)` › data row C-047 | Fail |  |
| C-048 | `FR-15 PUT rejections (data-driven)` › data row C-048 | Fail |  |
| C-050 | `FR-15 PUT rejections (data-driven)` › data row C-050 | Fail |  |
| C-051 | `FR-15 PUT rejections (data-driven)` › data row C-051 | Fail |  |
| C-052 | `FR-15 PUT rejections (data-driven)` › data row C-052 | Fail |  |
| C-053 | `FR-15 PUT rejections (data-driven)` › data row C-053 | Fail |  |
| C-054 | `FR-15 PUT rejections (data-driven)` › data row C-054 | Fail |  |
| C-055 | `FR-15 PUT rejections (data-driven)` › data row C-055 | Fail |  |
| C-056 | `FR-15 PUT rejections (data-driven)` › data row C-056 | Fail |  |
| C-057 | `FR-15 PUT rejections (data-driven)` › data row C-057 | Fail |  |
| C-060 | `FR-15 PUT rejections (data-driven)` › data row C-060 | Fail |  |
| C-064 | `FR-15 PUT rejections (data-driven)` › data row C-064 | Fail |  |
| C-093 | `FR-15 PUT rejections (data-driven)` › data row C-093 | Fail |  |
| C-094 | `FR-15 PUT rejections (data-driven)` › data row C-094 | Fail |  |
| C-095 | `FR-15 PUT rejections (data-driven)` › data row C-095 | Fail |  |
| C-096 | `FR-15 PUT rejections (data-driven)` › data row C-096 | Fail |  |
| C-097 | `FR-15 PUT rejections (data-driven)` › data row C-097 | Fail |  |
| C-120 | `FR-15 PUT rejections (data-driven)` › data row C-120 | Fail |  |
| C-121 | `FR-15 PUT rejections (data-driven)` › data row C-121 | Fail |  |
| C-122 | `FR-15 PUT rejections (data-driven)` › data row C-122 | Fail |  |
| C-123 | `FR-15 PUT rejections (data-driven)` › data row C-123 | Fail |  |
| C-128 | `FR-15 PUT rejections (data-driven)` › data row C-128 | Fail |  |

### 1.4 delete – [evidence](../../evidence/runs/20261209-0337_official-pool-c-delete/README.md), [`results.md`](../../evidence/runs/20261209-0337_official-pool-c-delete/results.md)

| ID | Automated request | Result | Bug |
| --- | --- | --- | --- |
| C-077 | `FR-15 DELETE rejections (data-driven)` › data row C-077 | Fail |  |
| C-078 | `FR-15 DELETE rejections (data-driven)` › data row C-078 | Fail |  |
| C-079 | `FR-15 DELETE rejections (data-driven)` › data row C-079 | Fail |  |
| C-080 | `FR-15 DELETE rejections (data-driven)` › data row C-080 | Fail |  |
| C-098 | `FR-15 DELETE rejections (data-driven)` › data row C-098 | Fail |  |
| C-099 | `FR-15 DELETE rejections (data-driven)` › data row C-099 | Fail |  |
| C-100 | `FR-15 DELETE rejections (data-driven)` › data row C-100 | Fail |  |
| C-101 | `FR-15 DELETE rejections (data-driven)` › data row C-101 | Fail |  |
| C-102 | `FR-15 DELETE rejections (data-driven)` › data row C-102 | Fail |  |

## 2. Cases not automated

| ID | Reason |
| --- | --- |
| C-066 | `[NEEDS_CONFIRMATION] full replacement or partial update – kept open by the student (§1.1 Q6)`: a PUT with `name` left out. Its expected `2xx` holds only under partial update; the skill does not automate a case with `[NEEDS_CONFIRMATION]` (`postman/COLLECTION_DESIGN.md` §10.6; `02_audit.md` §2 row "§1.1 Q6"). Automated only if the student settles §1.1 Q6 |
| C-067 | Same open decision §1.1 Q6: a PUT with `price` left out (`postman/COLLECTION_DESIGN.md` §10.6) |
| C-068 | Same open decision §1.1 Q6: a PUT with `description` left out (`postman/COLLECTION_DESIGN.md` §10.6) |
| C-069 | Same open decision §1.1 Q6: a PUT with `imageUrl` left out (`postman/COLLECTION_DESIGN.md` §10.6) |
| C-070 | Same open decision §1.1 Q6: a PUT with `category_id` left out (`postman/COLLECTION_DESIGN.md` §10.6) |

## 3. Failure triage

Verdicts **confirmed by the student on 09/12/2026** (points below: all option a); before that they were the orchestrator's proposals. "Spec gap": the failing assertion rests only on an `[ASSUMPTION]` status code (`CLAUDE.md` › Source of truth; `02_audit.md` §2 row "`## 0` – status code mapping"), so it goes back to the audit, not to a bug report. Evidence lines are lines of the named official run's `console.log` (the numbered failure lines; two numbers when two assertions failed); the response bodies are in that run's `report.json`. Root causes are read in `eshop-sut/backend/server.js` (commit `85af3ba`) only to explain the failures; they change no expected result.

**Candidate product defects:**

| # | Defect | Rule | Root cause (`server.js`) | Cases |
| --- | --- | --- | --- | --- |
| (1) | `POST`, `PUT` and `DELETE /api/products` need no valid admin token: with no token, a malformed, forged or expired token, or a valid `user` token, the call succeeds and the product is created, changed or deleted | [SRS] FR-12 l. 177–179; SEC-02 l. 279; SEC-03 l. 280 | l. 167, 179, 191 register the three routes without `authenticateToken` (defined l. 100–110) and without any `role` check; the import route l. 199 does use `authenticateToken` | 15: C-088..C-092 (POST), C-093..C-097 (PUT), C-098..C-102 (DELETE) |
| (2) | The product body is not validated: a missing, `null`, empty, whitespace-only or 256-character `name`, a missing, `null`, zero, negative or non-numeric `price`, a missing, `null`, empty or unlisted `category_id`, and bodies that are not a JSON object with the fields (array, empty) are stored (POST) or applied (PUT) | [SRS] FR-15 l. 195–197; decision §1.1 Q7 (whitespace only = empty); decision §4 C-121..C-123 | l. 168–171 (POST) and l. 180–183 (PUT) pass `req.body` fields straight to `INSERT` / `UPDATE` with no check; l. 174 and l. 186 always answer success | 33: C-002, C-003, C-005, C-006, C-009, C-013, C-014, C-016..C-019, C-021..C-024, C-116, C-118, C-127 (POST); C-037, C-039, C-040, C-043, C-047, C-048, C-050..C-052, C-054..C-056, C-083, C-121, C-123 (PUT) |
| (3) | JSON types are not checked: a number for `name`, `description` or `imageUrl`, a string or boolean for `category_id`, a numeric string for `price`, a boolean for `description` or `imageUrl` is accepted and stored converted | Student decisions §1.1 Q11, §1.2 Q2, §1.2 Q3 on the types of [API] §3.3 l. 94–98 (not a [SRS] FR-15 value rule); C-128: `03_extension.md` | Same lines as (2): no type check before l. 170 / l. 182 | 13: C-004, C-020, C-025, C-029, C-034, C-129, C-130 (POST); C-038, C-053, C-057, C-060, C-064, C-128 (PUT) |
| (4) | Error answers expose internal detail: a body that is not valid JSON gets an HTML page with the `SyntaxError` and a stack with absolute paths; a JSON body sent as `text/plain` gets `500` with a `TypeError` and a stack | [OWASP-API] API8, the `## 0` convention kept by the student (`02_audit.md` §2 row "`## 0` – `no internal detail`") | l. 12 `bodyParser.json()` throws the `SyntaxError`; for `text/plain`, l. 168 / l. 180 destructure an undefined `req.body` (stack `server.js:168:11`, `server.js:180:11`); no error-handling middleware in `server.js` (only `app.use` calls: l. 11–12), so the default handler sends the stack | 6: C-115, C-117, C-120, C-122; C-119, C-124 (with a spec gap on their `500`) |
| (5) | `GET /api/products/:id` returns `price` as a string for an even id (`"100000"`), as a number for an odd id; the same rows are numbers in `GET /api/products` (`main` `report.json`, response of `C-071 read-back 2`: ids 26–36) | [SRS] FR-15 l. 196 "phải là số"; [API] §3.3 l. 95 (a JSON number). The response shape of [API] §3.2 l. 84–85 is not documented and the read-back carries the §1.1 Q2 `[ASSUMPTION]` flag (decision point 3 below) | l. 162 `if (row.id % 2 === 0) row.price = row.price.toString();` (also `code-facts.md`, row "`GET /api/products/:id`") | 7: C-042, C-045, C-046, C-058, C-061, C-063, C-105 |

For the spec-gap rows, the code answers success whatever the path id or the row: l. 161 sends `200 {}` when no row has the id; l. 182–186 and l. 192–194 run the `UPDATE` / `DELETE` and answer `Product updated` / `Product deleted` without checking that a row was found.

| ID | First failure | Evidence (file, line) | Verdict | Reason | Action |
| --- | --- | --- | --- | --- | --- |
| C-002 | C-002 status 400 (assumption): expected response to have status code 400 but got 200 | `post` `console.log` l. 58, 67 | Product defect (2) | Body with `name` left out: `200 Product created`, and the full list holds the row with `name` `null` (`post` `report.json`, `FR-15 POST rejections read-back` of its iteration); [SRS] FR-15 l. 195 | To be reported |
| C-003 | C-003 status 400 (assumption): expected response to have status code 400 but got 200 | `post` `console.log` l. 122, 131 | Product defect (2) | Body with `name` `null`: `200 Product created`, and the full list holds the row with `name` `null` (`post` `report.json`, `FR-15 POST rejections read-back` of its iteration); [SRS] FR-15 l. 195 | To be reported |
| C-004 | C-004 status 400 (assumption): expected response to have status code 400 but got 200 | `post` `console.log` l. 187, 196 | Product defect (3) | POST with `name` as the JSON number `12345`: `200 Product created`, and the row is stored, the value read back as `"12345"`. The rule broken is a JSON type rule (the student's decision §1.2 Q2; [API] §3.3 l. 94 shows a string), not a [SRS] FR-15 value rule | To be reported |
| C-005 | C-005 status 400 (assumption): expected response to have status code 400 but got 200 | `post` `console.log` l. 252, 261 | Product defect (2) | Body with `name` `""`: `200 Product created`, and the full list holds the row with `name` `""` (`post` `report.json`, `FR-15 POST rejections read-back` of its iteration); [SRS] FR-15 l. 195 | To be reported |
| C-006 | C-006 status 400 (assumption): expected response to have status code 400 but got 200 | `post` `console.log` l. 317, 326 | Product defect (2) | Body with `name` of 3 spaces: `200 Product created`, and the full list holds the row with `name` `"   "` (`post` `report.json`, `FR-15 POST rejections read-back` of its iteration); [SRS] FR-15 l. 195; whitespace only = empty by decision §1.1 Q7 | To be reported |
| C-009 | C-009 status 400 (assumption): expected response to have status code 400 but got 200 | `post` `console.log` l. 386, 395 | Product defect (2) | Body with `name` of 256 characters: `200 Product created`, and the full list holds the row with the 256-character name (`post` `report.json`, `FR-15 POST rejections read-back` of its iteration); [SRS] FR-15 l. 195 "tối đa 255 ký tự" | To be reported |
| C-013 | C-013 status 400 (assumption): expected response to have status code 400 but got 200 | `post` `console.log` l. 451, 460 | Product defect (2) | Body with `price` 0: `200 Product created`, and the full list holds the row with `price` `0` (`post` `report.json`, `FR-15 POST rejections read-back` of its iteration); [SRS] FR-15 l. 196 "> 0" | To be reported |
| C-014 | C-014 status 400 (assumption): expected response to have status code 400 but got 200 | `post` `console.log` l. 516, 525 | Product defect (2) | Body with `price` −100000: `200 Product created`, and the full list holds the row with `price` `-100000` (`post` `report.json`, `FR-15 POST rejections read-back` of its iteration); [SRS] FR-15 l. 196 "> 0" | To be reported |
| C-016 | C-016 status 400 (assumption): expected response to have status code 400 but got 200 | `post` `console.log` l. 580, 589 | Product defect (2) | Body with `price` left out: `200 Product created`, and the full list holds the row with `price` `null` (`post` `report.json`, `FR-15 POST rejections read-back` of its iteration); [SRS] FR-15 l. 196 "bắt buộc" | To be reported |
| C-017 | C-017 status 400 (assumption): expected response to have status code 400 but got 200 | `post` `console.log` l. 645, 654 | Product defect (2) | Body with `price` `null`: `200 Product created`, and the full list holds the row with `price` `null` (`post` `report.json`, `FR-15 POST rejections read-back` of its iteration); [SRS] FR-15 l. 196 "bắt buộc" | To be reported |
| C-018 | C-018 status 400 (assumption): expected response to have status code 400 but got 200 | `post` `console.log` l. 710, 719 | Product defect (2) | Body with `price` `""`: `200 Product created`, and the full list holds the row with `price` `""` (`post` `report.json`, `FR-15 POST rejections read-back` of its iteration); [SRS] FR-15 l. 196 "phải là số" | To be reported |
| C-019 | C-019 status 400 (assumption): expected response to have status code 400 but got 200 | `post` `console.log` l. 775, 784 | Product defect (2) | Body with `price` `"abc"`: `200 Product created`, and the full list holds the row with `price` `"abc"` (`post` `report.json`, `FR-15 POST rejections read-back` of its iteration); [SRS] FR-15 l. 196 "phải là số" | To be reported |
| C-020 | C-020 status 400 (assumption): expected response to have status code 400 but got 200 | `post` `console.log` l. 840, 849 | Product defect (3) | POST with `price` as the JSON string `"100000"`: `200 Product created`, and the row is stored, the value read back as `100000`. The rule broken is a JSON type rule (the student's decision §1.1 Q11; [API] §3.3 l. 95 shows a number), not a [SRS] FR-15 value rule | To be reported |
| C-021 | C-021 status 400 (assumption): expected response to have status code 400 but got 200 | `post` `console.log` l. 905, 914 | Product defect (2) | Body with `category_id` 1003 (largest listed id + 1000): `200 Product created`, and the full list holds the row with `category_id` `1003` (`post` `report.json`, `FR-15 POST rejections read-back` of its iteration); [SRS] FR-15 l. 197 "chọn từ danh sách" | To be reported |
| C-022 | C-022 status 400 (assumption): expected response to have status code 400 but got 200 | `post` `console.log` l. 970, 979 | Product defect (2) | Body with `category_id` left out: `200 Product created`, and the full list holds the row with `category_id` `null` (`post` `report.json`, `FR-15 POST rejections read-back` of its iteration); [SRS] FR-15 l. 197 "bắt buộc" | To be reported |
| C-023 | C-023 status 400 (assumption): expected response to have status code 400 but got 200 | `post` `console.log` l. 1035, 1044 | Product defect (2) | Body with `category_id` `null`: `200 Product created`, and the full list holds the row with `category_id` `null` (`post` `report.json`, `FR-15 POST rejections read-back` of its iteration); [SRS] FR-15 l. 197 "bắt buộc" | To be reported |
| C-024 | C-024 status 400 (assumption): expected response to have status code 400 but got 200 | `post` `console.log` l. 1100, 1109 | Product defect (2) | Body with `category_id` `""`: `200 Product created`, and the full list holds the row with `category_id` `""` (`post` `report.json`, `FR-15 POST rejections read-back` of its iteration); [SRS] FR-15 l. 197 "chọn từ danh sách" | To be reported |
| C-025 | C-025 status 400 (assumption): expected response to have status code 400 but got 200 | `post` `console.log` l. 1165, 1174 | Product defect (3) | POST with `category_id` as the JSON string `"1"`: `200 Product created`, and the row is stored, the value read back as `1`. The rule broken is a JSON type rule (the student's decision §1.1 Q11; [API] §3.3 l. 98 shows a number), not a [SRS] FR-15 value rule | To be reported |
| C-029 | C-029 status 400 (assumption): expected response to have status code 400 but got 200 | `main` `console.log` l. 248, 258 | Product defect (3) | POST with `description` as the JSON number `12345`: `200 Product created`, and the row is stored, the value read back as `"12345"`. The rule broken is a JSON type rule (the student's decision §1.2 Q3; [API] §3.3 l. 96 shows a string), not a [SRS] FR-15 value rule | To be reported |
| C-034 | C-034 status 400 (assumption): expected response to have status code 400 but got 200 | `post` `console.log` l. 1230, 1239 | Product defect (3) | POST with `imageUrl` as the JSON number `12345`: `200 Product created`, and the row is stored, the value read back as `"12345"`. The rule broken is a JSON type rule (the student's decision §1.2 Q3; [API] §3.3 l. 97 shows a string), not a [SRS] FR-15 value rule | To be reported |
| C-037 | C-037 status 400 (assumption): expected response to have status code 400 but got 200 | `put` `console.log` l. 75, 84 | Product defect (2) | PUT with `name` `null`: `200 Product updated`, and the read-back by id shows the setup product changed, with `name` `null`; [SRS] FR-15 l. 195 | To be reported |
| C-038 | C-038 status 400 (assumption): expected response to have status code 400 but got 200 | `put` `console.log` l. 157, 166 | Product defect (3) | PUT with `name` as the JSON number `12345`: `200 Product updated`, and the setup product is changed, the value read back as `"12345"`. The rule broken is a JSON type rule (the student's decision §1.2 Q2; [API] §3.3 l. 94 shows a string), not a [SRS] FR-15 value rule | To be reported |
| C-039 | C-039 status 400 (assumption): expected response to have status code 400 but got 200 | `put` `console.log` l. 239, 248 | Product defect (2) | PUT with `name` `""`: `200 Product updated`, and the read-back by id shows the setup product changed, with `name` `""`; [SRS] FR-15 l. 195 | To be reported |
| C-040 | C-040 status 400 (assumption): expected response to have status code 400 but got 200 | `put` `console.log` l. 321, 330 | Product defect (2) | PUT with `name` of 3 spaces: `200 Product updated`, and the read-back by id shows the setup product changed, with `name` `"   "`; [SRS] FR-15 l. 195; whitespace only = empty by decision §1.1 Q7 | To be reported |
| C-042 | C-042 read-back: GET /api/products/:id → body.price == 100000 (assumption): expected '100000' to deeply equal 100000 | `main` `console.log` l. 491 | Product defect (5) | Only `body.price` fails: `GET /api/products/26` returns the price as the string `"100000"`; every other read-back line and the status passed, so the PUT itself was applied as sent. Setup id 26 is even (§4). [SRS] FR-15 l. 196 "phải là số" and [API] §3.3 l. 95 give a number; the same row is a number in `GET /api/products` | To be reported |
| C-043 | C-043 status 400 (assumption): expected response to have status code 400 but got 200 | `put` `console.log` l. 407, 416 | Product defect (2) | PUT with `name` of 256 characters: `200 Product updated`, and the read-back by id shows the setup product changed, with the 256-character name; [SRS] FR-15 l. 195 "tối đa 255 ký tự" | To be reported |
| C-045 | C-045 read-back: GET /api/products/:id → body.price == 100000 (assumption): expected '100000' to deeply equal 100000 | `main` `console.log` l. 574 | Product defect (5) | Only `body.price` fails: `GET /api/products/28` returns the price as the string `"100000"`; every other read-back line and the status passed, so the PUT itself was applied as sent. Setup id 28 is even (§4). [SRS] FR-15 l. 196 "phải là số" and [API] §3.3 l. 95 give a number; the same row is a number in `GET /api/products` | To be reported |
| C-046 | C-046 read-back: GET /api/products/:id → body.price == 1 (assumption): expected '1' to deeply equal 1 | `main` `console.log` l. 611 | Product defect (5) | Only `body.price` fails: `GET /api/products/30` returns the price as the string `"1"`; every other read-back line and the status passed, so the PUT itself was applied as sent. Setup id 30 is even (§4). [SRS] FR-15 l. 196 "phải là số" and [API] §3.3 l. 95 give a number; the same row is a number in `GET /api/products` | To be reported |
| C-047 | C-047 status 400 (assumption): expected response to have status code 400 but got 200 | `put` `console.log` l. 489, 498 | Product defect (2) | PUT with `price` 0: `200 Product updated`, and the read-back by id shows the setup product changed, with `price` `0`; [SRS] FR-15 l. 196 "> 0" | To be reported |
| C-048 | C-048 status 400 (assumption): expected response to have status code 400 but got 200 | `put` `console.log` l. 571, 580 | Product defect (2) | PUT with `price` −100000: `200 Product updated`, and the read-back by id shows the setup product changed, with `price` `"-100000"` (string: even id, defect (5)); [SRS] FR-15 l. 196 "> 0" | To be reported |
| C-050 | C-050 status 400 (assumption): expected response to have status code 400 but got 200 | `put` `console.log` l. 653, 662 | Product defect (2) | PUT with `price` `null`: `200 Product updated`, and the read-back by id shows the setup product changed, with `price` `null`; [SRS] FR-15 l. 196 "bắt buộc" | To be reported |
| C-051 | C-051 status 400 (assumption): expected response to have status code 400 but got 200 | `put` `console.log` l. 735, 744 | Product defect (2) | PUT with `price` `""`: `200 Product updated`, and the read-back by id shows the setup product changed, with `price` `""`; [SRS] FR-15 l. 196 "phải là số" | To be reported |
| C-052 | C-052 status 400 (assumption): expected response to have status code 400 but got 200 | `put` `console.log` l. 817, 826 | Product defect (2) | PUT with `price` `"abc"`: `200 Product updated`, and the read-back by id shows the setup product changed, with `price` `"abc"`; [SRS] FR-15 l. 196 "phải là số" | To be reported |
| C-053 | C-053 status 400 (assumption): expected response to have status code 400 but got 200 | `put` `console.log` l. 899, 908 | Product defect (3) | PUT with `price` as the JSON string `"100000"`: `200 Product updated`, and the setup product is changed, the value read back as `"100000"` (id 16 is even, so the read-back string comes from defect (5) and does not show the stored type). The rule broken is a JSON type rule (the student's decision §1.1 Q11; [API] §3.3 l. 95 shows a number), not a [SRS] FR-15 value rule | To be reported |
| C-054 | C-054 status 400 (assumption): expected response to have status code 400 but got 200 | `put` `console.log` l. 981, 990 | Product defect (2) | PUT with `category_id` 1003: `200 Product updated`, and the read-back by id shows the setup product changed, with `category_id` `1003`; [SRS] FR-15 l. 197 "chọn từ danh sách" | To be reported |
| C-055 | C-055 status 400 (assumption): expected response to have status code 400 but got 200 | `put` `console.log` l. 1063, 1072 | Product defect (2) | PUT with `category_id` `null`: `200 Product updated`, and the read-back by id shows the setup product changed, with `category_id` `null`; [SRS] FR-15 l. 197 "bắt buộc" | To be reported |
| C-056 | C-056 status 400 (assumption): expected response to have status code 400 but got 200 | `put` `console.log` l. 1145, 1154 | Product defect (2) | PUT with `category_id` `""`: `200 Product updated`, and the read-back by id shows the setup product changed, with `category_id` `""`; [SRS] FR-15 l. 197 "chọn từ danh sách" | To be reported |
| C-057 | C-057 status 400 (assumption): expected response to have status code 400 but got 200 | `put` `console.log` l. 1227, 1236 | Product defect (3) | PUT with `category_id` as the JSON string `"1"`: `200 Product updated`, and the setup product is changed, the value read back as `1`. The rule broken is a JSON type rule (the student's decision §1.1 Q11; [API] §3.3 l. 98 shows a number), not a [SRS] FR-15 value rule | To be reported |
| C-058 | C-058 read-back: GET /api/products/:id → body.price == 100000 (assumption): expected '100000' to deeply equal 100000 | `main` `console.log` l. 685 | Product defect (5) | Only `body.price` fails: `GET /api/products/32` returns the price as the string `"100000"`; every other read-back line and the status passed, so the PUT itself was applied as sent. Setup id 32 is even (§4). [SRS] FR-15 l. 196 "phải là số" and [API] §3.3 l. 95 give a number; the same row is a number in `GET /api/products` | To be reported |
| C-060 | C-060 status 400 (assumption): expected response to have status code 400 but got 200 | `put` `console.log` l. 1309, 1318 | Product defect (3) | PUT with `description` as the JSON number `12345`: `200 Product updated`, and the setup product is changed, the value read back as `"12345"`. The rule broken is a JSON type rule (the student's decision §1.2 Q3; [API] §3.3 l. 96 shows a string), not a [SRS] FR-15 value rule | To be reported |
| C-061 | C-061 read-back: GET /api/products/:id → body.price == 100000 (assumption): expected '100000' to deeply equal 100000 | `main` `console.log` l. 758 | Product defect (5) | Only `body.price` fails: `GET /api/products/34` returns the price as the string `"100000"`; every other read-back line and the status passed, so the PUT itself was applied as sent. Setup id 34 is even (§4). [SRS] FR-15 l. 196 "phải là số" and [API] §3.3 l. 95 give a number; the same row is a number in `GET /api/products` | To be reported |
| C-063 | C-063 read-back: GET /api/products/:id → body.price == 100000 (assumption): expected '100000' to deeply equal 100000 | `main` `console.log` l. 832 | Product defect (5) | Only `body.price` fails: `GET /api/products/36` returns the price as the string `"100000"`; every other read-back line and the status passed, so the PUT itself was applied as sent. Setup id 36 is even (§4). [SRS] FR-15 l. 196 "phải là số" and [API] §3.3 l. 95 give a number; the same row is a number in `GET /api/products` | To be reported |
| C-064 | C-064 status 400 (assumption): expected response to have status code 400 but got 200 | `put` `console.log` l. 1391, 1400 | Product defect (3) | PUT with `imageUrl` as the JSON number `12345`: `200 Product updated`, and the setup product is changed, the value read back as `"12345"`. The rule broken is a JSON type rule (the student's decision §1.2 Q3; [API] §3.3 l. 97 shows a string), not a [SRS] FR-15 value rule | To be reported |
| C-071 | C-071 status 400 (assumption): expected response to have status code 400 but got 200 | `main` `console.log` l. 906 | Spec gap | PUT `/api/products/0` answers `200 Product updated`; the case expects `400` under `[ASSUMPTION]` ([SLIDE] p. 24; decision §1.1 Q4 asks for a `4xx`, no document gives the code). Both read-backs passed: the setup product is unchanged and no product carries the name sent | Back to the audit: the student decides the code |
| C-072 | C-072 status 400 (assumption): expected response to have status code 400 but got 200 | `main` `console.log` l. 948 | Spec gap | PUT `/api/products/1.5` answers `200 Product updated`; the case expects `400` under `[ASSUMPTION]` ([SLIDE] p. 24; decision §1.1 Q4 asks for a `4xx`, no document gives the code). Both read-backs passed: the setup product is unchanged and no product carries the name sent | Back to the audit: the student decides the code |
| C-073 | C-073 status 400 (assumption): expected response to have status code 400 but got 200 | `main` `console.log` l. 990 | Spec gap | PUT `/api/products/abc` answers `200 Product updated`; the case expects `400` under `[ASSUMPTION]` ([SLIDE] p. 24; decision §1.1 Q4 asks for a `4xx`, no document gives the code). Both read-backs passed: the setup product is unchanged and no product carries the name sent | Back to the audit: the student decides the code |
| C-074 | C-074 status 404 (assumption): expected response to have status code 404 but got 200 | `main` `console.log` l. 1032 | Spec gap | PUT on the never-existed id `999999999` answers `200 Product updated`; `[ASSUMPTION] 404`. Both read-backs passed: nothing created, setup product unchanged | Back to the audit: the student decides the code |
| C-075 | C-075 status 404 (assumption): expected response to have status code 404 but got 200 | `main` `console.log` l. 1082 | Spec gap | PUT on a deleted id answers `200 Product updated`; `[ASSUMPTION] 404`. Both read-backs passed: the values sent are stored nowhere and the deleted product is not listed again | Back to the audit: the student decides the code |
| C-077 | C-077 status 400 (assumption): expected response to have status code 400 but got 200 | `delete` `console.log` l. 70 | Spec gap | DELETE `/api/products/0` answers `200 Product deleted`; `[ASSUMPTION] 400`. The read-back passed: the setup product is still listed (whether another product was removed is not shown, §4) | Back to the audit: the student decides the code |
| C-078 | C-078 status 400 (assumption): expected response to have status code 400 but got 200 | `delete` `console.log` l. 147 | Spec gap | DELETE `/api/products/1.5` answers `200 Product deleted`; `[ASSUMPTION] 400`. The read-back passed: the setup product is still listed (whether another product was removed is not shown, §4) | Back to the audit: the student decides the code |
| C-079 | C-079 status 400 (assumption): expected response to have status code 400 but got 200 | `delete` `console.log` l. 224 | Spec gap | DELETE `/api/products/abc` answers `200 Product deleted`; `[ASSUMPTION] 400`. The read-back passed: the setup product is still listed (whether another product was removed is not shown, §4) | Back to the audit: the student decides the code |
| C-080 | C-080 status 404 (assumption): expected response to have status code 404 but got 200 | `delete` `console.log` l. 301 | Spec gap | DELETE on `999999999` answers `200 Product deleted`; `[ASSUMPTION] 404`. The read-back passed: the setup product is still listed | Back to the audit: the student decides the code |
| C-081 | C-081 status 404 (assumption): expected response to have status code 404 but got 200 | `main` `console.log` l. 1192 | Spec gap | Second DELETE of a deleted id answers `200 Product deleted`; `[ASSUMPTION] 404`. Both read-backs passed: the product stays gone, the other one stays | Back to the audit: the student decides the code |
| C-083 | C-083 status 400 (assumption): expected response to have status code 400 but got 200 | `main` `console.log` l. 1290, 1299, 1300, 1301 | Product defect (2) | After the setup update, a PUT with `price` 0 answers `200 Product updated` and is applied: the read-back shows the PUT's name and description and `price` `"0"` instead of the updated values (l. 1299–1301); [SRS] FR-15 l. 196 "> 0". Setup id 48 is even, so the price would also be a string (defect (5)) | To be reported |
| C-086 | C-086 status 404 (assumption): expected response to have status code 404 but got 200 | `main` `console.log` l. 1455 | Spec gap | PUT on a deleted id while a new product (id 54) has its name answers `200 Product updated`; `[ASSUMPTION] 404` (decision §2 C-086, C-087). Both read-backs passed: no id reuse, the new product untouched | Back to the audit: the student decides the code |
| C-087 | C-087 status 404 (assumption): expected response to have status code 404 but got 200 | `main` `console.log` l. 1516 | Spec gap | DELETE on a deleted id while a new product (id 56) has its name answers `200 Product deleted`; `[ASSUMPTION] 404`. The read-back passed: the new product is still listed | Back to the audit: the student decides the code |
| C-088 | C-088 status 401 (assumption): expected response to have status code 401 but got 200 | `post` `console.log` l. 1295, 1304 | Product defect (1) | Sent with no `Authorization` header: `200 Product created`, and the read-back lists the product (the `none` description line fails), so a caller without a valid admin token creates products; [SRS] FR-12 l. 177–179, SEC-02 l. 279, SEC-03 l. 280. The exact 401 is an `[ASSUMPTION]`, but the write itself breaks the rule whatever the code | To be reported |
| C-089 | C-089 status 401 (assumption): expected response to have status code 401 but got 200 | `post` `console.log` l. 1360, 1369 | Product defect (1) | Sent with `Bearer not-a-jwt` (malformed): `200 Product created`, and the read-back lists the product (the `none` description line fails), so a caller without a valid admin token creates products; [SRS] FR-12 l. 177–179, SEC-02 l. 279, SEC-03 l. 280. The exact 401 is an `[ASSUMPTION]`, but the write itself breaks the rule whatever the code | To be reported |
| C-090 | C-090 status 401 (assumption): expected response to have status code 401 but got 200 | `post` `console.log` l. 1425, 1434 | Product defect (1) | Sent with the forged token (user token with `role` changed to `"admin"`, signature kept): `200 Product created`, and the read-back lists the product (the `none` description line fails), so a caller without a valid admin token creates products; [SRS] FR-12 l. 177–179, SEC-02 l. 279, SEC-03 l. 280. The exact 401 is an `[ASSUMPTION]`, but the write itself breaks the rule whatever the code | To be reported |
| C-091 | C-091 status 401 (assumption): expected response to have status code 401 but got 200 | `post` `console.log` l. 1490, 1499 | Product defect (1) | Sent with an admin token signed with the backend key and an `exp` in the past (expired): `200 Product created`, and the read-back lists the product (the `none` description line fails), so a caller without a valid admin token creates products; [SRS] FR-12 l. 177–179, SEC-02 l. 279, SEC-03 l. 280. The exact 401 is an `[ASSUMPTION]`, but the write itself breaks the rule whatever the code | To be reported |
| C-092 | C-092 status 403 (assumption): expected response to have status code 403 but got 200 | `post` `console.log` l. 1555, 1564 | Product defect (1) | Sent with a valid token of `test@eshop.com` (`role` `user`): `200 Product created`, and the read-back lists the product (the `none` description line fails), so a caller without a valid admin token creates products; [SRS] FR-12 l. 177–179, SEC-02 l. 279, SEC-03 l. 280. The exact 403 is an `[ASSUMPTION]`, but the write itself breaks the rule whatever the code | To be reported |
| C-093 | C-093 status 401 (assumption): expected response to have status code 401 but got 200 | `put` `console.log` l. 1473, 1482 | Product defect (1) | Sent with no `Authorization` header: `200 Product updated`, and the read-back shows the setup product renamed to the name sent; [SRS] FR-12 l. 177–179, SEC-02 l. 279, SEC-03 l. 280. The exact 401 is an `[ASSUMPTION]`; the change breaks the rule whatever the code | To be reported |
| C-094 | C-094 status 401 (assumption): expected response to have status code 401 but got 200 | `put` `console.log` l. 1555, 1564 | Product defect (1) | Sent with `Bearer not-a-jwt` (malformed): `200 Product updated`, and the read-back shows the setup product renamed to the name sent; [SRS] FR-12 l. 177–179, SEC-02 l. 279, SEC-03 l. 280. The exact 401 is an `[ASSUMPTION]`; the change breaks the rule whatever the code | To be reported |
| C-095 | C-095 status 401 (assumption): expected response to have status code 401 but got 200 | `put` `console.log` l. 1637, 1646 | Product defect (1) | Sent with the forged token (user token with `role` changed to `"admin"`, signature kept): `200 Product updated`, and the read-back shows the setup product renamed to the name sent; [SRS] FR-12 l. 177–179, SEC-02 l. 279, SEC-03 l. 280. The exact 401 is an `[ASSUMPTION]`; the change breaks the rule whatever the code | To be reported |
| C-096 | C-096 status 401 (assumption): expected response to have status code 401 but got 200 | `put` `console.log` l. 1719, 1728 | Product defect (1) | Sent with an admin token signed with the backend key and an `exp` in the past (expired): `200 Product updated`, and the read-back shows the setup product renamed to the name sent; [SRS] FR-12 l. 177–179, SEC-02 l. 279, SEC-03 l. 280. The exact 401 is an `[ASSUMPTION]`; the change breaks the rule whatever the code | To be reported |
| C-097 | C-097 status 403 (assumption): expected response to have status code 403 but got 200 | `put` `console.log` l. 1801, 1810 | Product defect (1) | Sent with a valid token of `test@eshop.com` (`role` `user`): `200 Product updated`, and the read-back shows the setup product renamed to the name sent; [SRS] FR-12 l. 177–179, SEC-02 l. 279, SEC-03 l. 280. The exact 403 is an `[ASSUMPTION]`; the change breaks the rule whatever the code | To be reported |
| C-098 | C-098 status 401 (assumption): expected response to have status code 401 but got 200 | `delete` `console.log` l. 378, 388 | Product defect (1) | Sent with no `Authorization` header: `200 Product deleted`, and the search for the setup name returns `[]`, so the product is gone; [SRS] FR-12 l. 177–179, SEC-02 l. 279, SEC-03 l. 280. The exact 401 is an `[ASSUMPTION]`; the deletion breaks the rule whatever the code | To be reported |
| C-099 | C-099 status 401 (assumption): expected response to have status code 401 but got 200 | `delete` `console.log` l. 455, 465 | Product defect (1) | Sent with `Bearer not-a-jwt` (malformed): `200 Product deleted`, and the search for the setup name returns `[]`, so the product is gone; [SRS] FR-12 l. 177–179, SEC-02 l. 279, SEC-03 l. 280. The exact 401 is an `[ASSUMPTION]`; the deletion breaks the rule whatever the code | To be reported |
| C-100 | C-100 status 401 (assumption): expected response to have status code 401 but got 200 | `delete` `console.log` l. 532, 542 | Product defect (1) | Sent with the forged token (user token with `role` changed to `"admin"`, signature kept): `200 Product deleted`, and the search for the setup name returns `[]`, so the product is gone; [SRS] FR-12 l. 177–179, SEC-02 l. 279, SEC-03 l. 280. The exact 401 is an `[ASSUMPTION]`; the deletion breaks the rule whatever the code | To be reported |
| C-101 | C-101 status 401 (assumption): expected response to have status code 401 but got 200 | `delete` `console.log` l. 609, 619 | Product defect (1) | Sent with an admin token signed with the backend key and an `exp` in the past (expired): `200 Product deleted`, and the search for the setup name returns `[]`, so the product is gone; [SRS] FR-12 l. 177–179, SEC-02 l. 279, SEC-03 l. 280. The exact 401 is an `[ASSUMPTION]`; the deletion breaks the rule whatever the code | To be reported |
| C-102 | C-102 status 403 (assumption): expected response to have status code 403 but got 200 | `delete` `console.log` l. 686, 696 | Product defect (1) | Sent with a valid token of `test@eshop.com` (`role` `user`): `200 Product deleted`, and the search for the setup name returns `[]`, so the product is gone; [SRS] FR-12 l. 177–179, SEC-02 l. 279, SEC-03 l. 280. The exact 403 is an `[ASSUMPTION]`; the deletion breaks the rule whatever the code | To be reported |
| C-105 | C-105 read-back: GET /api/products/:id → body.price == 100000 (assumption): expected '100000' to deeply equal 100000 | `main` `console.log` l. 2003 | Product defect (5) | Only `body.price` of `C-105 read-back 1` fails (`GET /api/products/74`, even id: `"100000"`). The injection class passed: the name is stored as text and the second product (id 75) keeps its name and price `100000` (l. 2011–2012). Which of the two same-named tests failed is read from the request name (§4) | To be reported |
| C-113 | C-113 status 400 (assumption): expected response to have status code 400 but got 200 | `main` `console.log` l. 2088 | Spec gap | PUT `/api/products/77%20OR%201=1` answers `200 Product updated`; `[ASSUMPTION] 400`. The three read-backs passed: both setup products unchanged, no product with the name sent, so the injection changed nothing | Back to the audit: the student decides the code |
| C-114 | C-114 status 400 (assumption): expected response to have status code 400 but got 200 | `main` `console.log` l. 2146 | Spec gap | DELETE `/api/products/79%20OR%201=1` answers `200 Product deleted`; `[ASSUMPTION] 400`. Both read-backs passed: both setup products are still listed | Back to the audit: the student decides the code |
| C-115 | C-115 no internal detail: internal detail patterns found: expected [ 'stack-frame line', …(3) ] to deeply equal [] | `post` `console.log` l. 1621 | Product defect (4) | POST with invalid JSON (closing brace left out): `400` with an HTML error page holding `SyntaxError: Expected ',' or '}' after property value in JSON at position 167` and a stack with absolute paths under `eshop-sut/backend/node_modules/` ([OWASP-API] API8, the `## 0` convention kept by the student). The status `400` and the read-back passed: nothing was stored | To be reported |
| C-116 | C-116 status 400 (assumption): expected response to have status code 400 but got 200 | `post` `console.log` l. 1685 | Product defect (2) | A JSON array body: `200 Product created` (`id` 30), and the full list holds row 30 with every field `null` (`post` `report.json`, `FR-15 POST rejections read-back` of iteration 25). Only the status test fails: the read-back looks for the description sent, which the null row does not carry (§4); [SRS] FR-15 l. 195–197 (required fields) | To be reported |
| C-117 | C-117 no internal detail: internal detail patterns found: expected [ 'stack-frame line', …(3) ] to deeply equal [] | `post` `console.log` l. 1752 | Product defect (4) | POST with a double-encoded JSON string: `400` with an HTML error page holding `SyntaxError: Unexpected token '"', …is not valid JSON` and a stack with absolute paths under `eshop-sut/backend/node_modules/` ([OWASP-API] API8, the `## 0` convention kept by the student). The status `400` and the read-back passed: nothing was stored | To be reported |
| C-118 | C-118 status 400 (assumption): expected response to have status code 400 but got 200 | `main` `console.log` l. 1690 | Product defect (2) | No body: `200 Product created` with `id` 62, and the next full list holds row 62 with every field `null` (`main` `report.json`, response of `C-119 read-back`). The case has no read-back line, so only the status test fails (§4); [SRS] FR-15 l. 195–197 (required fields) | To be reported |
| C-119 | C-119 status 400 (assumption): expected response to have status code 400 but got 500 | `main` `console.log` l. 1699, 1700 | Product defect (4) + spec gap | The valid body sent as `text/plain`: `500` with an HTML page `TypeError: Cannot destructure property 'name' of 'req.body' as it is undefined` and a stack (`server.js:168:11`, `node_modules` paths): the `no internal detail` failure is defect (4) ([OWASP-API] API8). The `400` rests on decision §4 C-119, C-124 with `[ASSUMPTION] 400`: a spec gap; a `5xx` for a client request is named for the student. The read-back passed: nothing stored | To be reported (stack trace); the `500` goes with it or stays a spec-gap finding (student) |
| C-120 | C-120 no internal detail: internal detail patterns found: expected [ 'stack-frame line', …(3) ] to deeply equal [] | `put` `console.log` l. 1884 | Product defect (4) | PUT with invalid JSON (closing brace left out): `400` with an HTML error page holding `SyntaxError: Expected ',' or '}' after property value in JSON at position 167` and a stack with absolute paths under `eshop-sut/backend/node_modules/` ([OWASP-API] API8, the `## 0` convention kept by the student). The status `400` and the read-back passed: nothing was changed | To be reported |
| C-121 | C-121 status 400 (assumption): expected response to have status code 400 but got 200 | `put` `console.log` l. 1965, 1974 | Product defect (2) | A JSON array body on PUT: `200 Product updated`, and the read-back shows the setup product with every field `null`; [SRS] FR-15 l. 195–197; decision §4 C-121..C-123 (product unchanged) | To be reported |
| C-122 | C-122 no internal detail: internal detail patterns found: expected [ 'stack-frame line', …(3) ] to deeply equal [] | `put` `console.log` l. 2049 | Product defect (4) | PUT with a double-encoded JSON string: `400` with an HTML error page holding `SyntaxError: Unexpected token '"', …is not valid JSON` and a stack with absolute paths under `eshop-sut/backend/node_modules/` ([OWASP-API] API8, the `## 0` convention kept by the student). The status `400` and the read-back passed: nothing was changed | To be reported |
| C-123 | C-123 status 400 (assumption): expected response to have status code 400 but got 200 | `put` `console.log` l. 2127, 2136 | Product defect (2) | An empty PUT body: `200 Product updated`, and the read-back shows the setup product with every field `null`; [SRS] FR-15 l. 195–197; decision §4 C-121..C-123 (product unchanged) | To be reported |
| C-124 | C-124 status 400 (assumption): expected response to have status code 400 but got 500 | `main` `console.log` l. 1733, 1734 | Product defect (4) + spec gap | The valid PUT body sent as `text/plain`: `500` with an HTML page `TypeError: Cannot destructure property 'name' of 'req.body' as it is undefined` and a stack (`server.js:180:11`): defect (4) ([OWASP-API] API8). The `400` rests on decision §4 C-119, C-124 with `[ASSUMPTION] 400`: a spec gap. The read-back passed: the setup product is unchanged | To be reported (stack trace); the `500` goes with it or stays a spec-gap finding (student) |
| C-127 | C-127 status 400 (assumption): expected response to have status code 400 but got 200 | `post` `console.log` l. 1816, 1825 | Product defect (2) | Body with `price` `true`: `200 Product created`, and the full list holds the row with `price` `1` (`post` `report.json`, `FR-15 POST rejections read-back` of its iteration); [SRS] FR-15 l. 196 "phải là số" | To be reported |
| C-128 | C-128 status 400 (assumption): expected response to have status code 400 but got 200 | `put` `console.log` l. 2209, 2218 | Product defect (3) | PUT with `category_id` `true`: `200 Product updated`, and the setup product is changed, `category_id` read back as `1`. The rule broken is the JSON type: [API] §3.3 l. 98 shows a number and the student's case says "not a category id" (`03_extension.md` C-128), not a [SRS] FR-15 value rule | To be reported |
| C-129 | C-129 status 400 (assumption): expected response to have status code 400 but got 200 | `main` `console.log` l. 1800, 1810 | Product defect (3) | POST with `description` `true`: `200 Product created`, and the row is stored, the value read back as `"1"`. The rule broken is a JSON type rule (the student's decision §1.2 Q3; [API] §3.3 l. 96 shows a string), not a [SRS] FR-15 value rule | To be reported |
| C-130 | C-130 status 400 (assumption): expected response to have status code 400 but got 200 | `post` `console.log` l. 1881, 1890 | Product defect (3) | POST with `imageUrl` `true`: `200 Product created`, and the row is stored, the value read back as `"1"`. The rule broken is a JSON type rule (the student's decision §1.2 Q3; [API] §3.3 l. 97 shows a string), not a [SRS] FR-15 value rule | To be reported |
| C-133 | C-133 status 404 (assumption): expected response to have status code 404 but got 200 | `main` `console.log` l. 1879 | Spec gap | `GET /api/products/69` after the delete answers `200` with `{}`; `[ASSUMPTION] 404` (decision row "§3 Student's case 8"). `body.name absent` and `no internal detail` passed | Back to the audit: the student decides the code |

Count by verdict (89 failed cases): product defect (1) 15, (2) 33, (3) 13, (4) 4, (4) + spec gap 2 (C-119, C-124), (5) 7; spec gap 15 (C-071..C-075, C-077..C-081, C-086, C-087, C-113, C-114, C-133: `200` where the assumed `400` / `404` was expected, read-backs passed); precondition not met 0 (no setup request failed: "Requests without a case ID … 0 failed" in each `results.md`, and no case's own setup request has a failed assertion); test defect 0; environment 0.

**Points for the student** (decided 09/12/2026):

| # | Point | Why the student decides | Options | Recommended |
| --- | --- | --- | --- | --- |
| 1 | The five candidate product defects (1)–(5) | Triage verdicts are the student's (`CLAUDE.md` › Orchestration) | (a) confirm all five, each a bug report and an issue; (b) confirm some, the rest go back to the audit | (a) |
| 2 | (2) and (3) have one root cause (l. 168–171, 180–183) | (3) rests on the student's type decisions, (2) on [SRS] FR-15 | (a) two reports, so (3) can be dropped or changed without touching (2); (b) one report with two groups of cases | (a) (agent judgement) |
| 3 | (5) the string price | The read-back's response shape is not documented ([API] §3.2), only the request's ([API] §3.3 l. 95) | (a) product defect: [SRS] FR-15 l. 196 makes the price a number and the same row is a number in the list and for odd ids; (b) spec-gap finding | (a) |
| 4 | The `500` of C-119 and C-124 | The expected `400` is an `[ASSUMPTION]`; a `5xx` for a client request may itself be a finding | (a) part of report (4), as pool A's decision 2-a for A-075; (b) a spec-gap finding only | (a) |
| 5 | C-116 and C-118: only the status test fails | The stored null rows are seen in `report.json`, not by an assertion of the case (§4) | (a) product defect (2) with the `report.json` rows as evidence; (b) spec gap, the failing assertion being the assumed `400` | (a) |
| 6 | The 15 spec-gap findings (`200` for the assumed `400` / `404`) | Expected results are the student's | (a) keep the expected results; the cases keep failing and are reported as specification-gap findings, as pool A's decision 3-a; (b) change the audit | (a) |

**Decisions (student, 09/12/2026, "từ mục 1 - 11 mình chọn a hết"):** points 1–6 option a. Login answer with the plain-text password (§5): a comment with this evidence on the BUG-06 issue of pool A, no new issue.

## 4. Passes and fails that do not reach their class

Notes from `postman/REQUEST_REVIEW.md` › Pool C (findings 1, 3–5) and the batch reviews (`postman/COLLECTION_DESIGN.md` §10.11, rows R2, R5, R6). They say what a result does **not** show; the result itself stays as the report gives it.

**Id parity of the price read-back by id** (review finding 3; batch R2). Each case below reads `body.price` back with `GET /api/products/:id`; `server.js` l. 162 turns the price of an even id into a string. Setup ids from the official main run's `report.json` (responses of `<ID> setup find id`), the same selection and order as the full dev run, so the same ids:

| Case | Setup id checked | Parity | Result |
| --- | --- | --- | --- |
| C-036 | 23 (second product 24: name only) | odd | Pass |
| C-041 | 25 | odd | Pass |
| C-042 | 26 | even | Fail (price only) |
| C-044 | 27 | odd | Pass |
| C-045 | 28 | even | Fail (price only) |
| C-046 | 30 | even | Fail (price only) |
| C-049 | 31 | odd | Pass |
| C-058 | 32 | even | Fail (price only) |
| C-059 | 33 | odd | Pass |
| C-061 | 34 | even | Fail (price only) |
| C-062 | 35 | odd | Pass |
| C-063 | 36 | even | Fail (price only) |
| C-065 | 37 | odd | Pass |
| C-082 | 47 | odd | Pass |
| C-083 | 48 | even | Fail (own class, defect (2); the price would fail on the type too) |
| C-105 | 74 (read-back 1), 75 (read-back 2) | even, odd | Fail on read-back 1 only |

The passing cases tested "price stored as sent" for odd ids only, the failing ones show the string price instead of their class. A different `--folder` selection, or a case added earlier in `FR-15 Main`, changes the ids and can move a case between pass and fail (in the batch runs C-083 had id 16, C-105 ids 10 and 11). The data-driven PUT rows read back `body.name` only, so parity does not touch them.

| Case | Note | Source |
| --- | --- | --- |
| C-116 | Failed on the status only. The JSON array body created row 30 with every field `null` (`post` `report.json`, `FR-15 POST rejections read-back` of iteration 25), but the read-back looks for the description sent, which that row does not carry, so it passed. The "nothing stored" side of the class rests on the assumed status alone | Review finding 4; batch R6 |
| C-118 | Failed on the status only; the case has no read-back line. The empty body created row 62 with every field `null`, seen in the next full list (`main` `report.json`, response of `C-119 read-back`) | Review finding 4; batch R4 |
| C-071, C-072, C-073 | PUT on path ids `0`, `1.5`, `abc`: failed on the assumed `400` only. Their full-list line `none body[*].name == "HW06-C <ID> <run id>"` passed (`main` `console.log` l. 923, 965, 1007), so no row of the table took the name sent, and the seed rows 1–5 keep their seed names and prices in that list (`main` `report.json`, `C-072 read-back 2`; seed values in `code-facts.md`). For the PUT, the run shows that no other product changed | Review finding 5 |
| C-077, C-078, C-079 | DELETE on path ids `0`, `1.5`, `abc`: the read-back checks only the case's own setup product (still listed). D3 has no full-list request, so the run cannot show whether another product (for example id 1 for `1.5`) was removed (§6) | Review finding 5; `02_audit.md` §2 row "§1 C-077..C-079" (kept VALID) |
| C-105 | Its two read-back lines have the same test name, `C-105 read-back: GET /api/products/:id → body.price == 100000 (assumption)`. The failure at `main` `console.log` l. 2003 is under the request `C-105 read-back 1` (`GET /api/products/74`, l. 1996–2001); the same test in `C-105 read-back 2` (`/api/products/75`) passed at l. 2012 | Review finding 1, decision (a) (`02_audit.md` §2 last row) |
| C-088..C-102 | No route of `/api/products` checks a token (`server.js` l. 167, 179, 191), so the five credential classes per method (none, malformed, forged, expired, user role) all reach the same code path. The runs show that each one is let through; they cannot show that the forged and expired tokens are built right against a real check (that was shown offline, `postman/COLLECTION_DESIGN.md` §10.10 P9–P11) | Batches R5–R7 |
| C-133 | Failed on the assumed `404` only; `body.name absent` passed because the deleted id answers `{}` | Batch R4 |

## 5. Observations outside the cases

Seen in the responses of these runs while checking the triage; no pool C case asserts them.

| Observation | Evidence | Rule |
| --- | --- | --- |
| The login answer of the setup returns the whole user record, with `password`, `reset_token`, `login_attempts`, `locked_until` | `main` `report.json`, response of `Pool C setup login admin` (`console.log` l. 6–11) | Already reported by pool A as BUG-06 (`apis/pool-a/04_execution.md` §5). **Reported as a comment on the BUG-06 issue** (student 09/12/2026) |
| Rows with every field `null` (from C-116, C-118, C-121, C-123) are listed by `GET /api/products` to any caller | `post` `report.json`, full-list read-backs after iteration 25 (row 30); `main` `report.json`, `C-119 read-back` (row 62) | A consequence of defect (2), not a separate finding |
| The error pages of defect (4) also name the tester's home directory (`/home/hg/source/software-testing/week06/eshop-sut/backend/…`) | `main` `report.json`, response of `C-119 POST JSON body sent as text/plain` | Part of defect (4) |
| Newman prints `Using "CryptoJS" is deprecated. Use "require('crypto-js')" instead.` in the setup and token-building scripts; no test or script fails | `main` `console.log` l. 13–16 | Test tool, not the system (`postman/COLLECTION_DESIGN.md` §10.10 P9) |

## 6. Not verified

- `Not verified: whether DELETE /api/products/0, /1.5 or /abc (C-077..C-079) removed a product other than the setup one – the delete run has no full-list request.`
- `Not verified: the content of pool-c-newman-console-x-student-id.png and pool-c-newman-summary-put.png – the images were not opened in this step; their description comes from the run READMEs and the file names.`
- `Not verified: why req.body is undefined for a text/plain body (C-119, C-124) – body-parser in eshop-sut/backend/node_modules was not opened; the stack in report.json names server.js:168:11 / 180:11 and body-parser/lib/read.js.`
- `Not verified: whether the stack trace of defect (4) depends on NODE_ENV – the backend environment of the run was not inspected.`
- `Not verified: the results of C-066..C-070 – not automated (§2).`
