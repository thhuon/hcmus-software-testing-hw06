# Collection design

Design of the whole collection; filled for pool A (FR-03), with a placeholder for pools B and C. Written from `skills/api-test-automation/templates/collection-design.md`.

**Status:** pool A proposed by the agent on 08/12/2026 and decided by the student on 08/12/2026 (Decisions needed below); pools B and C proposed on 09/12/2026 and decided by the student on 09/12/2026 (§9.7, §10.7). The open points left are the `Not verified` items, answered by the pre-runs.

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

Pool B (FR-08 checkout): §9. Pool C (FR-15 product management): §10. Each pool has its own top-level folder, `b…` / `c…` variables and `fr08_*` / `fr15_*` data files (`CLAUDE.md` › Parallel sessions).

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

## 9. Pool B – FR-08 checkout

**Status:** proposed by the agent on 09/12/2026; every item of §9.7 decided by the student on 09/12/2026 (the recommended answer each time, which the folders, variables and mappings below already assume). Pre-run results: §9.10 (every point passed).

**Input:** the 50 final cases of pool B. These are the 41 generated cases (`apis/pool-b/01_generation.md` §1.3–§4) with the audit corrections of `apis/pool-b/02_audit.md` §1 applied (B-019, B-025..B-029, B-031..B-034, B-037, B-041), plus the added cases B-042..B-050 (`apis/pool-b/03_extension.md`). "`## 0`" below means `01_generation.md` § 0. "Decision row …" means a row of `02_audit.md` §2. "Pool A §n" means a section of this file.

**What pool B takes over from pool A unchanged** (pool A decisions of 08/12/2026, general and binding):

- request naming `<case ID> <short title>`, setup steps `<ID> setup <what>` with tests `<ID> precondition: <what>` (pool A header row "Request naming"; decision 4 option a);
- the collection-level pre-request script (`X-Student-Id`, resolved URL, CI group selection), not touched by pool B (pool A §3; `CLAUDE.md` › Parallel sessions);
- `(assumption)` only on the tests that the flag covers (decision 5 option a);
- the `no internal detail` pattern list (pool A §6; decision 9 option a);
- a "rejected" setup call checked as any `4xx` code (pool A §6 Precondition row; decision 10);
- JSON data files, body templates with markers replaced in the pre-request script (pool A §5);
- `protocolProfileBehavior.disabledSystemHeaders` for a request whose `Content-Type` must not be the automatic one (pool A pre-run results, A-075);
- an empty raw body is sent with 0 body bytes (pool A pre-run results, P3);
- `pm.execution.setNextRequest` loops a setup request (pool A pre-run results, P5);
- setup steps are visible requests, never `pm.sendRequest`, so they carry `X-Student-Id` (pool A §3).

| Item | Value for pool B |
| --- | --- |
| Endpoints | Case requests: `POST /api/checkout` ([API] §4.3), `GET /api/orders/:id` (B-032, B-047; [API] §4.5). Setup and read-back: `POST /api/register`, `POST /api/login` ([API] §1.1–1.2), `GET /api/products`, `GET /api/products/:id` ([API] §3.1–3.2), `PUT /api/users/me` (B-020; [API] §2.2), `GET /api/cart`, `POST /api/cart` ([API] §4.1–4.2), `GET /api/orders/my-orders` ([API] §4.4) |
| Auth transport | `Authorization: Bearer <token>` ([API] §4 header note; §2 header note) |
| Data files | `postman/data/fr08_accepted_bodies.json`, `postman/data/fr08_rejected_bodies.json` (§9.4; prefix `fr08_` from `CLAUDE.md` › Parallel sessions) |
| Backend | Every use through `scripts/with_backend.sh -- <command>` (`CLAUDE.md` › Parallel sessions). A start drops and re-seeds the database (`code-facts.md` row 1) and empties every cart, because carts are kept in memory (`code-facts.md`, read-back shapes of pool B) |

### 9.1 Folders and run order

The top folder is `Pool B – FR-08 Checkout` (`CLAUDE.md` › Parallel sessions). Its sub-folders follow the sub-steps of the case files, as in pool A §1 (agent judgement there, kept here). Every sub-folder name starts with `FR-08`, so that `newman --folder` cannot match a folder of pool A or C (pool A decision 10, "folder names prefixed").

| Order | Folder | Purpose | Cases | Changes shared state | Reset |
| ---: | --- | --- | --- | --- | --- |
| 0 | `FR-08 Setup` | Read P1, P2 once per run (§9.2, decision 4) | – | Nothing (reads only). The add-products branch of `## 0` writes products only if fewer than two exist (decision 4) | – |
| 1 | `FR-08 Domain – cart, owner, default address` | §1.3.b cases that are not data-driven | B-015, B-016, B-017, B-018, B-019, B-020 | Each case: its own buyer (B-019 also its other user), their carts, and an order for the 2xx cases; B-020 also the buyer's profile | Not needed: the next case uses other users. The next backend start removes them (`code-facts.md` row 1; carts: read-back shapes row) |
| 2 | `FR-08 State transitions` | §2 sequences | B-021, B-022, B-023, B-024 | Own buyer, cart, 1–2 orders | As above |
| 3 | `FR-08 Security – auth matrix` | §3 credential classes | B-025, B-026, B-027, B-028, B-029, B-030, B-031 | Own buyer and cart. **B-031 changes the seed admin account**: one order, the admin cart filled then emptied | Admin: removed by the next backend start (`code-facts.md` row 1); a rerun on the same backend is covered by the B-031 correction (`02_audit.md` §1 B-031, decision row "§1 B-031") |
| 4 | `FR-08 Security – object level, exposure, injection` | §3 other cases | B-032, B-033, B-034, B-035, B-036 | Own buyer and other user, their carts and orders | As folder 1 |
| 5 | `FR-08 Schema and errors` | §4 case with a header difference | B-041 (only after its pre-run, §9.6) | Own buyer and cart | As folder 1 |
| 6 | `FR-08 Added cases` | Added cases that are not data-driven | B-043, B-046, B-047, B-048 (B-048 only after its pre-run), B-049, B-050 | Own buyer (B-050 also an other user), cart, 1 order (B-046: the first one only) | As folder 1 |
| 7 | `FR-08 Accepted bodies (data-driven)` | One checkout request per row, success read-backs (§9.4) | B-001..B-007, B-014, B-037, B-042, B-044, B-045 (12 rows; B-045 only after its pre-run) | Each row: own buyer, cart, 1 order | As folder 1 |
| 8 | `FR-08 Rejected bodies (data-driven)` | One checkout request per row, rejection read-backs (§9.4) | B-008..B-013, B-038, B-039, B-040 (9 rows) | Each row: own buyer and cart, no order expected | As folder 1 |

Count: 6 + 4 + 7 + 5 + 1 + 6 = 29 single cases, plus 12 + 9 = 21 data rows = 50 final cases (agent count from the tables of `01_generation.md` and `03_extension.md`). No case is dropped and none is left unautomated by a flag: the audit closed every `[NEEDS_CONFIRMATION]` (B-028, B-037, B-041: decision rows "§1.3–§4 B-028", "§3 B-037", "§4 B-041"), and B-043 / B-048 were decided (decision rows "§3 B-043", "§3 B-048"). Five cases wait for a pre-run (§9.6).

**Setup that every case needs** (`## 0` "Test accounts", "Products and cart"):

1. a fresh buyer: `<ID> setup register buyer` (`POST /api/register`, name `FR08 Buyer <case ID>`, e-mail `fr08.buyer.<case id>.<run id>@example.com`, password `Buyer123!`), then `<ID> setup login buyer` (stores `bBuyerToken`). B-031 is the only case without a buyer: it logs in the seed admin instead (`02_audit.md` §1 B-031);
2. the other user, the same way, for B-019, B-032, B-033, B-034, B-050 (`## 0`; §1.1 Q15, Q17);
3. P1 / P2 id, name and catalogue price: read once per run by `FR-08 Setup` (decision 4);
4. the cart: one `POST /api/cart` per cart row as the case's Preconditions write it, with the token of the cart's owner (`## 0`; [API] §4.2). The default cart is 2 × P1 (1 row);
5. `<cart total>`: computed in the test script of the last cart request, Σ catalogue price × quantity (§9.5.3).

**Order inside a case.** Each case runs as one block: its setup requests in the order its Preconditions give, the case request, then its read-backs (`<ID> read-back orders`, `<ID> read-back cart`, and the variants with another token, §9.5.2). The per-case table is §9.5.4.

**Order between folders.** Every case creates its own users and carts (`## 0`; §1.1 Q9), so no case reads the state another case left behind. The order between folders 1–8 is therefore not needed for correctness (agent judgement, the same argument as pool A §1). Two constraints remain:

- `FR-08 Setup` runs first in every pool B Newman run, because every case reads `bP1Id`, `bP1Price`… from it. It is the first sub-folder in the collection. Each case's first request has the test `<ID> precondition: P1 and P2 read by FR-08 Setup`, so a run that leaves the folder out fails at the precondition, not with a wrong total.
- B-031 is the only case that touches a seed account. On a fresh backend the admin has no order and an empty cart (`code-facts.md` row 1 seeds categories, users and products only; carts are in memory). Its folder can run anywhere in the run, because no other pool B case reads the admin's orders or cart (the add-products branch of decision 4 uses only the admin token).

**Newman runs of pool B** (proposal; decisions 1 and 2). Each run is one `with_backend.sh` call, wrapped around the evidence wrapper (`CLAUDE.md` › Parallel sessions; skill › Run and triage step 3):

1. Main run: `--folder "FR-08 Setup"` and `--folder` for each of the folders 1–6.
2. Data run 1: `--folder "FR-08 Setup" --folder "FR-08 Accepted bodies (data-driven)" -d postman/data/fr08_accepted_bodies.json`.
3. Data run 2: `--folder "FR-08 Setup" --folder "FR-08 Rejected bodies (data-driven)" -d postman/data/fr08_rejected_bodies.json`.

Shape of one call (sketch; the exact flags are checked when the requests are run):

```bash
scripts/with_backend.sh -- \
  skills/scripts/run_with_evidence.sh evidence/runs/<YYYYMMDD-HHMM>_pool-b-<main|accepted|rejected> --run-by <agent|human> \
    --info "base URL=http://localhost:3000" --info "system commit=85af3ba" --version-cmd "npx newman --version" -- \
    npx newman run postman/HW06_EShop_API.postman_collection.json -e postman/environments/local.postman_environment.json \
      --folder "FR-08 Setup" --folder "<folder>" … [-d postman/data/fr08_<group>.json] \
      -r cli,json,htmlextra --reporter-json-export <run>/report.json --reporter-htmlextra-export <run>/report.html
```

Why three runs: the same as pool A §1. A `-d` file applies to every request of the run, so `FR-08 Setup` repeats once per data row in the data runs (3 reads per row, no writes); that is accepted (agent judgement).

### 9.2 Variables

All pool B collection variables carry the prefix `b` (`CLAUDE.md` › Parallel sessions). Pool B uses **none** of the environment's `userToken` / `adminToken` (decision 7): pool C may set them, and a pool B value under its own name cannot be overwritten by pool C.

**Run-level values** (set once per run, never unset by a case):

| Variable | Scope | Set by | Used by |
| --- | --- | --- | --- |
| `baseUrl`, `studentId` | environment | environment file | every request; the collection pre-request script (pool A §2) |
| `bBuyerPassword` = `Buyer123!`, `bOtherPassword` = `Other123!` | collection (initial value) | collection file; values from `## 0` "Test accounts" | register and login of the buyer / the other user |
| `bAdminEmail` = `admin@eshop.com`, `bAdminPassword` = `Admin123!` | collection (initial value) | collection file; [SRS] §1 l. 23 (`## 0`) | B-031 setup login; the add-products branch (decision 4) |
| `bAddress` = `123 Le Loi, TP.HCM` | collection (initial value) | `## 0` "Default valid body" ([API] §4.3) | setup checkouts and the default body of the single cases. Data rows write the address in their own `body` |
| `bMalformedToken` = `not-a-jwt` | collection (initial value) | decision row "§1.1 Q18" | B-026 (`Authorization: Bearer {{bMalformedToken}}`) |
| `bJwtKey` | collection (initial value) or run-time, per decision 5 | the backend's signing key (`code-facts.md`, JWT key row, added by the orchestrator on 09/12/2026) | B-028 pre-request script |
| `bP1Id`, `bP1Name`, `bP1Price`, `bP2Id`, `bP2Name`, `bP2Price` | collection, set by script | `FR-08 Setup`: `id`, `name` of items 0 and 1 of `GET /api/products` ([API] §3.1; list of product rows with these columns: `code-facts.md`, read-back shapes of pool C); `price` of `GET /api/products/:id` of each ([API] §3.2; `## 0`) | every cart request; `<cart total>` computations; precondition tests of B-018 (price ≠ 1), B-023, B-034, B-046 (price ≠ 0) |
| `bAdminToken` | collection, set by script | B-031 `setup admin login`; the add-products branch | B-031 requests and read-backs |

**Case-level values** (the first setup request of each case or data row unsets all of them, so a value of the previous case can never reach the next one: pool A §2 "No stale values"):

| Variable | Scope | Set by | Used by |
| --- | --- | --- | --- |
| `bCaseRunId` | collection, set by script | first setup request of the case: `Date.now()` (`<run id>` of `## 0`; decision 7) | the e-mails below |
| `bBuyerEmail` | collection, set by script | same request: `fr08.buyer.<case id in lower case>.<bCaseRunId>@example.com`, for example `fr08.buyer.b016.1765260000000@example.com` (`## 0`) | buyer register and login |
| `bBuyerId` | collection, set by script | `id` of the buyer's register response ([API] §1.1 l. 21) | B-028 (the `id` of the expired token's payload, `02_audit.md` §1 B-028) |
| `bBuyerToken` | collection, set by script | `token` of the buyer's login response ([API] §1.2) | the buyer's setup, case request and read-backs; source of `bForgedToken`, `bExpiredToken`; B-030 header without `Bearer` |
| `bOtherEmail`, `bOtherId`, `bOtherToken` | collection, set by script | register / login of the other user (`fr08.other.<case id>.<bCaseRunId>@example.com`, `## 0`) | B-019, B-032, B-033 (`bOtherId` in the body), B-034, B-050; the read-backs `(other user's token)` |
| `bForgedToken` | collection, set by script | B-027 case pre-request: `bBuyerToken` with one character of its third part changed (§9.5.1) | B-027 |
| `bExpiredToken`, `bControlToken` | collection, set by script | B-028 setup pre-request: payload of the buyer with `exp` in the past / in the future, signed with `bJwtKey` (§9.5.1) | B-028 case request / B-028 control request |
| `bCartTotal` | collection, set by script | test script of the case's last cart request (§9.5.3). B-015: 0 (Σ over an empty cart, its Preconditions). B-031: from the admin's `GET /api/cart` | the case body (`<cart total>`), the read-back tests |
| `bCartTotal1`, `bCartTotal2` | collection, set by script | B-023, B-046: after the first and the second cart | the setup checkout (total 1), the case body (total 2), the read-backs |
| `bOtherTotal` | collection, set by script | B-034: 1 × `bP1Price` | the other user's setup checkout and its read-back tests |
| `bOtherOrderId` | collection, set by script | B-032, B-034: field `id` of item 0 of the other user's `GET /api/orders/my-orders`, after a precondition `length == 1` (decision row "§1.1 Q9, Q10"; `code-facts.md`, read-back shapes of pool B) | B-032 path; B-034 body |
| `bOwnOrderId` | collection, set by script | B-047: the same, from the buyer's list | B-047 path |
| `bAdminOldTotals`, `bAdminAddCount` | collection, set by script | B-031: the `total_amount` values of the admin's `GET /api/orders/my-orders` before the checkout; the number of extra P1 added | B-031 loop and its precondition |
| `bBody`, `bCartBody` | local (`pm.variables`) | pre-request script: the row's body template with its markers replaced (data folders); a cart body built with `JSON.stringify` (§9.5.3) | raw body `{{bBody}}` / `{{bCartBody}}` of that request |
| `caseId`, `title`, `body`, `expectedStatus`, `statusAssumption` | data | data file row (§9.4) | data-driven folders only; same column names as pool A §5 |

### 9.3 Test data and reset

**What each case creates** (from the Preconditions columns; counts are agent counts, assuming every call behaves as the cases expect):

| Data | Created by | Amount per full pool B run |
| --- | --- | --- |
| Users | every case except B-031 registers one buyer; B-019, B-032, B-033, B-034, B-050 also an other user | 49 buyers + 5 other users = 54 new users |
| Cart rows | every case except B-015 (empty cart on purpose) and the first call of B-049; held in memory per user id (`code-facts.md`, read-back shapes of pool B) | 1–2 rows per cart |
| Orders | each `2xx` checkout: 12 accepted data rows + 16 single cases (B-016..B-019, B-022..B-024, B-031, B-033..B-036, B-043, B-048..B-050); setup checkouts of B-021, B-023, B-032, B-034, B-046, B-047 | 34 orders, one of them the admin's (B-031) |
| Profile | B-020 (`PUT /api/users/me`, its own buyer) | 1 |
| Products | none (the add-products branch of decision 4 runs only if fewer than two exist) | 0 |

**What a backend start resets.** Every start drops and re-seeds the database (users, products, categories; no orders: `code-facts.md` row 1) and empties every cart (carts live in memory, `code-facts.md`, read-back shapes of pool B). `scripts/with_backend.sh` starts a fresh backend for every call and refuses if something already answers on port 3000 (`CLAUDE.md` › Parallel sessions). So each `with_backend.sh` call starts from the seed state.

**Does pool B need a fresh backend?** Not for correctness of the per-case data: users are new per case, e-mails carry a timestamp. Only B-031 uses seed data (the admin's orders and cart). Its audit correction makes it pass on a used backend as well: `<cart total>` must differ from every earlier admin order total, and the total is computed over every row of the admin cart (`02_audit.md` §1 B-031). A fresh backend per run keeps the official runs comparable (as pool A §1) and keeps B-031's cart free of rows from an earlier failed run. Options (decision 1):

- **(a) One `with_backend.sh` call per Newman run (recommended, agent judgement).** Each of the three runs of §9.1 starts from the seed. The evidence folder of each run states "fresh backend, re-seeded" (shared rules §2, "Against what"). Cost: three backend starts per official run.
- (b) One `with_backend.sh` call for the three runs (a small script runs them one after another). The data runs then see the users and orders of the main run. No case is affected (none of the data rows uses the admin). It saves two starts, but the evidence folders no longer each start from a known state.
- (c) No restart rule (dev runs against whatever backend is up). Not possible in these sessions: `with_backend.sh` is the only allowed way to use the backend (`CLAUDE.md` › Parallel sessions).

**Pools B and C never share a run.** Pool C writes products (`POST`, `PUT`, `DELETE /api/products`, `CLAUDE.md` › Selected APIs). If it ran in the same backend before pool B's setup, P1 could be a product pool C created or re-priced; if it ran between pool B's setup and a case, `bP1Price` would be stale and every `<cart total>` wrong. What keeps them apart:

- the lock of `with_backend.sh`: one backend at a time, re-seeded at each start (`CLAUDE.md` › Parallel sessions);
- every pool B Newman command selects only `FR-08 …` folders with `--folder`, never the whole collection and never an `FR-15` folder (agent judgement);
- pool B's variables are all `b…`; pool B reads no environment token (§9.2);
- data files `fr08_*` only.

The CI run of the whole collection is decided after both pools (`CLAUDE.md` › Parallel sessions, "Left for after both pools finish"). In collection order pool B runs before pool C, so pool C's product changes come after pool B's reads; this is noted for that step and `Not verified` here.

**On a rerun.** On a fresh backend (option a), a rerun is identical to the first run: new timestamps, new users, the admin back to no orders. A rerun of one folder (`--folder "FR-08 Setup" --folder "<folder>"`) needs nothing else, because each case sets up its own data. A rerun on a used backend (option b, or two Newman commands in one `with_backend.sh` call) still works: e-mails are new; B-031 handles the admin's earlier orders by its loop (at most 3 extra P1, §9.5.4) and fails at its precondition only if the admin cart holds a product other than P1 / P2 (agent judgement: such a row cannot come from pool B).

### 9.4 Data-driven folders

Two groups share one request, the same setup and the same assertion lines, and differ only in the body (and, for the rejected group, the flag that covers the status). JSON data files, as pool A §5 (decided, pool A decision 10).

| Folder | Data file | Columns | Cases (one row each) |
| --- | --- | --- | --- |
| `FR-08 Accepted bodies (data-driven)` | `postman/data/fr08_accepted_bodies.json` | `caseId`, `title`, `body` (raw text template; marker `<CART_TOTAL>` replaced by `bCartTotal` as a JSON number), `expectedStatus` (`2xx` in every row), `statusAssumption` (`false` in every row) | B-001, B-002, B-003, B-004, B-005, B-006, B-007, B-014, B-037, B-042, B-044, B-045 (12) |
| `FR-08 Rejected bodies (data-driven)` | `postman/data/fr08_rejected_bodies.json` | the same columns; `expectedStatus` `400` and `statusAssumption` `true` in every row (`## 0` mapping; decision row "`## 0` – status code mapping"); `body` empty for B-040 | B-008, B-009, B-010, B-011, B-012, B-013, B-038, B-039, B-040 (9) |

**Requests of each data folder, in order** (default cart of `## 0`):

1. `FR-08 <group> setup register buyer` (unsets the case-level values; e-mail from `{{caseId}}`);
2. `FR-08 <group> setup login buyer`;
3. `FR-08 <group> setup cart add P1` (2 × P1; its test script sets `bCartTotal` = 2 × `bP1Price`);
4. `FR-08 <group> case request` (`POST /api/checkout`, buyer token, `Content-Type: application/json`, raw body `{{bBody}}`);
5. `FR-08 <group> read-back orders` (`GET /api/orders/my-orders`, buyer token);
6. `FR-08 <group> read-back cart` (`GET /api/cart`, buyer token).

**Tests of each row**, each named with `{{caseId}}` (skill › Collection design; results built with `newman_results.py --id-from assertion`, skill › Run and triage step 4):

- Accepted group (`## 0` "Checkout success"; every row's Expected assertions): status `2xx`; `read-back: GET /api/orders/my-orders → body length == 1`; `… every body[*].total_amount == <cart total>`; `… every body[*].status == "pending"`; `read-back: GET /api/cart → body length == 0`.
- Rejected group (`## 0` "Checkout rejection"; every row): status `400 (assumption)`; `no internal detail`; `read-back: GET /api/orders/my-orders → body length == 0`; `read-back: GET /api/cart → body length == 1`.

The body column holds the text exactly as Request data writes it, with `<cart total>` written as `<CART_TOTAL>`. Notes on single rows:

- B-008: the closing brace is missing on purpose (raw text, as pool A's A-003 / A-014).
- B-039: the body is the JSON string `"123 Le Loi, TP.HCM"`, quotes included.
- B-040: empty `body` → 0 body bytes (pool A pre-run P3). The request still carries `Content-Type: application/json`, as pool A's A-002 / A-013 in their data folder did; Request data says only `none` (decision 7).
- B-045: `1e20` stays literal in the data file's string; it is never built with `JSON.stringify`, which would print `100000000000000000000` (§9.6).
- B-042: UTF-8 text with diacritics, written as is in the data file.

**Kept out of the data folders, with the reason** (agent judgement, the same rules as pool A §5):

- **B-036, B-043, B-048:** accepted bodies, but each has the extra test `no internal detail`. A column that switches a test on or off would put a check inside an `if` (skill › Review the requests). Three rows do not justify a third data run. B-048 is also at risk (§9.6).
- **B-035:** two body tests on the checkout response (`body.password absent`, `body.token absent`).
- **B-015:** empty cart, other setup and other read-back (`GET /api/cart → body length == 0`).
- **B-016, B-017, B-018, B-019, B-020:** each has its own cart or profile setup.
- **B-021..B-024, B-046, B-049:** a setup checkout before the case.
- **B-025..B-031 (auth matrix):** they differ in the `Authorization` header, not in the body: one has no header (B-025), two need a token built by a script (B-027, B-028, with a control request for B-028), two are at risk (B-029, B-030), and B-031 uses the admin. A third data folder keyed on a header column is decision 3 option (d).
- **B-032, B-047:** another endpoint (`GET /api/orders/:id`).
- **B-033, B-034, B-050:** an other user and read-backs with its token.
- **B-041:** a header difference (`Content-Type: text/plain`), as pool A's A-075.

### 9.5 From the case columns to requests

Pool A §7.1 applies, with the differences below.

#### 9.5.1 Auth column and the auth matrix

Every pool B request sets `auth` to `noauth` and sends the credential as an explicit `Authorization` header (agent judgement): an inherited or helper-built auth could add a second `Authorization` header or a `Bearer` the case does not want (B-025, B-029, B-030).

| Auth in the case | Header sent | Source |
| --- | --- | --- |
| `buyer token` | `Authorization: Bearer {{bBuyerToken}}` | [API] §4 header note |
| `admin token` (B-031) | `Authorization: Bearer {{bAdminToken}}` | [API] §4; §1.1 Q12 |
| `none` (B-025) | no `Authorization` header at all | `## 0` mapping |
| `malformed token` (B-026) | `Authorization: Bearer {{bMalformedToken}}` = `Bearer not-a-jwt` | decision row "§1.1 Q18" |
| `forged token` (B-027) | `Authorization: Bearer {{bForgedToken}}`. Built in the case's pre-request script from `bBuyerToken`: the **first** character of the third dot-separated part (the signature) replaced by another base64url character (`A`, or `B` if it already is `A`). The first character is chosen because the last character of a 43-character HS256 signature carries 2 unused bits, so changing it might not change the decoded signature (agent judgement). Precondition test: `bForgedToken` ≠ `bBuyerToken`, three parts | Q18 ("one character of its signature changed") |
| `expired token` (B-028) | `Authorization: Bearer {{bExpiredToken}}`. Built in the pre-request script of `B-028 setup control token`: payload = the buyer's real payload (`id`, `role` decoded from the middle part of `bBuyerToken`), `exp` = now − 3600 s for `bExpiredToken` and now + 3600 s for `bControlToken`; header `{"alg":"HS256","typ":"JWT"}`; signature HMAC-SHA256 over `<header>.<payload>` with `bJwtKey`, base64url (CryptoJS in the sandbox). Precondition tests: payload `id` == `bBuyerId` (`02_audit.md` §1 B-028); `B-028 setup control token` (`GET /api/cart` with `bControlToken`) is accepted (status `2xx`, agent judgement). The control shows that key and algorithm are right, so a `401` of the case comes from `exp`, not from a bad signature | `code-facts.md`, JWT row; decision row "§1.3–§4 B-028". `HS256`: `[ASSUMPTION] HS256 – reason: jwt.sign is called with no algorithm option (code-facts.md, JWT row), and HS256 is the library default – based on: agent judgement; checked by the control request` |
| `header: Authorization="Bearer "` (B-029, Auth `malformed token`) | the header value `Bearer` followed by one space, written literally in the request | Request data; decision row "§1.2 Q1". At risk, §9.6 |
| `header: Authorization=<buyer token>` (B-030, Auth `buyer token`) | `Authorization: {{bBuyerToken}}`, no scheme, for the case request only | Request data; skill › From the case format ("A `header:` in Request data overrides the transport for that case only"). At risk, §9.6 |

Requests with a body send `Content-Type: application/json` explicitly (pool A §6), except B-041 (`text/plain`, §9.6) and B-040 (no body, §9.4). GET requests send no `Content-Type`.

#### 9.5.2 Read-back forms

A case has up to three read-back requests. Each line of Expected assertions becomes one `pm.test` named `<ID> <the line>` in the read-back request of its endpoint and token (skill › From the case format to a request):

| Line form | Request | Token |
| --- | --- | --- |
| `read-back: GET /api/orders/my-orders → …` | `<ID> read-back orders` | the case's own credential: buyer token; B-031 admin token; B-030 the buyer token with `Bearer` (the header override is for the case request only) |
| `read-back: GET /api/cart → …` | `<ID> read-back cart` | as above |
| `read-back (buyer token): …` (B-025..B-029) | `<ID> read-back orders (buyer token)`, `<ID> read-back cart (buyer token)` | `bBuyerToken`, because the case's own credential is missing or invalid (decision row "§1 B-025..B-029, B-034") |
| `read-back (other user's token): …` (B-019, B-033, B-034, B-050) | `<ID> read-back cart (other user's token)` (B-019) or `<ID> read-back orders (other user's token)` (B-033, B-034, B-050) | `bOtherToken` (decision rows "§1.3–§3 B-019, B-033", "§1 B-025..B-029, B-034") |

Request names start with the case ID, so `newman_results.py` counts them for the case (pool A "Orchestrator review", row "How `newman_results.py` groups the setup requests").

List forms (skill; `code-facts.md`: both read-backs answer JSON arrays):

- `body length == n` → `pm.expect(list).to.have.lengthOf(n)`; B-031's `body length >= 1` → `pm.expect(list.length).to.be.at.least(1)`;
- `every body[*].total_amount == <cart total>` → one `pm.expect(list.every(o => o.total_amount === total)).to.be.true`; `some` → `list.some(…)`;
- a body that is not a JSON array fails the test (no `if` around it; pool A §6 "Helpers").

`every` is true on an empty list; each case pairs it with a `body length` line, so an empty list still fails the case (agent check of the case tables). Totals are compared as JSON numbers with no conversion (agent judgement: a conversion would accept a string `"400000"`).

Test names keep the placeholder text (`<cart total>`), so names are the same in every run; the value used is printed with `console.log` (agent judgement).

#### 9.5.3 `<cart total>` and the body placeholders

- **`<cart total>`** is computed in the test script of the case's last cart request, from the run-level catalogue prices, never from a response of the checkout or the read-back (`## 0` "Products and cart"; skill › Requests of one API "No assertion value may come from a response observed by the agent"):
  - default cart: 2 × `bP1Price`; B-016: `bP1Price` + 3 × `bP2Price`; B-017: 2 × `bP1Price` (two calls of quantity 1); B-018: 2 × `bP1Price` (the cart row carries price `1`); B-019: 1 × `bP1Price`; B-015: 0;
  - B-023, B-046: `bCartTotal1` = 2 × `bP1Price`, `bCartTotal2` = 1 × `bP1Price`; B-034: `bOtherTotal` = 1 × `bP1Price`;
  - B-031: Σ catalogue price × `quantity` over every row of the admin's `GET /api/cart` (`02_audit.md` §1 B-031), using `bP1Price` / `bP2Price` for rows whose `id` is P1 / P2 (cart rows are the item bodies sent with `POST /api/cart`, `code-facts.md`, read-back shapes of pool B). A row of another product fails the precondition (agent judgement, §9.3).
- **Cart bodies** are built in the pre-request script with `JSON.stringify({id, name, price, quantity})` into `bCartBody`, so a product name with a quote cannot break the JSON (agent judgement).
- **Body placeholders of the case request:**

| Placeholder in Request data | In the request |
| --- | --- |
| `<cart total>`, `<cart total 2>` | `{{bCartTotal}}`, `{{bCartTotal2}}`, unquoted (a JSON number); data rows: marker `<CART_TOTAL>` |
| `<other user id>` (B-033) | `{{bOtherId}}`, unquoted |
| `<other order id>` (B-034 body; B-032 path) | `{{bOtherOrderId}}`, unquoted in the body; path `/api/orders/{{bOtherOrderId}}` |
| `<own order id>` (B-047) | path `/api/orders/{{bOwnOrderId}}` |
| `<buyer token>` (B-030 header) | `{{bBuyerToken}}` |
| `"123 Le Loi, TP.HCM"` and the other literal values | sent exactly as written (B-036's quotes, B-037's `<script>`, B-043's spaces, B-048's `\n`: §9.6) |

#### 9.5.4 Requests per case (single-request folders)

"buyer" = `setup register buyer` + `setup login buyer`; "other" = the same for the other user; "cart k × P" = one `POST /api/cart`. Every setup request has its precondition test (pool A decision 4): register `200` and `id` present ([API] §1.1 l. 21); login `200` and `token` present ([API] §1.2); a cart call `2xx`, a profile update `2xx` (agent judgement: [API] §4.2, §2.2 state no status); a setup checkout that "returned 2xx" `2xx`; a setup checkout that is "refused" any `4xx` (pool A §6); a setup `my-orders` read `length == 1`.

| Case | Setup requests | Case request | Read-backs |
| --- | --- | --- | --- |
| B-015 | buyer (no cart) | checkout, total 0 | orders, cart |
| B-016 | buyer; cart 1 × P1; cart 3 × P2 | checkout | orders, cart |
| B-017 | buyer; cart 1 × P1; cart 1 × P1 again | checkout | orders, cart |
| B-018 | buyer (precondition `bP1Price` ≠ 1); cart P1 with price 1, quantity 2 | checkout | orders, cart |
| B-019 | buyer; other; buyer cart 1 × P1; other cart 3 × P2 (other token) | checkout | orders, cart; cart (other user's token) |
| B-020 | buyer; `PUT /api/users/me` with the profile of the Preconditions; cart 2 × P1 | checkout without `shipping_address` | orders, cart |
| B-021 | buyer; cart 2 × P1; first checkout (`2xx`) | checkout again | orders, cart |
| B-022 | buyer; cart 2 × P1; checkout without `shipping_address` (`4xx`) | checkout | orders, cart |
| B-023 | buyer (precondition `bP1Price` ≠ 0); cart 2 × P1; first checkout with `bCartTotal1` (`2xx`); cart 1 × P1 | checkout with `bCartTotal2` | orders, cart |
| B-024 | buyer; cart 2 × P1; checkout with no `Authorization` (`4xx`) | checkout with the buyer token | orders, cart |
| B-025 | buyer; cart 2 × P1 | checkout, no `Authorization` | orders, cart (buyer token) |
| B-026 | as B-025 | checkout, `Bearer not-a-jwt` | as B-025 |
| B-027 | as B-025 (the case pre-request builds `bForgedToken`) | checkout, forged token | as B-025 |
| B-028 | as B-025; `setup control token` (builds both tokens; `GET /api/cart` with `bControlToken`) | checkout, expired token | as B-025 |
| B-029 | as B-025 | checkout, `Authorization: Bearer ` | as B-025 |
| B-030 | as B-025 | checkout, `Authorization: <token>` | orders, cart (plain form, buyer token) |
| B-031 | admin login (`bAdminToken`); admin orders before (stores `bAdminOldTotals`); admin cart 2 × P1; admin cart read (computes `bCartTotal`; while it equals an old total, setNextRequest to "admin cart 1 × P1" and read again, at most 3 times, agent judgement) | checkout, admin token | orders, cart (admin token) |
| B-032 | buyer; other; other cart 1 × P1; other checkout, total `1` (`2xx`); other `my-orders` (stores `bOtherOrderId`) | `GET /api/orders/{{bOtherOrderId}}`, buyer token | none (no state change) |
| B-033 | buyer; other (stores `bOtherId`); buyer cart 2 × P1 | checkout with `"user_id"` | orders, cart; orders (other user's token) |
| B-034 | buyer (precondition `bP1Price` ≠ 0); other; other cart 1 × P1; other checkout with `bOtherTotal` (`2xx`); other `my-orders` (stores `bOtherOrderId`); buyer cart 2 × P1 | checkout with `"id"` | orders, cart; orders (other user's token) |
| B-035 | buyer; cart 2 × P1 | checkout (tests `body.password absent (assumption)`, `body.token absent (assumption)` on its response) | orders, cart |
| B-036 | buyer; cart 2 × P1 | checkout, SQL metacharacters in the address | orders, cart |
| B-041 | buyer; cart 2 × P1 | checkout, `Content-Type: text/plain` | orders, cart |
| B-043 | buyer; cart 2 × P1 | checkout, spaces around the address | orders, cart |
| B-046 | buyer (precondition `bP1Price` ≠ 0); cart 2 × P1; first checkout with `bCartTotal1` (`2xx`); cart 1 × P1 | checkout without `shipping_address` | orders, cart |
| B-047 | buyer; cart 2 × P1; checkout (`2xx`); buyer `my-orders` (stores `bOwnOrderId`) | `GET /api/orders/{{bOwnOrderId}}` | none (the case changes nothing) |
| B-048 | buyer; cart 2 × P1 | checkout, `\n` in the address | orders, cart |
| B-049 | buyer; checkout with an empty cart, total `0` (`4xx`); cart 2 × P1 | checkout | orders, cart |
| B-050 | buyer; other; buyer cart 2 × P1 | checkout | orders, cart; orders (other user's token) |

**`(assumption)` suffix** (pool A decision 5 option a): the status tests of the 21 cases flagged with the `## 0` status mapping (B-008..B-013, B-015, B-020, B-021, B-025..B-030, B-032, B-038..B-041, B-046) and the two body tests of B-035 ([OWASP-API] API3). Total 22 flagged cases, all automated (agent count from the Flag columns after the audit corrections: the 20 flags of the generation header, plus B-041's new `[ASSUMPTION]`, plus B-046; B-028 and B-037 lost their `[NEEDS_CONFIRMATION]`). The orchestrator may recount them with `build_test_cases_xlsx.py`, as for pool A.

### 9.6 Cases not automated or at risk

No case is left unautomated by its Flag. The cases below are written only after a pre-run shows the mechanism works (shared rules §2: run plan, evidence folder). A pre-run checks the request that leaves Newman, or the validity of the test data; it reads no response value to use as an expected result (skill › Integrity). If a pre-run fails, the case gets a line in `04_execution.md` with the reason, as pool A did for A-043.

| Case | State | Reason | What the pre-run must show |
| --- | --- | --- | --- |
| B-028 | At risk | The key is now in `code-facts.md` (JWT key row, orchestrator 09/12/2026). Open: HMAC-SHA256 with CryptoJS in the Newman 6.2.3 sandbox, and the `HS256` `[ASSUMPTION]` (§9.5.1) | Against the backend (through `with_backend.sh`): the control token (same payload, `exp` in the future) is accepted on `GET /api/cart`, and the decoded payload of `bExpiredToken` has `exp` < now and the buyer's `id`. `Not verified: CryptoJS.HmacSHA256 in Newman 6.2.3 and acceptance of a token signed by a script – nothing was run in this step`. If the control is refused: the key or algorithm is wrong, B-028 is not automated until fixed |
| B-029 | At risk | The header value is `Bearer` followed by one space and nothing else (Request data). Postman / Newman, or the HTTP layer, may trim the trailing space or drop a header that looks empty | Sent once to the local echo listener used by pool A's pre-run (`postman/probes/echo_server.js`, pool A "Pre-run results"; not the backend): the raw request shows exactly one `Authorization` line, and its bytes (with or without the trailing space). `Not verified: whether Newman 6.2.3 keeps the trailing space of a header value – nothing was run in this step`. If the space is trimmed, the student decides whether `Authorization: Bearer` still represents the case (decision 6) |
| B-030 | At risk | `Authorization: <token>` without the scheme must leave as written, with no `Bearer` added and no second `Authorization` header (request `auth` `noauth`, §9.5.1) | Echo listener: one `Authorization` line whose value is the token alone. The same probe checks B-025: no `Authorization` line at all. `Not verified – nothing was run in this step` |
| B-041 | At risk | The valid JSON body must leave with `Content-Type: text/plain` only. A raw body with the JSON language adds `application/json` by itself (pool A pre-run P1, P2) | Proposed mechanism (agent judgement, from pool A's result): raw body with no JSON language option, `protocolProfileBehavior.disabledSystemHeaders` `{"content-type": true}`, and an explicit header `Content-Type: text/plain`. Echo listener: exactly one `Content-Type` line `text/plain`, body bytes unchanged. `Not verified: disabledSystemHeaders together with an explicit Content-Type header – pool A tested it with no Content-Type at all` |
| B-045 | At risk | The raw body must carry the characters `1e20`. A body built with `JSON.stringify` or a number variable would send `100000000000000000000`, which is another value of the same class but not the student's case | Echo listener: the body bytes contain `1e20` after the marker `<CART_TOTAL>` was replaced in the template. `Not verified – nothing was run in this step` |
| B-048 | At risk | The JSON text must contain a backslash and `n` (the JSON escape, Target of B-048) inside the string, not a raw line feed. In a data file or a script string, `\n` written once becomes a real line feed, which makes the JSON invalid and the case would fail for a reason that is not its own | The request is written with `\\n` in the collection JSON (single request, §9.4). Echo listener: the body bytes show `5c 6e` (`\` `n`) and no `0a` inside the address. `Not verified – nothing was run in this step` |
| B-042 | Automated; check in the same probe | Diacritics must leave as UTF-8 | Echo listener: the address bytes are UTF-8 (for example `Lê` = `4c c3 aa`). `Not verified – nothing was run in this step` |
| B-031 | Automated; mechanism to check in the review run | Its loop (extra P1 while the total equals an earlier admin order total) uses `pm.execution.setNextRequest`, verified for pool A (P5). On a fresh backend the loop never runs (no admin order) | `Not verified: the loop branch itself runs only on a used backend – not run` |
| Every case | Precondition | `FR-08 Setup` needs at least two products. `code-facts.md` row 1 says the start seeds products but gives no count | The first dev run shows the precondition `at least 2 products` passing on a fresh backend. `Not verified: number of seeded products – not in code-facts.md, the backend code is outside this step` (decision 4) |

The probe collection for the echo pre-run would be pool B's own file, `postman/probes/pool-b_prerun.postman_collection.json` (agent judgement, by analogy with pool A's `pool-a_prerun…`). `Not verified: the port of postman/probes/echo_server.js and whether it can run while the other pool holds the backend lock – the file was not opened in this step`.

### 9.7 Decisions needed

**All items were decided by the student on 09/12/2026: the recommendation of each one** (prompt "đồng ý với các đề xuất của bạn, làm tiếp đi"; C-066..C-070 stay not automated while §1.1 Q6 is open). The open points left are the `Not verified` items, answered by the pre-run of the requests step.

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
   - *Issue:* B-028 signs a token with the backend's key (decision row "§1.3–§4 B-028"). The key value is now in `code-facts.md` (JWT key row, orchestrator 09/12/2026); it must be stored somewhere the pre-request script can read.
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

### 9.8 Not verified

- Resolved by the orchestrator after this draft: the value of SECRET_KEY is in `code-facts.md` (JWT key row).
- `Not verified: CryptoJS.HmacSHA256 in the Newman 6.2.3 sandbox, and the HS256 [ASSUMPTION] – nothing was run in this step.`
- `Not verified: number of products seeded at a backend start – code-facts.md row 1 gives no count.`
- `Not verified: with several --folder options Newman runs the folders in collection order (needed for FR-08 Setup first) – listed as not verified in pool A's design; pool A's pre-run P6 checked only the selection of a nested folder.`
- `Not verified: the interface of scripts/with_backend.sh and its nesting with run_with_evidence.sh – the script was not opened; only its description in CLAUDE.md was read.`
- `Not verified: port of postman/probes/echo_server.js – not opened in this step.`
- `Not verified: how the CI group selection of the collection-level script (knownDefectCases) skips a data-driven row of pool B – ci/CI_REPORT.md and the collection file were not opened in this step.`
- `Not verified: the shape of the GET /api/orders/:id response (B-032, B-047 assert body.total_amount / body.status on an object) – code-facts.md names only the shapes of GET /api/cart and GET /api/orders/my-orders. The case assertions stand as written; a different shape shows as a failure for triage.`
- The B-029, B-030, B-041, B-045, B-048, B-042 and B-031 items of §9.6.

### 9.9 Orchestrator review (09/12/2026)

Checks and changes made by the orchestrator on the sub-agent's draft before it was placed here (run record `apis/pool-b/agent-runs/13_collection-design_output.md`):

| Point | Check | Result / change |
| --- | --- | --- |
| The signing key of B-028 was `[BLOCKED]` | Read `server.js` l. 9, 51 | Added to `code-facts.md` (JWT key row: the key, HS256); the `[BLOCKED]` lines of §9.2, §9.6 and §9.8 are updated. Decision 5 (where the key is kept) stays open |
| Seed products (decision 4) | Read `database.js` l. 97–102 | 5 products are seeded (`code-facts.md`, seed row), so P1 = id 1 and P2 = id 2 always exist after a start: under option a no add-products branch is needed |
| Catalogue price read by `GET /api/products/:id` (§9.2 `bP1Price`, `bP2Price`) | Read `server.js` l. 159–165 | For an **even** id the backend turns `price` into a string (`code-facts.md`, `GET /api/products/:id` row). P2 is id 2, so `bP2Price` must be stored with `Number(…)` before any `<cart total>` is computed (the setup is a computation, not an assertion; no case's expected value changes) |
| B-043, B-048 Target text still said "expected result open" | `03_extension.md` | Wording updated in the extension file (decision rows "§3 B-043", "§3 B-048") |
| File access of the sub-agent | Run record | Only the permitted files were opened |

### 9.10 Pre-run results (09/12/2026)

Agent runs of `postman/probes/pool-b_prerun.postman_collection.json` (two top-level folders `F-Setup`, `F-Case`; every request `noauth`) against a local listener on `127.0.0.1:3998`, and an offline check of the tokens with `postman/probes/pool-b_token_check.js`. Nothing was sent to the system under test, and the backend was not started. Newman 6.2.3, Node v22.22.1, `jsonwebtoken` 9.0.3 (the library of `eshop-sut/backend`). The tokens use a sample payload `{ "id": 9999, "role": "user" }`, because no login is possible without the backend.

Evidence folders:

- `evidence/runs/20261209-0225_prerun-pool-b-1/`: probe run against `postman/probes/echo_server.js` (Node `http` module), with `--folder F-Case --folder F-Setup`. Exit code 0; 13 requests, 20 assertions, 0 failed (`console.log` l. 230–241). It shows what a Node HTTP server receives after parsing.
- `evidence/runs/20261209-0226_prerun-pool-b-2/`: the same probe, the same command, against a raw TCP listener on the same port. That listener answers with the header lines exactly as received (no trimming, duplicate lines kept) and the body bytes in hex. Exit code 0; 13 requests, 26 assertions, 0 failed (`console.log` l. 333–344). Why this second run: a Node `http` listener trims a trailing space from a header value and keeps only one of two `Content-Type` lines, so `echo_server.js` cannot show P1's bytes or a duplicate header line (run 1 l. 114 shows `"Bearer"`, against `"Bearer "` in run 2 l. 154). The listener is `postman/probes/raw_listener.js` (written by the sub-agent as a scratch script, copied into the repository by the orchestrator so the run can be repeated).
- `evidence/runs/20261209-0226_prerun-pool-b-3/`: offline token check of the tokens that run 1 sent (read from the `authorization` header echoed in `…-1/report.json`). Each token is verified with `jsonwebtoken` and the key of `code-facts.md` (JWT key row). Exit code 0; 7 expectations, 7 met (`console.log` l. 9–18, 20).

| Point | Case | Result | Evidence (folder, file and line) | Consequence for the request |
| --- | --- | --- | --- | --- |
| P1 | B-029 | **Kept.** Newman sends exactly one line, `Authorization: Bearer ` (`Bearer`, one space, nothing else). The line's hex ends `…42 65 61 72 65 72 20`. Newman's report records the header value `"Bearer "`. A Node `http` listener receives the value as `"Bearer"`: the receiving parser trims the space, not Newman | `…-2/console.log` l. 146, 154–159; `…-1/console.log` l. 106–116 (l. 114 `"Bearer"`) | Written as planned: header value `Bearer ` typed literally, request `noauth`. For triage only: a server built on Node's `http` module sees `Bearer` without the space. The case's bytes leave Newman as designed, so no option is needed |
| P2 | B-030 | **As written.** One `Authorization` line whose value is the token alone: no `Bearer` added, no second line | `…-2/console.log` l. 182, 192–193; `…-1/console.log` l. 129–140 | Written as planned: `Authorization: {{bBuyerToken}}`, `noauth` |
| P3 | B-025 | **No header.** With `noauth` and no `Authorization` header, no `Authorization` line is sent | `…-2/console.log` l. 205, 212–213; `…-1/console.log` l. 145–153 | Written as planned |
| P4 | B-041 | **Works.** Raw body with no language option, `protocolProfileBehavior.disabledSystemHeaders` `{"content-type": true}`, explicit header `Content-Type: text/plain`. Exactly one `Content-Type` line, `text/plain`. The body arrives unchanged (66 bytes) | `…-2/console.log` l. 226–227, 234–236; `…-1/console.log` l. 158–168 | Written with this mechanism (§9.6 proposal) |
| P5 | B-045 | **Literal kept.** The text template `{"total_amount": 1e20, …}`, passed through the marker replacement as text (no `JSON.stringify`), arrives as `"total_amount": 1e20,`, byte for byte equal to the template | `…-2/console.log` l. 260–264; `…-1/console.log` l. 172–189 | Written as planned in the accepted data folder. The probe held the template in a collection variable, not in a `-d` data file (see "Not verified") |
| P6 | B-048 | **Escape kept.** The raw body written with `\\n` in the collection JSON arrives with the bytes `5c 6e` (`\`, `n`) and no `0a`. The body is valid JSON, and its parsed address holds one line feed | `…-2/console.log` l. 291–295; `…-1/console.log` l. 202–207 | Written as planned: single request, `\\n` in the collection JSON |
| P7 | B-042 | **UTF-8.** `"12/4A Lê Lợi, P. Bến Nghé, Q.1, TP.HCM"` in the body: 86 characters, `bodyLength` 92 = its UTF-8 byte length. `Lê` = `4c c3 aa`, and the body decodes back unchanged | `…-2/console.log` l. 322–330; `…-1/console.log` l. 222–228 | Written as planned in the accepted data folder (template path: see "Not verified") |
| P8 | run order | **Collection order.** With `--folder F-Case --folder F-Setup` (reverse order on the command line), `F-Setup` ran first, then `F-Case` (order `F-Setup > F-Case` in both runs) | `…-1/console.log` l. 8–12, 97–101; `…-2/console.log` l. 8–12, 129–133; command in `…-1/command.txt` | `FR-08 Setup` runs first because it is the first sub-folder in the collection, whatever the order of the `--folder` options. Keep it first in the collection. Shown for top-level folders only (see "Not verified") |
| P9 | B-028 | **`TokenExpiredError`** (`jwt expired`). The expired token (header `{"alg":"HS256","typ":"JWT"}`, payload `{"id":9999,"role":"user","exp":<built at − 3600>}`) was signed with `CryptoJS.HmacSHA256` in the Newman sandbox. It verifies when `exp` is ignored, so only `exp` refuses it | `…-3/console.log` l. 3, 7–11; tokens built at `…-1/console.log` l. 18–31 | The B-028 builder works as written in §9.5.1. The sandbox prints a deprecation notice for the global `CryptoJS` (`…-1/console.log` l. 16–17): the request may use `require('crypto-js')` instead (agent judgement; same library) |
| P10 | B-028 | **Verifies.** Control token (same payload, `exp` = built at + 3600): `jwt.verify` returns the payload | `…-3/console.log` l. 4, 12–13 | The control request `B-028 setup control token` can stay as designed. Its acceptance by the running backend is still checked in the first dev run (see "Not verified") |
| P11 | B-027 | **`JsonWebTokenError: invalid signature`.** The forged token (base token with the first signature character `I` replaced by `A`) is refused, while the unforged base token verifies. Their decoded signature bytes differ | `…-3/console.log` l. 5–6, 14–18; base and forged at `…-1/console.log` l. 20–22, 29–31 | The forging rule of §9.5.1 (first character, `A` or `B`) works as written |

No point failed, so no fallback option is needed for B-025, B-027..B-030, B-041, B-042, B-045 or B-048.

Not verified:

- `Not verified: the -d data-file path for B-045 and B-042 – the probe held the body template in a collection variable (read from the collection JSON file), not in a Newman data file. The first dev run of the accepted data folder shows it (the same tests can be kept there).`
- `Not verified: the run order when the selected folders are sub-folders of "Pool B – FR-08 Checkout" – P8 used two top-level folders, as briefed.`
- `Not verified: acceptance of a script-signed token by the running backend, and the backend's own verify options – the backend was not started and its code was not read in this step. The control request of the first dev run checks it.`
- `Not verified: tokens built from a real login token – the base token is a sample built in the sandbox with payload { id: 9999, role: "user", iat }, because no login is possible without the backend.`

Orchestrator review (09/12/2026): exit codes 0, 0 and 0 re-read from `exit_code.txt`; re-opened `…-1/console.log` l. 114 (`"Bearer"` after Node parsing), `…-2/console.log` l. 146–159 (one raw line `Authorization: Bearer `, hex ending `20`) and l. 291–295 (`5c 6e`, no `0a`), and `…-3/console.log` l. 1–20 (all expectations met, `jsonwebtoken` 9.0.3); the probe targets `127.0.0.1:3998` only and no console line names port 3000; port 3998 was free after the runs. `raw_listener.js` read before it was copied: it binds to `127.0.0.1` only and answers with what it received. Every point passed, so the requests follow §9.5–§9.6 unchanged. For triage (not an expected result): the backend is a Node HTTP server, so B-029's header reaches it as `Bearer` without the space.

### 9.11 Request batches: orchestrator review (09/12/2026)

Batches: R1 `FR-08 Setup` + folder 1; R2 folders 2–3; R3 folders 4–6; R4 folder 7 (data); R5 folder 8 (data). Briefs and run records: `apis/pool-b/agent-runs/15_requests-R<n>_*`. Rules added while the requests were written:

- **`no internal detail` patterns:** every pool uses the six patterns of the pool A requests, as widened in 3080726 (stack-frame line, `node_modules`, absolute file path, SQLite name, SQL statement, `Error:` followed by a stack, raw or as an HTML page with `<br>`). The R1 sub-agents wrote their own shorter lists from §6, because their brief kept them out of pool A's folder; batch R2 replaces those lists (orchestrator, 09/12/2026; the same check for every pool, decision 9).
- **Setup request names:** a request that belongs to no case starts with `Pool <X> setup` (`Pool B setup read products`, `Pool C setup login admin`), never with `FR-08` / `FR-15`: `newman_results.py` reads `<letters>-<digits>` at the start of a name as a case ID and would count the setup folder as a case (dev runs R1 of both pools). The setup **folders** keep their names `FR-08 Setup` / `FR-15 Setup`.

| Batch | Commit | Dev run | Result (from `results.md`) | Orchestrator review |
| --- | --- | --- | --- | --- |
| R1 | 85f6deb | `evidence/runs/20261209-0237_dev-pool-b-R1/` (round 1 fix of the setup names; first run `…-0235_…`) | 6 cases, 0 passed, 6 failed | Exit code 1 re-read; 45 `X-Student-Id` lines for 45 requests; `FR-08 Setup` ran first (P8 holds for sub-folders). Failures re-opened in `console.log`: B-015 200 and an order of total 0 (l. 73–83); cart not emptied B-016..B-019 (l. 164, 238, 303, 397); B-020 200 with `shipping_address: null` (l. 455–465). Request and assertions match the final cases: candidate product defects, for the triage step. Outside the cases: B-017's two adds of P1 give two cart rows (FR-07) |
| R2 | 4bed5ae | `evidence/runs/20261209-0244_dev-pool-b-R2/` (R1 cases rerun with the pool A pattern list; round 1 fix of B-028, first run `…-0243_…`) | 17 cases, 3 passed (B-025, B-029, B-030), 14 failed | Exit code 1 re-read; 118 `X-Student-Id` lines for 118 requests. Round 1: `const CryptoJS = require('crypto-js')` clashed with the sandbox's global `CryptoJS` (run 1 `console.log`), renamed; then the control token was accepted (2xx) and the expired token's `exp` is in the past (l. 1014–1016). Remaining failures re-opened: cart not emptied (B-023, B-024, B-031); B-021 second checkout 200 and a second order; **B-022's setup precondition fails** (checkout without `shipping_address` gets 200, l. 1317, as B-020), so B-022's own class is not reached; B-026..B-028 get 403 where 401 is assumed (l. 1342–1352): specification-gap findings. B-015 and B-020 `no internal detail` still pass with the new list. Not run: B-031's extra-add loop (the fresh admin had no order) |
| R3 | 68d53d4 | `evidence/runs/20261209-0248_dev-pool-b-R3/` | 12 cases, 1 passed (B-047), 11 failed | Exit code 1 re-read; 92 `X-Student-Id` lines for 92 requests. Responses re-read in `report.json`: **B-032** `GET /api/orders/1` with the buyer token answers 200 with the other user's order (`user_id` 4, total, address): candidate product defect (object-level access); **B-041** `text/plain` body answers 500 with an HTML page `TypeError: Cannot destructure property 'total_amount' of 'req.body'` and a stack with absolute paths: candidate product defect (internal detail), 500 against the assumed 400 a specification-gap point; read-backs: no order, cart kept. B-046: checkout without `shipping_address` accepted (as B-020, B-022). **B-049's setup precondition fails** (empty-cart checkout accepted, as B-015), so its own sequence is not reached. Cart not emptied: B-033..B-036, B-043, B-048, B-050 (every other test of these passes, the B-035 `absent` tests and the B-036 injection `no internal detail` included) |
| R4 | 77e6a9c | `evidence/runs/20261209-0253_dev-pool-b-R4/` (12 iterations, `-d postman/data/fr08_accepted_bodies.json`) | 12 rows, 0 passed, 12 failed | Exit code 1 re-read; 108 `X-Student-Id` lines for 108 requests; `FR-08 Setup` ran first in every iteration. Request bodies re-read in `report.json`: B-045 left as `1e20` and B-042 as UTF-8 through the `-d` path (closes the §9.10 `Not verified` item). Every checkout answered 200 with one `pending` order. Cart not emptied in all 12 rows; the client's `total_amount` is stored instead of the cart total in 8 rows (B-002 `1`, B-003 / B-004 `null`, B-005 `"abc"`, B-006 `0`, B-007 `-200000`, B-044 `1` from `true`, B-045 `1e20`): candidate product defects ([SRS] FR-08 l. 107–108). B-014 sent `"status": "delivered"` and the order is `pending` (passes). The shared requests of a data-driven folder keep the names of §9.4 (`FR-08 accepted bodies …`): with `--id-from assertion` their tests carry the row's case ID, so they form no pseudo-case |
| R5 | 105e131 | `evidence/runs/20261209-0256_dev-pool-b-R5/` (9 iterations, `-d postman/data/fr08_rejected_bodies.json`) | 9 rows, 0 passed, 9 failed | Exit code 1 re-read; 81 `X-Student-Id` lines for 81 requests. Responses re-read in `report.json`: B-008 and B-039 answer 400 with an HTML `SyntaxError` page and a body-parser stack with absolute paths, so only `no internal detail` fails: candidate product defect (internal detail). B-009..B-013, B-038, B-040 answer `200 Checkout successful` and create an order (`shipping_address` `null`, `"123"`, `""`, `"   "`; B-038 / B-040 also `total_amount` `null`): candidate product defects (decision §1.1 Q7, Q16). Their cart read-back passes only because the cart is never emptied. The sub-agent opened the `README.md` of the R4 evidence folder as a format model (outside the brief; no value used) |

**All 50 pool B cases have requests** (29 single cases in folders 1–6, 21 data rows in folders 7–8). Results of the last dev run of each folder: 4 passed (B-025, B-029, B-030, B-047), 46 failed, every failure triaged as a candidate product defect or a specification-gap finding except B-022 and B-049, whose setup precondition fails on a product defect. Open for the student: the triage verdicts, at the triage step after the official runs.

**Request review decisions and full dev run** (student 09/12/2026, option a; `apis/pool-b/02_audit.md` §2 last row): setup reads added after the first checkout of B-021, B-023, B-046 (cart emptied; one order) and after the refused call of B-022, B-024, B-049 (no order); the B-028 `exp` precondition decodes the token sent (2d61753). Full dev run, three Newman runs as the official runs (f0b84cd): `evidence/runs/20261209-0326_dev-pool-b-full-main/` (29 cases, 4 passed), `…-0327_dev-pool-b-full-accepted/` (12 rows, 0 passed), `…-0327_dev-pool-b-full-rejected/` (9 rows, 0 passed); exit codes 1, 1, 1 and the `X-Student-Id` counts (215, 108, 81) re-read; HTML reports written. No case changed its result against the batch runs; B-021, B-023, B-046 now fail first on the new precondition (`console.log` l. 524: cart not emptied), so their own class is reported as not reached.

## 10. Pool C – FR-15 product management

**Status:** proposed by the agent on 09/12/2026; every item of §10.7 decided by the student on 09/12/2026 (the recommended answer each time, which the folders, variables and mappings below already assume; C-066..C-070 stay not automated). Pre-run results: §10.10 (every point passed).

**Input:** the 133 final cases of pool C:

- the 124 generated cases (`apis/pool-c/01_generation.md` §1.3–§4), with the audit corrections of `apis/pool-c/02_audit.md` §1 applied to C-001, C-035, C-065, C-066, C-071..C-073, C-084, C-086, C-087, C-091, C-096, C-101, C-107, C-108, C-119, C-121..C-124;
- the added cases C-125..C-133 (`apis/pool-c/03_extension.md`).

"`## 0`" means `01_generation.md` § 0. A "decision" is a row of `02_audit.md` §2, cited by its question, for example "decision §1.1 Q3". The general rules of §1–§9 hold for pool C unless this section says otherwise: request naming, the collection-level script, the assertion pattern of §6, the `no internal detail` patterns (decision 9), `(assumption)` only on the tests the flag covers (decision 5a), visible setup requests with `<ID> precondition: …` tests (decision 4a), and JSON data files.

| Item | Value for pool C |
| --- | --- |
| Endpoints under test | `POST /api/products`, `PUT /api/products/:id`, `DELETE /api/products/:id` ([API] §3.3 l. 87–99); `GET /api/products/:id` for C-133 only (`03_extension.md`) |
| Support endpoints | `POST /api/login` ([API] §1.2 l. 23–32), `GET /api/categories` ([API] §3.4 l. 103), `GET /api/products[?search=]` and `GET /api/products/:id` ([API] §3.1–3.2 l. 80–85) |
| Accounts | `admin@eshop.com` / `Admin123!` and `test@eshop.com` / `Test1234!` ([SRS] §1 l. 23–24; `## 0` Accounts) |
| Auth | `Authorization: Bearer <token>` (decision §1.1 Q17). The read-back GETs and `GET /api/categories` send no token (decision §1.1 Q18) |
| Backend | Every use goes through `scripts/with_backend.sh -- <command>`. The script waits for a lock, starts a fresh backend, runs the command, then stops that backend (`CLAUDE.md` › Parallel sessions). Each start drops and re-seeds the database (`code-facts.md`, row 1) |
| Folder and variable names | Top-level folder `Pool C – FR-15 Product management`. Collection variables use the prefix `c…`. Data files are `postman/data/fr15_*.json` (`CLAUDE.md` › Parallel sessions). Sub-folder names start with `FR-15`, as pool A's start with `FR-03` (§1), so that `--folder` cannot match a folder of another pool |

### 10.1 Folders and run order

Every case creates its own products, with names unique to the run (decision §1.1 Q22; `## 0` Test data). No case reads data that another case left behind. Every case needs the same three setup values (`## 0`): the admin token, the category id from `GET /api/categories`, and the run id. The non-admin token is needed only by the forged-token and non-admin rows. So one setup folder per run is enough. Each case then adds only its own product setup.

| Order | Folder | Purpose | Cases | Changes shared state | Reset |
| ---: | --- | --- | --- | --- | --- |
| 1 | `FR-15 Setup` | Sets `cRunId`. Logs in admin and user, with the right passwords only. Builds the forged token and the expired token. Reads `GET /api/categories` | – | None. The logins succeed and change no account (`## 0` Accounts) | – |
| 2 | `FR-15 Main` › `FR-15 Domain – POST` | Valid POST cases and the POST rejections that do not fit data folder D1 (§1.3.a–c) | C-001, C-007, C-008, C-010, C-011, C-012, C-015, C-026..C-033, C-035 (16) | Adds products named `HW06-C <ID> … <run id>`. C-007 adds `X` | The next backend start (`code-facts.md`, row 1) |
| 3 | `FR-15 Main` › `FR-15 Domain – PUT` | Valid PUT cases (§1.3.d–f) | C-036, C-041, C-042, C-044, C-045, C-046, C-049, C-058, C-059, C-061, C-062, C-063, C-065 (13). C-066..C-070 are not automated (§10.6) | Adds and changes the case's own setup products | As above |
| 4 | `FR-15 Main` › `FR-15 Domain – path id and product state` | §1.3.g cases that are not in data folder D3 | C-071, C-072, C-073, C-074, C-075, C-076, C-081 (7) | Adds the case's own setup products. C-075, C-076 and C-081 delete them | As above |
| 5 | `FR-15 Main` › `FR-15 State transitions` | §2 sequences | C-082..C-087 (6) | Adds, updates, deletes and re-creates the case's own products | As above |
| 6 | `FR-15 Main` › `FR-15 Security – exposure and HTML` | §3.b cases that cannot destroy data | C-107, C-108, C-109, C-110, C-111 (5) | Own products | As above |
| 7 | `FR-15 Main` › `FR-15 Schema and errors` | §4 cases that are not data-driven | C-118, C-119, C-124 (3); C-119 and C-124 only after their pre-run (§10.6) | Own setup product (C-124) | As above |
| 8 | `FR-15 Main` › `FR-15 Added cases` | Added cases that are not data-driven | C-125, C-126, C-129, C-131, C-132, C-133 (6) | Own products. C-125 adds `Áo thun polo nam 240gsm (Bản giới hạn)`, with no run prefix | As above. C-125 also has a guard (§10.3) |
| 9 | `FR-15 Main` › `FR-15 Security – injection (last)` | §3.b injection cases | C-103, C-104, C-105, C-106, C-112, C-113, C-114 (7) | Own products. If the system were vulnerable, these cases could change or delete **every** product (below) | As above |
| 10 | `FR-15 POST rejections (data-driven)` | D1, §10.4 | 29 rows | None if the system behaves as the cases expect | As above |
| 11 | `FR-15 PUT rejections (data-driven)` | D2, §10.4 | 27 rows | One setup product per row | As above |
| 12 | `FR-15 DELETE rejections (data-driven)` | D3, §10.4 | 9 rows | One setup product per row | As above |

Count: 16 + 13 + 7 + 6 + 5 + 3 + 6 + 7 = 63 single cases. Add 29 + 27 + 9 = 65 data rows, which makes 128 automated. Add the 5 cases that are not automated (C-066..C-070, §10.6): 133 final cases. The agent counted these from the case IDs; the request-writing step re-counts them (skill › Review the requests, "Count").

**Order inside the main run.** Folders 2–9 run in the order above, and the cases inside each folder run in ID order. Each case is one block of requests: its own setup requests, the case request, then its read-backs (table below). Under the recommended data option (§10.3) the order matters in only two places:

- **`FR-15 Setup` runs first,** in every Newman run. Every case uses `cAdminToken`, `cCategoryId` and `cRunId`.
- **The injection folder runs last.** This is agent judgement. If the system were open to SQL injection ([SRS] SEC-05 l. 282), these cases would reach other products:
  - C-104 sends `'; DROP TABLE products; --`;
  - C-105 sends `', price = 1 WHERE '1'='1' --`;
  - C-106 sends `O'Brien'); --`, a comment that would cut off a `WHERE`;
  - C-113 and C-114 send the path id `<id> OR 1=1`.

  Run earlier, a vulnerability would also make every later case fail for a reason that is not its own. Inside the folder, the cases that only insert (C-103, C-112) run before the ones that update or delete (agent judgement).

**Setup requests of each case.** These come from the Preconditions column. Each request carries the case ID (`<ID> setup …`) and has a `<ID> precondition: …` test (pool A decision 4a):

| Setup pattern | Requests, in order | Cases |
| --- | --- | --- |
| none | only `FR-15 Setup` | C-001, C-007, C-008, C-010, C-012, C-015, C-026..C-033, C-035, C-103, C-107, C-109, C-112, C-118, C-119, C-126, C-129, C-131, C-132; every D1 row |
| guard | `C-125 setup guard`: `GET /api/products?search=<name>` → `body length == 0` (§10.3) | C-125 |
| one product, no id | `setup create`: POST with the admin token and the default valid body, name `HW06-C <ID> setup <run id>`, precondition `2xx` | C-011, C-104 |
| one product | `setup create`; `setup find id`: `GET /api/products?search=<setup name>`, precondition `body length == 1`; its test script stores `cSetupId = body[0].id` (decision §1.1 Q3; `code-facts.md`, read-back shapes of pool C: column `id`) | C-041, C-042, C-044, C-046, C-049, C-058, C-059, C-061..C-063, C-065, C-071..C-074, C-106, C-108, C-110, C-111, C-124; every D2 and D3 row |
| two products | `setup create`, `setup find id`, `setup create 2` (`… setup2 …`), `setup find id 2` (stores `cSetup2Id`, only where a case reads by `<setup2 id>`) | C-036, C-045, C-076, C-105, C-113, C-114 |
| product, then deleted | one product; `setup delete` (admin token, precondition `2xx`) | C-075, C-085, C-133 |
| two products, the first deleted | two products, where the second is created **before** the delete (C-081 Preconditions); then `setup delete` | C-081 |
| product, then updated | one product; `setup update` (PUT `upd1` body of the case, precondition `2xx`) | C-082, C-083 |
| two products, the first updated | two products; `setup update` (name `HW06-C C-084 <run id>`) | C-084 |
| deleted, then re-created with the same name | one product; `setup delete`; `setup re-create` (POST, same name, precondition `2xx`) | C-086, C-087 |

**Newman runs for pool C** (proposal; see "Decisions needed" item 2). Each run is its own `scripts/with_backend.sh` call and gets its own evidence folder (`skills/shared-rules.md` §2):

1. **Main run:** `--folder "FR-15 Setup" --folder "FR-15 Main"`.
2. **D1:** `--folder "FR-15 Setup" --folder "FR-15 POST rejections (data-driven)" -d postman/data/fr15_post_rejections.json`.
3. **D2:** the same, with the PUT folder and `fr15_put_rejections.json`.
4. **D3:** the same, with the DELETE folder and `fr15_delete_rejections.json`.

The runs are split for the same reason as in pool A: a `-d` file applies to every request of the run (§1). With `-d`, `FR-15 Setup` runs again for every row. Each row then logs in, reads the categories and gets its own run id. This is harmless: each login uses the right password, and each row creates and reads only its own products.

### 10.2 Variables

These come in addition to the variables of §2. Every variable that pool C sets has the prefix `c` (`CLAUDE.md` › Parallel sessions).

| Variable | Scope | Set by | Used by |
| --- | --- | --- | --- |
| `baseUrl`, `studentId` | environment | environment file (§2) | every request; the collection-level script |
| `adminToken`, `userToken` | environment (secret, empty) | – | Not used by pool C under the recommendation of decision item 4. Pool C keeps its own tokens, so it does not depend on pool B's choice for these two names |
| `cRunId` | collection, set by script | Pre-request script of `FR-15 setup login admin`, the first request of every run and of every data row: `String(Date.now())`, 13 digits, set every time and never reused (agent judgement) | every `<run id>` in names, descriptions, search URLs and tests |
| `cAdminToken` | collection, set by script | Test script of `FR-15 setup login admin`: `body.token` ([API] §1.2 l. 32). Precondition test: the token exists | `admin token` requests; every setup create, find, update and delete request |
| `cUserToken` | collection, set by script | Test script of `FR-15 setup login user` (`test@eshop.com`, [SRS] §1 l. 24) | the `user token` cases C-092, C-097 and C-102; the source of `cForgedToken` |
| `cMalformedToken` | collection, initial value `not-a-jwt` | collection file (§1.1 Auth transport table; decision §1.1 Q23) | C-089, C-094, C-099 |
| `cForgedToken` | collection, set by script | Test script of `FR-15 setup login user`: `cUserToken` with its payload's `role` set to `"admin"` and the original signature kept (§10.5) | C-090, C-095, C-100 |
| `cJwtKey` | collection, initial value (see decision item 5) | the requests step copies it from `eshop-sut/backend/server.js` l. 9 (`code-facts.md`, JWT row; that row names the place, not the value) | the expired-token builder only |
| `cExpiredToken` | collection, set by script | Test script of `FR-15 setup login admin`: the admin payload `{ id, role }` with an `exp` in the past, signed with `cJwtKey` (§10.5; decision §3 C-091, C-096, C-101) | C-091, C-096, C-101 |
| `cCategoryId` | collection, set by script | Test script of `FR-15 setup categories`: the first id returned (`## 0` Test data) | every `<category id>`: unquoted in bodies, quoted in C-025 and C-057; read-back tests |
| `cCategoryNotInList` | collection, set by script | same request: the largest id returned + 1000 (`## 0` Test data) | C-021 (D1), C-054 (D2) |
| `cSetupId`, `cSetup2Id` | collection, set by script | `<ID> setup find id` / `find id 2` (§10.1). The first setup request of each case unsets them, together with `cNewId` and `cLongName`, so no value from the previous case can reach the next one (the "No stale values" rule of §2) | the path of the case request; the read-backs by id |
| `cNewId` | collection, set by script | C-109 read-back 1 (the search): the id of the product found | C-109 read-back 2 (by id) |
| `cLongName` | collection, set by script | Pre-request script of the case request of C-008, C-010, C-042 and C-044: the 255-character name built by rule (§10.5) | that case's body, its search read-back and its tests |
| `cBody`, `cPathId`, `cAuthHeader` | local (`pm.variables`) | pre-request script of a data-driven case request: the row's body template with its markers replaced; the path id of a D3 row; the row's `Authorization` value | that request only |
| `caseId`, `title`, `auth`, `body`, `pathId`, `readBackDescription`, `expectedStatus`, `statusAssumption` | data | data file row (§10.4) | the data-driven folders only |

The non-existent id `999999999` (decision §1.2 Q5) and the path ids `0`, `1.5` and `abc` (decision §1.1 Q4, Q5) are written as they are in the URL or in the data row. They are not variables.

### 10.3 Test data and reset

**What each case creates.** These are the agent's counts from the Preconditions columns, assuming every accepted POST succeeds:

| Group | Creates | Deletes |
| --- | --- | --- |
| POST success cases: C-001, C-007, C-008, C-010, C-011, C-012, C-015, C-026..C-028, C-030..C-033, C-035, C-085, C-103, C-104, C-107, C-109, C-112, C-125, C-126, C-131, C-132 | 1 product each (25) | – |
| Cases with a setup product, main run | 1 or 2 setup products each. C-086 and C-087 also re-create one. About 47 in all | C-075, C-076, C-081, C-084, C-085, C-086, C-087, C-111 and C-133 each delete their own setup product (9) |
| Rejection cases (D1, C-029, C-118, C-119, C-129) | nothing, if the system refuses them (decision §1.1 Q21) | – |
| D2 and D3 rows | 1 setup product per row (27 + 9) | none, if the system refuses the DELETE |
| Accounts, categories, carts, orders | never changed by pool C: logins only, and `GET /api/categories` reads only (`## 0`) | – |

Data that a case creates is never removed by the case. The next backend start removes it, because every start drops and re-seeds the database (`code-facts.md`, row 1).

**Does pool C need a fresh backend?** Every backend use goes through `scripts/with_backend.sh`, which always starts a fresh backend (`CLAUDE.md` › Parallel sessions). So each Newman run starts on seed data without any extra step. Only one case **needs** the fresh start: C-125 (below). Every other case uses names with the run's unique `cRunId`, so it gets the same result on a backend that already holds earlier runs' products.

**The seed accounts are only logged in to.** `## 0` says: "Every login uses the right password: no case may lock an account". [SRS] FR-02 l. 42 locks an account for 30 s after 3 or more consecutive failed logins. Both seed accounts are shared with pool B. Pool C never sends a wrong password, so it can never lock them. The malformed, forged and expired tokens are not logins, so they do not count as failed logins (agent judgement, reading FR-02 l. 42 "đăng nhập sai"). With `-d`, the logins of `FR-15 Setup` run once per data row: 65 rows × 2 successful logins. FR-02 l. 42 counts only failures.

**Pool B and pool C must never share a run or a backend start.**

- Pool B reads the first products of the catalogue. This comes from the orchestrator's brief for this step; pool B's files were not opened.
- Pool C adds about 70 products in its main run.
- If the system were vulnerable, C-104, C-105, C-106, C-113 and C-114 could change or delete seed products.
- [API] §3.1 does not state the order of `GET /api/products`, so the effect of pool C's new products on "the first products" cannot be ruled out.

Rule: pool C's folders are never selected in the same Newman command as pool B's, and every pool C run is its own `with_backend.sh` call. The lock already makes the two pools' runs sequential, and the fresh start removes whatever the other pool left (`CLAUDE.md` › Parallel sessions).

**C-125 has no run prefix.** Its name, `Áo thun polo nam 240gsm (Bản giới hạn)`, is unique only because the data is re-seeded at every start (C-125 Preconditions; `code-facts.md`, row 1). On a backend that already holds a product with this name, for example after a rerun in the Postman app, its three `some body[*]…` read-back tests would pass on the old product even if the new one were never stored. That would be a false pass.

- (a) **Recommended:** fresh start through `with_backend.sh`, plus a guard request `C-125 setup guard`: `GET /api/products?search=<name>` with the precondition `body length == 0`. On a backend that is not fresh, C-125 then fails at its precondition, and triage reads that as an environment failure.
- (b) Fresh start only, with no guard. This is correct under `with_backend.sh`, but gives no protection in the Postman app.
- (c) Delete any old product with this name before the case. Not recommended: the cleanup would depend on `DELETE`, which is under test (the same reason as pool A's option c, §4.1).

**A rerun** gets a new `cRunId`, so every name it creates is new. On a fresh backend the rerun matches the first run. On a backend that is not fresh (several runs in one `with_backend.sh` call, or the Postman app), every case still works except C-125, which fails at its guard. The run id has a fixed length of 13 digits, so one run's names are never a substring of another run's names. This matters because `?search=` matches by substring (`code-facts.md`, read-back shapes of pool C: `name LIKE '%…%'`). The run id also holds no `%` and no `_`, the LIKE wildcards (agent judgement).

**Options for test data and reset** (decision item 1):

- (a) **Recommended:** every Newman run is its own `with_backend.sh` call, so each starts fresh. Cases use the run id, C-125 has its guard, and no cleanup requests are added.
- (b) All four runs in one `with_backend.sh` call. This saves three backend starts. The main run must then come first, because of C-125.
- (c) Cleanup requests that delete each case's products. Not recommended: they depend on `DELETE` under test, and the restart already resets the data.

### 10.4 Data-driven folders

The groups below send one request each, keep the same setup and read-back, and differ only in input (body, token, path id) and expected status (skill › Collection design). As in pool A, the data files are JSON rather than CSV: the bodies hold quotes, brackets, a JSON array, a double-encoded JSON string and an invalid JSON text (§5).

| Folder | Data file | Columns | Cases (one row each) |
| --- | --- | --- | --- |
| D1 `FR-15 POST rejections (data-driven)` | `postman/data/fr15_post_rejections.json` | `caseId`; `title`; `auth` (`admin` / `none` / `malformed` / `forged` / `expired` / `user`); `body` (raw text template, markers `<RUN_ID>`, `<CATEGORY_ID>`, `<CATEGORY_NOT_IN_LIST>`, `<NAME_256>`); `readBackDescription` (template `HW06-C <ID> desc <RUN_ID>`); `expectedStatus`; `statusAssumption` (always true here) | C-002..C-006, C-009, C-013, C-014, C-016..C-025, C-034 (body rejections, 400); C-088..C-091 (401) and C-092 (403), the POST auth matrix; C-115, C-116, C-117 (400); C-127, C-130 (400): 29 rows |
| D2 `FR-15 PUT rejections (data-driven)` | `postman/data/fr15_put_rejections.json` | `caseId`; `title`; `auth`; `body` (as D1; empty for C-123, which sends no body, §5 / pool A pre-run P3); `expectedStatus`; `statusAssumption` | C-037..C-040, C-043, C-047, C-048, C-050..C-057, C-060, C-064 (400); C-093..C-096 (401) and C-097 (403), the PUT auth matrix; C-120..C-123 (400); C-128 (400): 27 rows |
| D3 `FR-15 DELETE rejections (data-driven)` | `postman/data/fr15_delete_rejections.json` | `caseId`; `title`; `auth`; `pathId` (`<SETUP_ID>`, or `0`, `1.5`, `abc`, `999999999`); `expectedStatus`; `statusAssumption` | C-077, C-078, C-079 (400); C-080 (404); C-098..C-101 (401) and C-102 (403), the DELETE auth matrix: 9 rows |

**Requests and tests per row.** Every test name starts with `{{caseId}}`.

- **D1:**
  1. `FR-15 POST rejections case request`: `POST /api/products`, header `Authorization` from `auth` (none for `none`), `Content-Type: application/json`, raw body `{{cBody}}`.
  2. `FR-15 POST rejections read-back`: `GET /api/products`.

  Tests:
  - `status <code> (assumption)`;
  - `no internal detail`;
  - `read-back: GET /api/products → none body[*].description == "<readBackDescription>" (assumption)`.

  These are the "POST rejection" assertions of `## 0` and of the rows.
- **D2:**
  1. `setup create`;
  2. `setup find id`;
  3. `case request`: `PUT /api/products/{{cSetupId}}`, auth from `auth`, raw body `{{cBody}}`;
  4. `read-back`: `GET /api/products/{{cSetupId}}`.

  Tests:
  - the status `(assumption)`;
  - `no internal detail`;
  - `read-back: GET /api/products/:id → body.name == "HW06-C <ID> setup <run id>" (assumption)` ("PUT rejection" of `## 0`).
- **D3:**
  1. `setup create`;
  2. `setup find id`;
  3. `case request`: `DELETE /api/products/{{cPathId}}`, auth from `auth`;
  4. `read-back`: `GET /api/products?search=HW06-C <ID> setup <run id>`.

  Tests:
  - the status `(assumption)`;
  - `no internal detail`;
  - `read-back: … → some body[*].name == "HW06-C <ID> setup <run id>" (assumption)` ("DELETE rejection" of `## 0`).

The auth rows fit these folders because their setup and read-back are the same as for the body rows, and only the token and the expected status change (§3.a: "every other input is valid"). For the auth rows, the setup requests still use `cAdminToken` (Preconditions: "admin logged in … for the setup only").

**Kept out of the data folders, with the reason** (agent judgement):

- **C-029, C-129:** their read-back searches by name (`none body[*].name == …`), not the full list by description.
- **C-118:** it has no read-back.
- **C-119, C-124:** they use another `Content-Type` header, and they depend on a pre-run (§10.6).
- **C-071..C-074:** a PUT with an extra full-list read-back (C-071..C-073 audit correction; C-074). They are 4 rows that could form their own data folder; they stay as single requests so that pool C needs no fifth Newman run (see "Decisions needed" item 3).
- **C-075, C-081, C-083, C-086, C-087:** a different setup (deleted, updated, re-created).
- **C-113, C-114:** a second setup product and extra read-backs.
- **Every success case:** the number of read-back lines differs per case. They are kept as single requests, as pool A kept A-001, A-011, A-054, A-066 and A-067.

**Rows that depend on a pre-run:** C-090, C-091 (D1), C-095, C-096 (D2), C-100, C-101 (D3), C-115 (D1) and C-120 (D2), all in §10.6. If a pre-run fails, the row is left out of the data file, and the execution file gets a line with the reason.

### 10.5 From the case columns to requests

Only what differs from §7.1 is listed here.

| Case column | Pool C |
| --- | --- |
| Endpoint | `POST {{baseUrl}}/api/products`, `PUT {{baseUrl}}/api/products/{{cSetupId}}` (or the literal path id), `DELETE` the same way, and `GET {{baseUrl}}/api/products/{{cSetupId}}` for C-133. C-113 and C-114 put `{{cSetupId}}%20OR%201=1` in the path, URL-encoded as the case states (§10.6) |
| Auth | Each request carries an explicit `Authorization` header (§1.1 Auth transport table; decision §1.1 Q17), and the pool C folder sets its auth to `noauth` so that nothing is inherited (agent judgement). The values are listed after this table |
| Request data | `body:` → raw text with `Content-Type: application/json`, exactly as written. That includes invalid JSON (C-115, C-120), an array (C-116, C-121) and a double-encoded string (C-117, C-122). `header:` → explicit header: `Content-Type: text/plain` for C-119 and C-124, `application/json` for C-115, C-118, C-120 and C-123. No body (C-118, C-123) → empty raw body (pool A pre-run P3: 0 body bytes) |
| Preconditions | `FR-15 Setup` plus the case's setup pattern (§10.1) |
| Expected assertions | The list forms (`some` / `none` / `every` / `body length`) are one `pm.test` each, holding two expects: first `pm.expect(body).to.be.an('array')`, then the list check. A response that is not an array then fails `none …` instead of passing it vacuously (agent judgement: skill › Review the requests, "none is always true") |
| Flag | `[NEEDS_CONFIRMATION]` still open only on C-066..C-070 (§1.1 Q6): not automated (§10.6) |

The `Authorization` value for each kind of credential:

- `admin token`: `Bearer {{cAdminToken}}`;
- `user token`: `Bearer {{cUserToken}}`;
- `malformed token`: `Bearer {{cMalformedToken}}`;
- `forged token`: `Bearer {{cForgedToken}}`;
- `expired token`: `Bearer {{cExpiredToken}}`;
- `none`: no `Authorization` header at all.

In the data folders, the case request's pre-request script adds the header from the `auth` column with `pm.request.headers.upsert`, and adds nothing for `none`.

**The forged token** (C-090, C-095, C-100; decision §1.1 Q23; `## 0` Auth transport table). The test script of `FR-15 setup login user` builds it:

1. Split `cUserToken` on `.`.
2. Base64url-decode the second part and parse it as JSON.
3. Set `role` to `"admin"`.
4. Stringify it, base64url-encode it without padding, and join the original first part, the new payload and the original third part (the signature).

Two precondition tests, named `FR-15 setup precondition: …`, check that:

- the decoded user payload has a `role` that is not `admin` (decision §1.1 Q19), so the forged token really differs from the user token;
- the header and signature parts of the forged token are the same as the user token's.

**The expired token** (C-091, C-096, C-101; decision §3 C-091, C-096, C-101; `code-facts.md`, JWT row). The test script of `FR-15 setup login admin` builds it:

1. Decode the admin token's payload to get `id` and `role`. These are the payload fields of `jwt.sign({ id: user.id, role: user.role }, SECRET_KEY)`, `code-facts.md`. This avoids relying on the `user` object of the login response, whose fields [API] §1.2 l. 32 does not state.
2. Build the payload `{ id, role, exp }`, exactly the fields of `code-facts.md` (JWT row), with `exp` = now − 1 h in seconds. The offset is agent judgement; `code-facts.md` asks only for "a time in the past".
3. Use the header `{"alg":"HS256","typ":"JWT"}`. HS256 is the default of `jwt.sign` when no algorithm is given; this is tool behaviour, `Not verified` here and checked by the pre-run.
4. Sign with HMAC-SHA256 (`CryptoJS.HmacSHA256`) under `cJwtKey`.

The expected status stays `401` from `## 0` (decision §3 C-091…). The code is used only to build the precondition.

**Read-backs** (`## 0` Expected assertions; decision §1.1 Q2, Q3). All send no token (decision §1.1 Q18):

- **By name:** `GET {{baseUrl}}/api/products?search=<name>`, with the name written out, for example `?search=HW06-C C-001 {{cRunId}}`, or `{{cLongName}}`. Postman encodes the spaces (§10.6 for diacritics). `code-facts.md` (read-back shapes of pool C) says the search matches by substring, so the unique run-specific names make it exact.
- **By id:** `GET {{baseUrl}}/api/products/{{cSetupId}}` or `{{cSetup2Id}}`; the response is one row object (`code-facts.md`).
- **Full list:** `GET {{baseUrl}}/api/products`, a JSON array (`code-facts.md`). It is used when the sent value is not unique or must not be sent as a keyword: the POST rejections, C-071..C-075, C-103, C-107, C-113, C-131 and C-132.

**Naming of the read-backs.** A case whose read-back lines use one URL gets one request, `<ID> read-back`, with one test per line. A case that uses several URLs numbers them in the order of its lines: `<ID> read-back 1`, `read-back 2`, `read-back 3` (the same naming as §1 and decision 10). These cases have several read-backs:

- C-036, C-105: by setup id, then by setup2 id;
- C-071..C-074: by id, then the full list;
- C-075: the full list, then a search;
- C-076, C-081, C-086, C-104, C-114: two searches;
- C-084: three searches;
- C-109: a search (which stores `cNewId`), then by id;
- C-113: by id twice, then the full list.

**Placeholders.**

| Placeholder | In the request |
| --- | --- |
| `<run id>` | `{{cRunId}}` |
| `<category id>` | `{{cCategoryId}}`, written as a JSON number; `"{{cCategoryId}}"` in C-025 and C-057 |
| `<largest category id + 1000>` | `{{cCategoryNotInList}}` |
| `<setup id>` / `<setup2 id>` | `{{cSetupId}}` / `{{cSetup2Id}}` |
| `<name>` in Target | the name written out, the same way as in the body |
| The 255 / 256-character names (C-008, C-009, C-010, C-042, C-043, C-044) | Built in the pre-request script from the rule in Request data. Let `p = 'HW06-C <ID> ' + cRunId + ' '`. Then the name is `p + 'x'.repeat(255 − p.length)` (or 256), or `p + 'ệ'.repeat(255 − p.length)` for C-010 and C-044 (U+1EC7 is one UTF-16 unit, so one JS character). A guard `[...name].length === 255` fails the case at its precondition if the rule breaks. In D1 and D2 the marker `<NAME_256>` is replaced the same way |
| `\n`, `\r\n` (C-131, C-132) | Sent as the JSON escape text (backslash + letter) in the raw body. The test compares with a JS string that holds the real U+000A / U+000D (§10.6) |

**The read-back field-name `[ASSUMPTION]`** (decision §1.1 Q2). Per decision 5a, only the tests the flag covers end with `(assumption)`:

- every read-back test that compares `name`, `price`, `description`, `imageUrl` or `category_id`, for example `C-001 read-back: GET /api/products?search=<name> → some body[*].price == 100000 (assumption)`;
- the status test of every case with a status flag;
- the `body.password absent` and `body.token absent` tests of C-109..C-111 (their `[ASSUMPTION]` API3 flag);
- `body.name absent` of C-133 (covered by the field-name flag).

`body length == n` tests carry no suffix, because the flag does not cover them. For the `none body[*].id == 999999` tests of C-035 and C-065, see "Decisions needed" item 10.

### 10.6 Cases not automated or at risk

Each pre-run follows `skills/shared-rules.md` §2: a run plan, and an evidence folder `evidence/runs/<YYYYMMDD-HHMM>_prerun-pool-c-<n>/`. Unless stated otherwise, a pre-run is sent to pool A's local echo listener `postman/probes/echo_server.js`, not to the backend, so it takes no backend lock (`CLAUDE.md` › Parallel sessions). A pre-run checks the mechanism only. It never reads a response value to use as an expected result (skill › Integrity).

| Case | State | Reason | What the pre-run must show before the request is written |
| --- | --- | --- | --- |
| C-066..C-070 | **Not automated** while the question is open | `[NEEDS_CONFIRMATION] full replacement or partial update – kept open by the student (§1.1 Q6)` on all five; decision §1.1 Q6. Their expected `2xx` holds only under partial update. Under full replacement a missing field may be refused. The skill does not automate a case with `[NEEDS_CONFIRMATION]` (skill › From the case format to a request, Flag) | Nothing to pre-run. They are automated only if the student settles §1.1 Q6. Until then each gets a line in the execution file with this reason |
| C-091, C-096, C-101 | **At risk**: written only after a pre-run | The expired token is signed in a script with `cJwtKey` (§10.5). A wrong key, encoding or algorithm would make the token fail on its signature. The backend would then answer `401` for the wrong reason, and the case would pass while testing the forged-token class | A run of the builder alone, with no backend: `node` with `jsonwebtoken` loaded from `eshop-sut/backend/node_modules` calls `jwt.verify(<cExpiredToken>, <key>)`. The error must be `TokenExpiredError`, not `JsonWebTokenError`. That proves the signature is valid and only the expiry is wrong. Also that `CryptoJS.HmacSHA256` and base64url encoding run in the Newman 6.2.3 sandbox. `Not verified: CryptoJS and atob/btoa in the Newman 6.2.3 sandbox; the presence of jsonwebtoken in eshop-sut/backend/node_modules – nothing was run, and the backend folder was not opened in this step` |
| C-090, C-095, C-100 | **At risk**: written only after a pre-run | The forged token is built by base64url decode and re-encode in the sandbox (§10.5). A wrong encoding would give a malformed token, which is another class (C-089) | The same offline check. Parts 1 and 3 of `cForgedToken` must equal those of `cUserToken`. Part 2 must decode to the user payload with `role` `"admin"`. `jwt.verify` must fail with `invalid signature`. `Not verified: base64url decode / encode in the Newman 6.2.3 sandbox – not run` |
| C-119, C-124 | **At risk**: written only after a pre-run | The final cases send `Content-Type: text/plain`, not "no Content-Type" (C-119 and C-124 Request data; decision §4 C-119, C-124, expected `400`). Postman / Newman may add `application/json` for a raw JSON body next to the explicit header or in its place. Pool A's binding `disabledSystemHeaders` decision covers a request with **no** `Content-Type`. Here the mechanism is: raw body with no language option, the explicit header `Content-Type: text/plain`, and `protocolProfileBehavior.disabledSystemHeaders: {"content-type": true}`, as in pool A's P1 (agent judgement) | The request as it leaves Newman, seen at the echo listener: exactly one `Content-Type` line, with the value `text/plain`, and the body present. `Not verified: whether Newman 6.2.3 keeps an explicit text/plain header on a raw body, with or without disabledSystemHeaders – not run` |
| C-115, C-120 | **At risk** (rows of D1 and D2) | The body is deliberately not valid JSON. The client must send it byte for byte and must not reject or "fix" it. §7.1 sends pool A's A-003 / A-014 the same way, but that is pool A's design, not a pool C run | At the echo listener, the body bytes equal the template with `{{cRunId}}` and `{{cCategoryId}}` resolved and no closing `}`, together with `Content-Type: application/json`. `Not verified: Newman 6.2.3 sends an invalid raw JSON body unchanged – not checked for pool C` |
| C-118, C-123 | Automated; check in the review run | No body, but with `Content-Type: application/json`. Pool A's P3 shows 0 body bytes for an empty raw body (`evidence/runs/20261208-1132_prerun-pool-a-*`) | `Not verified: the Content-Type header is still sent when the raw body is empty – P3 checked the body length, as reported in §"Pre-run results"` |
| C-125, C-126, C-010 | **At risk**: written only after a pre-run | `?search=` carries diacritics (`Á`, `ả`, `ơ`, `ắ`), brackets and spaces (C-125, C-126), or 3-byte `ệ` characters (C-010's 255-character name, up to about 2.3 KB once percent-encoded). If the client encodes the query wrongly, the search finds nothing and the case fails at its read-back for a reason in the test, not in the system | At the echo listener, the decoded query value (`new URL(req.url, …).searchParams.get('search')`) is exactly the name sent, character for character, including `(`, `)` and the 255 × `ệ` name. `Not verified: postman-url-encoder of Newman 6.2.3 percent-encodes non-ASCII query characters as UTF-8 – not run`. How SQLite `LIKE` treats non-ASCII is a property of the system; a failure there is triaged, not pre-run |
| C-131, C-132 | **At risk**: written only after a pre-run | The case writes `\n` and `\r\n` as JSON escapes. If the raw body held a real line break inside a JSON string, the body would be invalid JSON and the `400` would look like a finding. The escaping has to survive the collection JSON written by script (`\\n` in the file) | At the echo listener, the body bytes hold `5C 6E` (and `5C 72 5C 6E`) and no raw `0A` inside the string, and `JSON.parse(body).name` contains U+000A. `Not verified – not run` |
| C-113, C-114 | Automated; check in the review run | The path `{{cSetupId}}%20OR%201=1` must not be encoded twice (`%2520`) | At the echo listener, the request line holds `/api/products/<id>%20OR%201=1`. `Not verified – not run` |
| C-008, C-009, C-010, C-042, C-043, C-044 | Automated | The names are built by rule, and the guard of §10.5 fails the case at its precondition if the length is wrong | – |

If a pre-run fails, the case (or the data row) is not automated, and its line in the execution file gives the reason (skill › Requests of one API).

### 10.7 Decisions needed

**All items were decided by the student on 09/12/2026: the recommendation of each one** (prompt "đồng ý với các đề xuất của bạn, làm tiếp đi"; item 7: C-066..C-070 stay not automated while §1.1 Q6 is open). The open points left are the `Not verified` items, answered by the pre-run of the requests step.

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

### 10.8 Not verified

- `Not verified: newman --folder with two folders ("FR-15 Setup" and another) runs them in collection order – pool A's P6 checked one nested folder only.` The pool C order depends on it.
- `Not verified: newman_results.py lists the requests and tests named "FR-15 setup …" (no case ID) – the script was not opened in this step.`
- `Not verified: collection variables set by script in one data iteration are still set in the next – not needed under the recommended design, because Setup runs again in every iteration.`
- `Not verified: the shape of GET /api/categories – no source allowed in this step states it` (decision item 10).
- `Not verified: how the collection-level CI group skip (§3, change of 08/12/2026) treats the case IDs of data rows – a CI step, left for after both pools (CLAUDE.md › Parallel sessions).`
- The `Not verified` items of §10.6.

### 10.9 Orchestrator review (09/12/2026)

Checks and changes made by the orchestrator on the sub-agent's draft before it was placed here (run record `apis/pool-c/agent-runs/24_collection-design_output.md`):

| Point | Check | Result / change |
| --- | --- | --- |
| Brief error: C-119, C-124 were described as "a JSON body without `Content-Type`" | Their final Request data (audit corrections) | They send `Content-Type: text/plain`, as the sub-agent designed them; the brief was wrong, the design is right |
| The JWT key (decision 5) | `code-facts.md` | The key and HS256 are in `code-facts.md` (JWT key row); pool B's design asks the same question (§9.7 decision 5), so one answer serves both pools |
| `GET /api/categories` shape, marked `[ASSUMPTION]` in decision 10 | Read `server.js` l. 243–247, `database.js` l. 23–26, 84–87 | A JSON array of rows `{ id, name }`, 3 seeded categories (`code-facts.md`, categories row): the setup precondition test stands, the `[ASSUMPTION]` is resolved |
| Read-back by `GET /api/products/:id` | Read `server.js` l. 159–165 | For an even id the backend returns `price` as a string, and for an unknown id `200 {}` (`code-facts.md`). The design keeps the cases' assertions as written (`body.price == <number>`, C-133's `404`): such failures are for the triage, not changes to the cases |
| Token variables (decision 4) | Pool B's design (§9.2) | Pool B also keeps its own `bAdminToken` and does not use the environment tokens: option (a) is consistent across the two pools |
| File access of the sub-agent | Run record | Only the permitted files were opened |

### 10.10 Pre-run results (09/12/2026)

Evidence: `evidence/runs/20261209-0225_prerun-pool-c-1/` and `…-2/`. These are agent runs of `postman/probes/pool-c_prerun.postman_collection.json` against the local echo listener `postman/probes/echo_server.js` on `127.0.0.1:3997`, then an offline token check, `postman/probes/pool-c_token_check.js`. Neither run touches the system under test, and no backend was started.

- **Tokens.** The probe tokens use a sample payload `{ "id": 9999, "role": "user" }`. No login is possible without the backend. The sample "user token" stands in for the backend's login token. It is signed in the sandbox with the key of `code-facts.md` and carries `iat`, as `jwt.sign` adds one by default. The `iat` is agent judgement: `code-facts.md` names only `{ id, role }`.
- **Variants.** The probe runs more variants than the brief listed. P1 has four variants (a–d). P4 also searches C-126's trimmed name. P7 also checks C-126's body name, which has spaces at both ends.
- **Line numbers** below are lines of `console.log` in the evidence folder named in the row.

| Point | Case | Result | Evidence (folder, file and line) | Consequence for the request |
| --- | --- | --- | --- | --- |
| P1 | C-119, C-124 | **Works.** Each of the 4 variants sends exactly one `Content-Type`, with the value `text/plain`. The body is present (168 bytes) and equals the resolved template. The variants are: (a) raw body with no language, explicit `text/plain`, `disabledSystemHeaders`; (b) the explicit header alone; (c) language `json` plus explicit `text/plain`; (d) as (c) plus `disabledSystemHeaders`, on a PUT. Newman did not add `application/json` in any variant. In Newman's report, the as-sent header list of each request (with `User-Agent`, `Host`, `Content-Length`) holds a single `Content-Type: text/plain` | `…-1/console.log` l. 75, 84–87 (P1a); l. 97, 106–109 (P1b); l. 119, 128–131 (P1c); l. 141, 150–153 (P1d); `…-1/report.json` `run.executions[2..5].request.header` | C-119 and C-124 can be automated with option (a) of decision 8, as decided: raw body with no language, explicit `Content-Type: text/plain`, `disabledSystemHeaders: {"content-type": true}`. Option (b), the explicit header alone, gives the same bytes. `disabledSystemHeaders` is therefore not needed for this header, and the student may drop it |
| P2 | C-115, C-120 | **Works.** The body with the closing brace left out arrives byte for byte: the received text equals the resolved template, 167 bytes, and it does not end with `}`. The header `Content-Type: application/json` arrives once. The same holds for the literal raw body on a POST (P2a) and for the D1 / D2 form, a `{{cBody}}` local variable built from a template with markers, on a PUT (P2b) | `…-1/console.log` l. 163–179 (P2a), l. 190–199 (P2b) | The C-115 (D1) and C-120 (D2) rows can stay in their data files. `{{cBody}}` with language `json` and the explicit `application/json` header sends the invalid text unchanged |
| P3 | C-118, C-123 | **Works.** `bodyLength` is 0 and `Content-Length: 0` is sent. The explicit `Content-Type: application/json` is **still sent**, for both an empty literal raw body on a POST (P3a) and an empty `{{cBody}}` on a PUT (P3b) | `…-1/console.log` l. 210, 217, 219–220 (P3a); l. 231, 238, 240–241 (P3b) | C-118 (single request, empty raw body) and the C-123 row of D2 (`body` empty) send what the cases state: no body, with `Content-Type: application/json`. This closes the §10.6 `Not verified` on the header |
| P4 | C-125, C-126, C-010 | **Works.** The query value is UTF-8 percent-encoded once, and `decodeURIComponent` of the received value gives back the exact name. There is no `%25` and no raw space or non-ASCII byte. C-125's name arrives as `/api/products?search=%C3%81o%20thun%20polo%20nam%20240gsm%20(B%E1%BA%A3n%20gi%E1%BB%9Bi%20h%E1%BA%A1n)`: `(` and `)` are left as they are, which is still a valid query. C-010's 255-character name (`{{cLongName}}`, 711 UTF-8 bytes) arrives as a 2106-character URL and decodes to the same 255 characters. C-126's trimmed name with `{{probeRunId}}` behaves the same way | `…-1/console.log` l. 253, 257–259 (C-125); l. 272, 277–279 (C-010); l. 292, 296–298 (C-126) | The search read-backs of C-125, C-126 and C-010 can be written as in §10.5, with the name typed in the URL or put in a variable. What the backend does with the decoded value (its query parser, SQLite `LIKE` on non-ASCII text) is a property of the system: a failure there goes to triage, not to the pre-run (§10.6) |
| P5 | C-131, C-132 | **Works.** The received body holds the escape text `\n` (bytes `5C 6E`) and `\r\n` (`5C 72 5C 6E`), and no raw `0A` or `0D`. `JSON.parse(body).name` holds U+000A, and `.description` holds U+000D U+000A. The collection file stores them as `\\n` and `\\r\\n` in the raw string | `…-1/console.log` l. 310, 316–319 | C-131 and C-132 can be automated as in §10.5. Their tests compare with JS strings that hold the real U+000A and U+000D U+000A |
| P6 | C-113, C-114 | **Works.** The path `{{probeSetupId}}%20OR%201=1` arrives as `/api/products/42%20OR%201=1` on both PUT and DELETE, with no `%2520` | `…-1/console.log` l. 332, 334–335 (PUT); l. 348, 350–351 (DELETE) | C-113 and C-114 can use `{{cSetupId}}%20OR%201=1` in the URL as written in §10.5 |
| P7 | C-008, C-009, C-010 (and C-126) | **Works.** The guard `[...name].length` passes in the pre-request script (255, 256, 255). The received `name` equals the built name: C-008 has 255 characters (255 bytes), C-009 has 256 characters through the `<NAME_256>` marker of the data-folder form, and C-010 has 255 characters (711 UTF-8 bytes). `bodyLength` equals the UTF-8 byte length of the resolved body (397 and 853). C-126's body name keeps its 1 leading and 2 trailing spaces: nothing trims them | `…-1/console.log` l. 361, 364, 367–368 (C-008); l. 397, 400, 402 (C-009); l. 379, 382, 385–386 (C-010); l. 415, 418 (C-126) | The name rule and guard of §10.5 can be used as designed, in single requests (`{{cLongName}}`) and in D1 / D2 rows (`<NAME_256>` replaced in `cBody`) |
| P8 | run order | **Collection order wins.** The command gives `--folder F-Case --folder F-Setup`, yet `F-Setup` (first in the collection) ran first and `F-Case` second. The recorded order is `F-Setup/S1;F-Setup/S2;F-Case/P1a;…;F-Case/END;` | `…-1/console.log` l. 5–9, 63, 66–70, 431, 437; `…-1/command.txt` | `FR-15 Setup` runs first in every pool C run as long as it comes **before** the other selected folder in the collection. The order of the `--folder` flags does not matter. Keep `FR-15 Setup` as the first pool C sub-folder when the requests are written. Limit: the probe folders are top-level, while the pool C folders are nested under `Pool C – FR-15 Product management` (see Not verified) |
| P9 | C-091, C-096, C-101 | **Works.** The expired token is built in the Newman sandbox with `CryptoJS.HmacSHA256` and base64url: payload `{ id, role, exp: now − 3600 }`, header `{"alg":"HS256","typ":"JWT"}`. It reaches the listener unchanged, both as `Authorization: Bearer …` and as a probe header. Offline, `jwt.verify` gives `TokenExpiredError: jwt expired`, so the signature is valid and only the expiry is wrong. The sandbox has `CryptoJS` (`object`), `atob` and `btoa` (`function`). Newman prints a warning that the global `CryptoJS` is deprecated ("Use require('crypto-js') instead") | `…-1/console.log` l. 10–12, 17, 61; `…-2/console.log` l. 17–23 | C-091, C-096 and C-101 can be automated with the builder of §10.5. The warning does not fail the run. Using `require('crypto-js')` instead of the global would remove it. That form was not run, so the request either keeps the global or is pre-run again |
| P10 | control | **Works.** The same payload with `exp` = now + 3600 verifies (`jwt.verify: OK`), with HS256 and payload keys `id, role, exp`. The sample user token signed the same way also verifies | `…-2/console.log` l. 7–8, 12–15 | It confirms that the CryptoJS signature and the key of `code-facts.md` match what `jsonwebtoken` 9.0.3 accepts. P9 then fails only because of `exp` |
| P11 | C-090, C-095, C-100 | **Works.** The forged token is the user token with its payload `role` changed to `"admin"`, re-encoded as base64url, with the original header and signature kept. The two precondition tests pass in the sandbox. Offline, `jwt.verify` gives `JsonWebTokenError: invalid signature`. The decoded payload has `role` = `admin` and is otherwise equal to the user payload. Its header and signature parts equal the user token's | `…-1/console.log` l. 20–21, 61; `…-2/console.log` l. 26–32 | C-090, C-095 and C-100 can be automated with the builder and the two precondition tests of §10.5 (decision 6a) |

No point failed, so no point needs another mechanism, and no case is recorded as not automatable because of a pre-run.

**Evidence folders**

- `evidence/runs/20261209-0225_prerun-pool-c-1/` – Newman 6.2.3, `npx newman run postman/probes/pool-c_prerun.postman_collection.json --folder F-Case --folder F-Setup -r cli,json --reporter-json-export …/report.json`. Target: echo listener `127.0.0.1:3997`, not the system under test. Run by the agent. Exit code 0. 21 requests, 56 assertions, 0 failed (`console.log` summary, `report.json`, `results.md`).
- `evidence/runs/20261209-0225_prerun-pool-c-2/` – `node postman/probes/pool-c_token_check.js evidence/runs/20261209-0225_prerun-pool-c-1/report.json`. Offline: `jsonwebtoken` 9.0.3 from `eshop-sut/backend/node_modules`, the key of `code-facts.md`, no network and no backend. Run by the agent. Exit code 0. 15 checks, 0 failed (`console.log` l. 34).

**Not verified**

- `Not verified: the raw Content-Type header lines on the wire – echo_server.js returns Node's req.headers, which keeps one value for a repeated Content-Type; "exactly one" rests on the as-sent header list in report.json and on pm.request.headers.`
- `Not verified: the folder order when both selected folders are nested under the pool C top-level folder – P8 used two top-level folders.` Pool A's P6 showed only that a nested folder can be selected by name.
- `Not verified: tokens from a real POST /api/login – no backend in this pre-run; the sample payload { "id": 9999, "role": "user" } (with iat) was used.`
- `Not verified: require('crypto-js') in the Newman 6.2.3 sandbox – only the global CryptoJS was run.`

Orchestrator review (09/12/2026): exit codes 0 and 0 re-read from `exit_code.txt`; the `ORDER` lines of `…-1/console.log` l. 9–92 show `F-Setup` first; no request to `localhost:3000` in `…-1/console.log`; the listener was stopped by its own PID. **Change to the design (P8):** the collection order, not the order of the `--folder` flags, decides which folder runs first, so `FR-15 Setup` is the first sub-folder of `Pool C – FR-15 Product management` (it already is in §10.1). Run record: `apis/pool-c/agent-runs/25_prerun_output.md`.

### 10.11 Request batches: orchestrator review (09/12/2026)

Batches: R1 `FR-15 Setup` + folder 2; R2 folder 3; R3 folders 4–5; R4 folders 6–8; R5 folder 9 and D3; R6 D1; R7 D2. Briefs and run records: `apis/pool-c/agent-runs/26_requests-R<n>_*`. Rules added while the requests were written: the two rules of §9.11 (pattern list, setup request names) hold for pool C too.

| Batch | Commit | Dev run | Result (from `results.md`) | Orchestrator review |
| --- | --- | --- | --- | --- |
| R1 | b556725 | `evidence/runs/20261209-0236_dev-pool-c-R1/` | 16 cases, 15 passed, 1 failed (the `FR-15` row of `results.md` is the setup folder, not a case) | Exit code 1 re-read; 35 `X-Student-Id` lines for 35 requests; `FR-15 Setup` ran first. C-029 (`"description": 12345`) got `200` and the product was stored (`console.log` l. 247–258): request matches the final case, candidate product defect or specification-gap finding, for the triage step. One precondition test added by the sub-agent (admin token payload holds `id` and `role`) kept |
| R2 | 94bb4e8 | `evidence/runs/20261209-0242_dev-pool-c-R2/` (R1 cases rerun with the new pattern list and setup names) | 29 cases, 22 passed, 7 failed; batch R2 alone 13 cases, 7 passed, 6 failed | Exit code 1 re-read; 92 `X-Student-Id` lines for 92 requests. C-042, C-045, C-046, C-058, C-061, C-063 fail only `body.price` (`'100000'` against `100000`; `console.log` l. 491, 574): their setup products have even ids, the passing ones odd ids, as `code-facts.md` row "`GET /api/products/:id`" (`server.js` l. 162) says. Request matches the final case: candidate product defect, for the triage step. **Which cases show it depends on the id parity, so on how many products the run created before** (a different `--folder` selection can move a case between pass and fail; deterministic for the same selection on a fresh backend). C-029 unchanged. The sub-agent ran `scripts/with_backend.sh --help`, which started and stopped a backend under the lock and sent no request: later briefs name the only allowed calls |
| R3 | 4297cbd | `evidence/runs/20261209-0248_dev-pool-c-R3/` | 13 cases, 4 passed (C-076, C-082, C-084, C-085), 9 failed | Exit code 1 re-read; 78 `X-Student-Id` lines for 78 requests. **C-083**: PUT with `price` 0 got 200 and was applied (`console.log` l. 448–460): candidate product defect ([SRS] FR-15 l. 196). C-071..C-075, C-081, C-086, C-087: 200 where 400 / 404 is assumed, read-backs show nothing stored or revived: specification-gap findings (200 is not even a 4xx, decision §1.1 Q4). **Open, for the student (`[NEEDS_CONFIRMATION]`):** the `read-back 2` line of C-071..C-074 (`none body[*].description == "HW06-C <ID> desc <run id>"`, audit correction of C-071..C-073, original line of C-074) fails whatever the system does: the setup product of `## 0` (l. 32) is created with the default valid body, whose description is the same text (l. 31), so it always matches (`console.log` l. 82; the matching items are the setup products). Orchestrator checked `## 0` l. 31–32. Options: (a) the audit correction gives those setup products another description; (b) the line checks the name sent instead, `none body[*].name == "HW06-C <ID> <run id>"` (recommended: the name sent differs from the setup name, and `## 0` stays as it is). The requests stay as the final case says until the student decides |
| R4 | c229ea9 | `evidence/runs/20261209-0253_dev-pool-c-R4/` | 14 cases, 9 passed, 5 failed | Exit code 1 re-read; 42 `X-Student-Id` lines for 42 requests. Responses re-read in `report.json`: **C-118** empty body with `Content-Type: application/json` answers `200 {"message":"Product created"}`: candidate product defect; **C-119, C-124** `text/plain` body answers 500 with an HTML `TypeError` page and a stack (as pool B's B-041): candidate product defect (internal detail), the read-backs show nothing stored or changed; **C-129** boolean `description` stored as `"1"` (as C-029): candidate product defect or specification-gap finding; **C-133** deleted id answers `200 {}`: specification-gap finding (`body.name absent` passes). One precondition test added by the sub-agent in C-109 (exactly one product with the name sent, so the two `absent` tests by id cannot pass on an empty id): kept |
| R5 | a2958e7 | `evidence/runs/20261209-0258_dev-pool-c-R5-injection/`, `…-0259_dev-pool-c-R5-delete/` (9 iterations, `-d postman/data/fr15_delete_rejections.json`) | injection 7 cases, 4 passed, 3 failed; D3 9 rows, 0 passed, 9 failed | Exit codes 1 and 1 re-read; 36 and 63 `X-Student-Id` lines for 36 and 63 requests. Requests and responses re-read in `report.json`: **C-098..C-102** DELETE with no token, `Bearer not-a-jwt`, the forged, the expired and the user token each answer `200 Product deleted` and the read-back is `[]`: candidate product defects (access control, [SRS] FR-12, SEC-02, SEC-03), not tied to the assumed codes. C-077..C-080, C-113, C-114: 200 with a success message where 400 / 404 is assumed and nothing changed: specification-gap findings. C-105: only the even-id string price (as batch R2); the injection repriced nothing. C-103, C-104, C-106, C-112 pass: the SQL metacharacters were stored as text. One precondition test added by the sub-agent in D3 (the `Authorization` sent matches the row's `auth` column): kept |
| R6 | a45a814 | `evidence/runs/20261209-0303_dev-pool-c-R6/` (29 iterations, `-d postman/data/fr15_post_rejections.json`) | 29 rows, 0 passed, 29 failed | Exit code 1 re-read; 145 `X-Student-Id` lines for 145 requests; responses spot-checked in `report.json` (rows 0, 19, 23, 25). 21 invalid bodies are created and stored with the invalid values (`200 Product created`): candidate product defects ([SRS] FR-15 l. 195–197). **C-088..C-092** POST with no token, malformed, forged, expired or user token creates the product (row 19 sent no `Authorization` and got id 25): candidate product defects (access control), as the DELETE matrix of R5. C-115, C-117: 400 with an HTML `SyntaxError` stack (internal detail). **C-116** (JSON array body) answers `200 Product created` and a row with every field `null` appears; its read-back (`none` description) passes, so only the status test shows it: candidate product defect, note for the triage. Two precondition tests added by the sub-agent (markers resolved, `Authorization` as the `auth` column): kept |
| R7 | 897e7d1 | `evidence/runs/20261209-0308_dev-pool-c-R7/` (27 iterations, `-d postman/data/fr15_put_rejections.json`) | 27 rows, 0 passed, 27 failed | Exit code 1 re-read; 189 `X-Student-Id` lines for 189 requests; rows 17 (C-093) and 24 (C-122) re-read in `report.json`. 18 invalid bodies are applied (`200 Product updated`, the read-back shows the invalid value): candidate product defects. **C-093..C-097** PUT with no token, malformed, forged, expired or user token renames the product (row 17 sent no `Authorization`): candidate product defects (access control), as POST (R6) and DELETE (R5). C-120, C-122: 400 with an HTML `SyntaxError` stack (internal detail). **C-121, C-123** (array or empty body) answer `200 Product updated` and the setup product's fields become `null`: candidate product defects |

**All 128 automated pool C cases have requests** (63 single cases in `FR-15 Main`, 65 data rows in D1–D3; C-066..C-070 not automated, §10.6). Open for the student before the official runs: the `read-back 2` line of C-071..C-074 (R3 row above).

**Request review decisions and full dev run** (student 09/12/2026; `apis/pool-c/02_audit.md` §2 last row): the full-list line of C-071..C-074 checks the name sent (08cb515); C-105 unchanged. Full dev run, four Newman runs as the official runs (a180713): `evidence/runs/20261209-0326_dev-pool-c-full-main/` (63 cases, 39 passed), `…-full-post/` (29 rows, 0 passed), `…-full-put/` (27 rows, 0 passed), `…-0327_dev-pool-c-full-delete/` (9 rows, 0 passed); exit codes 1, 1, 1, 1 and the `X-Student-Id` counts (239, 145, 189, 63) re-read; HTML reports written. No case changed its result against the batch runs; C-071..C-074 now fail only on the assumed status (`console.log` l. 923: the name line passes). Id parity as in the batches (even ids fail `body.price`).
