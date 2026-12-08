# Pool A – FR-03 Forgot password and reset: AI-generated test cases

<!-- Generate step of api-test-design. One sub-step per prompt, one commit per sub-step, saved as generated.
     The AI gets the test basis only. The audit never edits this file.
     Case tables use the fixed case format of the skill (SKILL.md › Case format). -->

| Item | Value |
| --- | --- |
| Endpoint(s) | `POST /api/forgot-password`, `POST /api/reset-password` ([API] §1.3–1.4). Support for setup and read-back: `POST /api/login` ([API] §1.2), `POST /api/register` ([API] §1.1, own test account; student 08/12/2026) |
| Test basis given to the AI | [API] `eshop-sut/api_specification.md` §1.2–1.4; [SRS] `eshop-sut/README.md` §1 (seed accounts), FR-01 (password rules, referred to by FR-03), FR-02 (login, lockout), FR-03, SEC-01–SEC-07; source-of-truth rules in `CLAUDE.md` › Source of truth |
| Not given to the AI | Backend code (`eshop-sut/backend/`), earlier bug reports (HW02–HW05 issues), `spec/eshop-openapi.yaml` |
| AI tool | Claude Code (claude-opus-5-5): orchestrator + one sub-agent per sub-step or batch; briefs and outputs in `agent-runs/` |
| Cases generated | 39 (§1.3.a: A-001..A-011; §1.3.b: A-012..A-020; §1.3.c: A-021..A-028; §1.3.d: A-029..A-039); target ≥ 35, brief §6.1. Counted by the orchestrator |
| Open markers | §1.1: all 12 `[NEEDS_CONFIRMATION]` and 2 `[ASSUMPTION]` decided by the student on 08/12/2026 (`02_audit.md` §2). §1.2: the 2 `[NEEDS_CONFIRMATION]` and 1 `[ASSUMPTION]` decided by the student on 08/12/2026 (`02_audit.md` §2). Open: `[BLOCKED]` 1 (class "OTP past its lifetime", from decision Q3). Case flags waiting for the audit: `[ASSUMPTION]` 35 (status codes of §0: A-002..A-010, A-013..A-033, A-035..A-039). Counted by the orchestrator |
| Classes in §1.2 | 53: 14 for `POST /api/forgot-password`, 39 for `POST /api/reset-password`; 15 valid, 38 invalid (counted by the orchestrator) |

## 0. Conventions shared by the case batches (orchestrator, 08/12/2026)

Kept by the orchestrator, like the header. Every case batch of sections 1.3–4 uses them, so that the batches agree. Every status code here is an `[ASSUMPTION]` for the student's audit (`CLAUDE.md` › Source of truth, decision 1).

**Test accounts** (decision Q12). Registered in setup with `POST /api/register` ([API] §1.1 l. 11–21, body `name`, `email`, `password`). The passwords are test data chosen by the orchestrator; they meet [SRS] FR-01 l. 34.

| Account | `name` | `email` | Initial password |
| --- | --- | --- | --- |
| user1 | `FR03 User1` | `fr03.user1@example.com` | `Init123!` |
| user2 | `FR03 User2` | `fr03.user2@example.com` | `Init456!` |
| unregistered | – | `fr03.unregistered@example.com` (never registered) | – |

**Status codes for rejections.** Only [SLIDE] p. 24 gives codes. It reads, verbatim: "400 Bad Request – malformed / invalid input", "401 Unauthorized – missing / invalid auth", "404 Not Found – resource does not exist". Mapping (orchestrator judgement):

| Rejection | Expected status | Flag of the case |
| --- | --- | --- |
| Malformed or invalid input: no body, malformed JSON, non-object body, missing / `null` / wrong-type / empty field, `email` not in e-mail format, `newPassword` breaking FR-01, `resetToken` not 6 digits | `400` | `[ASSUMPTION] 400 – based on [SLIDE] p. 24 "malformed / invalid input"` |
| `POST /api/forgot-password` for a well-formed e-mail with no account | `404` | `[ASSUMPTION] 404 – based on [SLIDE] p. 24 "resource does not exist"; decision Q4` |
| A 6-digit `resetToken` that is not valid for the e-mail: wrong value, another e-mail's OTP, no OTP issued, OTP already used | `400` | `[ASSUMPTION] 400 – based on [SLIDE] p. 24 "invalid input"; 401 ("invalid auth") is the alternative, since the OTP is the credential (decision Q11)` |
| Success of `POST /api/reset-password` | `2xx` | none (decision Q1; a class, not a code) |

**Category of a case** (coverage checklist of the skill):

- valid classes: `Happy path`;
- input errors (presence, type, format, boundary, FR-01 rules, body encoding): `Validation & bad input`;
- an OTP not valid for the e-mail (wrong value, another e-mail's OTP): `AuthN / AuthZ`;
- no account, no OTP issued, OTP used, OTP expired: `State & data errors`.

**Expected assertions** (forms of the skill):

| Case | Assertions | Source |
| --- | --- | --- |
| Forgot-password success | `body.message == "Mã đặt lại mật khẩu đã được tạo"`<br>`body.resetToken matches ^[0-9]{6}$` | [API] §1.3 l. 42; [SRS] FR-03 l. 51 (the value `123456` in [API] is an example, never asserted) |
| Forgot-password rejection | `body.resetToken absent`<br>`no internal detail` | decision Q4; [OWASP-API] API8 |
| Reset success | `read-back: POST /api/login → body.token exists` (login with the new password) | [API] §1.2 l. 32; decision Q1 |
| Reset rejection | `no internal detail`<br>`read-back: POST /api/login → body.token exists` (login with the unchanged password) | [SRS] FR-03 l. 58, 60; §1.1 state table |

- The login of a read-back uses body `{"email": …, "password": …}` ([API] §1.2 l. 25–31). Name the password used in Preconditions or Target.
- Plan at most 2 consecutive failed logins per account ([SRS] FR-02 l. 42).
- **Source** always holds at least one code in brackets, for example `[SRS] FR-03 l. 60; 02_audit.md §2 Q6`.

## 1. Model and domain partitions

### 1.1 Input and output model

<!-- Sub-step 1. No cases. Reviewed by the human before 1.2. -->

| Endpoint | Input | Where (path / query / header / body / state) | Type and rules | Source |
| --- | --- | --- | --- | --- |
| `POST /api/forgot-password` | Request body encoding | body | JSON object ("Body (JSON)"). [API] names no `Content-Type` or other header for this endpoint | [API] §1.3 l. 36–41 |
| `POST /api/forgot-password` | `email` | body | String in the example (`"test@domain.com"`). Must be a registered e-mail: "Người dùng nhập địa chỉ Email đã đăng ký." Required flag, type rule and maximum length: not stated (see Open questions) | [API] §1.3 l. 39; [SRS] FR-03 l. 50 |
| `POST /api/forgot-password` | Account exists for `email` | state | The e-mail belongs to a registered account. Seed accounts: `admin@eshop.com` / `Admin123!`, `test@eshop.com` / `Test1234!` | [SRS] FR-03 l. 50; [SRS] §1 l. 21–24 |
| `POST /api/forgot-password` | An OTP was already issued for `email` | state | Effect of a new request on an earlier, unused OTP: not stated (see Open questions) | [SRS] FR-03 l. 48–53 (silent) |
| `POST /api/reset-password` | Request body encoding | body | JSON object ("Body (JSON)"). [API] names no `Content-Type` or other header for this endpoint | [API] §1.4 l. 46–53 |
| `POST /api/reset-password` | `email` | body | String in the example (`"test@domain.com"`). Must be the e-mail that requested the OTP: "OTP chỉ hợp lệ cho email đã yêu cầu, không thể dùng cho email khác." | [API] §1.4 l. 49; [SRS] FR-03 l. 60 |
| `POST /api/reset-password` | `resetToken` | body | String in the example (`"123456"`). It is the OTP of step 1 ([API] §1.3 heading "Lấy OTP" l. 34, returned as `resetToken` l. 42). Value: "mã OTP **6 chữ số ngẫu nhiên**" ([SRS] FR-03 l. 51); "OTP đặt lại mật khẩu phải đủ entropy (tối thiểu 6 chữ số)" ([SRS] SEC-07 l. 284). Valid only with the e-mail that requested it ([SRS] FR-03 l. 60) | [API] §1.3 l. 34, 42; [API] §1.4 l. 50; [SRS] FR-03 l. 51, 60; [SRS] SEC-07 l. 284 |
| `POST /api/reset-password` | `newPassword` | body | String in the example (`"NewPassword123!"`). "Mật khẩu mới phải tuân thủ điều kiện như FR-01": "Tối thiểu 8 ký tự, có ít nhất 1 chữ hoa, 1 chữ thường, 1 chữ số và 1 ký tự đặc biệt (`@`, `$`, `!`, `%`, `*`, `?`, `&`)". Maximum length: not stated | [API] §1.4 l. 51; [SRS] FR-03 l. 58; [SRS] FR-01 l. 34 |
| `POST /api/reset-password` | OTP issued for this `email` | state | An OTP must have been requested through step 1 for this e-mail | [SRS] FR-03 l. 48–51, 60; [API] §1.3 l. 42 |
| `POST /api/reset-password` | OTP already used | state | "vô hiệu hóa sau khi dùng": a used OTP is no longer valid | [SRS] SEC-07 l. 284 |
| `POST /api/reset-password` | OTP age | state | "có thời hạn": the OTP expires. The lifetime is not stated (see Open questions) | [SRS] SEC-07 l. 284 |
| `POST /api/reset-password` | Account lockout state (failed-login counter, 30 s lock) | state | FR-02 defines the counter and the lock for login only. Whether it affects or is cleared by a reset: not stated (see Open questions) | [SRS] FR-02 l. 41–42 |
| `POST /api/login` (support) | `email`, `password` | body | Strings in the example (`"test@domain.com"`, `"Password123!"`) | [API] §1.2 l. 25–31; [SRS] FR-02 l. 40 |
| `POST /api/login` (support) | Failed-login counter and lock | state | Each failed login adds "**đúng 1 đơn vị**"; "từ **3 lần trở lên** liên tiếp, tài khoản bị tạm khóa **30 giây**" | [SRS] FR-02 l. 41–42 |

| Endpoint | Documented response | Status | Body | Source |
| --- | --- | --- | --- | --- |
| `POST /api/forgot-password` | Success (OTP created) | 200 OK | `{"message": "Mã đặt lại mật khẩu đã được tạo", "resetToken": "123456"}`; `resetToken` value is an example, rule: 6 random digits | [API] §1.3 l. 42; [SRS] FR-03 l. 51 |
| `POST /api/forgot-password` | Rejection (e-mail not registered, missing or malformed body) | 4xx – exact code per the project rule, decided when cases are written | `[NEEDS_CONFIRMATION] response not specified` | [API] §1.3 l. 34–42 (no error response); [SRS] FR-03 l. 50 |
| `POST /api/reset-password` | Success (password changed) | `[NEEDS_CONFIRMATION] response not specified` (`2xx` class only) | `[NEEDS_CONFIRMATION] response not specified` | [API] §1.4 l. 44–53 (body only, no response line) |
| `POST /api/reset-password` | Rejection (wrong OTP, OTP of another e-mail, used OTP, expired OTP, `newPassword` breaking FR-01, missing field) | 4xx – exact code per the project rule, decided when cases are written | `[NEEDS_CONFIRMATION] response not specified` | [API] §1.4 l. 44–53; [SRS] FR-03 l. 58, 60; [SRS] SEC-07 l. 284 |
| `POST /api/login` (support) | Success | 200 OK | "Trả về chuỗi JWT `token` và thông tin `user`" (shape of `user` not specified) | [API] §1.2 l. 32; [SRS] FR-02 l. 43 |
| `POST /api/login` (support) | Rejection (wrong password, account locked) | 4xx – exact code per the project rule, decided when cases are written | `[NEEDS_CONFIRMATION] response not specified`; for the lock: "thông báo lỗi phù hợp; không để lộ chi tiết nguyên nhân" | [API] §1.2 l. 23–32 (no error response); [SRS] FR-02 l. 42 |

| Endpoint | State read or changed | Side effect to read back | Read-back request |
| --- | --- | --- | --- |
| `POST /api/forgot-password` | Reads: account for `email` ([SRS] FR-03 l. 50). Changes: creates a 6-digit OTP bound to `email` ([SRS] FR-03 l. 51, 60; [API] §1.3 l. 42) | OTP returned in the body (demo environment, [SRS] FR-03 l. 51); it is accepted by step 2 for the same e-mail only ([SRS] FR-03 l. 60) | Response body `resetToken` of the same call; acceptance is checked by a later `POST /api/reset-password` written as a separate case with this call as its precondition |
| `POST /api/forgot-password` | Does not change the password: step 1 only creates the OTP ([SRS] FR-03 l. 48–53) | Current password still valid | `POST /api/login` with the current password → 200 OK + `token` ([API] §1.2 l. 32) |
| `POST /api/reset-password` | Reads: OTP for `email`, its use and age ([SRS] FR-03 l. 60; [SRS] SEC-07 l. 284). Changes: the account's password ([SRS] FR-03 l. 55–58) | New password works; old password no longer works | `POST /api/login` with `newPassword` → 200 OK + `token` ([API] §1.2 l. 32); `POST /api/login` with the old password → 4xx (exact code per the project rule) |
| `POST /api/reset-password` | Changes: the OTP becomes invalid after use ([SRS] SEC-07 l. 284) | Same OTP rejected | `POST /api/reset-password` again with the same `email` and `resetToken` → 4xx (a separate case, the first reset as its precondition) |
| `POST /api/reset-password` | Rejected call (wrong OTP, weak `newPassword`, other e-mail): password unchanged ([SRS] FR-03 l. 58, 60) | Old password still works | `POST /api/login` with the old password → 200 OK + `token` ([API] §1.2 l. 32) |
| `POST /api/reset-password` | Stored password is not plaintext ([SRS] SEC-01 l. 278) | Not observable through [API] (no endpoint returns the stored password) | none – see UI-only / not testable |
| `POST /api/login` (support) | A failed read-back login adds 1 to the counter; 3 consecutive failures lock the account for 30 s ([SRS] FR-02 l. 41–42) | A read-back with the old password counts as a failed login and can lock the account used by the next cases | Plan at most 2 consecutive failed logins per account, or wait 30 s ([SRS] FR-02 l. 42) |

| Endpoint | Auth transport (header, scheme) | Sample malformed / forged token | How an expired token is obtained | Source / marker |
| --- | --- | --- | --- | --- |
| `POST /api/forgot-password` | None. [API] §1.3 gives only the endpoint, a JSON body and the response; §1 (Authentication) has no auth note. The `Authorization: Bearer <token>` note appears only for §2 (l. 59), §4 (l. 112), §5.2 (l. 167) and §6 (l. 173) | N/A – the endpoint takes no token ([API] §1.3 l. 34–42) | N/A – the endpoint takes no token ([API] §1.3 l. 34–42) | [API] §1 l. 9–54, §2 l. 59, §4 l. 112, §5.2 l. 167, §6 l. 173; SEC-02 applicability: `[NEEDS_CONFIRMATION]`, see Open questions |
| `POST /api/reset-password` | None. [API] §1.4 gives only the endpoint and a JSON body; no auth header. `resetToken` is a body field (the OTP), not an auth credential | N/A – the endpoint takes no token ([API] §1.4 l. 44–53) | N/A – the endpoint takes no token ([API] §1.4 l. 44–53); expiry of the OTP itself: see Open questions | [API] §1 l. 9–54, §1.4 l. 44–53; SEC-02 applicability: `[NEEDS_CONFIRMATION]`, see Open questions |
| `POST /api/login` (support) | None sent. It returns the JWT `token`, which other endpoints send as `Authorization: Bearer <token>`; the two endpoints under test do not use it | N/A – the endpoint takes no token ([API] §1.2 l. 23–32) | N/A – the endpoint takes no token ([API] §1.2 l. 23–32) | [API] §1.2 l. 32; [SRS] FR-02 l. 43 |

UI-only rules (not testable through the API):

- Step indicator: "Giao diện phải hiển thị **chỉ báo bước (Step Indicator)** — ví dụ: "Bước 1 / 2"." – [SRS] FR-03 l. 52.
- Back button: "Có nút **Quay lại đăng nhập**." – [SRS] FR-03 l. 53.
- Showing the OTP on screen in the demo environment ("hiển thị trực tiếp trên màn hình") – [SRS] FR-03 l. 51. Through the API only the `resetToken` in the response body is checked ([API] §1.3 l. 42).
- "Confirm new password" field and its match rule: "Người dùng nhập OTP, Mật khẩu mới, và **Xác nhận mật khẩu mới**." / "Hai trường mật khẩu phải khớp nhau." – [SRS] FR-03 l. 57, 59. [API] §1.4 l. 47–53 has no such field, so it is a UI rule unless the human decides otherwise (see Open questions).
- E-mail field `type="email"` on the login form – [SRS] FR-02 l. 44.
- Escaping user input on display (no `innerHTML`) – [SRS] SEC-04 l. 281.
- Not UI, but not observable through [API] either: sending the OTP by e-mail ("gửi qua Email", [SRS] FR-03 l. 51; no mail endpoint in [API]); password stored as non-plaintext ([SRS] SEC-01 l. 278; no endpoint returns it); parameterized queries ([SRS] SEC-05 l. 282; only probed from outside by injection input).

Open questions (each with its marker):

- `[NEEDS_CONFIRMATION]` Success response of `POST /api/reset-password` (status and body) is not specified: [API] §1.4 l. 44–53 ends after the body – options: a) assert only the `2xx` class plus the login read-back / b) the human gives the status and body – recommended: a).
- `[NEEDS_CONFIRMATION]` Contradiction: [SRS] FR-03 l. 57, 59 requires "Xác nhận mật khẩu mới" and "Hai trường mật khẩu phải khớp nhau", but the [API] §1.4 body (l. 47–53) has only `email`, `resetToken`, `newPassword` – options: a) UI-only rule, API cases send no confirm field / b) the API must take a confirm field (name unknown, so such cases are `[BLOCKED]`) – recommended: a).
- `[NEEDS_CONFIRMATION]` OTP lifetime: [SRS] SEC-07 l. 284 says "có thời hạn" but gives no duration – options: a) the human gives a lifetime from a document / b) the expiry case is written `[BLOCKED] OTP lifetime – needed from: document` – recommended: b) until a value is given.
- `[NEEDS_CONFIRMATION]` `POST /api/forgot-password` with an e-mail that is not registered (well-formed or malformed): [SRS] FR-03 l. 50 says the user enters a registered e-mail but gives no system reaction; [API] §1.3 l. 34–42 gives no error response; the no-disclosure wording of [SRS] FR-02 l. 42 covers login only – options: a) 4xx and no `resetToken` in the body / b) the same success-like reply for any e-mail (no account enumeration) – recommended: a), with no assertion on the message wording.
- `[NEEDS_CONFIRMATION]` A second `POST /api/forgot-password` for the same e-mail: whether the earlier unused OTP stays valid is not stated ([SRS] FR-03 l. 48–53, SEC-07 l. 284) – options: a) only the newest OTP is valid / b) both are valid until used or expired / c) no case on it – recommended: c) unless the human decides a) or b).
- `[NEEDS_CONFIRMATION]` A rejected `POST /api/reset-password` (wrong OTP or weak `newPassword`): whether it consumes the valid OTP is not stated; SEC-07 l. 284 invalidates it only "sau khi dùng" – options: a) the OTP stays valid after a rejected call / b) it is invalidated – recommended: a), the closest reading of "sau khi dùng".
- `[NEEDS_CONFIRMATION]` Limit on wrong OTP attempts: [SRS] SEC-07 l. 284 asks for entropy (at least 6 digits) but states no attempt limit or rate limit – options: a) no expected limit; a brute-force probe that succeeds is reported as a specification gap / b) the human gives a limit – recommended: a).
- `[NEEDS_CONFIRMATION]` Lockout and reset: [SRS] FR-02 l. 41–42 defines the counter and the 30 s lock for login only; whether a locked account may request an OTP or reset, and whether a reset clears the counter or the lock, is not stated – options: a) no expected interaction; cases only avoid locking the account / b) the human states the rule – recommended: a).
- `[NEEDS_CONFIRMATION]` Special characters of FR-01: "1 ký tự đặc biệt (`@`, `$`, `!`, `%`, `*`, `?`, `&`)" ([SRS] FR-01 l. 34) – options: a) the list is exhaustive, so another symbol (for example `#`) does not count / b) the list is examples only – recommended: a), the list is written as the set of accepted characters.
- `[NEEDS_CONFIRMATION]` Maximum length of `email` and `newPassword` is not stated ([API] §1.3 l. 39, §1.4 l. 49–51; [SRS] FR-01 l. 34) – options: a) no upper boundary case / b) the human gives a maximum – recommended: a).
- `[NEEDS_CONFIRMATION]` SEC-02 ("Các API có tính bảo mật phải yêu cầu JWT Token hợp lệ", [SRS] SEC-02 l. 279) against [API] §1.3–1.4 (l. 34–53), which give no auth header for the reset flow, whose user cannot log in – options: a) SEC-02 does not apply; the OTP is the credential of these endpoints / b) SEC-02 applies and a JWT is required – recommended: a).
- `[NEEDS_CONFIRMATION]` Which account the reset cases change: the seed account `test@eshop.com` ([SRS] §1 l. 24) is shared data and a failed read-back login can lock it ([SRS] FR-02 l. 42) – options: a) use the seed account and restore its password `Test1234!` with a final reset / b) set up a fresh account with `POST /api/register` ([API] §1.1 l. 11–21), an endpoint outside the scope given for this API – recommended: b), the human decides whether it widens the scope.
- `[ASSUMPTION]` All body fields of both endpoints are required and of type string – reason: [API] gives example bodies only, with every field as a JSON string and no required flag; [SRS] FR-03 l. 50, 57 names each value as something the user enters – based on: [API] §1.3 l. 37–41, §1.4 l. 47–53, agent judgement. A non-string value (for example `resetToken` as the number `123456`) is a separate class whose expected result follows this assumption.
- `[ASSUMPTION]` The local backend is the "môi trường demo" of FR-03, so the OTP is read from `resetToken` in the `POST /api/forgot-password` response and not from an e-mail – reason: [API] §1.3 returns it in the body and FR-03 allows showing it directly in demo – based on: [API] §1.3 l. 42; [SRS] FR-03 l. 51.

### 1.2 Equivalence classes and boundaries

<!-- Sub-step 2. No cases. Reviewed by the human before 1.3. -->

| Input | Class | Valid? | Representative | Source |
| --- | --- | --- | --- | --- |
| Body encoding (forgot-password) | JSON object with the documented field | Yes | `{"email": "fr03.user1@example.com"}` | [API] §1.3 l. 36–41 |
| Body encoding (forgot-password) | No body | No | request sent with an empty body | [API] §1.3 l. 36 ("Body (JSON)") |
| Body encoding (forgot-password) | Malformed JSON | No | `{"email": "fr03.user1@example.com"` (closing brace missing) | [API] §1.3 l. 36 |
| Body encoding (forgot-password) | Valid JSON that is not an object | No | `["fr03.user1@example.com"]` | [API] §1.3 l. 37–41 (object in the example) |
| `email` (forgot-password) | String in e-mail format, registered | Yes | `"fr03.user1@example.com"` (account created in setup with `POST /api/register`) | [API] §1.3 l. 39; [SRS] FR-03 l. 50; `02_audit.md` §2 Q12 |
| `email` (forgot-password) | Missing | No | `{}` | `02_audit.md` §2 assumption 13 |
| `email` (forgot-password) | `null` | No | `{"email": null}` | `02_audit.md` §2 assumption 13 |
| `email` (forgot-password) | Wrong type (number) | No | `{"email": 12345}` | `02_audit.md` §2 assumption 13 |
| `email` (forgot-password) | Empty string | No | `{"email": ""}` | `02_audit.md` §2 assumption 13; [SRS] FR-03 l. 50 |
| `email` (forgot-password) | String not in the format `user@domain.com` | No | `"fr03.user1.example.com"` (no `@`) | [SRS] FR-03 l. 50 with FR-01 l. 33 (a registered e-mail has this format); `02_audit.md` §2 Q4 |
| Account exists for `email` (forgot-password, state) | An account is registered with the e-mail | Yes | `fr03.user1@example.com`, registered in setup | [SRS] FR-03 l. 50 |
| Account exists for `email` (forgot-password, state) | No account for a well-formed e-mail | No | `fr03.unregistered@example.com`, never registered | [SRS] FR-03 l. 50; `02_audit.md` §2 Q4 |
| OTP already issued for `email` (forgot-password, state) | No OTP issued before for the e-mail | Yes | first request for `fr03.user1@example.com` after its registration | [SRS] FR-03 l. 50–51 |
| OTP already issued for `email` (forgot-password, state) | An unused OTP was already issued for the e-mail (second request) | Yes | second request for `fr03.user1@example.com` while the OTP of the first is unused; only the new response is classed, not the earlier OTP | [SRS] FR-03 l. 50–51 (no rule against a new request); `02_audit.md` §2 Q5 |
| Body encoding (reset-password) | JSON object with the documented fields | Yes | `{"email": "fr03.user1@example.com", "resetToken": <OTP returned by POST /api/forgot-password for fr03.user1@example.com>, "newPassword": "NewPass1!"}` | [API] §1.4 l. 46–53 |
| Body encoding (reset-password) | No body | No | request sent with an empty body | [API] §1.4 l. 46 ("Body (JSON)") |
| Body encoding (reset-password) | Malformed JSON | No | the valid body with its closing brace missing | [API] §1.4 l. 46 |
| Body encoding (reset-password) | Valid JSON that is not an object | No | `["fr03.user1@example.com", "<OTP>", "NewPass1!"]` with the OTP returned by `POST /api/forgot-password` for `fr03.user1@example.com` | [API] §1.4 l. 47–53 (object in the example) |
| `email` (reset-password) | String, the e-mail that requested the OTP | Yes | `"fr03.user1@example.com"` | [API] §1.4 l. 49; [SRS] FR-03 l. 60 |
| `email` (reset-password) | Missing | No | body without `email` | `02_audit.md` §2 assumption 13 |
| `email` (reset-password) | `null` | No | `"email": null` | `02_audit.md` §2 assumption 13 |
| `email` (reset-password) | Wrong type (number) | No | `"email": 12345` | `02_audit.md` §2 assumption 13 |
| `email` (reset-password) | Empty string | No | `"email": ""` | `02_audit.md` §2 assumption 13; [SRS] FR-03 l. 60 |
| E-mail that requested the OTP (reset-password, state) | `email` is the e-mail the OTP was issued for | Yes | `email` = `fr03.user1@example.com`, `resetToken` = OTP returned by `POST /api/forgot-password` for `fr03.user1@example.com` | [SRS] FR-03 l. 60 |
| E-mail that requested the OTP (reset-password, state) | `email` is another registered e-mail that has its own OTP | No | `email` = `fr03.user2@example.com` (registered in setup, its own OTP requested), `resetToken` = OTP returned by `POST /api/forgot-password` for `fr03.user1@example.com` (the two OTPs differ) | [SRS] FR-03 l. 60 ("không thể dùng cho email khác") |
| `resetToken` | The issued OTP: string of exactly 6 digits (boundary value 6) | Yes | OTP returned by `POST /api/forgot-password` for `fr03.user1@example.com` | [API] §1.4 l. 50; [SRS] FR-03 l. 51 ("6 chữ số"), l. 60; [SRS] SEC-07 l. 284 |
| `resetToken` | Missing | No | body without `resetToken` | `02_audit.md` §2 assumption 13 |
| `resetToken` | `null` | No | `"resetToken": null` | `02_audit.md` §2 assumption 13 |
| `resetToken` | Wrong type (number) | No | OTP returned by `POST /api/forgot-password` for `fr03.user1@example.com`, sent as a JSON number (for example `482915` instead of `"482915"`); request a new OTP if it starts with `0` | `02_audit.md` §2 assumption 13 |
| `resetToken` | Empty string | No | `"resetToken": ""` | `02_audit.md` §2 assumption 13; [SRS] FR-03 l. 51 |
| `resetToken` | 5 digits (boundary value 5); cannot equal the issued OTP | No | OTP returned by `POST /api/forgot-password` for `fr03.user1@example.com` with its last digit removed | [SRS] FR-03 l. 51 ("6 chữ số") |
| `resetToken` | 7 digits (boundary value 7); cannot equal the issued OTP | No | OTP returned by `POST /api/forgot-password` for `fr03.user1@example.com` with `0` appended | [SRS] FR-03 l. 51 ("6 chữ số") |
| `resetToken` | 6 characters, one of them not a digit | No | OTP returned by `POST /api/forgot-password` for `fr03.user1@example.com` with its last digit replaced by `a` | [SRS] FR-03 l. 51 ("chữ số") |
| `resetToken` | 6 digits, not the OTP issued for the e-mail | No | OTP returned by `POST /api/forgot-password` for `fr03.user1@example.com` with its last digit changed (for example `482915` → `482916`) | [SRS] FR-03 l. 51, 60 |
| `newPassword` | Meets every FR-01 rule | Yes | `"NewPass1!"` (9 characters) | [API] §1.4 l. 51; [SRS] FR-03 l. 58; [SRS] FR-01 l. 34 |
| `newPassword` | Missing | No | body without `newPassword` | `02_audit.md` §2 assumption 13 |
| `newPassword` | `null` | No | `"newPassword": null` | `02_audit.md` §2 assumption 13 |
| `newPassword` | Wrong type (number) | No | `"newPassword": 12345678` | `02_audit.md` §2 assumption 13 |
| `newPassword` | Empty string | No | `"newPassword": ""` | `02_audit.md` §2 assumption 13; [SRS] FR-01 l. 34 |
| `newPassword` | 7 characters (boundary value 7), every other rule met | No | `"NewPa1!"` | [SRS] FR-01 l. 34 ("Tối thiểu 8 ký tự"); FR-03 l. 58 |
| `newPassword` | 8 characters (boundary value 8), every other rule met | Yes | `"NewPas1!"` | [SRS] FR-01 l. 34; FR-03 l. 58 |
| `newPassword` | No uppercase letter | No | `"newpass1!"` | [SRS] FR-01 l. 34 ("1 chữ hoa"); FR-03 l. 58 |
| `newPassword` | No lowercase letter | No | `"NEWPASS1!"` | [SRS] FR-01 l. 34 ("1 chữ thường"); FR-03 l. 58 |
| `newPassword` | No digit | No | `"NewPassw!"` | [SRS] FR-01 l. 34 ("1 chữ số"); FR-03 l. 58 |
| `newPassword` | No symbol at all | No | `"NewPass12"` | [SRS] FR-01 l. 34 ("1 ký tự đặc biệt"); FR-03 l. 58 |
| `newPassword` | Its only symbol is outside the FR-01 list (`@`, `$`, `!`, `%`, `*`, `?`, `&`) | No | `"NewPass1#"` | [SRS] FR-01 l. 34; `02_audit.md` §2 Q9 |
| OTP issued for `email` (reset-password, state) | An OTP was issued for the e-mail | Yes | `POST /api/forgot-password` for `fr03.user1@example.com` called before the reset | [SRS] FR-03 l. 50–51, 60; [API] §1.3 l. 42 |
| OTP issued for `email` (reset-password, state) | No OTP was ever issued for the e-mail | No | `email` = `fr03.user2@example.com` (registered in setup, no `POST /api/forgot-password` for it yet), `resetToken` = `"123456"` | [SRS] FR-03 l. 60; [API] §1.4 l. 50 (example value) |
| OTP already used (reset-password, state) | Not used yet | Yes | OTP returned by `POST /api/forgot-password` for `fr03.user1@example.com`, not yet sent in a successful reset | [SRS] SEC-07 l. 284 |
| OTP already used (reset-password, state) | Sent before only in rejected reset calls | Yes | OTP returned by `POST /api/forgot-password` for `fr03.user1@example.com`, after one reset rejected for `newPassword` = `"NewPa1!"` | [SRS] SEC-07 l. 284 ("vô hiệu hóa sau khi dùng"); `02_audit.md` §2 Q6 |
| OTP already used (reset-password, state) | Already used in a successful reset | No | OTP returned by `POST /api/forgot-password` for `fr03.user1@example.com`, after a successful reset with `"NewPass1!"`, sent again with `newPassword` = `"NewPass2@"` | [SRS] SEC-07 l. 284 ("vô hiệu hóa sau khi dùng") |
| OTP age (reset-password, state) | Within the lifetime | Yes | reset sent right after `POST /api/forgot-password` for `fr03.user1@example.com`, in the same run, with no deliberate wait – `[ASSUMPTION]`, see Open questions | [SRS] SEC-07 l. 284 ("có thời hạn") |
| OTP age (reset-password, state) | Past the lifetime | No | `[BLOCKED] OTP lifetime – needed from: document` | [SRS] SEC-07 l. 284; `02_audit.md` §2 Q3 |

Unless a row says otherwise, the other inputs of the request keep their valid class. Lengths are counted in characters; every representative is ASCII, so no class needs the multi-byte question. The support endpoints `POST /api/login` and `POST /api/register` are setup and read-back only (`02_audit.md` §2 Q12): no classes for them.

Not classed:

- Account lockout state (reset-password): no expected interaction with the reset flow; cases only avoid locking the account – `02_audit.md` §2 Q8.
- Maximum length of `email` and `newPassword`: no upper boundary – `02_audit.md` §2 Q10.
- Validity of the earlier OTP after a second `POST /api/forgot-password` for the same e-mail – `02_audit.md` §2 Q5.

Open questions:

- `[NEEDS_CONFIRMATION]` Normalisation of `email` and `resetToken`: whether `email` matches the account ignoring letter case (`"FR03.User1@Example.com"`) and whether surrounding spaces in `email` or `resetToken` (`" fr03.user1@example.com"`) are trimmed; [SRS] FR-01 l. 33, FR-03 l. 50, 60 do not say – options: a) no class, such values are not tested / b) the human states the rule and the classes are added – recommended: a).
- `[NEEDS_CONFIRMATION]` `newPassword` equal to the account's current password: [SRS] FR-03 l. 58 refers only to the FR-01 rules – options: a) no class / b) the human states that the new password must differ, and it becomes an invalid class – recommended: a).
- `[ASSUMPTION]` A reset sent right after its OTP request (same run, no deliberate wait) is within the OTP lifetime – reason: the lifetime is not stated ([SRS] SEC-07 l. 284; `02_audit.md` §2 Q3), and the two-step flow of FR-03 needs the OTP usable right after step 1 – based on: agent judgement (no duration is assumed; the orchestrator removed the sub-agent's "60 s", which had no source).
- `[BLOCKED]` The class "OTP age › Past the lifetime" has no representative: OTP lifetime – needed from: document (as decided in `02_audit.md` §2 Q3).

### 1.3 Domain cases

<!-- Sub-step 3, one batch per prompt (at most 5 inputs or 15 cases per batch). Copy the batch block for each batch. -->

#### 1.3.a POST /api/forgot-password – body encoding, email, account, earlier OTP

| ID | Endpoint | Category | Technique | Target | Preconditions | Auth | Request data | Expected status | Expected assertions | Source | Flag |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| A-001 | POST /api/forgot-password | Happy path | Domain partition | Valid classes: body is a JSON object with the documented field; `email` is a registered e-mail string; an account exists; no OTP issued before for the e-mail. Read-back login with the current password `Init123!` | user1 registered with `POST /api/register` body `{"name": "FR03 User1", "email": "fr03.user1@example.com", "password": "Init123!"}`; no earlier `POST /api/forgot-password` for user1 (first request since its registration); changes shared data: issues an OTP for user1 | none | body: {"email": "fr03.user1@example.com"} | 200 | body.message == "Mã đặt lại mật khẩu đã được tạo"<br>body.resetToken matches ^[0-9]{6}$<br>read-back: POST /api/login → body.token exists | [API] §1.3 l. 34–42; [SRS] FR-03 l. 50–51; [API] §1.2 l. 25–32 (read-back, §1.1 state table: step 1 does not change the password); 02_audit.md §2 Q12 and row 14 (demo environment: OTP read from `resetToken`, decided by the student on 08/12/2026) | |
| A-002 | POST /api/forgot-password | Validation & bad input | Domain partition | Body encoding: no body (request sent with an empty body) | user1 registered with `POST /api/register` (§0 test accounts) | none | none | 400 | body.resetToken absent<br>no internal detail | [API] §1.3 l. 36 ("Body (JSON)"); [SLIDE] p. 24; 02_audit.md §2 Q4; [OWASP-API] API8 | [ASSUMPTION] 400 – based on [SLIDE] p. 24 "malformed / invalid input" |
| A-003 | POST /api/forgot-password | Validation & bad input | Domain partition | Body encoding: malformed JSON (closing brace missing) with a registered `email`; not valid JSON on purpose | user1 registered with `POST /api/register` (§0 test accounts) | none | body: {"email": "fr03.user1@example.com" | 400 | body.resetToken absent<br>no internal detail | [API] §1.3 l. 36–41; [SLIDE] p. 24; 02_audit.md §2 Q4; [OWASP-API] API8 | [ASSUMPTION] 400 – based on [SLIDE] p. 24 "malformed / invalid input" |
| A-004 | POST /api/forgot-password | Validation & bad input | Domain partition | Body encoding: valid JSON that is not an object (array holding a registered e-mail) | user1 registered with `POST /api/register` (§0 test accounts) | none | body: ["fr03.user1@example.com"] | 400 | body.resetToken absent<br>no internal detail | [API] §1.3 l. 37–41 (object in the example); [SLIDE] p. 24; 02_audit.md §2 Q4; [OWASP-API] API8 | [ASSUMPTION] 400 – based on [SLIDE] p. 24 "malformed / invalid input" |
| A-005 | POST /api/forgot-password | Validation & bad input | Domain partition | `email` missing (empty JSON object) | none | none | body: {} | 400 | body.resetToken absent<br>no internal detail | [API] §1.3 l. 37–41; 02_audit.md §2 assumption 13, Q4; [SLIDE] p. 24; [OWASP-API] API8 | [ASSUMPTION] 400 – based on [SLIDE] p. 24 "malformed / invalid input" |
| A-006 | POST /api/forgot-password | Validation & bad input | Domain partition | `email` is `null` | none | none | body: {"email": null} | 400 | body.resetToken absent<br>no internal detail | [API] §1.3 l. 39; 02_audit.md §2 assumption 13, Q4; [SLIDE] p. 24; [OWASP-API] API8 | [ASSUMPTION] 400 – based on [SLIDE] p. 24 "malformed / invalid input" |
| A-007 | POST /api/forgot-password | Validation & bad input | Domain partition | `email` wrong type (number) | none | none | body: {"email": 12345} | 400 | body.resetToken absent<br>no internal detail | [API] §1.3 l. 39; 02_audit.md §2 assumption 13, Q4; [SLIDE] p. 24; [OWASP-API] API8 | [ASSUMPTION] 400 – based on [SLIDE] p. 24 "malformed / invalid input" |
| A-008 | POST /api/forgot-password | Validation & bad input | Domain partition | `email` empty string | none | none | body: {"email": ""} | 400 | body.resetToken absent<br>no internal detail | [API] §1.3 l. 39; [SRS] FR-03 l. 50; 02_audit.md §2 assumption 13, Q4; [SLIDE] p. 24; [OWASP-API] API8 | [ASSUMPTION] 400 – based on [SLIDE] p. 24 "malformed / invalid input" |
| A-009 | POST /api/forgot-password | Validation & bad input | Domain partition | `email` string not in the format `user@domain.com` (no `@`) | user1 registered with `POST /api/register` (§0 test accounts) | none | body: {"email": "fr03.user1.example.com"} | 400 | body.resetToken absent<br>no internal detail | [SRS] FR-03 l. 50, FR-01 l. 33; 02_audit.md §2 Q4; [SLIDE] p. 24; [OWASP-API] API8 | [ASSUMPTION] 400 – based on [SLIDE] p. 24 "malformed / invalid input" |
| A-010 | POST /api/forgot-password | State & data errors | Domain partition | Account exists: no account for a well-formed e-mail | `fr03.unregistered@example.com` never registered (§0 test accounts) | none | body: {"email": "fr03.unregistered@example.com"} | 404 | body.resetToken absent<br>no internal detail | [SRS] FR-03 l. 50; 02_audit.md §2 Q4; [SLIDE] p. 24; [OWASP-API] API8 | [ASSUMPTION] 404 – based on [SLIDE] p. 24 "resource does not exist"; decision Q4 |
| A-011 | POST /api/forgot-password | Happy path | Domain partition | OTP already issued: second request for an e-mail whose earlier OTP is unused; only the new response is checked, not the earlier OTP (decision Q5). Read-back login with the current password `Init123!` | user1 registered with `POST /api/register` (§0 test accounts); one earlier `POST /api/forgot-password` for user1 (for example A-001) whose OTP has not been used in a reset; changes shared data: issues a new OTP for user1 | none | body: {"email": "fr03.user1@example.com"} | 200 | body.message == "Mã đặt lại mật khẩu đã được tạo"<br>body.resetToken matches ^[0-9]{6}$<br>read-back: POST /api/login → body.token exists | [API] §1.3 l. 34–42; [SRS] FR-03 l. 50–51; [API] §1.2 l. 25–32 (read-back); 02_audit.md §2 Q5, Q12 | |

| Class or item from §1.2 | Case IDs |
| --- | --- |
| Body encoding (forgot-password): JSON object with the documented field (valid) | A-001, A-011 |
| Body encoding (forgot-password): No body | A-002 |
| Body encoding (forgot-password): Malformed JSON | A-003 |
| Body encoding (forgot-password): Valid JSON that is not an object | A-004 |
| `email` (forgot-password): String in e-mail format, registered (valid) | A-001, A-011 |
| `email` (forgot-password): Missing | A-005 |
| `email` (forgot-password): `null` | A-006 |
| `email` (forgot-password): Wrong type (number) | A-007 |
| `email` (forgot-password): Empty string | A-008 |
| `email` (forgot-password): String not in the format `user@domain.com` | A-009 |
| Account exists for `email` (forgot-password, state): An account is registered with the e-mail (valid) | A-001, A-011 |
| Account exists for `email` (forgot-password, state): No account for a well-formed e-mail | A-010 |
| OTP already issued for `email` (forgot-password, state): No OTP issued before for the e-mail (valid) | A-001 |
| OTP already issued for `email` (forgot-password, state): An unused OTP was already issued for the e-mail (second request) (valid) | A-011 |

#### 1.3.b POST /api/reset-password – body encoding, email, e-mail that requested the OTP

| ID | Endpoint | Category | Technique | Target | Preconditions | Auth | Request data | Expected status | Expected assertions | Source | Flag |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| A-012 | POST /api/reset-password | Happy path | Domain partition | Valid classes: body is a JSON object with the documented fields; `email` is a string, the e-mail that requested the OTP; `email` is the e-mail the OTP was issued for (`resetToken` and `newPassword` also valid). Read-back login: user1 with the new password `NewPass1!` | user1 registered with `POST /api/register` (§0 test accounts), current password `Init123!`; `POST /api/forgot-password` body {"email": "fr03.user1@example.com"} called right before this case, `<OTP from setup>` = its `resetToken`, not yet used; changes shared data: user1's password becomes `NewPass1!` and the OTP becomes used | none | body: {"email": "fr03.user1@example.com", "resetToken": "<OTP from setup>", "newPassword": "NewPass1!"} | 2xx | read-back: POST /api/login → body.token exists | [API] §1.4 l. 44–53; [SRS] FR-03 l. 55–60, FR-01 l. 34; [API] §1.2 l. 25–32 (read-back); 02_audit.md §2 Q1, Q12, row 14 (demo environment: OTP read from `resetToken`) and the §1.2 row on a reset sent right after its OTP request (both decided by the student on 08/12/2026) | |
| A-013 | POST /api/reset-password | Validation & bad input | Domain partition | Body encoding: no body (request sent with an empty body). Read-back login: user1 with the unchanged password `Init123!` | user1 registered with `POST /api/register` (§0 test accounts), current password `Init123!` (no successful reset of user1 before); `POST /api/forgot-password` for user1 called, its OTP not yet used; setup issues an OTP for user1; the case changes no shared data | none | none | 400 | no internal detail<br>read-back: POST /api/login → body.token exists | [API] §1.4 l. 46 ("Body (JSON)"); [SRS] FR-03 l. 58, 60; [API] §1.2 l. 25–32 (read-back); [SLIDE] p. 24; [OWASP-API] API8; 02_audit.md §2 Q12 | [ASSUMPTION] 400 – based on [SLIDE] p. 24 "malformed / invalid input" |
| A-014 | POST /api/reset-password | Validation & bad input | Domain partition | Body encoding: malformed JSON (the valid body with its closing brace missing); not valid JSON on purpose. Read-back login: user1 with the unchanged password `Init123!` | user1 registered with `POST /api/register` (§0 test accounts), current password `Init123!` (no successful reset of user1 before); `POST /api/forgot-password` for user1 called, `<OTP from setup>` = its `resetToken`, not yet used; setup issues an OTP for user1; the case changes no shared data | none | body: {"email": "fr03.user1@example.com", "resetToken": "<OTP from setup>", "newPassword": "NewPass1!" | 400 | no internal detail<br>read-back: POST /api/login → body.token exists | [API] §1.4 l. 46–53; [SRS] FR-03 l. 58, 60; [API] §1.2 l. 25–32 (read-back); [SLIDE] p. 24; [OWASP-API] API8; 02_audit.md §2 Q12 | [ASSUMPTION] 400 – based on [SLIDE] p. 24 "malformed / invalid input" |
| A-015 | POST /api/reset-password | Validation & bad input | Domain partition | Body encoding: valid JSON that is not an object (array of the three valid values). Read-back login: user1 with the unchanged password `Init123!` | user1 registered with `POST /api/register` (§0 test accounts), current password `Init123!` (no successful reset of user1 before); `POST /api/forgot-password` for user1 called, `<OTP from setup>` = its `resetToken`, not yet used; setup issues an OTP for user1; the case changes no shared data | none | body: ["fr03.user1@example.com", "<OTP from setup>", "NewPass1!"] | 400 | no internal detail<br>read-back: POST /api/login → body.token exists | [API] §1.4 l. 47–53 (object in the example); [SRS] FR-03 l. 58, 60; [API] §1.2 l. 25–32 (read-back); [SLIDE] p. 24; [OWASP-API] API8; 02_audit.md §2 Q12 | [ASSUMPTION] 400 – based on [SLIDE] p. 24 "malformed / invalid input" |
| A-016 | POST /api/reset-password | Validation & bad input | Domain partition | `email` missing (other fields valid). Read-back login: user1 with the unchanged password `Init123!` | user1 registered with `POST /api/register` (§0 test accounts), current password `Init123!` (no successful reset of user1 before); `POST /api/forgot-password` for user1 called, `<OTP from setup>` = its `resetToken`, not yet used; setup issues an OTP for user1; the case changes no shared data | none | body: {"resetToken": "<OTP from setup>", "newPassword": "NewPass1!"} | 400 | no internal detail<br>read-back: POST /api/login → body.token exists | [API] §1.4 l. 47–53; [SRS] FR-03 l. 58, 60; [API] §1.2 l. 25–32 (read-back); [SLIDE] p. 24; [OWASP-API] API8; 02_audit.md §2 assumption 13, Q12 | [ASSUMPTION] 400 – based on [SLIDE] p. 24 "malformed / invalid input" |
| A-017 | POST /api/reset-password | Validation & bad input | Domain partition | `email` is `null` (other fields valid). Read-back login: user1 with the unchanged password `Init123!` | user1 registered with `POST /api/register` (§0 test accounts), current password `Init123!` (no successful reset of user1 before); `POST /api/forgot-password` for user1 called, `<OTP from setup>` = its `resetToken`, not yet used; setup issues an OTP for user1; the case changes no shared data | none | body: {"email": null, "resetToken": "<OTP from setup>", "newPassword": "NewPass1!"} | 400 | no internal detail<br>read-back: POST /api/login → body.token exists | [API] §1.4 l. 49; [SRS] FR-03 l. 58, 60; [API] §1.2 l. 25–32 (read-back); [SLIDE] p. 24; [OWASP-API] API8; 02_audit.md §2 assumption 13, Q12 | [ASSUMPTION] 400 – based on [SLIDE] p. 24 "malformed / invalid input" |
| A-018 | POST /api/reset-password | Validation & bad input | Domain partition | `email` wrong type (number) (other fields valid). Read-back login: user1 with the unchanged password `Init123!` | user1 registered with `POST /api/register` (§0 test accounts), current password `Init123!` (no successful reset of user1 before); `POST /api/forgot-password` for user1 called, `<OTP from setup>` = its `resetToken`, not yet used; setup issues an OTP for user1; the case changes no shared data | none | body: {"email": 12345, "resetToken": "<OTP from setup>", "newPassword": "NewPass1!"} | 400 | no internal detail<br>read-back: POST /api/login → body.token exists | [API] §1.4 l. 49; [SRS] FR-03 l. 58, 60; [API] §1.2 l. 25–32 (read-back); [SLIDE] p. 24; [OWASP-API] API8; 02_audit.md §2 assumption 13, Q12 | [ASSUMPTION] 400 – based on [SLIDE] p. 24 "malformed / invalid input" |
| A-019 | POST /api/reset-password | Validation & bad input | Domain partition | `email` empty string (other fields valid). Read-back login: user1 with the unchanged password `Init123!` | user1 registered with `POST /api/register` (§0 test accounts), current password `Init123!` (no successful reset of user1 before); `POST /api/forgot-password` for user1 called, `<OTP from setup>` = its `resetToken`, not yet used; setup issues an OTP for user1; the case changes no shared data | none | body: {"email": "", "resetToken": "<OTP from setup>", "newPassword": "NewPass1!"} | 400 | no internal detail<br>read-back: POST /api/login → body.token exists | [API] §1.4 l. 49; [SRS] FR-03 l. 58, 60; [API] §1.2 l. 25–32 (read-back); [SLIDE] p. 24; [OWASP-API] API8; 02_audit.md §2 assumption 13, Q12 | [ASSUMPTION] 400 – based on [SLIDE] p. 24 "malformed / invalid input" |
| A-020 | POST /api/reset-password | AuthN / AuthZ | Domain partition | E-mail that requested the OTP: `email` is another registered e-mail (user2, which has its own OTP) while `resetToken` is user1's OTP. Read-back login: user2 with the unchanged password `Init456!` | user1 and user2 registered with `POST /api/register` (§0 test accounts), current passwords `Init123!` and `Init456!` (no successful reset of either before); `POST /api/forgot-password` called for user1 (`<OTP from setup>` = its `resetToken`, not yet used) and for user2 (its own OTP, not sent in this case); the two OTPs differ (if equal, request user2's OTP again); setup issues an OTP for each account; the case changes no shared data | none | body: {"email": "fr03.user2@example.com", "resetToken": "<OTP from setup>", "newPassword": "NewPass1!"} | 400 | no internal detail<br>read-back: POST /api/login → body.token exists | [SRS] FR-03 l. 60 ("không thể dùng cho email khác"), l. 58; [API] §1.4 l. 47–53; [API] §1.2 l. 25–32 (read-back); [SLIDE] p. 24; [OWASP-API] API8; 02_audit.md §2 Q12 and the §1.2 design choices (user2 gets its own OTP) | [ASSUMPTION] 400 – based on [SLIDE] p. 24 "invalid input"; 401 ("invalid auth") is the alternative, since the OTP is the credential (decision Q11) |

| Class or item from §1.2 | Case IDs |
| --- | --- |
| Body encoding (reset-password): JSON object with the documented fields (valid) | A-012 |
| Body encoding (reset-password): No body | A-013 |
| Body encoding (reset-password): Malformed JSON | A-014 |
| Body encoding (reset-password): Valid JSON that is not an object | A-015 |
| `email` (reset-password): String, the e-mail that requested the OTP (valid) | A-012 |
| `email` (reset-password): Missing | A-016 |
| `email` (reset-password): `null` | A-017 |
| `email` (reset-password): Wrong type (number) | A-018 |
| `email` (reset-password): Empty string | A-019 |
| E-mail that requested the OTP (reset-password, state): `email` is the e-mail the OTP was issued for (valid) | A-012 |
| E-mail that requested the OTP (reset-password, state): `email` is another registered e-mail that has its own OTP | A-020 |

#### 1.3.c POST /api/reset-password – resetToken

| ID | Endpoint | Category | Technique | Target | Preconditions | Auth | Request data | Expected status | Expected assertions | Source | Flag |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| A-021 | POST /api/reset-password | Validation & bad input | Domain partition | `resetToken` missing (other fields valid). Read-back login: user1 with the unchanged password `Init123!` | user1 registered with `POST /api/register` (§0 test accounts), current password `Init123!` (no successful reset of user1 before); `POST /api/forgot-password` body {"email": "fr03.user1@example.com"} called, its OTP not yet used (rejected resets do not use it, decision Q6); setup issues an OTP for user1; the case changes no shared data | none | body: {"email": "fr03.user1@example.com", "newPassword": "NewPass1!"} | 400 | no internal detail<br>read-back: POST /api/login → body.token exists | [API] §1.4 l. 47–53; [SRS] FR-03 l. 58, 60; [API] §1.2 l. 25–32 (read-back); [SLIDE] p. 24; [OWASP-API] API8; 02_audit.md §2 assumption 13, Q6, Q12 | [ASSUMPTION] 400 – based on [SLIDE] p. 24 "malformed / invalid input" |
| A-022 | POST /api/reset-password | Validation & bad input | Domain partition | `resetToken` is `null` (other fields valid). Read-back login: user1 with the unchanged password `Init123!` | user1 registered with `POST /api/register` (§0 test accounts), current password `Init123!` (no successful reset of user1 before); `POST /api/forgot-password` body {"email": "fr03.user1@example.com"} called, its OTP not yet used (rejected resets do not use it, decision Q6); setup issues an OTP for user1; the case changes no shared data | none | body: {"email": "fr03.user1@example.com", "resetToken": null, "newPassword": "NewPass1!"} | 400 | no internal detail<br>read-back: POST /api/login → body.token exists | [API] §1.4 l. 50; [SRS] FR-03 l. 58, 60; [API] §1.2 l. 25–32 (read-back); [SLIDE] p. 24; [OWASP-API] API8; 02_audit.md §2 assumption 13, Q6, Q12 | [ASSUMPTION] 400 – based on [SLIDE] p. 24 "malformed / invalid input" |
| A-023 | POST /api/reset-password | Validation & bad input | Domain partition | `resetToken` wrong type: the issued OTP sent as a JSON number (no quotes), for example `482915` instead of `"482915"` (other fields valid). Read-back login: user1 with the unchanged password `Init123!` | user1 registered with `POST /api/register` (§0 test accounts), current password `Init123!` (no successful reset of user1 before); `POST /api/forgot-password` body {"email": "fr03.user1@example.com"} called, `<OTP from setup>` = its `resetToken`, not yet used (rejected resets do not use it, decision Q6); if `<OTP from setup>` starts with `0`, call `POST /api/forgot-password` for user1 again and use the new `resetToken`; setup issues an OTP for user1; the case changes no shared data | none | body: {"email": "fr03.user1@example.com", "resetToken": <OTP from setup>, "newPassword": "NewPass1!"} | 400 | no internal detail<br>read-back: POST /api/login → body.token exists | [API] §1.4 l. 50 (string in the example); [SRS] FR-03 l. 58, 60; [API] §1.2 l. 25–32 (read-back); [SLIDE] p. 24; [OWASP-API] API8; 02_audit.md §2 assumption 13, Q6, Q12 | [ASSUMPTION] 400 – based on [SLIDE] p. 24 "malformed / invalid input" |
| A-024 | POST /api/reset-password | Validation & bad input | Domain partition | `resetToken` empty string (other fields valid). Read-back login: user1 with the unchanged password `Init123!` | user1 registered with `POST /api/register` (§0 test accounts), current password `Init123!` (no successful reset of user1 before); `POST /api/forgot-password` body {"email": "fr03.user1@example.com"} called, its OTP not yet used (rejected resets do not use it, decision Q6); setup issues an OTP for user1; the case changes no shared data | none | body: {"email": "fr03.user1@example.com", "resetToken": "", "newPassword": "NewPass1!"} | 400 | no internal detail<br>read-back: POST /api/login → body.token exists | [API] §1.4 l. 50; [SRS] FR-03 l. 51, 58, 60; [API] §1.2 l. 25–32 (read-back); [SLIDE] p. 24; [OWASP-API] API8; 02_audit.md §2 assumption 13, Q6, Q12 | [ASSUMPTION] 400 – based on [SLIDE] p. 24 "malformed / invalid input" |
| A-025 | POST /api/reset-password | Validation & bad input | Boundary value | `resetToken` of 5 digits (boundary value 5, below 6): the issued OTP with its last digit removed, so it cannot equal the issued OTP (other fields valid). Read-back login: user1 with the unchanged password `Init123!` | user1 registered with `POST /api/register` (§0 test accounts), current password `Init123!` (no successful reset of user1 before); `POST /api/forgot-password` body {"email": "fr03.user1@example.com"} called, `<OTP from setup>` = its `resetToken`, not yet used (rejected resets do not use it, decision Q6); setup issues an OTP for user1; the case changes no shared data | none | body: {"email": "fr03.user1@example.com", "resetToken": "<OTP from setup without its last digit>", "newPassword": "NewPass1!"} | 400 | no internal detail<br>read-back: POST /api/login → body.token exists | [SRS] FR-03 l. 51 ("6 chữ số"), l. 58, 60; [SRS] SEC-07 l. 284; [API] §1.4 l. 50; [API] §1.2 l. 25–32 (read-back); [SLIDE] p. 24; [OWASP-API] API8; 02_audit.md §2 Q6, Q12 | [ASSUMPTION] 400 – based on [SLIDE] p. 24 "malformed / invalid input" |
| A-026 | POST /api/reset-password | Validation & bad input | Boundary value | `resetToken` of 7 digits (boundary value 7, above 6): the issued OTP with `0` appended, so it cannot equal the issued OTP (other fields valid). Read-back login: user1 with the unchanged password `Init123!` | user1 registered with `POST /api/register` (§0 test accounts), current password `Init123!` (no successful reset of user1 before); `POST /api/forgot-password` body {"email": "fr03.user1@example.com"} called, `<OTP from setup>` = its `resetToken`, not yet used (rejected resets do not use it, decision Q6); setup issues an OTP for user1; the case changes no shared data | none | body: {"email": "fr03.user1@example.com", "resetToken": "<OTP from setup>0", "newPassword": "NewPass1!"} | 400 | no internal detail<br>read-back: POST /api/login → body.token exists | [SRS] FR-03 l. 51 ("6 chữ số"), l. 58, 60; [SRS] SEC-07 l. 284; [API] §1.4 l. 50; [API] §1.2 l. 25–32 (read-back); [SLIDE] p. 24; [OWASP-API] API8; 02_audit.md §2 Q6, Q12 | [ASSUMPTION] 400 – based on [SLIDE] p. 24 "malformed / invalid input" |
| A-027 | POST /api/reset-password | Validation & bad input | Domain partition | `resetToken` of 6 characters, one of them not a digit: the issued OTP with its last digit replaced by `a` (other fields valid). Read-back login: user1 with the unchanged password `Init123!` | user1 registered with `POST /api/register` (§0 test accounts), current password `Init123!` (no successful reset of user1 before); `POST /api/forgot-password` body {"email": "fr03.user1@example.com"} called, `<OTP from setup>` = its `resetToken`, not yet used (rejected resets do not use it, decision Q6); setup issues an OTP for user1; the case changes no shared data | none | body: {"email": "fr03.user1@example.com", "resetToken": "<OTP from setup with its last digit replaced by a>", "newPassword": "NewPass1!"} | 400 | no internal detail<br>read-back: POST /api/login → body.token exists | [SRS] FR-03 l. 51 ("chữ số"), l. 58, 60; [SRS] SEC-07 l. 284; [API] §1.4 l. 50; [API] §1.2 l. 25–32 (read-back); [SLIDE] p. 24; [OWASP-API] API8; 02_audit.md §2 Q6, Q12 | [ASSUMPTION] 400 – based on [SLIDE] p. 24 "malformed / invalid input" |
| A-028 | POST /api/reset-password | AuthN / AuthZ | Domain partition | `resetToken` of 6 digits that is not the OTP issued for the e-mail: the issued OTP with its last digit d replaced by (d + 1) mod 10, for example `482915` → `482916` (other fields valid; the OTP issued for user1 is not used). Read-back login: user1 with the unchanged password `Init123!` | user1 registered with `POST /api/register` (§0 test accounts), current password `Init123!` (no successful reset of user1 before); `POST /api/forgot-password` body {"email": "fr03.user1@example.com"} called, `<OTP from setup>` = its `resetToken`, issued for the same e-mail and not yet used (rejected resets do not use it, decision Q6); setup issues an OTP for user1; the case changes no shared data | none | body: {"email": "fr03.user1@example.com", "resetToken": "<OTP from setup with its last digit d replaced by (d + 1) mod 10>", "newPassword": "NewPass1!"} | 400 | no internal detail<br>read-back: POST /api/login → body.token exists | [SRS] FR-03 l. 51, 58, 60; [API] §1.4 l. 50; [API] §1.2 l. 25–32 (read-back); [SLIDE] p. 24; [OWASP-API] API8; 02_audit.md §2 Q6, Q11, Q12 | [ASSUMPTION] 400 – based on [SLIDE] p. 24 "invalid input"; 401 ("invalid auth") is the alternative, since the OTP is the credential (decision Q11) |

| Class or item from §1.2 | Case IDs |
| --- | --- |
| `resetToken`: The issued OTP: string of exactly 6 digits (boundary value 6) (valid) | A-012 |
| `resetToken`: Missing | A-021 |
| `resetToken`: `null` | A-022 |
| `resetToken`: Wrong type (number) | A-023 |
| `resetToken`: Empty string | A-024 |
| `resetToken`: 5 digits (boundary value 5); cannot equal the issued OTP | A-025 |
| `resetToken`: 7 digits (boundary value 7); cannot equal the issued OTP | A-026 |
| `resetToken`: 6 characters, one of them not a digit | A-027 |
| `resetToken`: 6 digits, not the OTP issued for the e-mail | A-028 |

#### 1.3.d POST /api/reset-password – newPassword

| ID | Endpoint | Category | Technique | Target | Preconditions | Auth | Request data | Expected status | Expected assertions | Source | Flag |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| A-029 | POST /api/reset-password | Validation & bad input | Domain partition | `newPassword` missing (other fields valid). Read-back login: user1 with the unchanged password `Init123!` | user1 registered with `POST /api/register` (§0 test accounts), current password `Init123!` (no successful reset of user1 before); `POST /api/forgot-password` body {"email": "fr03.user1@example.com"} called, `<OTP from setup>` = its `resetToken`, not yet used (rejected resets do not use it, decision Q6); setup issues an OTP for user1; the case changes no shared data | none | body: {"email": "fr03.user1@example.com", "resetToken": "<OTP from setup>"} | 400 | no internal detail<br>read-back: POST /api/login → body.token exists | [API] §1.4 l. 47–53; [SRS] FR-03 l. 58, 60; [API] §1.2 l. 25–32 (read-back); [SLIDE] p. 24; [OWASP-API] API8; 02_audit.md §2 assumption 13, Q6, Q12 | [ASSUMPTION] 400 – based on [SLIDE] p. 24 "malformed / invalid input" |
| A-030 | POST /api/reset-password | Validation & bad input | Domain partition | `newPassword` is `null` (other fields valid). Read-back login: user1 with the unchanged password `Init123!` | user1 registered with `POST /api/register` (§0 test accounts), current password `Init123!` (no successful reset of user1 before); `POST /api/forgot-password` body {"email": "fr03.user1@example.com"} called, `<OTP from setup>` = its `resetToken`, not yet used (rejected resets do not use it, decision Q6); setup issues an OTP for user1; the case changes no shared data | none | body: {"email": "fr03.user1@example.com", "resetToken": "<OTP from setup>", "newPassword": null} | 400 | no internal detail<br>read-back: POST /api/login → body.token exists | [API] §1.4 l. 51; [SRS] FR-03 l. 58, 60; [API] §1.2 l. 25–32 (read-back); [SLIDE] p. 24; [OWASP-API] API8; 02_audit.md §2 assumption 13, Q6, Q12 | [ASSUMPTION] 400 – based on [SLIDE] p. 24 "malformed / invalid input" |
| A-031 | POST /api/reset-password | Validation & bad input | Domain partition | `newPassword` wrong type (number) (other fields valid). Read-back login: user1 with the unchanged password `Init123!` | user1 registered with `POST /api/register` (§0 test accounts), current password `Init123!` (no successful reset of user1 before); `POST /api/forgot-password` body {"email": "fr03.user1@example.com"} called, `<OTP from setup>` = its `resetToken`, not yet used (rejected resets do not use it, decision Q6); setup issues an OTP for user1; the case changes no shared data | none | body: {"email": "fr03.user1@example.com", "resetToken": "<OTP from setup>", "newPassword": 12345678} | 400 | no internal detail<br>read-back: POST /api/login → body.token exists | [API] §1.4 l. 51 (string in the example); [SRS] FR-03 l. 58, 60; [API] §1.2 l. 25–32 (read-back); [SLIDE] p. 24; [OWASP-API] API8; 02_audit.md §2 assumption 13, Q6, Q12 | [ASSUMPTION] 400 – based on [SLIDE] p. 24 "malformed / invalid input" |
| A-032 | POST /api/reset-password | Validation & bad input | Domain partition | `newPassword` empty string (other fields valid). Read-back login: user1 with the unchanged password `Init123!` | user1 registered with `POST /api/register` (§0 test accounts), current password `Init123!` (no successful reset of user1 before); `POST /api/forgot-password` body {"email": "fr03.user1@example.com"} called, `<OTP from setup>` = its `resetToken`, not yet used (rejected resets do not use it, decision Q6); setup issues an OTP for user1; the case changes no shared data | none | body: {"email": "fr03.user1@example.com", "resetToken": "<OTP from setup>", "newPassword": ""} | 400 | no internal detail<br>read-back: POST /api/login → body.token exists | [API] §1.4 l. 51; [SRS] FR-01 l. 34; [SRS] FR-03 l. 58, 60; [API] §1.2 l. 25–32 (read-back); [SLIDE] p. 24; [OWASP-API] API8; 02_audit.md §2 assumption 13, Q6, Q12 | [ASSUMPTION] 400 – based on [SLIDE] p. 24 "malformed / invalid input" |
| A-033 | POST /api/reset-password | Validation & bad input | Boundary value | `newPassword` of 7 characters (boundary value 7, below the minimum 8), every other FR-01 rule met: `NewPa1!` (other fields valid). Read-back login: user1 with the unchanged password `Init123!` | user1 registered with `POST /api/register` (§0 test accounts), current password `Init123!` (no successful reset of user1 before); `POST /api/forgot-password` body {"email": "fr03.user1@example.com"} called, `<OTP from setup>` = its `resetToken`, not yet used (rejected resets do not use it, decision Q6); setup issues an OTP for user1; the case changes no shared data | none | body: {"email": "fr03.user1@example.com", "resetToken": "<OTP from setup>", "newPassword": "NewPa1!"} | 400 | no internal detail<br>read-back: POST /api/login → body.token exists | [API] §1.4 l. 51; [SRS] FR-01 l. 34 ("Tối thiểu 8 ký tự"); [SRS] FR-03 l. 58, 60; [API] §1.2 l. 25–32 (read-back); [SLIDE] p. 24; [OWASP-API] API8; 02_audit.md §2 Q6, Q12 | [ASSUMPTION] 400 – based on [SLIDE] p. 24 "malformed / invalid input" |
| A-034 | POST /api/reset-password | Happy path | Boundary value | `newPassword` of 8 characters (boundary value 8, the minimum), every other FR-01 rule met: `NewPas1!`; other inputs in their valid classes. Read-back login: user1 with the new password `NewPas1!` | user1 registered with `POST /api/register` (§0 test accounts); `POST /api/forgot-password` body {"email": "fr03.user1@example.com"} called right before this case, `<OTP from setup>` = its `resetToken`, not yet used; changes shared data: user1's password becomes `NewPas1!` and the OTP becomes used | none | body: {"email": "fr03.user1@example.com", "resetToken": "<OTP from setup>", "newPassword": "NewPas1!"} | 2xx | read-back: POST /api/login → body.token exists | [API] §1.4 l. 44–53; [SRS] FR-01 l. 34 ("Tối thiểu 8 ký tự"), FR-03 l. 58, 60; [API] §1.2 l. 25–32 (read-back); 02_audit.md §2 Q1, Q12, row 14 (demo environment: OTP read from `resetToken`) and the §1.2 row on a reset sent right after its OTP request (both decided by the student on 08/12/2026) | |
| A-035 | POST /api/reset-password | Validation & bad input | Domain partition | `newPassword` with no uppercase letter: `newpass1!` (other fields valid). Read-back login: user1 with the unchanged password `Init123!` | user1 registered with `POST /api/register` (§0 test accounts), current password `Init123!` (no successful reset of user1 before); `POST /api/forgot-password` body {"email": "fr03.user1@example.com"} called, `<OTP from setup>` = its `resetToken`, not yet used (rejected resets do not use it, decision Q6); setup issues an OTP for user1; the case changes no shared data | none | body: {"email": "fr03.user1@example.com", "resetToken": "<OTP from setup>", "newPassword": "newpass1!"} | 400 | no internal detail<br>read-back: POST /api/login → body.token exists | [API] §1.4 l. 51; [SRS] FR-01 l. 34 ("1 chữ hoa"); [SRS] FR-03 l. 58, 60; [API] §1.2 l. 25–32 (read-back); [SLIDE] p. 24; [OWASP-API] API8; 02_audit.md §2 Q6, Q12 | [ASSUMPTION] 400 – based on [SLIDE] p. 24 "malformed / invalid input" |
| A-036 | POST /api/reset-password | Validation & bad input | Domain partition | `newPassword` with no lowercase letter: `NEWPASS1!` (other fields valid). Read-back login: user1 with the unchanged password `Init123!` | user1 registered with `POST /api/register` (§0 test accounts), current password `Init123!` (no successful reset of user1 before); `POST /api/forgot-password` body {"email": "fr03.user1@example.com"} called, `<OTP from setup>` = its `resetToken`, not yet used (rejected resets do not use it, decision Q6); setup issues an OTP for user1; the case changes no shared data | none | body: {"email": "fr03.user1@example.com", "resetToken": "<OTP from setup>", "newPassword": "NEWPASS1!"} | 400 | no internal detail<br>read-back: POST /api/login → body.token exists | [API] §1.4 l. 51; [SRS] FR-01 l. 34 ("1 chữ thường"); [SRS] FR-03 l. 58, 60; [API] §1.2 l. 25–32 (read-back); [SLIDE] p. 24; [OWASP-API] API8; 02_audit.md §2 Q6, Q12 | [ASSUMPTION] 400 – based on [SLIDE] p. 24 "malformed / invalid input" |
| A-037 | POST /api/reset-password | Validation & bad input | Domain partition | `newPassword` with no digit: `NewPassw!` (other fields valid). Read-back login: user1 with the unchanged password `Init123!` | user1 registered with `POST /api/register` (§0 test accounts), current password `Init123!` (no successful reset of user1 before); `POST /api/forgot-password` body {"email": "fr03.user1@example.com"} called, `<OTP from setup>` = its `resetToken`, not yet used (rejected resets do not use it, decision Q6); setup issues an OTP for user1; the case changes no shared data | none | body: {"email": "fr03.user1@example.com", "resetToken": "<OTP from setup>", "newPassword": "NewPassw!"} | 400 | no internal detail<br>read-back: POST /api/login → body.token exists | [API] §1.4 l. 51; [SRS] FR-01 l. 34 ("1 chữ số"); [SRS] FR-03 l. 58, 60; [API] §1.2 l. 25–32 (read-back); [SLIDE] p. 24; [OWASP-API] API8; 02_audit.md §2 Q6, Q12 | [ASSUMPTION] 400 – based on [SLIDE] p. 24 "malformed / invalid input" |
| A-038 | POST /api/reset-password | Validation & bad input | Domain partition | `newPassword` with no symbol at all: `NewPass12` (other fields valid). Read-back login: user1 with the unchanged password `Init123!` | user1 registered with `POST /api/register` (§0 test accounts), current password `Init123!` (no successful reset of user1 before); `POST /api/forgot-password` body {"email": "fr03.user1@example.com"} called, `<OTP from setup>` = its `resetToken`, not yet used (rejected resets do not use it, decision Q6); setup issues an OTP for user1; the case changes no shared data | none | body: {"email": "fr03.user1@example.com", "resetToken": "<OTP from setup>", "newPassword": "NewPass12"} | 400 | no internal detail<br>read-back: POST /api/login → body.token exists | [API] §1.4 l. 51; [SRS] FR-01 l. 34 ("1 ký tự đặc biệt"); [SRS] FR-03 l. 58, 60; [API] §1.2 l. 25–32 (read-back); [SLIDE] p. 24; [OWASP-API] API8; 02_audit.md §2 Q6, Q12 | [ASSUMPTION] 400 – based on [SLIDE] p. 24 "malformed / invalid input" |
| A-039 | POST /api/reset-password | Validation & bad input | Domain partition | `newPassword` whose only symbol is outside the FR-01 list (`@`, `$`, `!`, `%`, `*`, `?`, `&`): `NewPass1#` (other fields valid). Read-back login: user1 with the unchanged password `Init123!` | user1 registered with `POST /api/register` (§0 test accounts), current password `Init123!` (no successful reset of user1 before); `POST /api/forgot-password` body {"email": "fr03.user1@example.com"} called, `<OTP from setup>` = its `resetToken`, not yet used (rejected resets do not use it, decision Q6); setup issues an OTP for user1; the case changes no shared data | none | body: {"email": "fr03.user1@example.com", "resetToken": "<OTP from setup>", "newPassword": "NewPass1#"} | 400 | no internal detail<br>read-back: POST /api/login → body.token exists | [API] §1.4 l. 51; [SRS] FR-01 l. 34; [SRS] FR-03 l. 58, 60; [API] §1.2 l. 25–32 (read-back); [SLIDE] p. 24; [OWASP-API] API8; 02_audit.md §2 Q6, Q9, Q12 | [ASSUMPTION] 400 – based on [SLIDE] p. 24 "malformed / invalid input" |

| Class or item from §1.2 | Case IDs |
| --- | --- |
| `newPassword`: Meets every FR-01 rule (valid) | A-012 |
| `newPassword`: Missing | A-029 |
| `newPassword`: `null` | A-030 |
| `newPassword`: Wrong type (number) | A-031 |
| `newPassword`: Empty string | A-032 |
| `newPassword`: 7 characters (boundary value 7), every other rule met | A-033 |
| `newPassword`: 8 characters (boundary value 8), every other rule met (valid) | A-034 |
| `newPassword`: No uppercase letter | A-035 |
| `newPassword`: No lowercase letter | A-036 |
| `newPassword`: No digit | A-037 |
| `newPassword`: No symbol at all | A-038 |
| `newPassword`: Its only symbol is outside the FR-01 list (`@`, `$`, `!`, `%`, `*`, `?`, `&`) | A-039 |

## 2. State transitions

| From | Event (call) | Guard | To | Source |
| --- | --- | --- | --- | --- |

| ID | Endpoint | Category | Technique | Target | Preconditions | Auth | Request data | Expected status | Expected assertions | Source | Flag |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |

## 3. Security

| ID | Endpoint | Category | Technique | Target | Preconditions | Auth | Request data | Expected status | Expected assertions | Source | Flag |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |

## 4. Schema and error responses

| ID | Endpoint | Category | Technique | Target | Preconditions | Auth | Request data | Expected status | Expected assertions | Source | Flag |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |

## 5. Coverage

### 5.1 Checklist per endpoint

Every endpoint × every checklist item of the skill: case IDs, `N/A – <reason and source>`, or a marker.

| Endpoint | Category | Checklist item | Cases | Not applicable / marker |
| --- | --- | --- | --- | --- |

### 5.2 Model coverage

| Input / rule / transition / requirement | Cases |
| --- | --- |

Total: 0 cases (target: ≥ 35, brief §6.1).
