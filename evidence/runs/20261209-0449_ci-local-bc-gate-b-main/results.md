Run of `HW06 EShop API` started 2026-12-09T04:49:58+07:00: 1 iteration(s), 27 request(s), 47 assertion(s), 0 failed.

| Case ID | Requests | Status codes | Assertions failed / total | Result | First failure | Console line |
| --- | --- | --- | ---: | --- | --- | ---: |
| B-025 | B-025 setup register buyer<br>B-025 setup login buyer<br>B-025 setup cart 2 x P1<br>B-025 checkout without Authorization<br>B-025 read-back orders (buyer token)<br>B-025 read-back cart (buyer token) | 200, 401 | 0 / 10 | Pass |  | 593 |
| B-029 | B-029 setup register buyer<br>B-029 setup login buyer<br>B-029 setup cart 2 x P1<br>B-029 checkout with Bearer and an empty token<br>B-029 read-back orders (buyer token)<br>B-029 read-back cart (buyer token) | 200, 401 | 0 / 10 | Pass |  | 785 |
| B-030 | B-030 setup register buyer<br>B-030 setup login buyer<br>B-030 setup cart 2 x P1<br>B-030 checkout with the token without Bearer<br>B-030 read-back orders<br>B-030 read-back cart | 200, 401 | 0 / 10 | Pass |  | 844 |
| B-047 | B-047 setup register buyer<br>B-047 setup login buyer<br>B-047 setup cart 2 x P1<br>B-047 setup checkout<br>B-047 setup my-orders<br>B-047 buyer reads their own order | 200 | 0 / 11 | Pass |  | 1396 |

Cases: 4 executed, 4 passed, 0 failed, 0 without assertions.
Requests without a case ID (setup, helpers): 3, 0 failed.
