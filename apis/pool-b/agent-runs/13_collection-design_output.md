# Sub-agent run – pool B, Automation: collection design

Brief: [13_collection-design_brief.md](13_collection-design_brief.md). Model: claude-opus-5-5. Started 02:07 09/12/2026, finished 02:15 09/12/2026 (from the sub-agent transcript).
Written by `extract_subagent_run.py`: the commands and the report are copied from the transcript, not retyped.

## Tool calls of the sub-agent

1. `Bash: wc -l skills/shared-rules.md skills/api-test-automation/SKILL.md skills/api-test-automation/templates/collection-design.md CLAUDE.md code-facts.md postman/COLLECTION_DESIGN.md postman/environments/loc`
2. `Bash: sed -n 1,95p skills/shared-rules.md; echo ======; sed -n 1,170p skills/api-test-automation/SKILL.md; echo =====; cat skills/api-test-automation/templates/collection-design.md`
3. `Bash: cat CLAUDE.md; echo =====; cat code-facts.md; echo ====; cat postman/environments/local.postman_environment.json`
4. `Bash: cat postman/COLLECTION_DESIGN.md`
5. `Read: /home/hg/source/software-testing/week06/postman/COLLECTION_DESIGN.md`
6. `Bash: grep -n '^#' apis/pool-b/01_generation.md | head -80`
7. `Bash: sed -n 1,62p apis/pool-b/01_generation.md; echo ...; sed -n 209,380p apis/pool-b/01_generation.md`
8. `Read: /home/hg/source/software-testing/week06/apis/pool-b/01_generation.md`
9. `Read: /home/hg/source/software-testing/week06/apis/pool-b/01_generation.md`
10. `Read: /home/hg/source/software-testing/week06/apis/pool-b/01_generation.md`
11. `Bash: sed -n 277,378p apis/pool-b/01_generation.md | cut -c1-6000`
12. `Bash: python3 -I - <<'EOF'`
13. `Bash: cat apis/pool-b/02_audit.md | cut -c1-4000`
14. `Bash: python3 -I - <<'EOF'`
15. `Bash: python3 -I - <<'EOF'`
16. `Bash: sed -n 1,35p eshop-sut/api_specification.md; echo ...; sed -n 76,150p eshop-sut/api_specification.md`
17. `Bash: sed -n 58,75p eshop-sut/api_specification.md; echo ...; sed -n 18,26p eshop-sut/README.md; sed -n 92,110p eshop-sut/README.md; sed -n 276,284p eshop-sut/README.md`
18. `Bash: mkdir -p /tmp/claude-1000/s/535116457231/scratchpad/pool-b && ls /tmp/claude-1000/s/535116457231/scratchpad/pool-b`
19. `Write: /tmp/claude-1000/s/535116457231/scratchpad/pool-b/collection-design.md`

## Final report (verbatim)

---

## 1. Files opened

- `skills/shared-rules.md` (lines 1–95: §1 and §2)
- `skills/api-test-automation/SKILL.md` (lines 1–170: the core rules, Project context, Collection design, Requests of one API with From the case format to a request, Review, Run and triage)
- `skills/api-test-automation/templates/collection-design.md`
- `CLAUDE.md` (whole file)
- `code-facts.md`
- `postman/COLLECTION_DESIGN.md` (whole file, read only)
- `postman/environments/local.postman_environment.json`
- `apis/pool-b/01_generation.md`: header, `## 0`, and every case table in §1.3.a, §1.3.b, §2, §3 and §4
- `apis/pool-b/02_audit.md`: whole file (the corrections in §1 and every decision row in §2)
- `apis/pool-b/03_extension.md`: whole file (B-042..B-050)
- `eshop-sut/api_specification.md`: lines 1–35 and 58–150 (auth, profile, products, cart, orders)
- `eshop-sut/README.md`: lines 18–26 (accounts), 92–110 (FR-07, FR-08) and 276–284 (SEC table)
- I also ran `ls` on the scratch folder `/tmp/claude-1000/s/535116457231/scratchpad/pool-b/` to create it. Other files were already there; I did not open them.

I wrote one file: `/tmp/claude-1000/s/535116457231/scratchpad/pool-b/collection-design.md`. It contains `## 9. Pool B – FR-08 checkout` with sub-sections 9.1–9.8. I changed no other file, committed nothing and ran no request.

## 2. Summary of the design

**What it keeps from pool A.** Pool A's general decisions apply unchanged:
- naming, with setup requests and precondition tests visible
- the collection-level script, which pool B does not touch
- `(assumption)` only on the tests a flag covers
- the `no internal detail` pattern list
- a "refused" setup call checked as any 4xx
- JSON data files with body markers
- `disabledSystemHeaders`
- the pre-run results P3 (empty body) and P5 (`setNextRequest` loop)

**Folders.** The top folder is `Pool B – FR-08 Checkout`. Every sub-folder name starts with `FR-08`:
- 0 `FR-08 Setup`: reads P1 and P2 once per run.
- 1 Domain – cart, owner, default address: B-015..B-020
- 2 State transitions: B-021..B-024
- 3 Security – auth matrix: B-025..B-031
- 4 Security – object level, exposure, injection: B-032..B-036
- 5 Schema and errors: B-041
- 6 Added cases: B-043, B-046..B-050
- 7 Accepted bodies (data-driven), 12 rows
- 8 Rejected bodies (data-driven), 9 rows

That is 29 single cases plus 21 data rows, so all 50 cases are automated. Five of them wait for a pre-run.

**Order.**
- Each case is one block: its own fresh buyer (and other user when needed) is registered and logged in, then the cart is filled, `<cart total>` is computed, then the case request, then the read-backs.
- No case depends on another, so the order between folders does not matter. The one exception is that `FR-08 Setup` must run first, and every case has a precondition test that P1 and P2 were read.
- There are three Newman runs: a main run (Setup plus folders 1–6), then one run per data file (Setup plus that data folder). Each run is wrapped as `with_backend.sh` → `run_with_evidence.sh` → newman.

**Data and reset.**
- One full run creates 54 users and 34 orders (agent count).
- A backend start re-seeds the database and empties the in-memory carts (`code-facts.md`).
- Only B-031 touches seed data (the admin's orders and cart). Its audit correction already covers a rerun on a backend that was used before.
- Recommendation: one `with_backend.sh` call per Newman run, so each run starts from the seed.
- Pools B and C stay apart in four ways: the backend lock, `--folder` selecting only `FR-08` folders, `b…` variables only (no environment token is used), and `fr08_*` data files only.

**Variables.**
- Run level: `bBuyerPassword`, `bOtherPassword`, `bAdminEmail`, `bAdminPassword`, `bAddress`, `bMalformedToken`, `bJwtKey`, `bP1Id`, `bP1Name`, `bP1Price`, `bP2Id`, `bP2Name`, `bP2Price`, `bAdminToken`.
- Case level, unset at the start of each case: `bCaseRunId`, `bBuyerEmail`, `bBuyerId`, `bBuyerToken`, `bOtherEmail`, `bOtherId`, `bOtherToken`, `bForgedToken`, `bExpiredToken`, `bControlToken`, `bCartTotal`, `bCartTotal1`, `bCartTotal2`, `bOtherTotal`, `bOtherOrderId`, `bOwnOrderId`, `bAdminOldTotals`, `bAdminAddCount`.
- Local: `bBody`, `bCartBody`.
- Data columns: `caseId`, `title`, `body`, `expectedStatus`, `statusAssumption`.

**Data-driven folders.**
- `fr08_accepted_bodies.json`: B-001..B-007, B-014, B-037, B-042, B-044, B-045.
- `fr08_rejected_bodies.json`: B-008..B-013, B-038, B-039, B-040.
- Kept single, each with its reason: B-036, B-043 and B-048 (extra `no internal detail` test); B-035 (two body tests); the auth matrix; and the cases with their own setup.

**Auth matrix.**
- Every request uses `noauth` plus an explicit `Authorization` header.
- B-027 changes the *first* character of the signature. The last character of an HS256 signature carries unused bits, so changing it might not change the signature.
- B-028 re-signs the buyer's real payload with an `exp` in the past. A control request sends the same payload with an `exp` in the future and must be accepted. That shows a 401 comes from the expiry, not from a wrong key or algorithm.

**Cases at risk.**
- B-028: blocked until the key value is known, then needs a pre-run.
- B-029: a trailing space in `Bearer ` may be trimmed.
- B-030 (checked together with B-025): `Authorization: <token>` must leave exactly as written.
- B-041: `Content-Type: text/plain` via `disabledSystemHeaders` plus an explicit header.
- B-045: `1e20` must stay literal in the body.
- B-048: the body must carry a backslash and `n`, not a raw line feed.
- B-042: diacritics must leave as UTF-8 (checked in the same probe).
- B-031's loop branch runs only on a backend that was used before.

## 3. Decisions needed (copied in full)

### 9.7 Decisions needed

All items are open. The recommendation of each is agent judgement unless a source is named.

1. **Backend restarts (test data and reset)** (§9.3)
   - *Issue:* every case makes its own users (`## 0`), so the cases do not depend on each other. Only B-031 reads seed data (the admin's orders and cart). A backend start re-seeds the database and empties the in-memory carts (`code-facts.md`). The question is how many backend starts an official pool B run uses.
   - *Why the student decides:* the reset strategy is the human's (skill › Overview, "Who decides"), and the official runs are the student's own evidence (`CLAUDE.md` › Postman / Newman).
   - *Options:*
     - (a) one `with_backend.sh` call per Newman run: each of the three runs starts from the seed;
     - (b) one `with_backend.sh` call for the three runs, one after another;
     - (c) no restart rule (not possible: `with_backend.sh` is the only allowed way to use the backend).
   - *Recommendation:* (a). Each evidence folder then starts from a known state, and B-031's admin cart holds no row of an earlier run.

2. **Run order and Newman runs** (§9.1)
   - *Issue:* a `-d` file applies to every request of the run, so the data folders need their own runs. `FR-08 Setup` must run first in every run.
   - *Why the student decides:* the run order is the human's (skill › Overview); it fixes the number of evidence folders and what CI later runs.
   - *Options:*
     - (a) three runs: main (`FR-08 Setup` + folders 1–6), accepted bodies, rejected bodies, each with `FR-08 Setup` first;
     - (b) one run per folder (8 runs);
     - (c) no data folders (item 3 c), one run.
   - *Recommendation:* (a), as pool A decision 2.

3. **Data-driven groups** (§9.4)
   - *Issue:* 21 cases share one request each: 12 accepted bodies (2xx + success read-backs) and 9 rejected bodies (400 + rejection read-backs). The 6 auth-matrix rejections could form a third group keyed on the `Authorization` header.
   - *Why the student decides:* it changes the structure of the collection, the number of runs and the CI step.
   - *Options:*
     - (a) the two body groups (12 + 9 rows); the auth matrix stays single;
     - (b) only the rejected group (9 rows);
     - (c) none: 50 single requests in one run;
     - (d) (a) plus a third folder for B-025..B-030 with a header-template column (one row with no header, two with tokens built by script, two at risk).
   - *Recommendation:* (a). It follows the skill rule and pool A's choice; (d) would put the setup differences of B-027 / B-028 and the at-risk headers inside one request.

4. **Where P1 / P2 are read, and the add-products branch** (§9.1, §9.2)
   - *Issue:* every case's Preconditions read P1 / P2 with `GET /api/products` and `GET /api/products/:id` (`## 0`). No pool B case changes a product, so the values are the same for the whole run. `## 0` also says the admin adds products if fewer than two exist; the seed count is not in `code-facts.md`.
   - *Why the student decides:* it changes how the Preconditions are carried out (once per run instead of once per case) and whether a branch that writes products exists in pool B.
   - *Options:*
     - (a) once per run in `FR-08 Setup`, with a precondition `P1 and P2 read` in every case; the add-products branch (`POST /api/products` with the admin token, [API] §3.3 body) written only if the first dev run shows fewer than two products, otherwise the precondition `at least 2 products` stands;
     - (b) once per run, with the add-products branch written now (setNextRequest);
     - (c) per case: 2–4 more requests in every case.
   - *Recommendation:* (a). The values cannot differ inside one run (pool C never shares it, §9.3), and a branch that never runs would be untested code.

5. **B-028: the signing key and where it is kept** (§9.5.1, §9.6)
   - *Issue:* B-028 signs a token with the backend's key (decision row "§1.3–§4 B-028"). The key value is not in `code-facts.md` (`[BLOCKED]`, §9.6). Once known, it must be stored somewhere the pre-request script can read.
   - *Why the student decides:* the skill keeps secrets out of git (skill › Core rules); this key is hard-coded in the public upstream code of the system, not the tester's credential. Passing it on the command line puts it into the committed `command.txt` of every evidence folder (shared rules §2).
   - *Options:*
     - (a) collection variable `bJwtKey`, with a note that it is the system's hard-coded key from `server.js` l. 9;
     - (b) `--env-var bJwtKey=…` in the run command (it then appears in `command.txt`);
     - (c) B-028 not automated, its line in `04_execution.md`.
   - *Recommendation:* (a), after the orchestrator adds the key value to `code-facts.md` (file and line, as the JWT row). Also approve the control request `B-028 setup control token` (§9.5.1), which is not in the Preconditions but shows that a `401` comes from `exp`.

6. **Pre-run of the at-risk cases** (§9.6)
   - *Issue:* B-029, B-030 (with B-025), B-041, B-045, B-048 and B-042 depend on bytes that Newman may change; B-028 depends on a script signature.
   - *Why the student decides:* a pre-run is a real run (shared rules §2), and the fallback leaves a case unautomated (B-042..B-048 are the student's own cases).
   - *Options:*
     - (a) one probe run against the echo listener for the header and body cases, plus one run through `with_backend.sh` for B-028's control token; the cases are written after;
     - (b) write all cases now and judge them in the first dev run;
     - (c) leave the at-risk cases out.
   - *Recommendation:* (a), as pool A did. For B-029: if Newman trims the trailing space, the student decides whether `Authorization: Bearer` still stands for "Bearer with an empty token" or the case is recorded as not automatable.

7. **Values the cases leave to the automation** (§9.2, §9.4, §9.5)
   - *Issue:* the agent chose these values:
     - `<run id>` = `Date.now()` taken per case (one value per case, not per run), case id in lower case in the e-mail;
     - pool B uses `bAdminToken` and no environment token (`userToken`, `adminToken`), although pool A §2 planned the environment tokens for pools B and C;
     - read-back request names `<ID> read-back orders` / `<ID> read-back cart` (+ the token in brackets);
     - precondition checks: a cart call and a profile update `2xx`, B-028's control `2xx`;
     - the forged token changes the **first** signature character;
     - B-028's `exp` = now − 3600 s, the control's now + 3600 s;
     - B-031's loop: at most 3 extra P1, and a cart row of another product fails its precondition;
     - B-040 in the rejected data folder with `Content-Type: application/json` and no body (as pool A's A-002, A-013);
     - every request `noauth` with an explicit `Authorization` header;
     - cart bodies built with `JSON.stringify`; totals compared as JSON numbers without conversion;
     - folder names prefixed `FR-08`, the probe file name `pool-b_prerun`.
   - *Why the student decides:* each one shows in the collection or the report that is handed in.
   - *Options:* (a) accept them as listed; (b) change any of them.
   - *Recommendation:* (a).

## 4. Not verified

- `[BLOCKED] value of SECRET_KEY – needed from: code-facts.md`. That file cites `server.js` l. 9 but does not give the value, and `server.js` was outside this step. B-028's request cannot be written until the value is added.
- Not verified: CryptoJS.HmacSHA256 in the Newman 6.2.3 sandbox, and the `[ASSUMPTION]` HS256 (the library default, since `jwt.sign` gets no algorithm option) – nothing was run. The B-028 control request would check both.
- Not verified: how many products a backend start seeds – `code-facts.md` row 1 gives no count.
- Not verified: whether several `--folder` options run in collection order, which `FR-08 Setup` needs in order to run first – pool A left this open, and its pre-run P6 checked only nested folder selection.
- Not verified: the interface of `scripts/with_backend.sh` and how it nests with `run_with_evidence.sh` – I did not open the script; I only read its description in `CLAUDE.md`.
- Not verified: the port of `postman/probes/echo_server.js`, and whether the echo pre-run can run while the other pool holds the backend lock – not opened.
- Not verified: how the CI `knownDefectCases` skip handles a pool B data row – `ci/CI_REPORT.md` and the collection file were not opened.
- Not verified: the response shape of `GET /api/orders/:id` (B-032, B-047) – `code-facts.md` gives only the cart and my-orders shapes. The case assertions stand as written.
- Not verified, all because nothing was run: the bytes that actually leave Newman for B-029, B-030 with B-025, B-041, B-045, B-048 and B-042, and B-031's loop branch.
- Not verified: the count of 22 flagged cases (21 status flags plus B-035's two body tests) is my own count from the case tables, not yet checked with `build_test_cases_xlsx.py`.
- One inconsistency to note: the Target text of B-043 and B-048 still says "Expected result open (Flag)", but decision rows "§3 B-043" and "§3 B-048" decided option a and their Flag columns are empty. The design automates them under option a.
