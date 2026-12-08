Run of `HW06 EShop API` started 2026-12-09T02:35:45+07:00: 1 iteration(s), 45 request(s), 79 assertion(s), 8 failed.

| Case ID | Requests | Status codes | Assertions failed / total | Result | First failure | Console line |
| --- | --- | --- | ---: | --- | --- | ---: |
| FR-08 | FR-08 Setup read products<br>FR-08 Setup read P1 price<br>FR-08 Setup read P2 price | 200 | 0 / 6 | Pass |  | 6 |
| B-015 | B-015 setup register buyer<br>B-015 setup login buyer<br>B-015 checkout with an empty cart<br>B-015 read-back orders<br>B-015 read-back cart | 200 | 2 / 9 | Fail | B-015 status 400 (assumption): expected response to have status code 400 but got 200 | 44 |
| B-016 | B-016 setup register buyer<br>B-016 setup login buyer<br>B-016 setup cart 1 x P1<br>B-016 setup cart 3 x P2<br>B-016 checkout with two different products<br>B-016 read-back orders<br>B-016 read-back cart | 200 | 1 / 12 | Fail | B-016 read-back: GET /api/cart → body length == 0: expected [ { id: 1, …(3) }, { id: 2, …(3) } ] to have a length of +0 but got 2 | 93 |
| B-017 | B-017 setup register buyer<br>B-017 setup login buyer<br>B-017 setup cart 1 x P1<br>B-017 setup cart 1 x P1 again<br>B-017 checkout with the same product added twice<br>B-017 read-back orders<br>B-017 read-back cart | 200 | 1 / 12 | Fail | B-017 read-back: GET /api/cart → body length == 0: expected [ { id: 1, …(3) }, { id: 1, …(3) } ] to have a length of +0 but got 2 | 167 |
| B-018 | B-018 setup register buyer<br>B-018 setup login buyer<br>B-018 setup cart P1 with price 1, quantity 2<br>B-018 checkout after a cart price of 1<br>B-018 read-back orders<br>B-018 read-back cart | 200 | 1 / 12 | Fail | B-018 read-back: GET /api/cart → body length == 0: expected [ { id: 1, …(3) } ] to have a length of +0 but got 1 | 241 |
| B-019 | B-019 setup register buyer<br>B-019 setup login buyer<br>B-019 setup register other<br>B-019 setup login other<br>B-019 setup cart 1 x P1<br>B-019 setup cart other user 3 x P2<br>B-019 checkout while another user has a cart<br>B-019 read-back orders<br>B-019 read-back cart<br>B-019 read-back cart (other user's token) | 200 | 1 / 17 | Fail | B-019 read-back: GET /api/cart → body length == 0: expected [ { id: 1, …(3) } ] to have a length of +0 but got 1 | 306 |
| B-020 | B-020 setup register buyer<br>B-020 setup login buyer<br>B-020 setup profile address<br>B-020 setup cart 2 x P1<br>B-020 checkout without shipping_address, profile address set<br>B-020 read-back orders<br>B-020 read-back cart | 200 | 2 / 11 | Fail | B-020 status 400 (assumption): expected response to have status code 400 but got 200 | 408 |

Cases: 7 executed, 1 passed, 6 failed, 0 without assertions.
Requests without a case ID (setup, helpers): 0, 0 failed.
