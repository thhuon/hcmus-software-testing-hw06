Run of `HW06 EShop API` started 2026-12-08T11:37:15+07:00: 1 iteration(s), 7 request(s), 12 assertion(s), 3 failed.

| Case ID | Requests | Status codes | Assertions failed / total | Result | First failure | Console line |
| --- | --- | --- | ---: | --- | --- | ---: |
| A-001 | A-001 setup register user1<br>A-001 forgot-password user1<br>A-001 read-back | 200 | 1 / 5 | Fail | A-001 body.resetToken matches ^[0-9]{6}$: expected '7154' to match /^[0-9]{6}$/ | not found |
| A-011 | A-011 setup register user1<br>A-011 setup OTP user1<br>A-011 forgot-password user1 (second request)<br>A-011 read-back | 200 | 2 / 7 | Fail | A-011 precondition: OTP user1 resetToken matches ^[0-9]{6}$: expected '6456' to match /^[0-9]{6}$/ | not found |

Cases: 2 executed, 0 passed, 2 failed, 0 without assertions.
Requests without a case ID (setup, helpers): 0, 0 failed.
