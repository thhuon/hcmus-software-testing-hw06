Run of `HW06 EShop API` started 2026-12-09T05:10:47+07:00: 1 iteration(s), 53 request(s), 92 assertion(s), 20 failed.

| Case ID | Requests | Status codes | Assertions failed / total | Result | First failure | Console line |
| --- | --- | --- | ---: | --- | --- | ---: |
| A-001 | A-001 setup register user1<br>A-001 forgot-password user1<br>A-001 read-back | 200 | 1 / 5 | Fail | A-001 body.resetToken matches ^[0-9]{6}$: expected '5152' to match /^[0-9]{6}$/ | 12 |
| A-011 | A-011 setup register user1<br>A-011 setup OTP user1<br>A-011 forgot-password user1 (second request)<br>A-011 read-back | 200 | 1 / 7 | Fail | A-011 body.resetToken matches ^[0-9]{6}$: expected '4361' to match /^[0-9]{6}$/ | 38 |
| A-023 | A-023 setup register user1<br>A-023 setup OTP user1<br>A-023 reset with resetToken as a JSON number<br>A-023 read-back | 200, 401 | 2 / 7 | Fail | A-023 status 400 (assumption): expected response to have status code 400 but got 200 | 144 |
| A-041 | A-041 setup register user1<br>A-041 setup OTP user1<br>A-041 setup reset NewPa1! (rejected)<br>A-041 reset with OTP sent before only in a rejected call<br>A-041 read-back | 200, 400, 401 | 3 / 6 | Fail | A-041 precondition: reset NewPa1! rejected (4xx): expected 200 to be within 400..499 | 231 |
| A-045 | A-045 setup register user1<br>A-045 setup OTP user1<br>A-045 setup reset NewPass1! (2xx)<br>A-045 forgot-password after a successful reset<br>A-045 read-back | 200 | 1 / 8 | Fail | A-045 body.resetToken matches ^[0-9]{6}$: expected '8678' to match /^[0-9]{6}$/ | 343 |
| A-053 | A-053 setup register user1<br>A-053 forgot-password with client resetToken 123456<br>A-053 read-back | 200 | 1 / 5 | Fail | A-053 body.resetToken matches ^(?!123456$)[0-9]{6}$: expected '1131' to match /^(?!123456$)[0-9]{6}$/ | 604 |
| A-054 | A-054 setup register user1<br>A-054 forgot-password response holds no password<br>A-054 read-back | 200 | 1 / 6 | Fail | A-054 body.resetToken matches ^[0-9]{6}$: expected '9488' to match /^[0-9]{6}$/ | 630 |
| A-055 | A-055 setup register user1<br>A-055 setup register user2<br>A-055 setup OTP user1<br>A-055 forgot-password user2 OTP differs from user1 OTP<br>A-055 read-back | 200 | 1 / 9 | Fail | A-055 body.resetToken matches ^[0-9]{6}$: expected '9466' to match /^[0-9]{6}$/ | 657 |
| A-066 | A-066 setup register user1<br>A-066 forgot-password response schema<br>A-066 read-back | 200 | 2 / 8 | Fail | A-066 schema: POST /api/forgot-password success response ([API] §1.3 l. 42): expected data to satisfy schema but found following errors:  data.resetToken should match pattern "^[0-9]{6}$" | 916 |
| A-067 | A-067 setup register user1<br>A-067 forgot-password with unknown field note<br>A-067 read-back | 200 | 1 / 5 | Fail | A-067 body.resetToken matches ^[0-9]{6}$: expected '5686' to match /^[0-9]{6}$/ | 945 |
| A-071 | A-071 setup register user1<br>A-071 forgot-password with spaces around email | 200, 404 | 2 / 5 | Fail | A-071 status 400 (assumption): expected response to have status code 400 but got 404 | 1028 |
| A-072 | A-072 setup register user1<br>A-072 setup OTP user1<br>A-072 reset with spaces around resetToken<br>A-072 read-back | 200, 400 | 1 / 7 | Fail | A-072 body.message exists: message key in the body: expected false to equal true | 1047 |
| A-073 | A-073 setup register user1<br>A-073 setup failed login 1<br>A-073 setup failed login 2<br>A-073 setup failed login 3<br>A-073 setup OTP user1<br>A-073 reset while account is locked<br>A-073 read-back | 200, 401, 403 | 1 / 10 | Fail | A-073 read-back: POST /api/login → body.token exists: token key in the login body: expected false to equal true | 1111 |
| A-075 | A-075 setup register user1<br>A-075 forgot-password with no Content-Type header | 200, 500 | 2 / 4 | Fail | A-075 status 400 (assumption): expected response to have status code 400 but got 500 | 1189 |

Cases: 14 executed, 0 passed, 14 failed, 0 without assertions.
Requests without a case ID (setup, helpers): 0, 0 failed.
