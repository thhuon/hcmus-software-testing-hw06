Run of `HW06 EShop API` started 2026-12-08T12:24:57+07:00: 1 iteration(s), 31 request(s), 44 assertion(s), 5 failed.

| Case ID | Requests | Status codes | Assertions failed / total | Result | First failure | Console line |
| --- | --- | --- | ---: | --- | --- | ---: |
| A-012 | A-012 setup register user1<br>A-012 setup OTP user1<br>A-012 reset with valid OTP<br>A-012 read-back | 200 | 0 / 5 | Pass |  | 6 |
| A-020 | A-020 setup register user1<br>A-020 setup register user2<br>A-020 setup OTP user1<br>A-020 setup OTP user2<br>A-020 reset with user2 e-mail and user1 OTP<br>A-020 read-back | 200, 400 | 0 / 10 | Pass |  | 39 |
| A-023 | A-023 setup register user1<br>A-023 setup OTP user1<br>A-023 reset with resetToken as a JSON number<br>A-023 read-back | 200, 401 | 2 / 7 | Fail | A-023 status 400 (assumption): expected response to have status code 400 but got 200 | 94 |
| A-034 | A-034 setup register user1<br>A-034 setup OTP user1<br>A-034 reset with 8-character password<br>A-034 read-back | 200 | 0 / 5 | Pass |  | 132 |
| A-040 | A-040 setup register user2<br>A-040 reset user2 with OTP never issued<br>A-040 read-back | 200, 400 | 0 / 4 | Pass |  | 165 |
| A-041 | A-041 setup register user1<br>A-041 setup OTP user1<br>A-041 setup reset NewPa1! (rejected)<br>A-041 reset with OTP sent before only in a rejected call<br>A-041 read-back | 200, 400, 401 | 3 / 6 | Fail | A-041 precondition: reset NewPa1! rejected (4xx): expected 200 to be within 400..499 | 190 |
| A-042 | A-042 setup register user1<br>A-042 setup OTP user1<br>A-042 setup reset NewPass1! (2xx)<br>A-042 reset with used OTP<br>A-042 read-back | 200, 400 | 0 / 7 | Pass |  | 231 |

Cases: 7 executed, 5 passed, 2 failed, 0 without assertions.
Requests without a case ID (setup, helpers): 0, 0 failed.
