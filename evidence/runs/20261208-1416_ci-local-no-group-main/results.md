Run of `HW06 EShop API` started 2026-12-08T14:16:45+07:00: 1 iteration(s), 162 request(s), 236 assertion(s), 20 failed.

| Case ID | Requests | Status codes | Assertions failed / total | Result | First failure | Console line |
| --- | --- | --- | ---: | --- | --- | ---: |
| A-001 | A-001 setup register user1<br>A-001 forgot-password user1<br>A-001 read-back | 200 | 1 / 5 | Fail | A-001 body.resetToken matches ^[0-9]{6}$: expected '2234' to match /^[0-9]{6}$/ | 12 |
| A-011 | A-011 setup register user1<br>A-011 setup OTP user1<br>A-011 forgot-password user1 (second request)<br>A-011 read-back | 200 | 1 / 7 | Fail | A-011 body.resetToken matches ^[0-9]{6}$: expected '8960' to match /^[0-9]{6}$/ | 38 |
| A-012 | A-012 setup register user1<br>A-012 setup OTP user1<br>A-012 reset with valid OTP<br>A-012 read-back | 200 | 0 / 5 | Pass |  | 74 |
| A-020 | A-020 setup register user1<br>A-020 setup register user2<br>A-020 setup OTP user1<br>A-020 setup OTP user2<br>A-020 reset with user2 e-mail and user1 OTP<br>A-020 read-back | 200, 400 | 0 / 10 | Pass |  | 107 |
| A-023 | A-023 setup register user1<br>A-023 setup OTP user1<br>A-023 reset with resetToken as a JSON number<br>A-023 read-back | 200, 401 | 2 / 7 | Fail | A-023 status 400 (assumption): expected response to have status code 400 but got 200 | 162 |
| A-034 | A-034 setup register user1<br>A-034 setup OTP user1<br>A-034 reset with 8-character password<br>A-034 read-back | 200 | 0 / 5 | Pass |  | 200 |
| A-040 | A-040 setup register user2<br>A-040 reset user2 with OTP never issued<br>A-040 read-back | 200, 400 | 0 / 4 | Pass |  | 233 |
| A-041 | A-041 setup register user1<br>A-041 setup OTP user1<br>A-041 setup reset NewPa1! (rejected)<br>A-041 reset with OTP sent before only in a rejected call<br>A-041 read-back | 200, 400, 401 | 3 / 6 | Fail | A-041 precondition: reset NewPa1! rejected (4xx): expected 200 to be within 400..499 | 258 |
| A-042 | A-042 setup register user1<br>A-042 setup OTP user1<br>A-042 setup reset NewPass1! (2xx)<br>A-042 reset with used OTP<br>A-042 read-back | 200, 400 | 0 / 7 | Pass |  | 299 |
| A-044 | A-044 setup register user1<br>A-044 setup OTP user1<br>A-044 reset NewPass1! with valid OTP<br>A-044 read-back 1<br>A-044 read-back 2 | 200, 401 | 0 / 6 | Pass |  | 342 |
| A-045 | A-045 setup register user1<br>A-045 setup OTP user1<br>A-045 setup reset NewPass1! (2xx)<br>A-045 forgot-password after a successful reset<br>A-045 read-back | 200 | 1 / 8 | Fail | A-045 body.resetToken matches ^[0-9]{6}$: expected '9730' to match /^[0-9]{6}$/ | 383 |
| A-046 | A-046 setup register user1<br>A-046 setup OTP user1<br>A-046 setup reset NewPass1! (2xx)<br>A-046 setup second OTP user1<br>A-046 second reset NewPass2@ with new OTP<br>A-046 read-back 1<br>A-046 read-back 2 | 200, 401 | 0 / 9 | Pass |  | 426 |
| A-047 | A-047 setup register user1<br>A-047 setup OTP user1<br>A-047 setup second OTP user1<br>A-047 reset NewPass1! with newest of two OTPs<br>A-047 read-back | 200 | 0 / 7 | Pass |  | 484 |
| A-048 | A-048 setup register user1<br>A-048 setup register user2<br>A-048 setup OTP user1<br>A-048 setup OTP user2<br>A-048 setup reset user1 NewPass1! (2xx)<br>A-048 reset user2 with its own OTP after user1 reset<br>A-048 read-back | 200 | 0 / 9 | Pass |  | 526 |
| A-049 | A-049 setup register user1<br>A-049 setup register user2<br>A-049 setup OTP user1<br>A-049 setup OTP user2<br>A-049 setup reset with user2 e-mail and user1 OTP (rejected)<br>A-049 reset user1 after rejected call with user2 e-mail<br>A-049 read-back | 200, 400 | 0 / 9 | Pass |  | 584 |
| A-050 | A-050 setup register user1<br>A-050 setup OTP user1<br>A-050 setup reset with wrong OTP (rejected)<br>A-050 reset with right OTP after a wrong guess<br>A-050 read-back | 200, 400 | 0 / 6 | Pass |  | 642 |
| A-053 | A-053 setup register user1<br>A-053 forgot-password with client resetToken 123456<br>A-053 read-back | 200 | 1 / 5 | Fail | A-053 body.resetToken matches ^(?!123456$)[0-9]{6}$: expected '6524' to match /^(?!123456$)[0-9]{6}$/ | 686 |
| A-054 | A-054 setup register user1<br>A-054 forgot-password response holds no password<br>A-054 read-back | 200 | 1 / 6 | Fail | A-054 body.resetToken matches ^[0-9]{6}$: expected '4415' to match /^[0-9]{6}$/ | 712 |
| A-055 | A-055 setup register user1<br>A-055 setup register user2<br>A-055 setup OTP user1<br>A-055 forgot-password user2 OTP differs from user1 OTP<br>A-055 read-back | 200 | 1 / 9 | Fail | A-055 body.resetToken matches ^[0-9]{6}$: expected '1085' to match /^[0-9]{6}$/ | 739 |
| A-060 | A-060 setup register user1<br>A-060 setup register user2<br>A-060 setup OTP user1<br>A-060 reset with SQL metacharacters in newPassword<br>A-060 read-back 1<br>A-060 read-back 2 | 200 | 0 / 7 | Pass |  | 787 |
| A-061 | A-061 setup register user1<br>A-061 setup OTP user1<br>A-061 reset with HTML in newPassword<br>A-061 read-back | 200 | 0 / 5 | Pass |  | 836 |
| A-062 | A-062 setup register user1<br>A-062 setup register user2<br>A-062 setup OTP user1<br>A-062 reset user2 with user1 OTP, user2 has no OTP<br>A-062 read-back | 200, 400 | 0 / 7 | Pass |  | 869 |
| A-063 | A-063 setup register user1<br>A-063 setup register user2<br>A-063 setup OTP user1<br>A-063 reset user1 with extra id of user2<br>A-063 read-back 1<br>A-063 read-back 2 | 200 | 0 / 8 | Pass |  | 911 |
| A-064 | A-064 setup register user1<br>A-064 setup OTP user1<br>A-064 reset response holds no password<br>A-064 read-back | 200 | 0 / 7 | Pass |  | 961 |
| A-065 | A-065 setup register user1<br>A-065 setup OTP user1<br>A-065 setup wrong guess<br>A-065 11th wrong OTP guess<br>A-065 read-back | 200, 400 | 0 / 17 | Pass |  | 996 |
| A-066 | A-066 setup register user1<br>A-066 forgot-password response schema<br>A-066 read-back | 200 | 2 / 8 | Fail | A-066 schema: POST /api/forgot-password success response ([API] §1.3 l. 42): expected data to satisfy schema but found following errors:  data.resetToken should match pattern "^[0-9]{6}$" | 1152 |
| A-067 | A-067 setup register user1<br>A-067 forgot-password with unknown field note<br>A-067 read-back | 200 | 1 / 5 | Fail | A-067 body.resetToken matches ^[0-9]{6}$: expected '4880' to match /^[0-9]{6}$/ | 1181 |
| A-068 | A-068 setup register user1<br>A-068 setup OTP user1<br>A-068 reset with unknown field note<br>A-068 read-back | 200 | 0 / 5 | Pass |  | 1207 |
| A-070 | A-070 setup register user1<br>A-070 setup OTP user1<br>A-070 reset with newPassword equal to current password<br>A-070 read-back | 200 | 0 / 5 | Pass |  | 1241 |
| A-071 | A-071 setup register user1<br>A-071 forgot-password with spaces around email | 200, 404 | 2 / 5 | Fail | A-071 status 400 (assumption): expected response to have status code 400 but got 404 | 1274 |
| A-072 | A-072 setup register user1<br>A-072 setup OTP user1<br>A-072 reset with spaces around resetToken<br>A-072 read-back | 200, 400 | 1 / 7 | Fail | A-072 body.message exists: message key in the body: expected false to equal true | 1293 |
| A-074 | A-074 setup register user1<br>A-074 setup OTP user1<br>A-074 reset response holds a confirmation message<br>A-074 read-back | 200 | 0 / 6 | Pass |  | 1328 |
| A-073 | A-073 setup register user1<br>A-073 setup failed login 1<br>A-073 setup failed login 2<br>A-073 setup failed login 3<br>A-073 setup OTP user1<br>A-073 reset while account is locked<br>A-073 read-back | 200, 401, 403 | 1 / 10 | Fail | A-073 read-back: POST /api/login → body.token exists: token key in the login body: expected false to equal true | 1363 |
| A-075 | A-075 setup register user1<br>A-075 forgot-password with no Content-Type header | 200, 500 | 2 / 4 | Fail | A-075 status 400 (assumption): expected response to have status code 400 but got 500 | 1441 |

Cases: 34 executed, 20 passed, 14 failed, 0 without assertions.
Requests without a case ID (setup, helpers): 0, 0 failed.
