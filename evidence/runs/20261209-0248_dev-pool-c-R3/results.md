Run of `HW06 EShop API` started 2026-12-09T02:48:12+07:00: 1 iteration(s), 78 request(s), 101 assertion(s), 16 failed.

| Case ID | Requests | Status codes | Assertions failed / total | Result | First failure | Console line |
| --- | --- | --- | ---: | --- | --- | ---: |
| C-071 | C-071 setup create<br>C-071 setup find id<br>C-071 PUT path id 0 (integer ≤ 0)<br>C-071 read-back 1<br>C-071 read-back 2 | 200 | 2 / 6 | Fail | C-071 status 400 (assumption): expected response to have status code 400 but got 200 | 42 |
| C-072 | C-072 setup create<br>C-072 setup find id<br>C-072 PUT path id 1.5 (fractional)<br>C-072 read-back 1<br>C-072 read-back 2 | 200 | 2 / 6 | Fail | C-072 status 400 (assumption): expected response to have status code 400 but got 200 | 84 |
| C-073 | C-073 setup create<br>C-073 setup find id<br>C-073 PUT path id abc (non-numeric)<br>C-073 read-back 1<br>C-073 read-back 2 | 200 | 2 / 6 | Fail | C-073 status 400 (assumption): expected response to have status code 400 but got 200 | 126 |
| C-074 | C-074 setup create<br>C-074 setup find id<br>C-074 PUT product that never existed<br>C-074 read-back 1<br>C-074 read-back 2 | 200 | 2 / 6 | Fail | C-074 status 404 (assumption): expected response to have status code 404 but got 200 | 168 |
| C-075 | C-075 setup create<br>C-075 setup find id<br>C-075 setup delete<br>C-075 PUT product deleted earlier<br>C-075 read-back 1<br>C-075 read-back 2 | 200 | 1 / 7 | Fail | C-075 status 404 (assumption): expected response to have status code 404 but got 200 | 210 |
| C-076 | C-076 setup create<br>C-076 setup find id<br>C-076 setup create 2<br>C-076 DELETE existing product, other product stays<br>C-076 read-back 1<br>C-076 read-back 2 | 200 | 0 / 6 | Pass |  | 261 |
| C-081 | C-081 setup create<br>C-081 setup find id<br>C-081 setup create 2<br>C-081 setup delete<br>C-081 DELETE product deleted earlier (second delete)<br>C-081 read-back 1<br>C-081 read-back 2 | 200 | 1 / 8 | Fail | C-081 status 404 (assumption): expected response to have status code 404 but got 200 | 312 |
| C-082 | C-082 setup create<br>C-082 setup find id<br>C-082 setup update<br>C-082 PUT second update (update → update)<br>C-082 read-back | 200 | 0 / 9 | Pass |  | 373 |
| C-083 | C-083 setup create<br>C-083 setup find id<br>C-083 setup update<br>C-083 PUT refused (price 0) after an update keeps the updated values<br>C-083 read-back | 200 | 4 / 8 | Fail | C-083 status 400 (assumption): expected response to have status code 400 but got 200 | 418 |
| C-084 | C-084 setup create<br>C-084 setup find id<br>C-084 setup create 2<br>C-084 setup update<br>C-084 DELETE updated product, other product stays<br>C-084 read-back 1<br>C-084 read-back 2<br>C-084 read-back 3 | 200 | 0 / 8 | Pass |  | 462 |
| C-085 | C-085 setup create<br>C-085 setup find id<br>C-085 setup delete<br>C-085 POST same name as a deleted product<br>C-085 read-back | 200 | 0 / 8 | Pass |  | 530 |
| C-086 | C-086 setup create<br>C-086 setup find id<br>C-086 setup delete<br>C-086 setup re-create<br>C-086 PUT deleted id while a new product has its name<br>C-086 read-back 1<br>C-086 read-back 2 | 200 | 1 / 9 | Fail | C-086 status 404 (assumption): expected response to have status code 404 but got 200 | 575 |
| C-087 | C-087 setup create<br>C-087 setup find id<br>C-087 setup delete<br>C-087 setup re-create<br>C-087 DELETE deleted id while a new product has its name<br>C-087 read-back | 200 | 1 / 8 | Fail | C-087 status 404 (assumption): expected response to have status code 404 but got 200 | 636 |

Cases: 13 executed, 4 passed, 9 failed, 0 without assertions.
Requests without a case ID (setup, helpers): 3, 0 failed.
