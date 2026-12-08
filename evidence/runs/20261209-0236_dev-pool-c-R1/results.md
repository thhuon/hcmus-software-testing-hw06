Run of `HW06 EShop API` started 2026-12-09T02:36:50+07:00: 1 iteration(s), 35 request(s), 75 assertion(s), 2 failed.

| Case ID | Requests | Status codes | Assertions failed / total | Result | First failure | Console line |
| --- | --- | --- | ---: | --- | --- | ---: |
| FR-15 | FR-15 setup login admin<br>FR-15 setup login user<br>FR-15 setup categories | 200 | 0 / 6 | Pass |  | 6 |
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

Cases: 17 executed, 16 passed, 1 failed, 0 without assertions.
Requests without a case ID (setup, helpers): 0, 0 failed.
