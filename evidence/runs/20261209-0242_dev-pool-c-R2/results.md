Run of `HW06 EShop API` started 2026-12-09T02:43:00+07:00: 1 iteration(s), 92 request(s), 184 assertion(s), 8 failed.

| Case ID | Requests | Status codes | Assertions failed / total | Result | First failure | Console line |
| --- | --- | --- | ---: | --- | --- | ---: |
| C-001 | C-001 POST valid product (name 2–254 characters, every field)<br>C-001 read-back | 200 | 0 / 6 | Pass |  | 42 |
| C-007 | C-007 POST name length 1 (min) | 200 | 0 / 2 | Pass |  | 63 |
| C-008 | C-008 POST name length 255 (max)<br>C-008 read-back | 200 | 0 / 5 | Pass |  | 72 |
| C-010 | C-010 POST name 255 multi-byte characters (max)<br>C-010 read-back | 200 | 0 / 5 | Pass |  | 96 |
| C-011 | C-011 setup create<br>C-011 POST name same as an existing product<br>C-011 read-back | 200 | 0 / 4 | Pass |  | 120 |
| C-012 | C-012 POST price 1 (smallest valid)<br>C-012 read-back | 200 | 0 / 4 | Pass |  | 146 |
| C-015 | C-015 POST price 0.5 (fractional)<br>C-015 read-back | 200 | 0 / 4 | Pass |  | 165 |
| C-026 | C-026 POST description missing<br>C-026 read-back | 200 | 0 / 4 | Pass |  | 184 |
| C-027 | C-027 POST description empty string<br>C-027 read-back | 200 | 0 / 5 | Pass |  | 203 |
| C-028 | C-028 POST description null<br>C-028 read-back | 200 | 0 / 4 | Pass |  | 223 |
| C-029 | C-029 POST description wrong type (number)<br>C-029 read-back | 200 | 2 / 3 | Fail | C-029 status 400 (assumption): expected response to have status code 400 but got 200 | 242 |
| C-030 | C-030 POST imageUrl missing<br>C-030 read-back | 200 | 0 / 4 | Pass |  | 260 |
| C-031 | C-031 POST imageUrl empty string<br>C-031 read-back | 200 | 0 / 5 | Pass |  | 279 |
| C-032 | C-032 POST imageUrl not a URL<br>C-032 read-back | 200 | 0 / 5 | Pass |  | 299 |
| C-033 | C-033 POST imageUrl null<br>C-033 read-back | 200 | 0 / 4 | Pass |  | 319 |
| C-035 | C-035 POST extra field id ignored (mass assignment)<br>C-035 read-back | 200 | 0 / 5 | Pass |  | 338 |
| C-036 | C-036 setup create<br>C-036 setup find id<br>C-036 setup create 2<br>C-036 setup find id 2<br>C-036 PUT valid name (2–254 characters), other product unchanged<br>C-036 read-back 1<br>C-036 read-back 2 | 200 | 0 / 11 | Pass |  | 359 |
| C-041 | C-041 setup create<br>C-041 setup find id<br>C-041 PUT name length 1 (min)<br>C-041 read-back | 200 | 0 / 8 | Pass |  | 421 |
| C-042 | C-042 setup create<br>C-042 setup find id<br>C-042 PUT name length 255 (max)<br>C-042 read-back | 200 | 1 / 9 | Fail | C-042 read-back: GET /api/products/:id → body.price == 100000 (assumption): expected '100000' to deeply equal 100000 | 458 |
| C-044 | C-044 setup create<br>C-044 setup find id<br>C-044 PUT name 255 multi-byte characters (max)<br>C-044 read-back | 200 | 0 / 9 | Pass |  | 496 |
| C-045 | C-045 setup create<br>C-045 setup find id<br>C-045 setup create 2<br>C-045 PUT name same as an existing product<br>C-045 read-back | 200 | 1 / 9 | Fail | C-045 read-back: GET /api/products/:id → body.price == 100000 (assumption): expected '100000' to deeply equal 100000 | 534 |
| C-046 | C-046 setup create<br>C-046 setup find id<br>C-046 PUT price 1 (smallest valid)<br>C-046 read-back | 200 | 1 / 8 | Fail | C-046 read-back: GET /api/products/:id → body.price == 1 (assumption): expected '1' to deeply equal 1 | 579 |
| C-049 | C-049 setup create<br>C-049 setup find id<br>C-049 PUT price 0.5 (fractional)<br>C-049 read-back | 200 | 0 / 8 | Pass |  | 616 |
| C-058 | C-058 setup create<br>C-058 setup find id<br>C-058 PUT description empty string<br>C-058 read-back | 200 | 1 / 8 | Fail | C-058 read-back: GET /api/products/:id → body.price == 100000 (assumption): expected '100000' to deeply equal 100000 | 653 |
| C-059 | C-059 setup create<br>C-059 setup find id<br>C-059 PUT description null<br>C-059 read-back | 200 | 0 / 7 | Pass |  | 690 |
| C-061 | C-061 setup create<br>C-061 setup find id<br>C-061 PUT imageUrl empty string<br>C-061 read-back | 200 | 1 / 8 | Fail | C-061 read-back: GET /api/products/:id → body.price == 100000 (assumption): expected '100000' to deeply equal 100000 | 726 |
| C-062 | C-062 setup create<br>C-062 setup find id<br>C-062 PUT imageUrl not a URL<br>C-062 read-back | 200 | 0 / 8 | Pass |  | 763 |
| C-063 | C-063 setup create<br>C-063 setup find id<br>C-063 PUT imageUrl null<br>C-063 read-back | 200 | 1 / 7 | Fail | C-063 read-back: GET /api/products/:id → body.price == 100000 (assumption): expected '100000' to deeply equal 100000 | 800 |
| C-065 | C-065 setup create<br>C-065 setup find id<br>C-065 PUT extra field id ignored (mass assignment)<br>C-065 read-back 1<br>C-065 read-back 2 | 200 | 0 / 9 | Pass |  | 836 |

Cases: 29 executed, 22 passed, 7 failed, 0 without assertions.
Requests without a case ID (setup, helpers): 3, 0 failed.
