Run of `HW06 EShop API` started 2026-12-08T12:33:12+07:00: 1 iteration(s), 41 request(s), 54 assertion(s), 1 failed.

| Case ID | Requests | Status codes | Assertions failed / total | Result | First failure | Console line |
| --- | --- | --- | ---: | --- | --- | ---: |
| A-044 | A-044 setup register user1<br>A-044 setup OTP user1<br>A-044 reset NewPass1! with valid OTP<br>A-044 read-back 1<br>A-044 read-back 2 | 200, 401 | 0 / 6 | Pass |  | 6 |
| A-045 | A-045 setup register user1<br>A-045 setup OTP user1<br>A-045 setup reset NewPass1! (2xx)<br>A-045 forgot-password after a successful reset<br>A-045 read-back | 200 | 1 / 8 | Fail | A-045 body.resetToken matches ^[0-9]{6}$: expected '1020' to match /^[0-9]{6}$/ | 47 |
| A-046 | A-046 setup register user1<br>A-046 setup OTP user1<br>A-046 setup reset NewPass1! (2xx)<br>A-046 setup second OTP user1<br>A-046 second reset NewPass2@ with new OTP<br>A-046 read-back 1<br>A-046 read-back 2 | 200, 401 | 0 / 9 | Pass |  | 90 |
| A-047 | A-047 setup register user1<br>A-047 setup OTP user1<br>A-047 setup second OTP user1<br>A-047 reset NewPass1! with newest of two OTPs<br>A-047 read-back | 200 | 0 / 7 | Pass |  | 148 |
| A-048 | A-048 setup register user1<br>A-048 setup register user2<br>A-048 setup OTP user1<br>A-048 setup OTP user2<br>A-048 setup reset user1 NewPass1! (2xx)<br>A-048 reset user2 with its own OTP after user1 reset<br>A-048 read-back | 200 | 0 / 9 | Pass |  | 190 |
| A-049 | A-049 setup register user1<br>A-049 setup register user2<br>A-049 setup OTP user1<br>A-049 setup OTP user2<br>A-049 setup reset with user2 e-mail and user1 OTP (rejected)<br>A-049 reset user1 after rejected call with user2 e-mail<br>A-049 read-back | 200, 400 | 0 / 9 | Pass |  | 248 |
| A-050 | A-050 setup register user1<br>A-050 setup OTP user1<br>A-050 setup reset with wrong OTP (rejected)<br>A-050 reset with right OTP after a wrong guess<br>A-050 read-back | 200, 400 | 0 / 6 | Pass |  | 306 |

Cases: 7 executed, 6 passed, 1 failed, 0 without assertions.
Requests without a case ID (setup, helpers): 0, 0 failed.
