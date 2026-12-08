Run of `Pool A pre-run probes` started 2026-12-08T11:32:27+07:00: 1 iteration(s), 7 request(s), 9 assertion(s), 1 failed.

| Case ID | Requests | Status codes | Assertions failed / total | Result | First failure | Console line |
| --- | --- | --- | ---: | --- | --- | ---: |
| P1 | P1 no Content-Type via disabledSystemHeaders | 200 | 0 / 2 | Pass |  | 5 |
| P2 | P2 no Content-Type via headers.remove | 200 | 1 / 2 | Fail | P2 no content-type header: expected { 'x-student-id': 'probe', …(9) } to not have property 'content-type' | 18 |
| P3 | P3 empty raw body from an empty variable | 200 | 0 / 1 | Pass |  | 32 |
| P4 | P4 setTimeout of 35 s in a pre-request script | 200 | 0 / 1 | Pass |  | 44 |
| P5 | P5 setNextRequest loop | 200 | 0 / 3 | Pass |  | 57 |

Cases: 5 executed, 4 passed, 1 failed, 0 without assertions.
Requests without a case ID (setup, helpers): 0, 0 failed.
