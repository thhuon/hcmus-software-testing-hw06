# HW06 – Bug Report (automated API tests)

| Field | Value |
| --- | --- |
| System under test | EShop @ commit `85af3ba` (`ttbhanh/eshop-sut`), backend `http://localhost:3000` |
| Issue tracker | Issues of [`thhuon/hcmus-software-testing-hw06`](https://github.com/thhuon/hcmus-software-testing-hw06/issues) (student 08/12/2026, `CLAUDE.md` › Bug reports) |
| Earlier bug reports matched | HW02 group tracker [`angquoc/software-testing-2026-HW02-group`](https://github.com/angquoc/software-testing-2026-HW02-group/issues) (FR-02, FR-03 and API issues of HW02–HW05) |
| Reporter | HỒ THÙY HƯƠNG – 23120046 |
| Run | Official Newman run of pool A by the student, 08/12/2026 13:57 (`evidence/runs/20261208-1357_official-pool-a-*`); triage confirmed by the student, [`apis/pool-a/04_execution.md`](../apis/pool-a/04_execution.md) §3 |
| Screenshots | `screenshots/<case ID>.png`: the failed request's card in the Requests tab of the official run's `report.html` (request headers with `X-Student-Id`, body, response, tests), captured by the agent with headless Chrome on 08/12/2026 (student decision 3-a); JWTs replaced by `<JWT masked>` in the page before the capture. Plus the student's own terminal screenshots, linked where they show the failure |
| Proof (Issues page) | `screenshots/issues-hw06.png` – after filing |
| Count | Bugs: 6 · New in this tracker: 6 (4 of them already reported in the HW02 group tracker, see Outcome) · Filed: 6 (#1–#6) |

## 1. Severity / priority scale

Severity: the scale of the HW02 group tracker (README §4, "Chọn severity"), adopted for this tracker (student 08/12/2026, decision 2-a). Labels of this tracker (decision 4-a): `bug`, `severity: critical|high|medium|low`, `pool: A|B|C`; title `[23120046][FR-xx][API] <wrong behaviour> (<value>)`. Go through the questions in order and stop at the first "yes".

| Severity | Definition |
| --- | --- |
| Critical | Exposes or loses data, bypasses authorisation, or blocks a main flow (register, log in, buy) |
| High | The system accepts wrong data or computes wrongly, and the user cannot avoid it |
| Medium | Breaks a business or validation rule, but there is a way around it |
| Low | Only the interface, wording or a message is wrong; no effect on data |

| Priority | Definition |
| --- | --- |
| P1 | Fix before the next release: security or a broken requirement on a main flow |
| P2 | Fix in the next release |
| P3 | Fix when convenient |

Priority scale: proposed by the agent (the group tracker has none), adopted by the student on 08/12/2026.

## 2. Overview

| Bug ID | Requirement | Title | Found by (case ID, data row) | Where it fails | Outcome | Tracker | Severity / Priority |
| --- | --- | --- | --- | --- | --- | --- | --- |
| BUG-01 | [SRS] FR-03 l. 51, SEC-07 l. 284 | `POST /api/forgot-password` returns a 4-digit OTP instead of 6 digits (`"9310"`) | A-001, A-011, A-045, A-053, A-054, A-055, A-066, A-067 | `localhost:3000`, `85af3ba` | New in this tracker; same defect as group #3 | [#1](https://github.com/thhuon/hcmus-software-testing-hw06/issues/1) | High / P1 (confirmed by the student, 08/12/2026) |
| BUG-02 | [SRS] FR-03 l. 58 → FR-01 l. 34 | `POST /api/reset-password` accepts a `newPassword` that breaks the password rule, also a missing, `null` or empty one, and changes the password | A-029..A-033, A-035..A-039 (reset data rows); A-041 blocked | `localhost:3000`, `85af3ba` | New in this tracker; same defect as group #2, #8 | [#2](https://github.com/thhuon/hcmus-software-testing-hw06/issues/2) | High / P1 (confirmed by the student, 08/12/2026) |
| BUG-03 | [API] §1.4 l. 50 | `POST /api/reset-password` accepts `resetToken` sent as a JSON number (`1732`) and changes the password | A-023 | `localhost:3000`, `85af3ba` | New | [#3](https://github.com/thhuon/hcmus-software-testing-hw06/issues/3) | Medium / P3 (confirmed by the student, 08/12/2026) |
| BUG-04 | [SLIDE] p. 22, [OWASP-API] API8 | Malformed JSON or a body with no `Content-Type` on `/api/forgot-password` and `/api/reset-password` returns an HTML error page with a stack trace and absolute server paths (`500` without `Content-Type`) | A-003 (forgot data row), A-014 (reset data row), A-075 | `localhost:3000`, `85af3ba` | New; same behaviour on other endpoints in group #124, #126, #132 | [#4](https://github.com/thhuon/hcmus-software-testing-hw06/issues/4) | Medium / P2 (confirmed by the student, 08/12/2026) |
| BUG-05 | [SRS] FR-02 l. 42 | The account is still locked 35 s after the 3rd failed login (403 "Tài khoản đã bị khóa…"), not 30 s | A-073 | `localhost:3000`, `85af3ba` | New in this tracker; same defect as group #91 | [#5](https://github.com/thhuon/hcmus-software-testing-hw06/issues/5) | Medium / P2 (confirmed by the student, 08/12/2026) |
| BUG-06 | [SRS] SEC-01 l. 278; [OWASP-API] API3 | `POST /api/login` returns the user record with the password in clear text (`"password":"NewPass1!"`), `reset_token`, `login_attempts`, `locked_until` | Seen in the read-back of A-012 (and every read-back login of pool A); no case asserts it (`04_execution.md` §5) | `localhost:3000`, `85af3ba` | New in this tracker; same defect as group #121 | [#6](https://github.com/thhuon/hcmus-software-testing-hw06/issues/6) | Critical / P1 (confirmed by the student, 08/12/2026) |

Outcome: "same defect as group #n" = the same requirement sentence and the same wrong behaviour as issue #n of the HW02 group tracker. Student decision of 08/12/2026 (1-a): every bug is a new issue in this tracker, with a `Related:` line to the group issue; no comment on the group tracker.

## 3. Details

### BUG-01

| Field | Value |
| --- | --- |
| Title | `POST /api/forgot-password` returns a 4-digit OTP instead of 6 digits (`"9310"`) |
| Requirement | [SRS] FR-03 – "Hệ thống sinh mã OTP **6 chữ số ngẫu nhiên** và gửi qua Email (trong môi trường demo: hiển thị trực tiếp trên màn hình)." (`eshop-sut/README.md:51`); SEC-07 – "OTP đặt lại mật khẩu phải đủ entropy (tối thiểu 6 chữ số), có thời hạn và vô hiệu hóa sau khi dùng." (`eshop-sut/README.md:284`); [API] §1.3 success body `"resetToken": "123456"` (`eshop-sut/api_specification.md:42`) |
| Found by | A-001 `A-001 forgot-password user1`; also A-011, A-045, A-053, A-054, A-055, A-066 (schema), A-067 – every case that checks the OTP format |
| Where it fails | `http://localhost:3000`, system commit `85af3ba`, Newman 6.2.3 |
| Preconditions | A registered account, e.g. `POST /api/register` with `{"name": "FR03 User1", "email": "<new e-mail>", "password": "Init123!"}` |
| Steps to reproduce | 1. Register an account. 2. `POST /api/forgot-password` with its e-mail. 3. Read `resetToken` in the answer. |
| Request (API) | `POST http://localhost:3000/api/forgot-password` · `Content-Type: application/json`, `X-Student-Id: 23120046` · body `{"email": "fr03.user1.a001.1796713023346@example.com"}` |
| Test data | Eight accounts, one per case; OTPs received: `9310` (A-001), `2459` (A-011), `2306` (A-045), `4668` (A-053), `6144` (A-054), `4496` (A-055), `7010` (A-066), `2143` (A-067) |
| Expected | `200` with `resetToken` = a string of exactly 6 digits |
| Actual | `200 {"message":"Mã đặt lại mật khẩu đã được tạo","resetToken":"9310"}`: 4 digits. Assertion `A-001 body.resetToken matches ^[0-9]{6}$`: expected '9310' to match `/^[0-9]{6}$/` |
| Evidence | `evidence/runs/20261208-1357_official-pool-a-main/`: `results.md` rows A-001…A-067, `console.log` l. 12, 38, 383, 686, 712, 739, 1152, 1181; `report.json` (response of `A-001 forgot-password user1`); [report.html](../evidence/runs/20261208-1357_official-pool-a-main/report.html) · screenshot [A-001.png](screenshots/A-001.png) |
| Outcome | New in this tracker. Same requirement sentence and same wrong behaviour as group issue [#3](https://github.com/angquoc/software-testing-2026-HW02-group/issues/3) (`[23120046][FR-03][Web] OTP has 4 digits instead of 6`), found then on the Web UI, now by the API tests |
| Tracker | [https://github.com/thhuon/hcmus-software-testing-hw06/issues/1](https://github.com/thhuon/hcmus-software-testing-hw06/issues/1) (filed 08/12/2026, labels `bug`, `severity: …`, `pool: A`) |
| Severity / Priority | High / P1 (confirmed by the student, 08/12/2026): the system issues a code with 10⁴ instead of 10⁶ values, which the user cannot avoid; group #3 has `severity: high` |

### BUG-02

| Field | Value |
| --- | --- |
| Title | `POST /api/reset-password` accepts a `newPassword` that breaks the password rule, also a missing, `null` or empty one, and changes the password |
| Requirement | [SRS] FR-03 Bước 2 – "Mật khẩu mới phải tuân thủ điều kiện như FR-01." (`eshop-sut/README.md:58`); FR-01 – "**Yêu cầu mật khẩu mạnh**: Tối thiểu 8 ký tự, có ít nhất 1 chữ hoa, 1 chữ thường, 1 chữ số và 1 ký tự đặc biệt (`@`, `$`, `!`, `%`, `*`, `?`, `&`)." (`eshop-sut/README.md:34`) |
| Found by | Data rows of `FR-03 Reset-password rejections (data-driven)` › `FR-03 reset rejections case request`: A-029, A-030, A-031, A-032, A-033, A-035, A-036, A-037, A-038, A-039. A-041 could not test its own class because its setup reset with `NewPa1!` was accepted (`04_execution.md` §3) |
| Where it fails | `http://localhost:3000`, system commit `85af3ba`, Newman 6.2.3 |
| Preconditions | A registered account with password `Init123!` and an OTP from `POST /api/forgot-password` |
| Steps to reproduce | 1. Register an account with `Init123!`. 2. Get an OTP with `POST /api/forgot-password`. 3. `POST /api/reset-password` with the e-mail, the OTP and `"newPassword": "NewPa1!"` (7 characters). 4. Log in with `Init123!`. |
| Request (API) | `POST http://localhost:3000/api/reset-password` · `Content-Type: application/json`, `X-Student-Id: 23120046` · body `{"email": "fr03.user1.a033.1796713068306@example.com", "resetToken": "8737", "newPassword": "NewPa1!"}` |
| Test data | `newPassword`: missing (A-029), `null` (A-030), `12345678` as a number (A-031), `""` (A-032), `NewPa1!` 7 characters (A-033), `newpass1!` no upper case (A-035), `NEWPASS1!` no lower case (A-036), `NewPassw!` no digit (A-037), `NewPass12` no special character (A-038), `NewPass1#` `#` not in the allowed list (A-039) |
| Expected | The reset is refused (`400`, the code an `[ASSUMPTION]` from [SLIDE] p. 24) and the password stays `Init123!` |
| Actual | `200 {"message":"Password reset successfully"}` for all ten rows, and the read-back login with `Init123!` answers `401 {"error":"Invalid email or password"}`: the password was changed. Assertions `<ID> status 400 (assumption)`: expected 400 but got 200; `<ID> read-back: POST /api/login → body.token exists`: false |
| Evidence | `evidence/runs/20261208-1357_official-pool-a-reset-data/`: `results.md` rows A-029…A-039, `console.log` l. 574, 614, 654, 694, 734, 775, 816, 857, 898, 939; `report.json` (iterations 15–24); [report.html](../evidence/runs/20261208-1357_official-pool-a-reset-data/report.html); the student's [terminal-summary.png](../evidence/runs/20261208-1357_official-pool-a-reset-data/terminal-summary.png) (failures 02–08: A-029…A-032) · screenshot [A-033.png](screenshots/A-033.png) |
| Outcome | New in this tracker. Same requirement sentence and same wrong behaviour as group issues [#2](https://github.com/angquoc/software-testing-2026-HW02-group/issues/2) (weak and empty password accepted) and [#8](https://github.com/angquoc/software-testing-2026-HW02-group/issues/8) (no `newPassword` accepted); this run adds `null`, a number and each missing character class |
| Tracker | [https://github.com/thhuon/hcmus-software-testing-hw06/issues/2](https://github.com/thhuon/hcmus-software-testing-hw06/issues/2) (filed 08/12/2026, labels `bug`, `severity: …`, `pool: A`) |
| Severity / Priority | High / P1 (confirmed by the student, 08/12/2026): the system accepts a password that breaks FR-01, and the user cannot avoid it; group #2 and #8 have `severity: high` |

### BUG-03

| Field | Value |
| --- | --- |
| Title | `POST /api/reset-password` accepts `resetToken` sent as a JSON number (`1732`) and changes the password |
| Requirement | [API] §1.4 – request body `"resetToken": "123456"`, a string (`eshop-sut/api_specification.md:50`); the audit decision that every field is a string (`apis/pool-a/02_audit.md` §2 row 13). No [SRS] sentence states the type |
| Found by | A-023 `A-023 reset with resetToken as a JSON number` |
| Where it fails | `http://localhost:3000`, system commit `85af3ba`, Newman 6.2.3 |
| Preconditions | A registered account with password `Init123!` and an OTP from `POST /api/forgot-password` (here `"1732"`) |
| Steps to reproduce | 1. Register an account with `Init123!`. 2. Get an OTP. 3. `POST /api/reset-password` with the OTP as a number, without quotes. 4. Log in with `Init123!`. |
| Request (API) | `POST http://localhost:3000/api/reset-password` · `Content-Type: application/json`, `X-Student-Id: 23120046` · body `{"email": "fr03.user1.a023.1796713023800@example.com", "resetToken": 1732, "newPassword": "NewPass1!"}` |
| Test data | `resetToken` = the issued OTP `1732` as a JSON number |
| Expected | The reset is refused (`400` `[ASSUMPTION]`, [SLIDE] p. 24) and the password stays `Init123!` |
| Actual | `200 {"message":"Password reset successfully"}`; read-back login with `Init123!` → `401 {"error":"Invalid email or password"}`. Assertions `A-023 status 400 (assumption)`: expected 400 but got 200; `A-023 read-back: POST /api/login → body.token exists`: false |
| Evidence | `evidence/runs/20261208-1357_official-pool-a-main/`: `results.md` row A-023, `console.log` l. 162, 182–192; `report.json`; [report.html](../evidence/runs/20261208-1357_official-pool-a-main/report.html) · screenshot [A-023.png](screenshots/A-023.png) |
| Outcome | New: no issue in either tracker accepts a numeric OTP (search `resetToken number`, `FR-03`) |
| Tracker | [https://github.com/thhuon/hcmus-software-testing-hw06/issues/3](https://github.com/thhuon/hcmus-software-testing-hw06/issues/3) (filed 08/12/2026, labels `bug`, `severity: …`, `pool: A`) |
| Severity / Priority | Medium / P3 (confirmed by the student, 08/12/2026): a validation rule is broken, but only the right OTP is accepted, so the effect on data is small |

### BUG-04

| Field | Value |
| --- | --- |
| Title | Malformed JSON or a body with no `Content-Type` on `/api/forgot-password` and `/api/reset-password` returns an HTML error page with a stack trace and absolute server paths |
| Requirement | No [SRS] sentence. [SLIDE] p. 22 (Error handling) – "No leakage — never return a stack trace on 500."; [OWASP-API] API8 Security Misconfiguration (the source of the cases). The student confirmed the verdict on this basis (`04_execution.md` §3, decision 1-a; A-075's `500` is part of this bug, decision 2-a) |
| Found by | A-003 (forgot data row), A-014 (reset data row), A-075 `A-075 forgot-password with no Content-Type header` |
| Where it fails | `http://localhost:3000`, system commit `85af3ba`, Newman 6.2.3 |
| Preconditions | A registered account (A-014: also an OTP) |
| Steps to reproduce | 1. `POST /api/forgot-password` with `Content-Type: application/json` and the body `{"email": "<registered e-mail>"` (closing brace missing). 2. Read the answer. 3. Send `{"email": "<registered e-mail>"}` with no `Content-Type` header. |
| Request (API) | (A-003) `POST http://localhost:3000/api/forgot-password` · `Content-Type: application/json`, `X-Student-Id: 23120046` · body `{"email": "fr03.user1.a003.1796713063764@example.com"`. (A-075) same URL, no `Content-Type`, body `{"email": "fr03.user1.a075.1796713061311@example.com"}` |
| Test data | Malformed JSON (A-003, A-014); valid JSON without `Content-Type` (A-075) |
| Expected | A client error without internal details: no stack frame, no file path, no library name |
| Actual | A-003, A-014: `400`, HTML page `<pre>SyntaxError: Expected ',' or '}' after property value in JSON at position 53 … at JSON.parse (<anonymous>) at parse (/home/hg/source/software-testing/week06/eshop-sut/backend/node_modules/body-parser/lib/types/json.js:72:19) …`. A-075: `500`, HTML page `TypeError: Cannot destructure property 'email' of 'req.body' as it is undefined. at /home/hg/source/software-testing/week06/eshop-sut/backend/server.js:69:11 …`. Assertion `<ID> no internal detail`: patterns found `stack-frame line`, `node_modules`, `absolute file path`, `Error: followed by a stack` |
| Evidence | forgot-data run `console.log` l. 35 and `report.json` iteration 2 (A-003); reset-data run `console.log` l. 52 and iteration 2 (A-014); main run `console.log` l. 1441 and `report.json` (A-075); the student's [terminal-summary.png](../evidence/runs/20261208-1357_official-pool-a-reset-data/terminal-summary.png) (failure 01: A-014) · screenshot [A-075.png](screenshots/A-075.png) |
| Outcome | New for these two endpoints. The same behaviour on other endpoints is in group issues [#124](https://github.com/angquoc/software-testing-2026-HW02-group/issues/124) (`/api/register`), [#126](https://github.com/angquoc/software-testing-2026-HW02-group/issues/126) (`/api/cart`), [#132](https://github.com/angquoc/software-testing-2026-HW02-group/issues/132) (`/api/admin/orders/:id/status`): related, not the same issue (another endpoint) |
| Tracker | [https://github.com/thhuon/hcmus-software-testing-hw06/issues/4](https://github.com/thhuon/hcmus-software-testing-hw06/issues/4) (filed 08/12/2026, labels `bug`, `severity: …`, `pool: A`) |
| Severity / Priority | Medium / P2 (confirmed by the student, 08/12/2026): information disclosure without data loss; group #124 and #126 have `severity: medium` |

### BUG-05

| Field | Value |
| --- | --- |
| Title | The account is still locked 35 s after the 3rd failed login (403 "Tài khoản đã bị khóa…"), not 30 s |
| Requirement | [SRS] FR-02 – "Nếu đăng nhập sai từ **3 lần trở lên** liên tiếp, tài khoản bị tạm khóa **30 giây** (môi trường demo)." (`eshop-sut/README.md:42`) |
| Found by | A-073 `A-073 read-back` (folder `FR-03 Lockout (slow)`) |
| Where it fails | `http://localhost:3000`, system commit `85af3ba`, Newman 6.2.3 |
| Preconditions | A registered account with password `Init123!` |
| Steps to reproduce | 1. Log in 3 times with a wrong password (`Wrong123!`); the 3rd answer is `403` "Tài khoản đã bị khóa". 2. Within the lock, get an OTP and reset the password to `NewPass1!` (answer `200`). 3. Wait 35 s after the 3rd failed login. 4. Log in with `NewPass1!`. |
| Request (API) | `POST http://localhost:3000/api/login` · `Content-Type: application/json`, `X-Student-Id: 23120046` · body `{"email": "fr03.user1.a073.1796713026210@example.com", "password": "NewPass1!"}`, sent 35014 ms after the 3rd failed login |
| Test data | Wrong password `Wrong123!`; new password `NewPass1!` |
| Expected | After 30 s the lock is over: the login answers `200` with a `token` |
| Actual | `403 {"error":"Tài khoản đã bị khóa. Vui lòng thử lại sau."}` 35014 ms after the 3rd failed login. Assertion `A-073 read-back: POST /api/login → body.token exists`: false |
| Evidence | `evidence/runs/20261208-1357_official-pool-a-main/`: `console.log` l. 1363 (case start), 1388 (3rd failed login at 06:57:06.266Z), 1402–1429 (OTP 8 ms, reset 28 ms, read-back 35014 ms after it); `report.json` (`A-073 setup failed login 3`, `A-073 read-back`); the student's [newman-console-x-student-id.png](../evidence/x-student-id/newman-console-x-student-id.png) (A-073 during the 35 s wait) · screenshot [A-073.png](screenshots/A-073.png) |
| Outcome | New in this tracker. Same requirement sentence and same wrong behaviour as group issue [#91](https://github.com/angquoc/software-testing-2026-HW02-group/issues/91) (`[23120017][FR-02][Web] Tài khoản bị khóa khoảng 180 giây thay vì 30 giây`, another member). This run shows only "longer than 35 s"; it did not measure the lock's length. A reset during the lock may also matter: this case reset the password inside the lock |
| Tracker | [https://github.com/thhuon/hcmus-software-testing-hw06/issues/5](https://github.com/thhuon/hcmus-software-testing-hw06/issues/5) (filed 08/12/2026, labels `bug`, `severity: …`, `pool: A`) |
| Severity / Priority | Medium / P2 (confirmed by the student, 08/12/2026): the user can wait longer; group #91 has `severity: medium` |

### BUG-06

| Field | Value |
| --- | --- |
| Title | `POST /api/login` returns the user record with the password in clear text (`"password":"NewPass1!"`), `reset_token`, `login_attempts`, `locked_until` |
| Requirement | [SRS] SEC-01 – "Mật khẩu **không** được lưu dưới dạng plaintext." (`eshop-sut/README.md:278`); [OWASP-API] API3 Broken Object Property Level Authorization (excessive data exposure). [API] §1.2 says only "Trả về chuỗi JWT `token` và thông tin `user`." (`eshop-sut/api_specification.md:32`) |
| Found by | Read-back login of A-012 `A-012 read-back` (every read-back login of pool A shows it). No case asserts it: an observation of the triage (`04_execution.md` §5, decision 4-a) |
| Where it fails | `http://localhost:3000`, system commit `85af3ba`, Newman 6.2.3 |
| Preconditions | A registered account whose password was reset to `NewPass1!` |
| Steps to reproduce | 1. `POST /api/login` with the e-mail and the password. 2. Read `user` in the answer. |
| Request (API) | `POST http://localhost:3000/api/login` · `Content-Type: application/json`, `X-Student-Id: 23120046` · body `{"email": "fr03.user1.a012.1796713023581@example.com", "password": "NewPass1!"}` |
| Test data | Password `NewPass1!` set by the reset of A-012 |
| Expected | The answer holds the token and the user's public fields only; the password is never returned, and is not stored in a form that can be returned as typed |
| Actual | `200 {"message":"Login successful","token":"<JWT masked>","user":{"id":5,"name":"FR03 User1","email":"fr03.user1.a012.1796713023581@example.com","password":"NewPass1!","role":"user","login_attempts":0,"locked_until":null,"reset_token":null,"shipping_address":null,"phone":null}}` |
| Evidence | `evidence/runs/20261208-1357_official-pool-a-main/report.json`, response of `A-012 read-back` (`console.log` l. 93); [report.html](../evidence/runs/20261208-1357_official-pool-a-main/report.html) · screenshot [A-012-read-back.png](screenshots/A-012-read-back.png) |
| Outcome | New in this tracker. Same wrong behaviour as group issue [#121](https://github.com/angquoc/software-testing-2026-HW02-group/issues/121) (`[23120061][FR-02][API][Load] POST /api/login và GET /api/users/me trả về mật khẩu dạng rõ`, another member) |
| Tracker | [https://github.com/thhuon/hcmus-software-testing-hw06/issues/6](https://github.com/thhuon/hcmus-software-testing-hw06/issues/6) (filed 08/12/2026, labels `bug`, `severity: …`, `pool: A`) |
| Severity / Priority | Critical / P1 (confirmed by the student, 08/12/2026): the answer exposes the password (question 1 of the scale: "lộ dữ liệu"). Group #121 used `severity: high` |
