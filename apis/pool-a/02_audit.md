# Pool A – FR-03 Forgot password and reset: audit of the AI-generated cases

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

| Gap | Cases | Decision (expected result used) | Decided by | Reason |
| --- | --- | --- | --- | --- |
| §1.1 Q1 – success response of `POST /api/reset-password` not specified ([API] §1.4 l. 44–53) | all reset success cases | Assert the `2xx` class only, plus the read-back by `POST /api/login` with the new password (option a) | Student, 08/12/2026 | Nothing in [API] / [SRS] gives a status or a body |
| §1.1 Q2 – "Xác nhận mật khẩu mới" ([SRS] FR-03 l. 57, 59) is not in the [API] §1.4 body | – | UI-only rule; API cases send no confirm field (option a) | Student, 08/12/2026 | [API] §1.4 l. 47–53 has three fields only |
| §1.1 Q3 – OTP lifetime not stated ([SRS] SEC-07 l. 284: "có thời hạn") | expiry case(s) | The expiry case is written `[BLOCKED] OTP lifetime – needed from: document` (option b) | Student, 08/12/2026 | No duration in any source |
| §1.1 Q4 – `POST /api/forgot-password` with an unregistered or malformed e-mail ([SRS] FR-03 l. 50; [API] §1.3) | unregistered / malformed e-mail cases | `4xx` with no `resetToken` in the body; exact code per the project rule (`[ASSUMPTION]`, [SLIDE] p. 24); no check on the message wording (option a) | Student, 08/12/2026 | FR-03 asks for a registered e-mail; the no-disclosure rule of FR-02 l. 42 covers login only |
| §1.1 Q5 – a second OTP request for the same e-mail | – | No case on whether the earlier OTP stays valid (option c) | Student, 08/12/2026 | Not stated in [SRS] FR-03 / SEC-07 |
| §1.1 Q6 – a rejected reset call and the valid OTP | cases after a rejected reset | The OTP stays valid after a rejected call (option a) | Student, 08/12/2026 | SEC-07 l. 284 invalidates it only "sau khi dùng" |
| §1.1 Q7 – limit on wrong OTP attempts not stated | brute-force probe | No expected limit; a probe that succeeds is reported as a specification gap, not a bug (option a) | Student, 08/12/2026 | SEC-07 asks for entropy only |
| §1.1 Q8 – FR-02 lockout and the reset flow | all reset cases | No expected interaction; cases only avoid locking the account (option a) | Student, 08/12/2026 | FR-02 l. 41–42 covers login only |
| §1.1 Q9 – FR-01 special characters (`@`, `$`, `!`, `%`, `*`, `?`, `&`, [SRS] FR-01 l. 34) | `newPassword` classes | The list is exhaustive: another symbol (for example `#`) does not count as the special character (option a) | Student, 08/12/2026 | Written as the set of accepted characters |
| §1.1 Q10 – maximum length of `email` and `newPassword` not stated | – | No upper boundary case (option a) | Student, 08/12/2026 | No limit in [API] / [SRS] |
| §1.1 Q11 – SEC-02 (JWT required, [SRS] SEC-02 l. 279) for the reset flow | auth cases | SEC-02 does not apply; the OTP is the credential of these endpoints (option a) | Student, 08/12/2026 | [API] §1.3–1.4 give no auth header; the user of the flow cannot log in |
| §1.1 Q12 – which account the reset cases change | all reset cases | A fresh account set up with `POST /api/register` ([API] §1.1), added as a setup endpoint of this API (option b); matches `PLAN.md` stage 4 | Student, 08/12/2026 | Keeps the seed account `test@eshop.com` unchanged for the other pools |
| §1.1 assumption 13 – all body fields required and strings | all cases | Accepted as stated: every field is required and a string; a non-string value is an invalid class | Student, 08/12/2026 | Derived from the [API] example bodies |
| §1.1 assumption 14 – the local backend is the FR-03 demo environment | all reset cases | Accepted: the OTP is read from `resetToken` in the `POST /api/forgot-password` response | Student, 08/12/2026 | [API] §1.3 l. 42; [SRS] FR-03 l. 51 |
| §1.2 – case of letters in `email` and spaces around `email` / `resetToken` not stated ([SRS] FR-01 l. 33, FR-03 l. 50, 60) | – | No class, not tested (option a) | Student, 08/12/2026 | No rule in [API] / [SRS] |
| §1.2 – `newPassword` equal to the current password not stated ([SRS] FR-03 l. 58) | – | No class (option a) | Student, 08/12/2026 | FR-03 refers only to the FR-01 rules |
| §1.2 assumption – a reset sent right after its OTP request (same run, no deliberate wait) is within the OTP lifetime | all valid reset cases | Accepted | Student, 08/12/2026 | Needed for any valid reset; no duration assumed |
| §1.2 design choices – body-encoding classes; malformed `email` as its own class; `fr03.user2` gets its own OTP for the "other e-mail" class; `fr03.user2` in two classes with different setups | the classes named | All four kept | Student, 08/12/2026 | As proposed in the class table review |
| Case review – status code for an expired OTP (A-043); §0 had no row for it | A-043 | `400`, like the other OTPs not valid for the e-mail (option a); the case stays `[BLOCKED]` on the OTP lifetime (Q3) | Student, 08/12/2026 | Same rule as wrong, used or foreign OTPs ([SLIDE] p. 24 "invalid input") |
| Case review – an unknown body field: ignored or rejected (A-053, A-063, A-067, A-068) | A-053, A-063, A-067, A-068 | Ignored: the call succeeds as without the field, and the field has no effect (option a); the cases are written this way already | Student, 08/12/2026 | No source decides; the common behaviour of a JSON API |
| Case review – raw `<script>` / `<b>` values in the case tables (A-052, A-057, A-059, A-061) | A-052, A-057, A-059, A-061 | Kept raw, so the body is the exact value to send (option a) | Student, 08/12/2026 | A Markdown preview may hide them; the file text is the reference |
