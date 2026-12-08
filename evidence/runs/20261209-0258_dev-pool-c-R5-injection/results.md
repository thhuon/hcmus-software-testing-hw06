Run of `HW06 EShop API` started 2026-12-09T02:58:53+07:00: 1 iteration(s), 36 request(s), 47 assertion(s), 3 failed.

| Case ID | Requests | Status codes | Assertions failed / total | Result | First failure | Console line |
| --- | --- | --- | ---: | --- | --- | ---: |
| C-103 | C-103 POST SQL metacharacters in name stored as data<br>C-103 read-back | 200 | 0 / 3 | Pass |  | 42 |
| C-112 | C-112 POST SQL metacharacters in imageUrl stored as data<br>C-112 read-back | 200 | 0 / 3 | Pass |  | 59 |
| C-104 | C-104 setup create<br>C-104 POST stacked DROP TABLE in description stored as data<br>C-104 read-back 1<br>C-104 read-back 2 | 200 | 0 / 5 | Pass |  | 77 |
| C-105 | C-105 setup create<br>C-105 setup find id<br>C-105 setup create 2<br>C-105 setup find id 2<br>C-105 PUT SQL metacharacters in name, other product unchanged<br>C-105 read-back 1<br>C-105 read-back 2 | 200 | 1 / 9 | Fail | C-105 read-back: GET /api/products/:id → body.price == 100000 (assumption): expected '100000' to deeply equal 100000 | 112 |
| C-106 | C-106 setup create<br>C-106 setup find id<br>C-106 PUT SQL metacharacters in description stored as data<br>C-106 read-back | 200 | 0 / 5 | Pass |  | 172 |
| C-113 | C-113 setup create<br>C-113 setup find id<br>C-113 setup create 2<br>C-113 setup find id 2<br>C-113 PUT path id <setup id> OR 1=1<br>C-113 read-back 1<br>C-113 read-back 2<br>C-113 read-back 3 | 200 | 1 / 9 | Fail | C-113 status 400 (assumption): expected response to have status code 400 but got 200 | 206 |
| C-114 | C-114 setup create<br>C-114 setup find id<br>C-114 setup create 2<br>C-114 DELETE path id <setup id> OR 1=1<br>C-114 read-back 1<br>C-114 read-back 2 | 200 | 1 / 7 | Fail | C-114 status 400 (assumption): expected response to have status code 400 but got 200 | 273 |

Cases: 7 executed, 4 passed, 3 failed, 0 without assertions.
Requests without a case ID (setup, helpers): 3, 0 failed.
