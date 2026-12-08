# Sub-agent run – pool A, Generate sub-step 2: equivalence classes and boundaries

Brief: [02_classes_brief.md](02_classes_brief.md). Model: claude-opus-5-5. Started 09:36 08/12/2026, finished 09:40 08/12/2026 (from the sub-agent transcript).
Written by `extract_subagent_run.py`: the commands and the report are copied from the transcript, not retyped.

## Tool calls of the sub-agent

1. `Bash: grep -n '^#' skills/shared-rules.md | head -40; grep -n '^#\|Core rules' skills/api-test-design/SKILL.md; grep -n '^#' skills/SOURCES.md; grep -n '^#' apis/pool-a/01_generation.md apis/pool-a/02_audit`
2. `Bash: sed -n 5,32p skills/shared-rules.md; echo ----; sed -n 44,57p skills/api-test-design/SKILL.md; echo ----; sed -n 155,173p skills/api-test-design/SKILL.md; echo ----; sed -n '29,$p' skills/SOURCES.md`
3. `Bash: sed -n 1,98p apis/pool-a/01_generation.md; echo ----; sed -n '19,$p' apis/pool-a/02_audit.md`
4. `Bash: sed -n 20,62p eshop-sut/README.md; sed -n 278,286p eshop-sut/README.md; echo ----; sed -n 9,54p eshop-sut/api_specification.md; echo ----; awk '/Source of truth \(student 08\/12\/2026\)/{f=1} f&&/^## `
5. `Bash: grep -n 'Yêu cầu mật khẩu mạnh\|Email phải có định dạng\|Email đã đăng ký\|6 chữ số\|tuân thủ điều kiện\|OTP chỉ hợp lệ\|SEC-07\|User test' eshop-sut/README.md; grep -n '"email"\|resetToken\|newPasswo`
6. `Edit: /home/hg/source/software-testing/week06/apis/pool-a/01_generation.md`
7. `Bash: for p in 'NewPass1!' 'NewPa1!' 'NewPas1!' 'newpass1!' 'NEWPASS1!' 'NewPassw!' 'NewPass12' 'NewPass1#' 'NewPass2@'; do printf '%s %s\n' "$p" "${#p}"; done; sed -n 165,172p /home/hg/source/software-test`
8. `Bash: awk '/^### 1.2 /{f=1} /^### 1.3 /{f=0} f' apis/pool-a/01_generation.md`

## Final report (verbatim)

---

I filled in only the class table in §1.2 of `/home/hg/source/software-testing/week06/apis/pool-a/01_generation.md`, plus a short note and two lists under it. The table has 52 classes: 25 for `POST /api/forgot-password`'s three inputs and the reset flow's state inputs, the rest for the reset body. I wrote no test cases and edited no other part of the file (header untouched) and no other file. Nothing was committed, and I sent no request to the system.

## 1. Files opened
- `skills/shared-rules.md` §1
- `skills/api-test-design/SKILL.md` ("Core rules" bullets, "Equivalence classes and boundaries" with its "Boundaries by type" table)
- `skills/SOURCES.md` ("Source of truth by kind of fact")
- `apis/pool-a/01_generation.md` (§1.1 and the §1.2 placeholder; I edited §1.2 only)
- `apis/pool-a/02_audit.md` §2
- `eshop-sut/README.md` l. 20–62 and l. 278–286 (to check FR-01, FR-02, FR-03, SEC-01–SEC-07 and the cited line numbers)
- `eshop-sut/api_specification.md` l. 9–54 (§1.1–1.4)
- `CLAUDE.md` (loaded automatically; I used only "Source of truth (student 08/12/2026)")
- No code, `code-facts.md`, `spec/`, `bugs/`, other `apis/` folders, other weeks or the web.

## 2. Exact text written into §1.2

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
| OTP age (reset-password, state) | Within the lifetime | Yes | reset sent within 60 s of `POST /api/forgot-password` for `fr03.user1@example.com` – `[ASSUMPTION]`, see Open questions | [SRS] SEC-07 l. 284 ("có thời hạn") |
| OTP age (reset-password, state) | Past the lifetime | No | `[BLOCKED] OTP lifetime – needed from: document` | [SRS] SEC-07 l. 284; `02_audit.md` §2 Q3 |

Unless a row says otherwise, the other inputs of the request keep their valid class. Lengths are counted in characters; every representative is ASCII, so no class needs the multi-byte question. The support endpoints `POST /api/login` and `POST /api/register` are setup and read-back only (`02_audit.md` §2 Q12): no classes for them.

Not classed:

- Account lockout state (reset-password): no expected interaction with the reset flow; cases only avoid locking the account – `02_audit.md` §2 Q8.
- Maximum length of `email` and `newPassword`: no upper boundary – `02_audit.md` §2 Q10.
- Validity of the earlier OTP after a second `POST /api/forgot-password` for the same e-mail – `02_audit.md` §2 Q5.

Open questions:

- `[NEEDS_CONFIRMATION]` Normalisation of `email` and `resetToken`: whether `email` matches the account ignoring letter case (`"FR03.User1@Example.com"`) and whether surrounding spaces in `email` or `resetToken` (`" fr03.user1@example.com"`) are trimmed; [SRS] FR-01 l. 33, FR-03 l. 50, 60 do not say – options: a) no class, such values are not tested / b) the human states the rule and the classes are added – recommended: a).
- `[NEEDS_CONFIRMATION]` `newPassword` equal to the account's current password: [SRS] FR-03 l. 58 refers only to the FR-01 rules – options: a) no class / b) the human states that the new password must differ, and it becomes an invalid class – recommended: a).
- `[ASSUMPTION]` A reset sent within 60 s of its OTP request is within the OTP lifetime – reason: the lifetime is not stated ([SRS] SEC-07 l. 284; `02_audit.md` §2 Q3), and the two-step flow of FR-03 needs the OTP usable right after step 1 – based on: agent judgement (the value 60 s is agent judgement).
- `[BLOCKED]` The class "OTP age › Past the lifetime" has no representative: OTP lifetime – needed from: document (as decided in `02_audit.md` §2 Q3).

## 3. Markers raised (blocked first)
1. `[BLOCKED]`
   - Location: `01_generation.md` › §1.2 › row "OTP age (reset-password, state) › Past the lifetime", and Open questions.
   - Question: the OTP lifetime is missing, so this class has no representative. Needed from: a document.
   - This marker carries out the student's decision in `02_audit.md` §2 Q3; it is not a new question.
2. `[NEEDS_CONFIRMATION]`
   - Location: `01_generation.md` › §1.2 › Open questions.
   - Question: is `email` matched ignoring letter case, and are surrounding spaces in `email` or `resetToken` trimmed?
   - Options: a) no class / b) the human states the rule. Recommended: a).
3. `[NEEDS_CONFIRMATION]`
   - Location: `01_generation.md` › §1.2 › Open questions.
   - Question: may `newPassword` equal the account's current password?
   - Options: a) no class / b) it must differ, which adds an invalid class. Recommended: a).
4. `[ASSUMPTION]`
   - Location: `01_generation.md` › §1.2 › row "OTP age (reset-password, state) › Within the lifetime", and Open questions.
   - A reset sent within 60 s of its OTP request is treated as within the lifetime. The 60 s value is my own judgement; no source gives it. Every valid reset depends on this.

## 4. Not verified
- Not verified: the backend's real handling of any class (for example whether a JSON number `resetToken` or a malformed body is rejected) – this step is black-box and the system was not run.
- Not verified: that a value sent as a JSON number keeps its digits (a leading `0` is lost) – no request was sent; the row says to request a new OTP in that case.
- Not verified: the markdown lint warnings (MD033) the IDE reports – they are on the §1.3 template line `#### 1.3.a <endpoint> – <inputs of this batch>`, which was already there and which I did not touch.

Design choices the student should check:
- I gave the request body encoding classes: no body, malformed JSON, and valid JSON that is not an object. They rest only on [API]'s "Body (JSON)" label and the example object.
- The 5-digit, 7-digit and non-digit `resetToken` values can never equal the issued OTP. Each row says this, so the length or digit rule is the one being tested.
- For the class "another e-mail's OTP", `fr03.user2@example.com` gets its own OTP first. That way the row breaks only the rule that the OTP is valid for the e-mail that requested it ([SRS] FR-03 l. 60), not the rule that an OTP was issued.
- I used `fr03.user2@example.com` in two classes with different setups: one with its own OTP, one with no OTP yet.
- I gave the malformed `email` its own class, citing FR-01 l. 33 and decision Q4. A malformed e-mail is also, by definition, not registered.
