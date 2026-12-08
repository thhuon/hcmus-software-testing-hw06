# Sub-agent run – pool C, Automation: collection design

Brief: [24_collection-design_brief.md](24_collection-design_brief.md). Model: claude-opus-5-5. Started 02:07 09/12/2026, finished 02:16 09/12/2026 (from the sub-agent transcript).
Written by `extract_subagent_run.py`: the commands and the report are copied from the transcript, not retyped.

## Tool calls of the sub-agent

1. `Bash: wc -l skills/shared-rules.md skills/api-test-automation/SKILL.md skills/api-test-automation/templates/collection-design.md CLAUDE.md code-facts.md postman/COLLECTION_DESIGN.md postman/environments/loc`
2. `Bash: sed -n 1,80p skills/shared-rules.md; echo ======; cat skills/api-test-automation/SKILL.md`
3. `Bash: cat skills/api-test-automation/templates/collection-design.md; echo =====; cat CLAUDE.md; echo =====; cat code-facts.md; echo ====; cat postman/environments/local.postman_environment.json`
4. `Bash: cat postman/COLLECTION_DESIGN.md`
5. `Read: /home/hg/source/software-testing/week06/postman/COLLECTION_DESIGN.md`
6. `Read: /home/hg/source/software-testing/week06/apis/pool-c/01_generation.md`
7. `Read: /home/hg/source/software-testing/week06/apis/pool-c/01_generation.md`
8. `Read: /home/hg/source/software-testing/week06/apis/pool-c/01_generation.md`
9. `Bash: grep -n '^#' apis/pool-c/01_generation.md; grep -n '^#' apis/pool-c/02_audit.md apis/pool-c/03_extension.md`
10. `Bash: mkdir -p /tmp/claude-1000/s/535116457231/scratchpad/pool-c && cat > /tmp/claude-1000/s/535116457231/scratchpad/pool-c/extract.py <<'EOF'`
11. `Bash: cd /tmp/claude-1000/s/535116457231/scratchpad/pool-c && python3 - <<'EOF'`
12. `Bash: sed -n 518,530p apis/pool-c/01_generation.md | cut -c1-600; python3 /tmp/claude-1000/s/535116457231/scratchpad/pool-c/extract.py apis/pool-c/01_generation.md 518 615`
13. `Bash: python3 /tmp/claude-1000/s/535116457231/scratchpad/pool-c/extract.py apis/pool-c/01_generation.md 615 670`
14. `Bash: sed -n 570,580p apis/pool-c/01_generation.md | cut -c1-400; echo ...; sed -n 652,672p apis/pool-c/01_generation.md | grep -v '^| C-' | cut -c1-700; sed -n 743,817p apis/pool-c/01_generation.md | cut -`
15. `Bash: sed -n 1,16p apis/pool-c/02_audit.md; sed -n 16,145p apis/pool-c/02_audit.md | awk -F' \\| ' '{ if ($0 ~ /^\| C-/) { if ($2 !~ /VALID/ || $2 ~ /INVALID|INCOMPLETE/) print substr($0,1,3000); else print`
16. `Bash: sed -n 20,145p apis/pool-c/02_audit.md | grep -E '^\| C-[0-9]+ \| INCOMPLETE' | awk -F' \\| ' '{print $1" | "$2" || CORR: "$4"\n"}'`
17. `Bash: sed -n 145,193p apis/pool-c/02_audit.md`
18. `Bash: sed -n 1,18p apis/pool-c/03_extension.md | grep -v '^| C-' ; python3 /tmp/claude-1000/s/535116457231/scratchpad/pool-c/extract.py apis/pool-c/03_extension.md 1 45; sed -n 19,45p apis/pool-c/03_extensi`
19. `Bash: sed -n 1,10p eshop-sut/api_specification.md; sed -n 22,33p eshop-sut/api_specification.md; sed -n 76,106p eshop-sut/api_specification.md; grep -n -E 'FR-02|30 giây|3 lần|FR-15|Tài khoản|admin@|test@' `
20. `Write: /tmp/claude-1000/s/535116457231/scratchpad/pool-c/collection-design.md`
21. `Edit: /tmp/claude-1000/s/535116457231/scratchpad/pool-c/collection-design.md`
22. `Edit: /tmp/claude-1000/s/535116457231/scratchpad/pool-c/collection-design.md`
23. `Edit: /tmp/claude-1000/s/535116457231/scratchpad/pool-c/collection-design.md`
24. `Bash: rm /tmp/claude-1000/s/535116457231/scratchpad/pool-c/extract.py; ls /tmp/claude-1000/s/535116457231/scratchpad/pool-c/; grep -n 'iat' /tmp/claude-1000/s/535116457231/scratchpad/pool-c/collection-desig`

## Final report (verbatim)

---

## Pool C collection design: done

The draft is in `/tmp/claude-1000/s/535116457231/scratchpad/pool-c/collection-design.md`. It is written as `## 10. Pool C – FR-15 product management`, with sub-sections 10.1–10.8. I did not change any other file, made no commit, and ran nothing. I deleted my own helper script from the scratch folder. A markdown lint warning on line 1 ("first line should be an H1") can be ignored: the section is meant to sit under an existing H1.

**Correct the brief:** C-119 and C-124 do not send a JSON body without `Content-Type`. Their final Request data sends `Content-Type: text/plain`, and the audit decision expects 400. I designed them that way. Pool A's `disabledSystemHeaders` decision (for a request with no `Content-Type`) applies to them only as a safeguard.

### 1. Files opened

I used Bash (`sed`, `grep`, `wc`, `cat`) and Read. All files are under `/home/hg/source/software-testing/week06/`:
- `skills/shared-rules.md`, lines 1–80 (sections 1 and 2)
- `skills/api-test-automation/SKILL.md`
- `skills/api-test-automation/templates/collection-design.md`
- `CLAUDE.md`
- `code-facts.md`
- `postman/COLLECTION_DESIGN.md`
- `postman/environments/local.postman_environment.json`
- `apis/pool-c/01_generation.md`: header, `## 0`, §1.1–1.2, every case table, the §4 notes, §5.2.
- `apis/pool-c/02_audit.md`: label counts, the 20 INCOMPLETE corrections (the VALID rows only by label), all of §2.
- `apis/pool-c/03_extension.md`
- `eshop-sut/api_specification.md`: lines 1–10, 22–33, 76–106.
- `eshop-sut/README.md`: grep only (seed accounts, FR-02 l. 42, FR-15 heading).

I did not open `eshop-sut/backend/`, `spec/`, `bugs/`, the pool A or pool B case folders, or other weeks' folders.

### 2. Summary of the design

**Folders and order**
- Top-level folder `Pool C – FR-15 Product management`, containing:
  - `FR-15 Setup`: run id, admin and user logins, forged and expired tokens, `GET /api/categories`.
  - `FR-15 Main`, with eight sub-folders: Domain – POST (16), Domain – PUT (13), path id and product state (7), State transitions (6), Security – exposure and HTML (5), Schema and errors (3), Added cases (6), Security – injection (7, run last).
  - Three data-driven folders.
- Count: 63 single cases + 65 data rows = 128 automated, plus 5 not automated = 133.
- Every case creates its own run-named products, so cases do not depend on each other.
- Only two order rules:
  - Setup runs first in every run.
  - The injection cases (C-103..C-106, C-112..C-114) run last. If the system were vulnerable, they could change or delete every product.
- A table maps each case to its setup pattern (create, find id by `?search=`, second product, delete, update, re-create).

**Newman runs:** four (main, D1, D2, D3). Each is its own `scripts/with_backend.sh` call with `--folder "FR-15 Setup" --folder <…>`, and gets its own evidence folder.

**Data and reset (recommended)**
- Each run starts on a fresh backend through `with_backend.sh`. `code-facts.md` says every start drops and re-seeds the database.
- No cleanup requests.
- Seed accounts are only logged in to, always with the right password (`## 0`; FR-02 l. 42 lockout). Crafted tokens are not logins.
- Pool B and pool C are never in the same Newman command or on the same backend start.
- C-125 gets a guard request (`?search=<name>` → `body length == 0`) so that leftover data cannot give a false pass.
- On a rerun, a new 13-digit run id keeps every name unique. It contains no `%` or `_`, which are LIKE wildcards in the substring search.

**Variables** (all collection-scoped unless noted)
- `cRunId`
- `cAdminToken`, `cUserToken`
- `cMalformedToken` (`not-a-jwt`)
- `cForgedToken`
- `cJwtKey`, `cExpiredToken`
- `cCategoryId`, `cCategoryNotInList`
- `cSetupId`, `cSetup2Id`, `cNewId`, `cLongName`
- Local: `cBody`, `cPathId`, `cAuthHeader`
- Data columns.

The environment's `adminToken` and `userToken` are not used under the recommendation.

**Data-driven folders**
| Folder | File | Rows | Cases |
| --- | --- | --- | --- |
| D1 | `postman/data/fr15_post_rejections.json` | 29 | POST body rejections + C-088..C-092 + C-115..C-117 + C-127, C-130 |
| D2 | `postman/data/fr15_put_rejections.json` | 27 | PUT rejections + C-093..C-097 + C-120..C-123 + C-128 |
| D3 | `postman/data/fr15_delete_rejections.json` | 9 | C-077..C-080 + C-098..C-102 |

The auth matrix rows sit in the folder of their method, with an `auth` column. Cases that stay single requests are listed with their reason.

**Column mapping (what differs from pool A §7)**
- Each request carries an explicit `Authorization` header; `none` means no header.
- The forged token is the user token with `role` set to `"admin"`, re-encoded with the original signature kept, plus two precondition tests.
- The expired token is the payload `{ id, role, exp: now − 1 h }`, taken from the admin token and signed HS256 with `cJwtKey`.
- Read-backs work by search, by id, or on the full list.
- List tests first expect the body to be an array, so a `none` check cannot pass on a non-array.
- The 255/256-character names are built by rule, with a length guard.
- `\n` and `\r\n` are sent as JSON escapes.
- `(assumption)` goes only on the tests the flag covers.

**Cases not automated or at risk**
- C-066..C-070: not automated while §1.1 Q6 (full or partial PUT) stays open.
- These need a pre-run first, mostly against pool A's echo listener:
  - C-091, C-096, C-101 (offline check must give `TokenExpiredError`);
  - C-090, C-095, C-100 (offline check must give `invalid signature`);
  - C-119, C-124 (exactly one `Content-Type: text/plain` header);
  - C-115, C-120 (invalid JSON sent byte for byte);
  - C-125, C-126, C-010 (UTF-8 encoding of the `?search=` query);
  - C-131, C-132 (escapes, not raw line breaks).
- To check in the review run: C-118, C-123 (header kept with an empty body) and C-113, C-114 (`%20` not encoded twice).

### 3. Decisions needed (copied in full)

1. **Test data and reset** (§10.3)
   - *Issue:* pool C adds about 70 products per main run and never removes them. C-125's name has no run prefix. Pool B reads the first products of the catalogue, and pool C's injection cases could change every product if the system were vulnerable.
   - *Why the student decides:* the test data and reset strategy is the human's decision (skill › Overview, "Who decides"). C-125 is the student's own case, and its Preconditions rely on the re-seed.
   - *Options:*
     - (a) one `with_backend.sh` call per Newman run (a fresh start each time), run-id names, a guard request for C-125 (`body length == 0` before the POST), no cleanup requests;
     - (b) all four Newman runs in one `with_backend.sh` call, with the main run first;
     - (c) cleanup requests that delete each case's products.
   - *Recommendation:* (a). Pool C and pool B are never in the same Newman command or the same backend start.

2. **Run order and Newman runs** (§10.1)
   - *Issue:* a `-d` file applies to every request of the run (§1). The injection cases could damage the data of later cases.
   - *Why the student decides:* the run order is the human's (skill › Overview), and the official runs are the student's own evidence (brief §11).
   - *Options:*
     - (a) four runs (main, D1, D2, D3), each `--folder "FR-15 Setup" --folder <…>`; the main run nests folders 2–9 under `FR-15 Main` with the injection folder last;
     - (b) the same runs, with the injection folder in its natural place (§3.b, before §4);
     - (c) one Newman run per sub-folder.
   - *Recommendation:* (a).

3. **Data-driven groups** (§10.4)
   - *Issue:* 65 cases share one request per method and differ only in body, token, path id and status. Folding the auth matrix (C-088..C-102) into the per-method rejection folders keeps pool C at 3 data runs.
   - *Why the student decides:* the choice sets the structure of the collection, the number of evidence folders and what CI runs.
   - *Options:*
     - (a) D1, D2 and D3 as proposed, with the auth rows inside them;
     - (b) separate auth-matrix data folders (3 more data runs);
     - (c) also a data folder for C-071..C-074 (4 rows, a fifth run);
     - (d) no data folders: 128 single requests in one run.
   - *Recommendation:* (a).

4. **Token variables** (§10.2)
   - *Issue:* the environment has `adminToken` / `userToken` "for pools B and C" (§2). `CLAUDE.md` › Parallel sessions asks for each pool's own variables with a prefix. Pool B is being designed at the same time, and its use of the two environment names is not known here.
   - *Why the student decides:* the collection is shared, and the two pools' sessions write it at the same time.
   - *Options:*
     - (a) `cAdminToken` / `cUserToken` as pool C collection variables, leaving the environment entries untouched;
     - (b) the environment `adminToken` / `userToken`, which is safe only because the pools never share a run.
   - *Recommendation:* (a).

5. **The expired token: signing key and pre-run** (§10.2, §10.5, §10.6)
   - *Issue:* C-091, C-096 and C-101 need a token signed with the backend key (decision §3 C-091…). The key is written in `server.js` l. 9 (`code-facts.md`). The skill says "Secrets stay out of git". The key is the system's own hard-coded value in public upstream code, not a credential of the tester.
   - *Why the student decides:* the choice puts a value from the system's code into a submitted file. It should also match pool B, which uses the same method ("As pool B", decision §3 C-091…).
   - *Options:*
     - (a) collection variable `cJwtKey` with an initial value copied from `server.js` l. 9 at commit `85af3ba`, with a comment naming the source;
     - (b) passed only at run time with `--env-var cJwtKey=<value>`, which makes the official command longer and must be repeated in CI;
     - (c) not automated.
   - *Recommendation:* (a), aligned with pool B's choice. The pre-run of §10.6 (`TokenExpiredError`) comes before the requests are written. The offset (`exp` = now − 1 h) is agent judgement.

6. **The forged token: build and pre-run** (§10.5, §10.6)
   - *Issue:* the sandbox must decode and re-encode base64url correctly. Otherwise C-090, C-095 and C-100 test a malformed token instead.
   - *Why the student decides:* a pre-run is a real run (shared rules §2), and the fallback leaves security cases unautomated.
   - *Options:*
     - (a) build it in the test script of `FR-15 setup login user`, with two precondition tests, after the offline pre-run;
     - (b) a fixed forged token written into the collection, made once from a token the agent observed. Not recommended: it freezes a value taken from an observed response (skill › Integrity), and it would no longer be derived from the run's own user token;
     - (c) not automated.
   - *Recommendation:* (a).

7. **C-066..C-070 and §1.1 Q6** (§10.6)
   - *Issue:* the student kept the full-or-partial PUT question open. The five cases carry `[NEEDS_CONFIRMATION]`, and their `2xx` depends on the answer.
   - *Why the student decides:* only the student can close §1.1 Q6 (decision §1.1 Q6, "kept open").
   - *Options:*
     - (a) not automated, with a line in the execution file;
     - (b) the student decides partial update now, and the cases are automated with their current assertions;
     - (c) the student decides full replacement, and the cases go back to the audit (the expected status changes).
   - *Recommendation:* (a) unless the student wants to settle Q6 now.

8. **C-119 / C-124: header mechanism and pre-run** (§10.6)
   - *Issue:* the cases send `Content-Type: text/plain` (the final Request data). The brief for this step described them as "without Content-Type". Newman may add `application/json` by itself.
   - *Why the student decides:* the fallback leaves two cases unautomated.
   - *Options:*
     - (a) raw body with no language, the explicit `text/plain` header and `disabledSystemHeaders`, after the echo-listener pre-run;
     - (b) the explicit header only;
     - (c) not automated.
   - *Recommendation:* try (a), then (b), in the pre-run; (c) only if both fail.

9. **Shared setup and its precondition tests** (§10.1)
   - *Issue:* pool A had no shared setup, while pool C logs in, reads the categories and builds the tokens once per run (and once per data row). The test names `FR-15 setup precondition: …` carry no case ID, so a setup failure shows as a row without a case, and every case after it fails at its own precondition.
   - *Why the student decides:* it decides how a setup failure looks in the report and in triage.
   - *Options:*
     - (a) one `FR-15 Setup` folder per run, with tests named `FR-15 setup precondition: …`;
     - (b) setup requests repeated in each case, `<ID> setup login …`, about 130 more logins in the main run;
     - (c) as (a), but with the setup tests named after the first case of the run.
   - *Recommendation:* (a).

10. **Values the cases leave to the automation**
    - *Issue:* the agent chose these values:
      - the run id: 13 digits from `Date.now()`, with no `%` or `_`;
      - the folder names prefixed `FR-15`, and `FR-15 Main`;
      - the read-back numbering `read-back 1/2/3`;
      - the list tests that first expect an array;
      - the guard `[...name].length`;
      - `(assumption)` also on `none body[*].id == 999999` in C-035 and C-065, because `id` is a response field name that [API] does not specify (decision §1.3 C-035, C-065 kept the check, but `id` is outside the field-name list of §1.1 Q2);
      - `[ASSUMPTION] GET /api/categories answers a JSON array of objects with a numeric id – reason: [API] §3.4 l. 103 gives no response, and code-facts.md names the product shapes only – based on: ## 0 ("the first id returned", "the largest id returned"); agent judgement`. `FR-15 setup categories` has a precondition test for it, so a different shape fails the setup visibly.
    - *Why the student decides:* each one shows in the report or in the collection that is handed in.
    - *Options:*
      - (a) accept them as listed;
      - (b) change any of them.
    - *Recommendation:* (a).

### 4. Not verified

- **`--folder` order:** `Not verified: newman --folder with two folders runs them in collection order – pool A's P6 checked one nested folder only.`
- **Setup rows in the results table:** `Not verified: how newman_results.py lists "FR-15 setup …" requests and tests without a case ID – the script was not opened in this step.`
- **Variables across data iterations:** `Not verified: collection variables persist between data iterations in Newman 6.2.3 – not needed under the recommended design, because Setup runs again in every iteration.`
- **Categories response:** `Not verified: the shape of GET /api/categories – no source allowed in this step states it` (marked `[ASSUMPTION]` in decision 10).
- **Pool B's reads:** `Not verified: that pool B reads the first products of the catalogue – taken from the orchestrator's brief; pool B's files were not opened.`
- **CI skip and data rows:** `Not verified: how the collection-level CI group skip treats the case IDs of data rows – a CI step, left for after both pools.`
- **Sandbox crypto:** `Not verified: CryptoJS.HmacSHA256, base64url encode and decode, and atob/btoa in the Newman 6.2.3 sandbox; HS256 as the jwt.sign default; jsonwebtoken present in eshop-sut/backend/node_modules – nothing was run, and the backend folder was not opened.`
- **`Content-Type` header:** `Not verified: whether Newman 6.2.3 keeps an explicit text/plain header on a raw body (C-119, C-124), and whether it still sends Content-Type with an empty body (C-118, C-123) – not run.`
- **Raw body bytes:** `Not verified: Newman sends an invalid raw JSON body unchanged (C-115, C-120), and JSON escapes rather than raw line breaks (C-131, C-132) – not run.`
- **URL encoding:** `Not verified: UTF-8 percent-encoding of non-ASCII ?search= values (C-010, C-125, C-126), and %20 in the path not encoded twice (C-113, C-114) – not run.`
- **Product count:** `Not verified: the count of about 70 products per main run – the agent's own count from the Preconditions columns, assuming every POST succeeds.`
