Run of `HW06 EShop API` started 2026-12-08T12:49:30+07:00: 1 iteration(s), 33 request(s), 55 assertion(s), 9 failed.

| Case ID | Requests | Status codes | Assertions failed / total | Result | First failure | Console line |
| --- | --- | --- | ---: | --- | --- | ---: |
| A-066 | A-066 setup register user1<br>A-066 forgot-password response schema<br>A-066 read-back | 200 | 2 / 8 | Fail | A-066 schema: POST /api/forgot-password success response ([API] §1.3 l. 42): expected data to satisfy schema but found following errors:  data.resetToken should match pattern "^[0-9]{6}$" | 6 |
| A-067 | A-067 setup register user1<br>A-067 forgot-password with unknown field note<br>A-067 read-back | 200 | 1 / 5 | Fail | A-067 body.resetToken matches ^[0-9]{6}$: expected '2728' to match /^[0-9]{6}$/ | 35 |
| A-068 | A-068 setup register user1<br>A-068 setup OTP user1<br>A-068 reset with unknown field note<br>A-068 read-back | 200 | 0 / 5 | Pass |  | 61 |
| A-070 | A-070 setup register user1<br>A-070 setup OTP user1<br>A-070 reset with newPassword equal to current password<br>A-070 read-back | 200 | 0 / 5 | Pass |  | 95 |
| A-071 | A-071 setup register user1<br>A-071 forgot-password with spaces around email | 200, 404 | 2 / 5 | Fail | A-071 status 400 (assumption): expected response to have status code 400 but got 404 | 128 |
| A-072 | A-072 setup register user1<br>A-072 setup OTP user1<br>A-072 reset with spaces around resetToken<br>A-072 read-back | 200, 400 | 1 / 7 | Fail | A-072 body.message exists: message key in the body: expected false to equal true | 147 |
| A-074 | A-074 setup register user1<br>A-074 setup OTP user1<br>A-074 reset response holds a confirmation message<br>A-074 read-back | 200 | 0 / 6 | Pass |  | 182 |
| A-073 | A-073 setup register user1<br>A-073 setup failed login 1<br>A-073 setup failed login 2<br>A-073 setup failed login 3<br>A-073 setup OTP user1<br>A-073 reset while account is locked<br>A-073 read-back | 200, 401, 403 | 1 / 10 | Fail | A-073 read-back: POST /api/login → body.token exists: token key in the login body: expected false to equal true | 217 |
| A-075 | A-075 setup register user1<br>A-075 forgot-password with no Content-Type header | 200, 500 | 2 / 4 | Fail | A-075 status 400 (assumption): expected response to have status code 400 but got 500 | 295 |

Cases: 9 executed, 3 passed, 6 failed, 0 without assertions.
Requests without a case ID (setup, helpers): 0, 0 failed.
