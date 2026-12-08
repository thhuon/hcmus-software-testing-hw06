Run of `HW06 EShop API` started 2026-12-09T03:26:26+07:00: 1 iteration(s), 239 request(s), 387 assertion(s), 31 failed.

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
| C-071 | C-071 setup create<br>C-071 setup find id<br>C-071 PUT path id 0 (integer ≤ 0)<br>C-071 read-back 1<br>C-071 read-back 2 | 200 | 1 / 6 | Fail | C-071 status 400 (assumption): expected response to have status code 400 but got 200 | 883 |
| C-072 | C-072 setup create<br>C-072 setup find id<br>C-072 PUT path id 1.5 (fractional)<br>C-072 read-back 1<br>C-072 read-back 2 | 200 | 1 / 6 | Fail | C-072 status 400 (assumption): expected response to have status code 400 but got 200 | 925 |
| C-073 | C-073 setup create<br>C-073 setup find id<br>C-073 PUT path id abc (non-numeric)<br>C-073 read-back 1<br>C-073 read-back 2 | 200 | 1 / 6 | Fail | C-073 status 400 (assumption): expected response to have status code 400 but got 200 | 967 |
| C-074 | C-074 setup create<br>C-074 setup find id<br>C-074 PUT product that never existed<br>C-074 read-back 1<br>C-074 read-back 2 | 200 | 1 / 6 | Fail | C-074 status 404 (assumption): expected response to have status code 404 but got 200 | 1009 |
| C-075 | C-075 setup create<br>C-075 setup find id<br>C-075 setup delete<br>C-075 PUT product deleted earlier<br>C-075 read-back 1<br>C-075 read-back 2 | 200 | 1 / 7 | Fail | C-075 status 404 (assumption): expected response to have status code 404 but got 200 | 1051 |
| C-076 | C-076 setup create<br>C-076 setup find id<br>C-076 setup create 2<br>C-076 DELETE existing product, other product stays<br>C-076 read-back 1<br>C-076 read-back 2 | 200 | 0 / 6 | Pass |  | 1102 |
| C-081 | C-081 setup create<br>C-081 setup find id<br>C-081 setup create 2<br>C-081 setup delete<br>C-081 DELETE product deleted earlier (second delete)<br>C-081 read-back 1<br>C-081 read-back 2 | 200 | 1 / 8 | Fail | C-081 status 404 (assumption): expected response to have status code 404 but got 200 | 1153 |
| C-082 | C-082 setup create<br>C-082 setup find id<br>C-082 setup update<br>C-082 PUT second update (update → update)<br>C-082 read-back | 200 | 0 / 9 | Pass |  | 1214 |
| C-083 | C-083 setup create<br>C-083 setup find id<br>C-083 setup update<br>C-083 PUT refused (price 0) after an update keeps the updated values<br>C-083 read-back | 200 | 4 / 8 | Fail | C-083 status 400 (assumption): expected response to have status code 400 but got 200 | 1259 |
| C-084 | C-084 setup create<br>C-084 setup find id<br>C-084 setup create 2<br>C-084 setup update<br>C-084 DELETE updated product, other product stays<br>C-084 read-back 1<br>C-084 read-back 2<br>C-084 read-back 3 | 200 | 0 / 8 | Pass |  | 1303 |
| C-085 | C-085 setup create<br>C-085 setup find id<br>C-085 setup delete<br>C-085 POST same name as a deleted product<br>C-085 read-back | 200 | 0 / 8 | Pass |  | 1371 |
| C-086 | C-086 setup create<br>C-086 setup find id<br>C-086 setup delete<br>C-086 setup re-create<br>C-086 PUT deleted id while a new product has its name<br>C-086 read-back 1<br>C-086 read-back 2 | 200 | 1 / 9 | Fail | C-086 status 404 (assumption): expected response to have status code 404 but got 200 | 1416 |
| C-087 | C-087 setup create<br>C-087 setup find id<br>C-087 setup delete<br>C-087 setup re-create<br>C-087 DELETE deleted id while a new product has its name<br>C-087 read-back | 200 | 1 / 8 | Fail | C-087 status 404 (assumption): expected response to have status code 404 but got 200 | 1477 |
| C-107 | C-107 POST HTML / script in name stored as sent<br>C-107 read-back | 200 | 0 / 3 | Pass |  | 1530 |
| C-108 | C-108 setup create<br>C-108 setup find id<br>C-108 PUT HTML with event handler in description stored as sent<br>C-108 read-back | 200 | 0 / 5 | Pass |  | 1547 |
| C-109 | C-109 POST response holds no password or token<br>C-109 read-back 1<br>C-109 read-back 2 | 200 | 0 / 7 | Pass |  | 1581 |
| C-110 | C-110 setup create<br>C-110 setup find id<br>C-110 PUT response holds no password or token<br>C-110 read-back | 200 | 0 / 8 | Pass |  | 1610 |
| C-111 | C-111 setup create<br>C-111 setup find id<br>C-111 DELETE response holds no password or token<br>C-111 read-back | 200 | 0 / 6 | Pass |  | 1647 |
| C-118 | C-118 POST no body with Content-Type application/json | 200 | 1 / 2 | Fail | C-118 status 400 (assumption): expected response to have status code 400 but got 200 | 1684 |
| C-119 | C-119 POST JSON body sent as text/plain<br>C-119 read-back | 500, 200 | 2 / 3 | Fail | C-119 status 400 (assumption): expected response to have status code 400 but got 500 | 1693 |
| C-124 | C-124 setup create<br>C-124 setup find id<br>C-124 PUT JSON body sent as text/plain<br>C-124 read-back | 200, 500 | 2 / 5 | Fail | C-124 status 400 (assumption): expected response to have status code 400 but got 500 | 1710 |
| C-125 | C-125 setup guard<br>C-125 POST Vietnamese name with diacritics, brackets and unit<br>C-125 read-back | 200 | 0 / 5 | Pass |  | 1745 |
| C-126 | C-126 POST name with spaces at both ends<br>C-126 read-back | 200 | 0 / 6 | Pass |  | 1773 |
| C-129 | C-129 POST description wrong type (boolean)<br>C-129 read-back | 200 | 2 / 3 | Fail | C-129 status 400 (assumption): expected response to have status code 400 but got 200 | 1794 |
| C-131 | C-131 POST line feed inside name<br>C-131 read-back | 200 | 0 / 4 | Pass |  | 1812 |
| C-132 | C-132 POST carriage return and line feed inside description<br>C-132 read-back | 200 | 0 / 4 | Pass |  | 1830 |
| C-133 | C-133 setup create<br>C-133 setup find id<br>C-133 setup delete<br>C-133 GET product deleted earlier | 200 | 1 / 6 | Fail | C-133 status 404 (assumption): expected response to have status code 404 but got 200 | 1848 |
| C-103 | C-103 POST SQL metacharacters in name stored as data<br>C-103 read-back | 200 | 0 / 3 | Pass |  | 1884 |
| C-112 | C-112 POST SQL metacharacters in imageUrl stored as data<br>C-112 read-back | 200 | 0 / 3 | Pass |  | 1901 |
| C-104 | C-104 setup create<br>C-104 POST stacked DROP TABLE in description stored as data<br>C-104 read-back 1<br>C-104 read-back 2 | 200 | 0 / 5 | Pass |  | 1919 |
| C-105 | C-105 setup create<br>C-105 setup find id<br>C-105 setup create 2<br>C-105 setup find id 2<br>C-105 PUT SQL metacharacters in name, other product unchanged<br>C-105 read-back 1<br>C-105 read-back 2 | 200 | 1 / 9 | Fail | C-105 read-back: GET /api/products/:id → body.price == 100000 (assumption): expected '100000' to deeply equal 100000 | 1954 |
| C-106 | C-106 setup create<br>C-106 setup find id<br>C-106 PUT SQL metacharacters in description stored as data<br>C-106 read-back | 200 | 0 / 5 | Pass |  | 2014 |
| C-113 | C-113 setup create<br>C-113 setup find id<br>C-113 setup create 2<br>C-113 setup find id 2<br>C-113 PUT path id <setup id> OR 1=1<br>C-113 read-back 1<br>C-113 read-back 2<br>C-113 read-back 3 | 200 | 1 / 9 | Fail | C-113 status 400 (assumption): expected response to have status code 400 but got 200 | 2048 |
| C-114 | C-114 setup create<br>C-114 setup find id<br>C-114 setup create 2<br>C-114 DELETE path id <setup id> OR 1=1<br>C-114 read-back 1<br>C-114 read-back 2 | 200 | 1 / 7 | Fail | C-114 status 400 (assumption): expected response to have status code 400 but got 200 | 2115 |

Cases: 63 executed, 39 passed, 24 failed, 0 without assertions.
Requests without a case ID (setup, helpers): 3, 0 failed.
