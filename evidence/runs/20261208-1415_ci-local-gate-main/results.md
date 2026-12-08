Run of `HW06 EShop API` started 2026-12-08T14:15:23+07:00: 1 iteration(s), 109 request(s), 144 assertion(s), 0 failed.

| Case ID | Requests | Status codes | Assertions failed / total | Result | First failure | Console line |
| --- | --- | --- | ---: | --- | --- | ---: |
| A-012 | A-012 setup register user1<br>A-012 setup OTP user1<br>A-012 reset with valid OTP<br>A-012 read-back | 200 | 0 / 5 | Pass |  | 62 |
| A-020 | A-020 setup register user1<br>A-020 setup register user2<br>A-020 setup OTP user1<br>A-020 setup OTP user2<br>A-020 reset with user2 e-mail and user1 OTP<br>A-020 read-back | 200, 400 | 0 / 10 | Pass |  | 95 |
| A-034 | A-034 setup register user1<br>A-034 setup OTP user1<br>A-034 reset with 8-character password<br>A-034 read-back | 200 | 0 / 5 | Pass |  | 178 |
| A-040 | A-040 setup register user2<br>A-040 reset user2 with OTP never issued<br>A-040 read-back | 200, 400 | 0 / 4 | Pass |  | 211 |
| A-042 | A-042 setup register user1<br>A-042 setup OTP user1<br>A-042 setup reset NewPass1! (2xx)<br>A-042 reset with used OTP<br>A-042 read-back | 200, 400 | 0 / 7 | Pass |  | 271 |
| A-044 | A-044 setup register user1<br>A-044 setup OTP user1<br>A-044 reset NewPass1! with valid OTP<br>A-044 read-back 1<br>A-044 read-back 2 | 200, 401 | 0 / 6 | Pass |  | 314 |
| A-046 | A-046 setup register user1<br>A-046 setup OTP user1<br>A-046 setup reset NewPass1! (2xx)<br>A-046 setup second OTP user1<br>A-046 second reset NewPass2@ with new OTP<br>A-046 read-back 1<br>A-046 read-back 2 | 200, 401 | 0 / 9 | Pass |  | 390 |
| A-047 | A-047 setup register user1<br>A-047 setup OTP user1<br>A-047 setup second OTP user1<br>A-047 reset NewPass1! with newest of two OTPs<br>A-047 read-back | 200 | 0 / 7 | Pass |  | 448 |
| A-048 | A-048 setup register user1<br>A-048 setup register user2<br>A-048 setup OTP user1<br>A-048 setup OTP user2<br>A-048 setup reset user1 NewPass1! (2xx)<br>A-048 reset user2 with its own OTP after user1 reset<br>A-048 read-back | 200 | 0 / 9 | Pass |  | 490 |
| A-049 | A-049 setup register user1<br>A-049 setup register user2<br>A-049 setup OTP user1<br>A-049 setup OTP user2<br>A-049 setup reset with user2 e-mail and user1 OTP (rejected)<br>A-049 reset user1 after rejected call with user2 e-mail<br>A-049 read-back | 200, 400 | 0 / 9 | Pass |  | 548 |
| A-050 | A-050 setup register user1<br>A-050 setup OTP user1<br>A-050 setup reset with wrong OTP (rejected)<br>A-050 reset with right OTP after a wrong guess<br>A-050 read-back | 200, 400 | 0 / 6 | Pass |  | 606 |
| A-060 | A-060 setup register user1<br>A-060 setup register user2<br>A-060 setup OTP user1<br>A-060 reset with SQL metacharacters in newPassword<br>A-060 read-back 1<br>A-060 read-back 2 | 200 | 0 / 7 | Pass |  | 727 |
| A-061 | A-061 setup register user1<br>A-061 setup OTP user1<br>A-061 reset with HTML in newPassword<br>A-061 read-back | 200 | 0 / 5 | Pass |  | 776 |
| A-062 | A-062 setup register user1<br>A-062 setup register user2<br>A-062 setup OTP user1<br>A-062 reset user2 with user1 OTP, user2 has no OTP<br>A-062 read-back | 200, 400 | 0 / 7 | Pass |  | 809 |
| A-063 | A-063 setup register user1<br>A-063 setup register user2<br>A-063 setup OTP user1<br>A-063 reset user1 with extra id of user2<br>A-063 read-back 1<br>A-063 read-back 2 | 200 | 0 / 8 | Pass |  | 851 |
| A-064 | A-064 setup register user1<br>A-064 setup OTP user1<br>A-064 reset response holds no password<br>A-064 read-back | 200 | 0 / 7 | Pass |  | 901 |
| A-065 | A-065 setup register user1<br>A-065 setup OTP user1<br>A-065 setup wrong guess<br>A-065 11th wrong OTP guess<br>A-065 read-back | 200, 400 | 0 / 17 | Pass |  | 936 |
| A-068 | A-068 setup register user1<br>A-068 setup OTP user1<br>A-068 reset with unknown field note<br>A-068 read-back | 200 | 0 / 5 | Pass |  | 1134 |
| A-070 | A-070 setup register user1<br>A-070 setup OTP user1<br>A-070 reset with newPassword equal to current password<br>A-070 read-back | 200 | 0 / 5 | Pass |  | 1168 |
| A-074 | A-074 setup register user1<br>A-074 setup OTP user1<br>A-074 reset response holds a confirmation message<br>A-074 read-back | 200 | 0 / 6 | Pass |  | 1243 |

Cases: 20 executed, 20 passed, 0 failed, 0 without assertions.
Requests without a case ID (setup, helpers): 0, 0 failed.
