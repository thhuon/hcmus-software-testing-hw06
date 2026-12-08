Run of `HW06 EShop API` started 2026-12-09T02:53:36+07:00: 1 iteration(s), 42 request(s), 73 assertion(s), 8 failed.

| Case ID | Requests | Status codes | Assertions failed / total | Result | First failure | Console line |
| --- | --- | --- | ---: | --- | --- | ---: |
| C-107 | C-107 POST HTML / script in name stored as sent<br>C-107 read-back | 200 | 0 / 3 | Pass |  | 42 |
| C-108 | C-108 setup create<br>C-108 setup find id<br>C-108 PUT HTML with event handler in description stored as sent<br>C-108 read-back | 200 | 0 / 5 | Pass |  | 59 |
| C-109 | C-109 POST response holds no password or token<br>C-109 read-back 1<br>C-109 read-back 2 | 200 | 0 / 7 | Pass |  | 93 |
| C-110 | C-110 setup create<br>C-110 setup find id<br>C-110 PUT response holds no password or token<br>C-110 read-back | 200 | 0 / 8 | Pass |  | 122 |
| C-111 | C-111 setup create<br>C-111 setup find id<br>C-111 DELETE response holds no password or token<br>C-111 read-back | 200 | 0 / 6 | Pass |  | 159 |
| C-118 | C-118 POST no body with Content-Type application/json | 200 | 1 / 2 | Fail | C-118 status 400 (assumption): expected response to have status code 400 but got 200 | 196 |
| C-119 | C-119 POST JSON body sent as text/plain<br>C-119 read-back | 500, 200 | 2 / 3 | Fail | C-119 status 400 (assumption): expected response to have status code 400 but got 500 | 205 |
| C-124 | C-124 setup create<br>C-124 setup find id<br>C-124 PUT JSON body sent as text/plain<br>C-124 read-back | 200, 500 | 2 / 5 | Fail | C-124 status 400 (assumption): expected response to have status code 400 but got 500 | 222 |
| C-125 | C-125 setup guard<br>C-125 POST Vietnamese name with diacritics, brackets and unit<br>C-125 read-back | 200 | 0 / 5 | Pass |  | 257 |
| C-126 | C-126 POST name with spaces at both ends<br>C-126 read-back | 200 | 0 / 6 | Pass |  | 285 |
| C-129 | C-129 POST description wrong type (boolean)<br>C-129 read-back | 200 | 2 / 3 | Fail | C-129 status 400 (assumption): expected response to have status code 400 but got 200 | 306 |
| C-131 | C-131 POST line feed inside name<br>C-131 read-back | 200 | 0 / 4 | Pass |  | 324 |
| C-132 | C-132 POST carriage return and line feed inside description<br>C-132 read-back | 200 | 0 / 4 | Pass |  | 342 |
| C-133 | C-133 setup create<br>C-133 setup find id<br>C-133 setup delete<br>C-133 GET product deleted earlier | 200 | 1 / 6 | Fail | C-133 status 404 (assumption): expected response to have status code 404 but got 200 | 360 |

Cases: 14 executed, 9 passed, 5 failed, 0 without assertions.
Requests without a case ID (setup, helpers): 3, 0 failed.
