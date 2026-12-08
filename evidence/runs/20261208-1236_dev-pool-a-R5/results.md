Run of `HW06 EShop API` started 2026-12-08T12:36:54+07:00: 1 iteration(s), 50 request(s), 70 assertion(s), 3 failed.

| Case ID | Requests | Status codes | Assertions failed / total | Result | First failure | Console line |
| --- | --- | --- | ---: | --- | --- | ---: |
| A-053 | A-053 setup register user1<br>A-053 forgot-password with client resetToken 123456<br>A-053 read-back | 200 | 1 / 5 | Fail | A-053 body.resetToken matches ^(?!123456$)[0-9]{6}$: expected '4208' to match /^(?!123456$)[0-9]{6}$/ | 6 |
| A-054 | A-054 setup register user1<br>A-054 forgot-password response holds no password<br>A-054 read-back | 200 | 1 / 6 | Fail | A-054 body.resetToken matches ^[0-9]{6}$: expected '5187' to match /^[0-9]{6}$/ | 32 |
| A-055 | A-055 setup register user1<br>A-055 setup register user2<br>A-055 setup OTP user1<br>A-055 forgot-password user2 OTP differs from user1 OTP<br>A-055 read-back | 200 | 1 / 8 | Fail | A-055 body.resetToken matches ^(?!<OTP of user1>$)[0-9]{6}$ (assumption): expected '8131' to match /^(?!1805$)[0-9]{6}$/ | 59 |
| A-060 | A-060 setup register user1<br>A-060 setup register user2<br>A-060 setup OTP user1<br>A-060 reset with SQL metacharacters in newPassword<br>A-060 read-back 1<br>A-060 read-back 2 | 200 | 0 / 7 | Pass |  | 106 |
| A-061 | A-061 setup register user1<br>A-061 setup OTP user1<br>A-061 reset with HTML in newPassword<br>A-061 read-back | 200 | 0 / 5 | Pass |  | 155 |
| A-062 | A-062 setup register user1<br>A-062 setup register user2<br>A-062 setup OTP user1<br>A-062 reset user2 with user1 OTP, user2 has no OTP<br>A-062 read-back | 200, 400 | 0 / 7 | Pass |  | 188 |
| A-063 | A-063 setup register user1<br>A-063 setup register user2<br>A-063 setup OTP user1<br>A-063 reset user1 with extra id of user2<br>A-063 read-back 1<br>A-063 read-back 2 | 200 | 0 / 8 | Pass |  | 230 |
| A-064 | A-064 setup register user1<br>A-064 setup OTP user1<br>A-064 reset response holds no password<br>A-064 read-back | 200 | 0 / 7 | Pass |  | 280 |
| A-065 | A-065 setup register user1<br>A-065 setup OTP user1<br>A-065 setup wrong guess<br>A-065 11th wrong OTP guess<br>A-065 read-back | 200, 400 | 0 / 17 | Pass |  | 315 |

Cases: 9 executed, 6 passed, 3 failed, 0 without assertions.
Requests without a case ID (setup, helpers): 0, 0 failed.
