# Collection design

| Item | Value |
| --- | --- |
| Collection file | <path> (Postman Collection v2.1) |
| Environment file(s) | <path> |
| Data files | <folder> |
| System under test | <base URL>; start: <command>; a start reseeds the data: <yes / no> |
| Required headers | <header: value source> – set by the collection pre-request script |
| Request naming | `<case ID> <short title>`; read-back: `<case ID> read-back` |

## 1. Folders and run order

| Order | Folder | Purpose | Cases | Changes shared state | Reset |
| ---: | --- | --- | --- | --- | --- |
| 1 | Setup | Log in, create test data | – | | |

## 2. Variables

| Variable | Scope (environment / collection / data / local) | Set by | Used by |
| --- | --- | --- | --- |
| `baseUrl` | environment | environment file | every request |

## 3. Collection-level scripts

```javascript
// pre-request: header every request must carry, and a console line that shows it
pm.request.headers.upsert({ key: '<Header>', value: pm.variables.get('<variable>') });
console.log('<Header>:', pm.request.headers.get('<Header>'),
            '->', pm.request.method, pm.variables.replaceIn(pm.request.url.toString()));
```

## 4. Test accounts and test data

| Account / data | Source (system documentation) | Used by | Changed by | Restored by |
| --- | --- | --- | --- | --- |

## 5. Data-driven folders

| Folder | Data file | Columns | Cases (one row each) |
| --- | --- | --- | --- |

## 6. Assertion pattern

| Check | How | When |
| --- | --- | --- |
| Status | `pm.response.to.have.status(<code>)` or a class check for a decided `4xx` | every case |
| Body values | `pm.expect(json.<field>).to.eql(<value from the case>)` | the case names them |
| Schema | `pm.response.to.have.jsonSchema(<schema from the specification>)` | documented responses only |
| Headers | `pm.response.to.have.header('<name>')` | the specification states them |
| Read-back | a following request `<case ID> read-back` | state-changing cases |
| No internal detail | the error body does not contain a stack trace | error cases |
