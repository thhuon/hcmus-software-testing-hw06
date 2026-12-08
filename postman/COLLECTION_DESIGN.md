# Collection design

Design of the whole collection; filled for pool A (FR-03), with a placeholder for pools B and C. Written from `skills/api-test-automation/templates/collection-design.md`.

**Status:** proposed by the agent on 08/12/2026, not yet reviewed. Every item listed under "Decisions needed" is still open. The folders, variables and mappings below assume the recommended answers, so they change if the student chooses another option. Nothing was run to write this design.

**Input:** the 75 final cases of pool A. These are the 69 generated cases (`apis/pool-a/01_generation.md` §1.3–§4) with the audit corrections of `apis/pool-a/02_audit.md` §1 applied (A-043, A-053, A-063, A-067, A-068), plus the added cases A-070..A-075 (`apis/pool-a/03_extension.md`). "`## 0`" below means `01_generation.md` § 0 (conventions shared by the cases).

| Item | Value |
| --- | --- |
| Collection file | `postman/HW06_EShop_API.postman_collection.json` (Postman Collection v2.1; `CLAUDE.md` › Postman / Newman; skill › Requests of one API) |
| Environment file(s) | `postman/environments/local.postman_environment.json` (`baseUrl`, `studentId`, `userToken`, `adminToken`) |
| Data files | `postman/data/` (`CLAUDE.md` › Postman / Newman). Pool A proposes `fr03_forgot_rejections.json` and `fr03_reset_rejections.json` (§5) |
| System under test | `http://localhost:3000` ([API] header; `CLAUDE.md` › System under test). Start: `cd eshop-sut/backend` on its own line, then `node server.js > /dev/null 2>&1 &` and `BPID=$!`. Stop: `kill $BPID` (`CLAUDE.md` › System under test). Does a start reseed the data? **Yes**: every start drops and re-seeds the database (`code-facts.md`, row 1, verified 08/12/2026) |
| Required headers | `X-Student-Id: {{studentId}}` (environment value `23120046`), set by the collection-level pre-request script and logged with the resolved URL (`CLAUDE.md` › Postman / Newman; skill › Collection design) |
| Auth | None for pool A. Both endpoints take no token ([API] §1.3–1.4; `02_audit.md` §2 Q11). The support endpoints `POST /api/register` and `POST /api/login` take no token either ([API] §1.1–1.2) |
| Request naming | `<case ID> <short title>`. Read-back: `<case ID> read-back`; a case with two read-backs uses `<case ID> read-back 1` and `<case ID> read-back 2` (agent judgement). Setup step of a case: `<case ID> setup <what>`. In data-driven folders, the case ID goes into the assertion names instead (skill › Collection design) |

## 1. Folders and run order

### Pool A, under the recommended options (isolation option a, two data-driven folders)

The top folder is `Pool A – FR-03 Forgot password and reset`. Its sub-folders follow the sub-steps of the case files: §1.3 domain cases, §2 state transitions, §3 security, §4 schema and errors, and the added cases. The groups of cases that share one request are moved into the data-driven folders (§5). This is agent judgement: the skill asks for "sub-folders per technique", but the Technique column changes inside a batch (for example A-025 and A-026 are boundary-value cases in batch 1.3.c), so the sub-step keeps the trace to the case files. Every folder name starts with `FR-03` so that `newman --folder` cannot match a folder of pool B or C (agent judgement).

| Order | Folder | Purpose | Cases | Changes shared state | Reset |
| ---: | --- | --- | --- | --- | --- |
| 1 | `Setup` | Logins and test data of pools B and C | – (pool A needs no setup: each case registers its own accounts, §4) | – | – |
| 2 | `FR-03 Domain – forgot-password` | Valid step-1 requests (§1.3.a) | A-001, A-011 | Each case registers its own user1 and issues OTPs for it | Not needed: the next case uses other accounts. The database is reseeded at the next backend start (`code-facts.md`) |
| 3 | `FR-03 Domain – reset-password` | Step-2 cases that are not data-driven (§1.3.b–e) | A-012, A-020, A-023, A-034, A-040, A-041, A-042 (A-043 is not automated, §8) | The case's own accounts: passwords and OTPs | As above |
| 4 | `FR-03 State transitions` | Sequences over OTP and password states (§2) | A-044, A-045, A-046, A-047, A-048, A-049, A-050 | The case's own accounts. A-044 and A-046 make one failed login each, followed by a successful one (`## 0`: at most 2 consecutive failures) | As above |
| 5 | `FR-03 Security` | Security cases that are not data-driven (§3) | A-053, A-054, A-055, A-060, A-061, A-062, A-063, A-064, A-065 | The case's own accounts. A-065 sends 11 wrong OTPs; these are not logins (`02_audit.md` §2 Q8) | As above |
| 6 | `FR-03 Schema and errors` | Schema and unknown-field cases (§4) | A-066, A-067, A-068 | The case's own accounts | As above |
| 7 | `FR-03 Added cases` | Added cases with no special timing or header | A-070, A-071, A-072, A-074 | The case's own accounts | As above |
| 8 | `FR-03 Lockout (slow)` | Reset while the account is locked; waits for the end of the 30 s lock ([SRS] FR-02 l. 42) | A-073 | Locks its own user1 on purpose (3 failed logins) | The lock ends after 30 s ([SRS] FR-02 l. 42). No other case uses this account |
| 9 | `FR-03 No Content-Type` | JSON body sent without a `Content-Type` header | A-075 (only after its pre-run, §8) | Registers its own user1 | As above |
| 10 | `FR-03 Forgot-password rejections (data-driven)` | One request; one data row per case (§5) | A-002..A-010, A-051, A-052 (11 rows) | Each row registers its own user1 | As above |
| 11 | `FR-03 Reset-password rejections (data-driven)` | One request plus a read-back; one data row per case (§5) | A-013..A-019, A-021, A-022, A-024..A-033, A-035..A-039, A-056..A-059, A-069 (29 rows) | Each row registers its own user1 and issues one OTP. Rejected resets do not use the OTP (`02_audit.md` §2 Q6) | As above |

Count: 2 + 7 + 7 + 9 + 3 + 4 + 1 + 1 single cases = 34, plus 11 + 29 data rows = 74 automated, plus 1 not automated (A-043) = 75 final cases.

**Inside a folder**, the cases run in ID order. Each case runs as one block of requests: its setup requests, the case request, then its read-backs (table in §7.2). With option (a) no case reads the state left behind by another case, so the order between folders is a matter of convenience, not of correctness:

- The fast folders run first.
- The 35 s wait of A-073 runs once, near the end.
- A-075 runs after A-073 because it depends on a pre-run.
- The data-driven folders run on their own, because a Newman data file applies to every request of the run (below).

**Newman runs for pool A** (proposal; see "Decisions needed"):

1. Main run: `--folder` for each of the folders 2–9.
2. Data run 1: `--folder "FR-03 Forgot-password rejections (data-driven)" -d postman/data/fr03_forgot_rejections.json`.
3. Data run 2: `--folder "FR-03 Reset-password rejections (data-driven)" -d postman/data/fr03_reset_rejections.json`.

Why three runs: Newman runs the selected folders once per row of the `-d` file. A data-driven folder run with no data file would send rows with empty values. A plain folder run with a data file would repeat 11 or 29 times. Each run gets its own evidence folder (`skills/shared-rules.md` §2; skill › Run and triage). Restart the backend before each official run (skill › Run and triage step 2, because a start reseeds: `code-facts.md`). With option (a) the cases do not need the restart to pass; the restart keeps the official runs comparable.

### Order constraints that the cases state (needed only under option b or c)

These constraints come from the Preconditions columns. Option (a) satisfies all of them by construction, because every case creates its own accounts.

- **No OTP issued yet for user2:** A-040 and A-062 must run before any case that requests an OTP for user2 (A-020, A-048, A-049, A-055).
- **First OTP request for user1:** A-001 must be the first step-1 call for user1 after registration. A-011 needs an earlier unused OTP.
- **user1 still has `Init123!`** (no successful reset before): A-012, A-013..A-033, A-035..A-041, A-044, A-047, A-049, A-050, A-056..A-059, A-063, A-065, A-068..A-070, A-072..A-074. Each successful reset changes it: A-012, A-034, A-041, A-044, A-046..A-050, A-060, A-061, A-063, A-064, A-068, A-070, A-073, A-074.
- **Chained cases:**
  - A-042 needs A-012's used OTP, with no new step-1 call in between;
  - A-045 needs A-044;
  - A-046 needs A-045;
  - A-048 needs a reset of user1 first;
  - A-049 needs a rejected call of A-020's kind.
- **Lockout:** A-073 locks user1 for 30 s ([SRS] FR-02 l. 42). Every user1 case after it fails until the lock ends.

### Pools B and C

Placeholder: folders, order and reset of pool B (FR-08 checkout) and pool C (FR-15 product management) are added when those pools reach the automation step.

## 2. Variables

| Variable | Scope (environment / collection / data / local) | Set by | Used by |
| --- | --- | --- | --- |
| `baseUrl` | environment | environment file (`http://localhost:3000`) | every request (`{{baseUrl}}/api/...`) |
| `studentId` | environment | environment file (`23120046`, `CLAUDE.md` › Assignment and policies) | collection pre-request script (`X-Student-Id`) |
| `userToken`, `adminToken` | environment (type `secret`, empty in the file) | setup scripts of pools B and C | not used by pool A |
| `aUser1Name` = `FR03 User1`, `aUser1Password` = `Init123!`, `aUser2Name` = `FR03 User2`, `aUser2Password` = `Init456!` | collection (initial values in the collection file) | collection file; values from `## 0` (test accounts, decision Q12) | setup `register` requests; read-back logins with the initial password. These are test data of the case design, not accounts that the system documents, so they stay out of the committed environment (skill › Core rules "Secrets stay out of git"; agent judgement on the scope) |
| `aUnregisteredEmail` = `fr03.unregistered@example.com` | collection (initial value) | collection file; `## 0` | A-010 (data row), A-069 (data row). Kept as written: no case registers it |
| `aUser1Email`, `aUser2Email` | collection, set by script | pre-request script of the case's first setup request (option a): `fr03.user1.<case id>.<Date.now()>@example.com`, for example `fr03.user1.a012.1765180800000@example.com` (agent judgement) | every request of that case |
| `aOtp` | collection, set by script | test script of the case's `setup OTP user1` request: `resetToken` of the step-1 response ([API] §1.3 l. 42; `02_audit.md` §2 row 14, the OTP is read from the response) | the case request (`{{aOtp}}`, or a value derived from it, see below) |
| `aOtp2` | collection, set by script | second step-1 call for user1 (A-046, A-047) | the case request |
| `aOtpUser2` | collection, set by script | `setup OTP user2` (A-020, A-048, A-049) | A-048; the check in A-020 that the two OTPs differ |
| `aUser2Id` | collection, set by script | `id` of the `register user2` response ([API] §1.1 l. 21) | A-063 body (`"id": {{aUser2Id}}`, not quoted) |
| `aGuessCount` | collection, set by script | A-065 loop over the 10 wrong guesses | A-065 |
| `aOtpRetry` | collection, set by script | A-023 (new OTP while it starts with `0`) and A-020 (new user2 OTP while it equals user1's) | the same requests |
| `aLockedAt` | collection, set by script | A-073, time of the 3rd failed login | A-073 read-back wait |
| `aBody` | local (`pm.variables`) | pre-request script of a data-driven case request: the row's body template with its markers replaced | raw body `{{aBody}}` of that request |
| derived OTP values (`otp5`, `otp7`, `otpAlpha`, `otpWrong`, `guess`) | local | pre-request script of the request that sends them | the same request |
| `caseId`, `title`, `body`, `expectedStatus`, `statusAssumption` | data | data file row (§5) | data-driven folders only |

- **No stale values.** The first setup request of each case unsets every `a*` value that a script sets. An OTP or an e-mail left over from the previous case can then never reach the next one (agent judgement).
- **Values derived from the OTP** are computed in the pre-request script from `aOtp`, as the Request data columns describe them:
  - A-025: the OTP without its last digit;
  - A-026: the OTP with `0` appended;
  - A-027: its last digit replaced by `a`;
  - A-028 and A-050: last digit d replaced by (d + 1) mod 10;
  - A-065: guess k = (OTP + k) mod 1000000, padded to 6 digits.

## 3. Collection-level scripts

```javascript
// pre-request (collection level): the header every request must carry, and a console line that shows it
pm.request.headers.upsert({ key: 'X-Student-Id', value: pm.variables.get('studentId') });
console.log('X-Student-Id:', pm.request.headers.get('X-Student-Id'),
            '->', pm.request.method, pm.variables.replaceIn(pm.request.url.toString()));
```

- Source: `CLAUDE.md` › Postman / Newman (brief §6.4, §11) and skill › Collection design. The console screenshot is taken by the student (`evidence/x-student-id/`, `CLAUDE.md` › Postman / Newman).
- **Setup steps must be real requests in the collection.** The collection script reaches only requests of the collection. A setup step sent with `pm.sendRequest` from a script would leave without `X-Student-Id` unless it adds the header itself. This is one reason to keep setup steps as visible requests (see "Decisions needed").
- No collection-level test script is proposed: each test comes from the case's Expected columns (skill › Requests of one API).
- **Change of 08/12/2026 (CI step):** the pre-request script now continues, after the lines above, with the CI group selection: with `ciGroup` set (`gate` or `known-defects`, CI only) it skips, with `pm.execution.skipRequest()`, the requests of the cases of the other group, from the list `knownDefectCases` of `postman/environments/ci.postman_environment.json`. With `ciGroup` unset (local and official runs) nothing is skipped. The script verbatim and its checks: `ci/CI_REPORT.md` §1 and the collection file; local checks `evidence/runs/20261208-1415_ci-local-*`, `…-1416_ci-local-no-group-main`.

## 4. Test accounts and test data

| Account / data | Source | Used by | Changed by | Restored by |
| --- | --- | --- | --- | --- |
| Seed accounts `admin@eshop.com`, `test@eshop.com` | [SRS] §1 | Not used by pool A | Never changed by pool A (`02_audit.md` §2 Q12) | – |
| user1 of a case (`FR03 User1`, `Init123!`) | `## 0` test accounts (registered with `POST /api/register`, [API] §1.1) | the case or data row that registers it | its own resets, OTP requests and failed logins | nothing needed under option (a): it is never used again; the next backend start deletes it (`code-facts.md`) |
| user2 of a case (`FR03 User2`, `Init456!`) | `## 0` | A-020, A-040, A-048, A-049, A-055, A-060, A-062, A-063 | its own resets and OTP requests | as above |
| unregistered e-mail `fr03.unregistered@example.com` | `## 0` | A-010, A-069 | never registered | – |
| Wrong password for the 3 failed logins of A-073 | not stated by the case ("a wrong password", `03_extension.md` A-073) | A-073 | – | Proposed `Wrong123!` (agent judgement: any value other than `Init123!` falls in the same class) |

### 4.1 Test data isolation: options

The problem:

- Many cases change user1's password or use its OTP.
- A read-back login with a wrong password counts towards the FR-02 lock. `## 0` allows at most 2 consecutive failures per account ([SRS] FR-02 l. 41–42).
- `POST /api/register` cannot create an e-mail that already exists ([SRS] FR-01 l. 33: "là duy nhất trong hệ thống").

**(a) Every case registers its own accounts (recommended, agent judgement).**

- *How:* each case, and each data row, starts with `register user1` (and `register user2` when needed). The e-mail is unique per case and per run: `fr03.<role>.<case id>.<Date.now()>@example.com`. The roles, names and passwords stay as written (`## 0`).
- *What changes in the case data:* the e-mails in Request data and Preconditions (`fr03.user1@example.com`, `fr03.user2@example.com`) become the case's own `{{aUser1Email}}` / `{{aUser2Email}}`. Values that are not a registered account's e-mail stay as written:
  - the unregistered e-mail (A-010, A-069);
  - the injection strings (A-051, A-052, A-056, A-057).

  Two values are built from the case's own e-mail:
  - A-009: the e-mail with `@` replaced by `.`, still with no `@`;
  - A-071: spaces around the e-mail.

  The execution file states this rule once, so a reader can map each request back to the case table.
- *Does a class change?* No (agent judgement, for the student to confirm). The class of `email` is "string in e-mail format, registered" (`01_generation.md` §1.2), and `fr03.user1.a012.<n>@example.com` is in that class: lower case, no spaces, one `@` (the §1.2 decision on letter case and spaces is not touched). §1.2 lists the e-mails only as representatives. The state classes come from each case's own setup, as its Preconditions say:
  - account exists or not;
  - OTP issued, none, used;
  - current password `Init123!`.

  No maximum e-mail length is stated (`02_audit.md` §2 Q10).
- *Effects:* no case depends on another. A-040 and A-062 get a user2 that has never had an OTP. A-073's lock touches only its own account. The read-back failures of A-044 and A-046 stay at 1 per account. Folder order and `--folder` reruns do not matter. A rerun without a restart still works, because the e-mails are new.
- *Cost:* about 1–3 setup requests per case. The database grows by about 100 accounts per run, and the next backend start removes them (`code-facts.md`).

**(b) The fixed accounts of `## 0`, a strict order, and backend restarts between folders.**

- *What changes in the case data:* nothing. The e-mails stay as written.
- *What it needs:*
  - The order constraints of §1 hold.
  - A restart (which reseeds, `code-facts.md`) and a new registration of user1 / user2 before every case that needs `Init123!` after a successful reset. That is at least 11 restarts: A-012, A-041, A-044, A-047, A-049, A-050, A-063, A-068, A-070, A-073 and A-074 state "no successful reset before".
  - Every restart ends a Newman run, so pool A becomes 10 or more Newman runs and evidence folders, driven by a shell script outside the collection. CI needs the same.
  - A-073 must run last, or be followed by a restart.
- *Does a class change?* No.

**(c) Fixed accounts, with each change undone inside the run.**

- *How:* after each successful reset, a new OTP and a reset back to `Init123!`.
- *What changes in the case data:* nothing.
- *Drawbacks:*
  - The undo depends on the reset under test. If the reset is defective, every later case fails for a reason that is not its own.
  - An issued OTP cannot be undone, so A-040 and A-062 still need an order.
  - The lock of A-073 still needs a 30 s wait.
- *Does a class change?* No.

## 5. Data-driven folders

The two groups below share one request and differ only in the body and the expected status (skill › Collection design). JSON data files are proposed instead of CSV: the bodies contain quotes, brackets and a deliberately broken JSON text, and CSV escaping of those values is error-prone (agent judgement).

| Folder | Data file | Columns | Cases (one row each) |
| --- | --- | --- | --- |
| `FR-03 Forgot-password rejections (data-driven)` | `postman/data/fr03_forgot_rejections.json` | `caseId`, `title`, `body` (raw text template; markers `<USER1_EMAIL>`, `<USER1_EMAIL_NO_AT>`; empty for "no body"), `expectedStatus`, `statusAssumption` (true: the status test name ends with `(assumption)`) | A-002, A-003, A-004, A-005, A-006, A-007, A-008, A-009, A-010 (`expectedStatus` 404), A-051, A-052 |
| `FR-03 Reset-password rejections (data-driven)` | `postman/data/fr03_reset_rejections.json` | `caseId`, `title`, `body` (raw text template; markers `<USER1_EMAIL>`, `<UNREGISTERED_EMAIL>`, `<OTP>`, `<OTP_5>`, `<OTP_7>`, `<OTP_ALPHA>`, `<OTP_WRONG>`; empty for "no body"), `expectedStatus`, `statusAssumption` | A-013..A-019, A-021, A-022, A-024..A-033, A-035..A-039, A-056..A-059, A-069 |

**Requests of the forgot-password data folder**, in order:

1. `FR-03 forgot rejections setup register user1`. Every row runs it. The rows A-005..A-008 have no precondition, but one more account does not change their class (agent judgement).
2. `FR-03 forgot rejections case request`.

The tests of each row, each named with `{{caseId}}`, are:

- the status (`expectedStatus`, with `(assumption)`);
- `body.resetToken absent`;
- `no internal detail`.

These come from `## 0` "Forgot-password rejection" and the case rows.

**Requests of the reset-password data folder**, in order:

1. `setup register user1`;
2. `setup OTP user1`;
3. `case request`;
4. `read-back`: `POST /api/login` with `Init123!`.

The tests of each row are:

- the status 400 `(assumption)`;
- `no internal detail`;
- `read-back: POST /api/login → body.token exists`.

These come from `## 0` "Reset rejection" and the case rows. All 29 rows carry the same §0 status flag. A-069 uses `<UNREGISTERED_EMAIL>` with user1's OTP, and its read-back is user1's, the owner of the OTP (case A-069).

**Kept out of the data folders, with the reason (agent judgement):**

- **A-023:** it needs a new OTP while the OTP starts with `0` (its Preconditions), which is a setup difference.
- **A-020, A-040, A-062:** different accounts and setups (user2).
- **A-065:** a loop of 10 guesses before the case.
- **A-071, A-072:** an extra `body.message exists` test.
- **A-075:** a header difference.
- **A-001, A-011, A-054, A-066, A-067:** all valid step-1 requests, but each has different assertions.

## 6. Assertion pattern

| Check | How | When |
| --- | --- | --- |
| Status | `pm.response.to.have.status(<code>)` for `200`, `400`, `404`. For `2xx` (decision Q1): `pm.expect(pm.response.code).to.be.within(200, 299)`. No final case expects the `4xx` class: A-043's correction sets `400`, and A-043 is not automated | every case |
| Body values | One `pm.test` per Expected-assertion line, named `<ID> <the line>`, for example `A-001 body.message == "Mã đặt lại mật khẩu đã được tạo"` and `A-001 body.resetToken matches ^[0-9]{6}$`. `absent` / `exists` check whether the key is in the parsed body. A body that is not JSON counts as "absent" and fails "exists" (agent judgement: one `pm.expect`, no `if` around it). A-055's pattern is built at run time from user1's OTP (`^(?!<OTP of user1>$)[0-9]{6}$`). A-053's pattern is literal | the case names them |
| Schema | `pm.response.to.have.jsonSchema(schema)`, schema written from [API] §1.3 l. 42: an object with `message` (string) and `resetToken` (string, pattern `^[0-9]{6}$`, `02_audit.md` §2 row 13). Other properties are left open, because [API] does not close the object (agent judgement) | A-066 only (the only documented response, `01_generation.md` §4) |
| Headers | `Content-Type` media type (the part before `;`) `== application/json` | A-066 only (its `[ASSUMPTION]`) |
| Read-back | A following request `<ID> read-back` (`POST /api/login`, body `{"email": …, "password": …}`, [API] §1.2 l. 25–31), whose only test is the case's line (`body.token exists` / `body.token absent`). No status test is added, because the case names none | every case with a `read-back:` line |
| No internal detail | The raw response text matches none of: a stack-frame line (`at <name> (<path>:<line>:<col>)`), `node_modules`, an absolute file path, `SQLITE`, `Error:` followed by a stack (pattern list: agent judgement, from no observed response) | every case with the line `no internal detail` |
| Precondition | In setup requests, named `<ID> precondition: <what>`. Examples: register `200` ([API] §1.1 l. 21); OTP `200` and `resetToken` present ([API] §1.3 l. 42) – its 6-digit format is checked only by the cases A-001 and A-011, so that one product defect does not fail every case at its setup (student 08/12/2026, after the dev run of R1 showed 4-digit OTPs); a successful setup reset `2xx` (Q1); a rejected setup call returns a `4xx` code (agent judgement: the class, not an assumed code); a failed login has no `token` | every setup request (see "Decisions needed") |

- **Helpers.** Each script parses the body in its own way (`try { json = pm.response.json() } catch { json = null }`), because a helper defined in the collection script is not visible in request scripts. This is agent judgement; `pm.require` packages exist only in the Postman app.
- **Content-Type on requests.** Every request with a body sends `Content-Type: application/json` as an explicit header ([API] §1.3 l. 36, §1.4 l. 46: "Body (JSON)"). The only exception is A-075.

## 7. From the case columns to requests

### 7.1 Column mapping (skill › From the case format to a request)

| Case column | In this collection |
| --- | --- |
| ID + Target | Request name `<ID> <short title>`, for example `A-012 reset with valid OTP`; data rows: `caseId` and `title` columns |
| Endpoint | `POST {{baseUrl}}/api/forgot-password` or `POST {{baseUrl}}/api/reset-password` ([API] §1.3–1.4) |
| Auth | `none` for every pool A case: no `Authorization` header |
| Request data | `body:` → raw body, sent exactly as written. This includes the deliberately malformed JSON of A-003 / A-014 and the raw `<script>` / `<b>` values (`02_audit.md` §2 row "raw `<script>` / `<b>` values"). Placeholders: `<OTP from setup>` → `{{aOtp}}` (quoted as in the case, unquoted in A-023), `<id of user2>` → `{{aUser2Id}}` (unquoted), e-mails per §4.1. `none` (A-002, A-013) → empty body |
| Preconditions | Setup requests of the case, in the order the Preconditions give (§7.2), each with a precondition test |
| Expected status | Status test, named `<ID> status <code>`, or `<ID> status 2xx` |
| Expected assertions | One `pm.test` per line, named `<ID> <the line>`. A `read-back:` line becomes the request `<ID> read-back` (or `read-back 1` / `read-back 2`) |
| Flag | `[BLOCKED]`: not automated (A-043). `[ASSUMPTION]`: automated, and the tests that the flag covers end with `(assumption)` (see "Decisions needed" for the scope). `[NEEDS_CONFIRMATION]`: none left in the final cases (A-053, A-063, A-067 and A-068 were closed by `02_audit.md` §2 row "an unknown body field") |

**Cases with an `[ASSUMPTION]` flag** (automated, 54 cases):

- The §0 status flag, 49 cases:
  - A-002..A-010;
  - A-013..A-033;
  - A-035..A-040;
  - A-042, A-051, A-052, A-056..A-059, A-062, A-065, A-069, A-071, A-072, A-075.

  Count: 9 + 21 + 6 + 1 + 2 + 4 + 1 + 1 + 1 + 3 = 49, of which A-065 also has a body flag.
- A body or header flag:
  - A-054 (`body.password absent`);
  - A-055 (the OTPs differ);
  - A-064 (`body.password absent`, `body.newPassword absent`);
  - A-065 (`body.resetToken absent`);
  - A-066 (`Content-Type`);
  - A-074 (`body.message exists`).

Total: 49 + 5 = 54 automated cases with a flag (A-065 counted once). A-043 also has one, but it is not automated. Counted by the agent from the Flag columns, after the audit corrections.

### 7.2 Requests per case (single-request folders)

Below, "OTP u1" means a step-1 call for the case's user1 that stores `aOtp`. Each request in a row runs in the order written.

| Case | Setup requests | Case request (body as in the case) | Read-backs (login) |
| --- | --- | --- | --- |
| A-001 | register user1 | forgot-password user1 | user1 `Init123!` |
| A-011 | register user1; OTP u1 | forgot-password user1 (second request) | user1 `Init123!` |
| A-012 | register user1; OTP u1 | reset `NewPass1!` | user1 `NewPass1!` |
| A-020 | register user1, user2; OTP u1; OTP user2 (requested again while equal to user1's, as the Preconditions say) | reset with user2's e-mail and user1's OTP | user2 `Init456!` |
| A-023 | register user1; OTP u1 (requested again while it starts with `0`, at most 5 tries, agent judgement) | reset with `resetToken` as a JSON number | user1 `Init123!` |
| A-034 | register user1; OTP u1 | reset `NewPas1!` | user1 `NewPas1!` |
| A-040 | register user2 | reset user2 with `"123456"` | user2 `Init456!` |
| A-041 | register user1; OTP u1; reset `NewPa1!` (precondition: rejected) | reset `NewPass1!`, same OTP | user1 `NewPass1!` |
| A-042 | register user1; OTP u1; reset `NewPass1!` (precondition: `2xx`) | reset `NewPass2@`, same OTP | user1 `NewPass1!` |
| A-044 | register user1; OTP u1 | reset `NewPass1!` | read-back 1: `Init123!` (`body.token absent`); read-back 2: `NewPass1!` |
| A-045 | register user1; OTP u1; reset `NewPass1!` (`2xx`) | forgot-password user1 | user1 `NewPass1!` |
| A-046 | register user1; OTP u1; reset `NewPass1!` (`2xx`); second OTP u1 (`aOtp2`) | reset `NewPass2@` with `aOtp2` | read-back 1: `NewPass1!` (absent); read-back 2: `NewPass2@` |
| A-047 | register user1; OTP u1; second OTP u1 (`aOtp2`) | reset `NewPass1!` with `aOtp2` | user1 `NewPass1!` |
| A-048 | register user1, user2; OTP u1; OTP user2; reset user1 `NewPass1!` (`2xx`) | reset user2 with its own OTP | user2 `NewPass1!` |
| A-049 | register user1, user2; OTP u1; OTP user2; reset with user2's e-mail and user1's OTP (rejected) | reset user1 `NewPass1!` | user1 `NewPass1!` |
| A-050 | register user1; OTP u1; reset with the wrong OTP (rejected) | reset user1 with the right OTP | user1 `NewPass1!` |
| A-053 | register user1 | forgot-password with `"resetToken": "123456"` | user1 `Init123!` |
| A-054 | register user1 | forgot-password user1 | user1 `Init123!` |
| A-055 | register user1, user2; OTP u1 | forgot-password user2 | user2 `Init456!` |
| A-060 | register user1, user2; OTP u1 | reset `Pass1!'--` | read-back 1: user1 `Pass1!'--`; read-back 2: user2 `Init456!` |
| A-061 | register user1; OTP u1 | reset `<b>Pass1!</b>` | user1 `<b>Pass1!</b>` |
| A-062 | register user1, user2; OTP u1 | reset with user2's e-mail and user1's OTP | user2 `Init456!` |
| A-063 | register user1, user2 (stores `aUser2Id`); OTP u1 | reset user1 `NewPass1!` with `"id": <id of user2>` | read-back 1: user2 `Init456!`; read-back 2: user1 `NewPass1!` (audit correction) |
| A-064 | register user1; OTP u1 | reset `NewPass1!` | user1 `NewPass1!` |
| A-065 | register user1; OTP u1; wrong guess k = 1..10 (one request looped 10 times, each checked as rejected) | guess 11 | user1 `Init123!` |
| A-066 | register user1 | forgot-password user1 | user1 `Init123!` |
| A-067 | register user1 | forgot-password with `"note": "x"` | user1 `Init123!` |
| A-068 | register user1; OTP u1 | reset `NewPass1!` with `"note": "x"` | user1 `NewPass1!` |
| A-070 | register user1; OTP u1 | reset with `newPassword` `Init123!` | user1 `Init123!` |
| A-071 | register user1 | forgot-password with `" <e-mail> "` | none |
| A-072 | register user1; OTP u1 | reset with `" <OTP> "` | user1 `Init123!` |
| A-073 | register user1; 3 logins with `Wrong123!` (each: `body.token absent`; the 3rd stores `aLockedAt`); OTP u1, sent within the 30 s | reset `NewPass1!` | user1 `NewPass1!`, sent only after `aLockedAt` + 30 s + a 5 s margin (margin: agent judgement) |
| A-074 | register user1; OTP u1 | reset `NewPass1!` | user1 `NewPass1!` |
| A-075 | register user1 | forgot-password user1, with no `Content-Type` header | none |

## 8. Cases not automated or at risk

| Case | State | Reason | What is needed before it is written |
| --- | --- | --- | --- |
| A-043 | **Not automated** | `[BLOCKED] OTP lifetime – needed from: document` (`02_audit.md` §2 Q3; correction: status `400` `[ASSUMPTION]`) | A lifetime from a document. Then the case can use the same wait mechanism as A-073. It gets a line in the execution file with this reason (skill › Requests of one API) |
| A-073 | **At risk**: written only after a pre-run | Needs 3 failed logins, then a step-1 call and a reset within 30 s, then a wait until the 30 s lock ends before the read-back ([SRS] FR-02 l. 42; `03_extension.md` A-073). The proposed wait is a `setTimeout` in the read-back's pre-request script, so that only A-073 waits. Newman's `--delay-request` would slow every request | The pre-run (shared rules §2: run plan, evidence folder) must show, in `console.log` timestamps, that: (1) a script wait of at least 35 s completes in Newman 6.2.3 without a script timeout, and the next request starts after it; (2) the step-1 call and the reset are sent less than 30 s after the 3rd failed login. The pre-run checks the timing only: it reads no response value to use as an expected result (skill › Integrity). `Not verified: Newman 6.2.3 waits for a 35 s setTimeout in a pre-request script – nothing was run in this step`. If the pre-run fails: A-073 is not automated, and its line in the execution file gives the reason |
| A-075 | **At risk**: written only after a pre-run | The JSON body must go out with **no** `Content-Type` header (`03_extension.md` A-075). Postman / Newman may add one by itself for a raw body. Candidate mechanisms (agent judgement): (1) the request setting `protocolProfileBehavior.disabledSystemHeaders` with `content-type: true`, raw body with no language option and no `Content-Type` header; (2) removing the header in the request's pre-request script (`pm.request.headers.remove('Content-Type')`), which may run before the runtime adds its own | The pre-run must show the request as it leaves Newman. Proposed: send it once to a local listener that prints the raw request (not the backend; agent judgement), together with the request headers of Newman's JSON report. The output must show the body present and no `Content-Type` line. `Not verified: whether Newman 6.2.3 adds a Content-Type header to a raw body, and whether either mechanism removes it – nothing was run in this step`. If neither mechanism works: A-075 is not automated, and its line in the execution file gives the reason |
| A-023 | Automated; mechanism to check in the review run | Its new-OTP retry (about 1 run in 10 gets an OTP starting with `0`) loops a setup request with `pm.execution.setNextRequest` (fallback: `postman.setNextRequest`). A-065's 10 guesses and A-020's retry use the same loop | `Not verified: pm.execution.setNextRequest in Newman 6.2.3 – not run` |
| A-002, A-013 (data rows) | Automated; check in the review run | "No body" is an empty `{{aBody}}` | `Not verified: an empty raw body is sent with no body bytes – not run` |
| A-020, A-053, A-055 | Automated | A random OTP may collide with another value, with probability 10^-6 per run ([SRS] FR-03 l. 51). A-020's collision is handled in setup (above). For A-053 and A-055 the case says "send the case once more": no automatic retry is proposed (see "Decisions needed") | – |

## Decisions needed

**All ten items were decided by the student on 08/12/2026: the recommendation of each one** (prompt "đồng ý với các đề xuất, tiếp tục viết request"). The open points left are the `Not verified` items, answered by the pre-run of the requests step.

1. **Test data isolation** (§4.1)
   - *Issue:* the cases change user1's password and OTP. Read-back logins with a wrong password count towards the FR-02 lock ([SRS] FR-02 l. 41–42; `## 0`: at most 2 consecutive failures). A registered e-mail cannot be registered again ([SRS] FR-01 l. 33). With the fixed e-mails of `## 0`, the cases depend on each other's leftovers.
   - *Why the student decides:* option (a) replaces the e-mails written in the cases' Request data with per-case e-mails. The cases are the student's audited data, and the skill makes the test data strategy the human's decision (skill › Overview, "Who decides").
   - *Options:*
     - (a) every case and data row registers its own user1 / user2, with the e-mail `fr03.<role>.<case id>.<timestamp>@example.com`. Roles, names and passwords are kept. No class changes, but the execution file states the e-mail rule.
     - (b) the fixed accounts of `## 0`, a strict order, and at least 11 backend restarts. That means 10 or more Newman runs, driven by a script.
     - (c) fixed accounts, each password change undone by another reset. A reset defect then cascades, and an issued OTP cannot be undone.
   - *Recommendation:* (a).

2. **Run order and Newman runs** (§1)
   - *Issue:* Newman applies a `-d` data file to every request of the run, so the data-driven folders cannot run in the same run as the other folders.
   - *Why the student decides:* the run order is the human's decision (skill › Overview), and the official runs are the student's own evidence (brief §11, `CLAUDE.md` › Postman / Newman).
   - *Options:*
     - (a) per official run: restart the backend, then run the main run (folders 2–9 by `--folder`, A-073 near the end), then the two data runs. Each run gets its own evidence folder.
     - (b) one Newman run per folder.
     - (c) no data-driven folders (see item 3), so a single run.
   - *Recommendation:* (a). Under isolation option (b) the order becomes the strict list of §1 instead.

3. **Data-driven folders** (§5)
   - *Issue:* 40 cases (11 forgot-password rejections and 29 reset-password rejections) share one request each and differ only in body and expected status. The skill moves such groups into a data file. The cost is the separate Newman runs of item 2.
   - *Why the student decides:* it changes the structure of the collection, the number of evidence folders and what the CI step runs.
   - *Options:*
     - (a) both data folders;
     - (b) only the reset-password one (29 rows), with the forgot-password rejections as single requests;
     - (c) none: 74 single requests in one run.
   - *Recommendation:* (a). It follows the skill rule, and `CLAUDE.md` already plans `postman/data/` for data-driven runs.

4. **Setup steps and their checks** (§3, §6, §7.2)
   - *Issue:* each case needs 1–5 setup calls (register, OTP, a rejected or successful reset, failed logins). They can be visible requests named `<ID> setup …`, each with a `<ID> precondition: …` test, or hidden `pm.sendRequest` calls in the case's pre-request script.
   - *Why the student decides:* precondition tests appear in the report under the case's ID. A step-1 defect would then fail about 50 cases at "precondition", and triage must read those failures as "precondition not met", not as failures of the case.
   - *Options:*
     - (a) visible setup requests with precondition tests;
     - (b) visible setup requests without tests;
     - (c) `pm.sendRequest`, which also misses `X-Student-Id` unless the header is added by hand (§3).
   - *Recommendation:* (a).

5. **Scope of the `(assumption)` suffix** (§7.1)
   - *Issue:* the skill says that the test name of an `[ASSUMPTION]` case ends with `(assumption)`. For 54 cases the flag covers one test (the status, or one body or header line), while their other tests (`no internal detail`, the read-back) rest on [SRS] / decisions.
   - *Why the student decides:* in triage, `(assumption)` tells the reader that a failure is a spec-gap finding, not a bug (`CLAUDE.md` › Source of truth, decision 1).
   - *Options:*
     - (a) only the tests that the flag covers, for example `A-002 status 400 (assumption)`;
     - (b) every test of a flagged case.
   - *Recommendation:* (a). Option (b) would label a failed read-back as a spec gap.

6. **A-073 (lockout): wait mechanism and pre-run** (§8)
   - *Issue:* the case needs actions within 30 s and a wait of at least 30 s before its read-back.
   - *Why the student decides:* a pre-run is a real run against the system (shared rules §2). The fallback is to leave one of the student's own added cases unautomated.
   - *Options:*
     - (a) a `setTimeout` (35 s from the 3rd failed login) in the read-back's pre-request script, after a pre-run that shows the timing;
     - (b) `--delay-request` for a separate run of that folder;
     - (c) not automated, run by hand.
   - *Recommendation:* (a). The margin of 5 s and the wrong password `Wrong123!` are agent judgement. `Not verified`, §8.

7. **A-075 (no `Content-Type`): mechanism and pre-run** (§8)
   - *Issue:* Postman / Newman may add `Content-Type` to a raw body by itself.
   - *Why the student decides:* the pre-run needs a local listener outside the system under test, and the fallback leaves an added case unautomated.
   - *Options:*
     - (a) `protocolProfileBehavior.disabledSystemHeaders`;
     - (b) removing the header in a pre-request script;
     - (c) not automated, sent by hand with another client and recorded in the execution file.
   - *Recommendation:* try (a), then (b), in the pre-run; (c) only if both still send the header. `Not verified`, §8.

8. **Retries for random OTP values** (§7.2, §8)
   - *Issue:* the OTP is random ([SRS] FR-03 l. 51).
     - A-023 needs an OTP that does not start with `0` (1 run in 10 fails the first try).
     - A-020 needs user2's OTP to differ from user1's.
     - A-053 and A-055 say "send the case once more" on a 10^-6 match.
   - *Why the student decides:* an automatic retry of a case request could hide a defect that keeps returning the same value.
   - *Options:*
     - (a) automatic retry in setup only (A-023: at most 5 tries; A-020: at most 2), and no retry of a case request. A-053 or A-055 then fail on a match, and triage reruns them once.
     - (b) automatic retry of A-053 / A-055 too.
     - (c) no automatic retry at all.
   - *Recommendation:* (a).

9. **The `no internal detail` check** (§6)
   - *Issue:* the cases name the check but no pattern. The proposed list (stack-frame line, `node_modules`, absolute path, `SQLITE`, `Error:` with a stack) is agent judgement and was written without looking at any response.
   - *Why the student decides:* the pattern decides when 40+ cases fail.
   - *Options:*
     - (a) the list as proposed;
     - (b) the student adds or removes patterns.
   - *Recommendation:* (a), reviewed in the step that reviews the requests.

10. **Values the cases leave to the automation** (§2, §6, §7.2)
    - *Issue:* the agent chose these values:
      - the per-case e-mail pattern (item 1);
      - the test names `read-back 1` / `read-back 2`;
      - a precondition "rejected" checked as any `4xx` code;
      - the schema of A-066 left open to other properties;
      - the folder names prefixed `FR-03`;
      - JSON data files instead of CSV.
    - *Why the student decides:* each one shows in the report or in the collection that is handed in.
    - *Options:*
      - (a) accept them as listed;
      - (b) change any of them.
    - *Recommendation:* (a).

## Not verified

- `Not verified: newman --folder selects a nested sub-folder by name, and with several --folder options the folders run in collection order – nothing was run in this step.` Under isolation option (a), the order does not change the results.
- `Not verified: how skills/api-test-automation/scripts/newman_results.py groups setup requests named "<ID> setup …" and tests named "<ID> precondition: …" – the script was not opened (outside the files allowed for this step).`
- `Not verified: pm.response.to.have.jsonSchema in Newman 6.2.3 – not run.`
- The A-073, A-075, A-023, A-002 / A-013 items of §8.

## Orchestrator review (08/12/2026)

Checks made by the orchestrator on this draft, with what they show:

| Point | Check | Result |
| --- | --- | --- |
| Count of final cases with an `[ASSUMPTION]` flag | `build_test_cases_xlsx.py` on `apis/pool-a`, Flag column counted with openpyxl | 55, A-043 included, so 54 automated: matches the count above |
| `pm.response.to.have.jsonSchema` in Newman 6.2.3 (A-066) | A probe run of Newman 6.2.3 against the local backend on 08/12/2026, test `schema` on `GET /api/products` | The assertion runs and passed. The probe's output was in the scratch folder and is not kept as evidence; the review run of the requests repeats it with evidence |
| How `newman_results.py` groups the setup requests | Reading the script (`skills/api-test-automation/scripts/newman_results.py`, default `--id-pattern`) | A request or test whose name starts with the case ID (`A-001 setup …`, `A-001 precondition: …`) counts for that case: a failed setup makes the case fail, and the "First failure" column shows the precondition. This matches decision 4 option (a) |
| File access of the sub-agent | Its run record `apis/pool-a/agent-runs/10_collection-design_output.md` | Only the permitted files were opened |

## Pre-run results (08/12/2026)

Evidence: `evidence/runs/20261208-1132_prerun-pool-a-1/` and `…-2/` (agent runs of `postman/probes/pool-a_prerun.postman_collection.json` against the local echo listener `postman/probes/echo_server.js`, not against the system under test).

| `Not verified` point | Result | Consequence |
| --- | --- | --- |
| A-075: a JSON body with no `Content-Type` | `disabledSystemHeaders` works (P1); `pm.request.headers.remove` does not (P2: the header is still sent) | A-075 is automated with `protocolProfileBehavior.disabledSystemHeaders` (option a of decision 7) |
| A-073: a 35 s `setTimeout` in a pre-request script | Awaited: 35027 ms (P4) | A-073 is automated with the wait (option a of decision 6) |
| `pm.execution.setNextRequest` in Newman 6.2.3 | Loops as expected (P5) | The setup retries of decision 8 use it |
| An empty raw body | 0 body bytes (P3) | A-002 and A-013 send no body as intended |
| `--folder` on a nested folder | Selected and run (P6) | The `FR-03 …` sub-folders can be run by name |

**Change of 08/12/2026 (student):** the setup precondition of an OTP request checks `status 200` and that `resetToken` is present, not its format (see the Precondition row of §6). The dev run of batch R1 (`evidence/runs/20261208-1137_dev-pool-a-R1-folder2/`) showed 4-digit OTPs, which made the setup of A-011 fail; with the old check every case with an OTP setup would fail at its precondition.
