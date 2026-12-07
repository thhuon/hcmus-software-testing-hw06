# Sub-agent run – pool A, Generate sub-step 1: input and output model

Brief: [01_model_brief.md](01_model_brief.md). Model: claude-opus-5-5. Started 02:43 08/12/2026, finished 02:46 08/12/2026 (from the sub-agent transcript).
Written by `extract_subagent_run.py`: the commands and the report are copied from the transcript, not retyped.

## Tool calls of the sub-agent

1. `Bash: grep -n '^#' skills/shared-rules.md | head -40; grep -n '^#\|Core rules' skills/api-test-design/SKILL.md; grep -n '^#' skills/SOURCES.md CLAUDE.md; wc -l eshop-sut/api_specification.md eshop-sut/READM`
2. `Bash: sed -n 5,30p skills/shared-rules.md; echo =====; sed -n 44,56p skills/api-test-design/SKILL.md; echo ====; sed -n 88,153p skills/api-test-design/SKILL.md; echo ====; sed -n '29,$p' skills/SOURCES.md; `
3. `Bash: cat -n eshop-sut/api_specification.md`
4. `Bash: cat -n eshop-sut/README.md`
5. `Bash: cat -n apis/pool-a/01_generation.md`
6. `Bash: cat > /tmp/claude-1000/s/511220597062/scratchpad/model.md <<'EOF'`
7. `Bash: sed -n '/^### 1.1/,/^### 1.2/p' apis/pool-a/01_generation.md | head -n -1 > /tmp/claude-1000/s/511220597062/scratchpad/final11.md; wc -l /tmp/claude-1000/s/511220597062/scratchpad/final11.md; grep -c `

## Final report (verbatim)

---

## 1. Files opened
- `skills/shared-rules.md` (§1 only)
- `skills/api-test-design/SKILL.md` (Core rules, Case format (fixed) incl. Auth row, Input and output model)
- `skills/SOURCES.md` (Source of truth by kind of fact)
- `CLAUDE.md` (I read the Source of truth section. The harness also showed me the whole file as context, but I did not use anything else from it.)
- `eshop-sut/api_specification.md` (all of it, with line numbers)
- `eshop-sut/README.md` (all of it, with line numbers)
- `apis/pool-a/01_generation.md`

I opened no code, no `spec/`, no `bugs/`, no other folders and nothing on the web. I did not run the system. I did not commit.

The only file I changed is `/home/hg/source/software-testing/week06/apis/pool-a/01_generation.md`, and only between `### 1.1` and `### 1.2`. I kept the HTML comment and all other parts. I left the header row "Open markers … 0" unchanged, because you said not to change any other part of the file. It is now out of date: it should read `[BLOCKED]` 0 · `[NEEDS_CONFIRMATION]` 12 open questions · `[ASSUMPTION]` 2.

## 2. Exact text written into §1.1
The text below follows the `<!-- Sub-step 1 … -->` comment, unchanged.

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

## 3. Markers raised
There are no `[BLOCKED]` markers. The OTP-lifetime question says a future expiry case would be `[BLOCKED]` if it stays open.

Open questions, all in §1.1 › Open questions:
1. `[NEEDS_CONFIRMATION]`: what does `POST /api/reset-password` return on success (status and body)?
2. `[NEEDS_CONFIRMATION]`: the "confirm new password" field is in [SRS] FR-03 l. 57, 59 but not in the [API] §1.4 body. Is it a UI-only rule, or an API field?
3. `[NEEDS_CONFIRMATION]`: how long is the OTP valid? SEC-07 says "có thời hạn" with no duration.
4. `[NEEDS_CONFIRMATION]`: how should forgot-password react to an unregistered or malformed e-mail: an error, or the same reply as for a registered one (to prevent account enumeration)?
5. `[NEEDS_CONFIRMATION]`: does a second forgot-password request make the earlier unused OTP invalid?
6. `[NEEDS_CONFIRMATION]`: does a rejected reset call use up the valid OTP?
7. `[NEEDS_CONFIRMATION]`: is there a limit on wrong OTP attempts (brute force)?
8. `[NEEDS_CONFIRMATION]`: how do the FR-02 lockout and the reset affect each other?
9. `[NEEDS_CONFIRMATION]`: is the FR-01 list of special characters complete, or only examples?
10. `[NEEDS_CONFIRMATION]`: what is the maximum length of `email` and `newPassword`?
11. `[NEEDS_CONFIRMATION]`: does SEC-02 (a JWT is required) apply to forgot-password and reset-password?
12. `[NEEDS_CONFIRMATION]`: which account do the reset cases change: the seed `test@eshop.com`, or a fresh account made with `/api/register`, which is outside the given scope?
13. `[ASSUMPTION]`: all body fields are required and are strings, taken from the example bodies.
14. `[ASSUMPTION]`: the local backend is the demo environment, so the OTP is read from `resetToken` in the response body.

Markers in the tables that point back to these questions or the project rule:
- Documented responses table, `[NEEDS_CONFIRMATION] response not specified`, on four rows:
  - forgot-password rejection: body;
  - reset-password success: status and body;
  - reset-password rejection: body;
  - login rejection: body.
- Auth transport table, `[NEEDS_CONFIRMATION]` on the forgot-password and reset-password rows: whether SEC-02 applies (question 11).

## 4. Not verified
- Not verified: whether the local backend really runs in the FR-03 "demo" mode and returns the OTP in the body – I was told not to run the system or read the code.
- Not verified: the exact 4xx codes – the lecture's status-code table is not available to me. This was left for the case-writing sub-step, as the brief says.
- Not verified: whether `POST /api/register` may be used for setup – that is a scope decision for the human (question 12).
