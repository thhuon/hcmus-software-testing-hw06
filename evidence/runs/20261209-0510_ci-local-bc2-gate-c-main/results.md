Run of `HW06 EShop API` started 2026-12-09T05:10:27+07:00: 1 iteration(s), 90 request(s), 158 assertion(s), 0 failed.

| Case ID | Requests | Status codes | Assertions failed / total | Result | First failure | Console line |
| --- | --- | --- | ---: | --- | --- | ---: |
| C-001 | C-001 POST valid product (name 2–254 characters, every field)<br>C-001 read-back | 200 | 0 / 6 | Pass |  | 48 |
| C-007 | C-007 POST name length 1 (min) | 200 | 0 / 2 | Pass |  | 69 |
| C-008 | C-008 POST name length 255 (max)<br>C-008 read-back | 200 | 0 / 5 | Pass |  | 77 |
| C-010 | C-010 POST name 255 multi-byte characters (max)<br>C-010 read-back | 200 | 0 / 5 | Pass |  | 101 |
| C-011 | C-011 setup create<br>C-011 POST name same as an existing product<br>C-011 read-back | 200 | 0 / 4 | Pass |  | 126 |
| C-012 | C-012 POST price 1 (smallest valid)<br>C-012 read-back | 200 | 0 / 4 | Pass |  | 152 |
| C-015 | C-015 POST price 0.5 (fractional)<br>C-015 read-back | 200 | 0 / 4 | Pass |  | 171 |
| C-026 | C-026 POST description missing<br>C-026 read-back | 200 | 0 / 4 | Pass |  | 190 |
| C-027 | C-027 POST description empty string<br>C-027 read-back | 200 | 0 / 5 | Pass |  | 209 |
| C-028 | C-028 POST description null<br>C-028 read-back | 200 | 0 / 4 | Pass |  | 229 |
| C-030 | C-030 POST imageUrl missing<br>C-030 read-back | 200 | 0 / 4 | Pass |  | 263 |
| C-031 | C-031 POST imageUrl empty string<br>C-031 read-back | 200 | 0 / 5 | Pass |  | 282 |
| C-032 | C-032 POST imageUrl not a URL<br>C-032 read-back | 200 | 0 / 5 | Pass |  | 302 |
| C-033 | C-033 POST imageUrl null<br>C-033 read-back | 200 | 0 / 4 | Pass |  | 322 |
| C-035 | C-035 POST extra field id ignored (mass assignment)<br>C-035 read-back | 200 | 0 / 5 | Pass |  | 341 |
| C-076 | C-076 setup create<br>C-076 setup find id<br>C-076 setup create 2<br>C-076 DELETE existing product, other product stays<br>C-076 read-back 1<br>C-076 read-back 2 | 200 | 0 / 6 | Pass |  | 965 |
| C-084 | C-084 setup create<br>C-084 setup find id<br>C-084 setup create 2<br>C-084 setup update<br>C-084 DELETE updated product, other product stays<br>C-084 read-back 1<br>C-084 read-back 2<br>C-084 read-back 3 | 200 | 0 / 8 | Pass |  | 1141 |
| C-085 | C-085 setup create<br>C-085 setup find id<br>C-085 setup delete<br>C-085 POST same name as a deleted product<br>C-085 read-back | 200 | 0 / 8 | Pass |  | 1209 |
| C-107 | C-107 POST HTML / script in name stored as sent<br>C-107 read-back | 200 | 0 / 3 | Pass |  | 1351 |
| C-108 | C-108 setup create<br>C-108 setup find id<br>C-108 PUT HTML with event handler in description stored as sent<br>C-108 read-back | 200 | 0 / 5 | Pass |  | 1368 |
| C-109 | C-109 POST response holds no password or token<br>C-109 read-back 1<br>C-109 read-back 2 | 200 | 0 / 7 | Pass |  | 1402 |
| C-110 | C-110 setup create<br>C-110 setup find id<br>C-110 PUT response holds no password or token<br>C-110 read-back | 200 | 0 / 8 | Pass |  | 1431 |
| C-111 | C-111 setup create<br>C-111 setup find id<br>C-111 DELETE response holds no password or token<br>C-111 read-back | 200 | 0 / 6 | Pass |  | 1468 |
| C-125 | C-125 setup guard<br>C-125 POST Vietnamese name with diacritics, brackets and unit<br>C-125 read-back | 200 | 0 / 5 | Pass |  | 1557 |
| C-126 | C-126 POST name with spaces at both ends<br>C-126 read-back | 200 | 0 / 6 | Pass |  | 1584 |
| C-131 | C-131 POST line feed inside name<br>C-131 read-back | 200 | 0 / 4 | Pass |  | 1620 |
| C-132 | C-132 POST carriage return and line feed inside description<br>C-132 read-back | 200 | 0 / 4 | Pass |  | 1638 |
| C-103 | C-103 POST SQL metacharacters in name stored as data<br>C-103 read-back | 200 | 0 / 3 | Pass |  | 1686 |
| C-112 | C-112 POST SQL metacharacters in imageUrl stored as data<br>C-112 read-back | 200 | 0 / 3 | Pass |  | 1703 |
| C-104 | C-104 setup create<br>C-104 POST stacked DROP TABLE in description stored as data<br>C-104 read-back 1<br>C-104 read-back 2 | 200 | 0 / 5 | Pass |  | 1721 |
| C-106 | C-106 setup create<br>C-106 setup find id<br>C-106 PUT SQL metacharacters in description stored as data<br>C-106 read-back | 200 | 0 / 5 | Pass |  | 1807 |

Cases: 31 executed, 31 passed, 0 failed, 0 without assertions.
Requests without a case ID (setup, helpers): 3, 0 failed.
