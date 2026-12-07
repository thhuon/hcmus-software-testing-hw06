# Knowledge sources of the skills

Order of authority:

1. The project's instructions.
2. The system's specification and requirements, which are the test basis.
3. The testing reference the project names.
4. Public standards and tool documentation.
5. The system's own code.

The code explains behaviour. It never replaces the specification as the expected result. A value that no source gives is written as an **assumption** with its reason, or as a **spec gap** for the human to decide.

| Code | Source | Content used | Used by |
| --- | --- | --- | --- |
| [PROJECT] | The project's instructions: `CLAUDE.md`, the task description, the README | Targets (cases per API, added cases), required techniques, file layout, ID scheme, deliverables, evidence the tester must produce personally, commit and logging rules | all |
| [SPEC] | The system's API specification (path in `CLAUDE.md`) | Endpoints, parameters, request bodies, documented responses | api-test-design, api-test-automation |
| [REQ] | The system's requirements and security requirements (path in `CLAUDE.md`) | Business rules, states and their transitions, security requirements by ID | api-test-design, api-test-automation, automation-bug-reporting |
| [REF] | The API-testing reference the project names, such as a lecture or a book. The project's `CLAUDE.md` maps each topic to a page | What an API test asserts on: status, body values, schema, headers, side effects. Read back state-changing calls. Assert more than the status. Write one negative case per failure mode. An AI-generated suite is a draft to review. Failure triage | api-test-design, api-test-automation |
| [ISTQB-FL] | ISTQB, *Certified Tester Foundation Level* syllabus v4.0 (2023), §4.2 black-box test techniques: <https://www.istqb.org/certifications/certified-tester-foundation-level-ctfl-v4-0/> | §4.2.1 equivalence partitioning. §4.2.2 boundary value analysis (2-value and 3-value). §4.2.4 state transition testing: states, events, guards, valid and invalid transitions | api-test-design |
| [OWASP-API] | OWASP, *API Security Top 10 – 2023*: <https://owasp.org/API-Security/editions/2023/en/0x11-t10/> | API1 Broken Object Level Authorization, API2 Broken Authentication, API3 Broken Object Property Level Authorization, API4 Unrestricted Resource Consumption, API5 Broken Function Level Authorization, API6 Unrestricted Access to Sensitive Business Flows, API7 Server Side Request Forgery, API8 Security Misconfiguration, API9 Improper Inventory Management, API10 Unsafe Consumption of APIs. Used to classify security cases, not as a list every API must cover | api-test-design |
| [RFC9110] | IETF RFC 9110, *HTTP Semantics*: <https://www.rfc-editor.org/rfc/rfc9110> | §15 status code classes. §15.5.1 400, §15.5.2 401 (no valid credentials), §15.5.4 403 (understood, refused), §15.5.5 404, §15.5.10 409, §15.5.21 422. §9.2.2 idempotent methods | api-test-design |
| [OAS] | OpenAPI Specification 3.0.3: <https://spec.openapis.org/oas/v3.0.3> | Responses Object (status codes and ranges such as `2XX`), Schema Object, `x-` specification extensions | api-test-design |
| [POSTMAN] | Postman Learning Center: <https://learning.postman.com/docs/> | Collections and folders. Variable scopes (global, collection, environment, data, local). Pre-request and post-response scripts (`pm.test`, `pm.expect`, `pm.response`, `pm.sendRequest`, `pm.request.headers.upsert`, `pm.variables.replaceIn`, `pm.response.to.have.jsonSchema`). Collection Runner with a CSV or JSON data file. Postman Console. Workspaces, monitors, mock servers | api-test-automation |
| [NEWMAN] | Newman README: <https://github.com/postmanlabs/newman>. htmlextra reporter: <https://github.com/DannyDainton/newman-reporter-htmlextra> | `newman run` with `-e` environment, `-d` iteration data, `--folder` (repeatable), `--env-var`. Reporters `cli`, `json`, `junit`, `htmlextra` and their `--reporter-<name>-export` paths. Non-zero exit code when an assertion fails. Check the installed version with `newman run --help` | api-test-automation |
| [GHA] | GitHub Actions documentation: <https://docs.github.com/actions> | Workflow syntax (`on`, `jobs`, `steps`, `if`, `continue-on-error`). `actions/checkout` (`repository`, `ref`, `path`), `actions/setup-node`, `actions/upload-artifact` | api-test-automation |
| [CODE] | The system under test's source code (paths in `CLAUDE.md`) | Read only from the audit step on: how to reach a state, the cause of a failure. Never the expected result | api-test-design, api-test-automation |
| [TRACKER] | The project's issue tracker conventions | Title, labels, template, rules for already-reported defects | automation-bug-reporting |

## Source of truth by kind of fact

Each kind of fact has exactly one place it may come from. A fact that this place does not give gets a marker ([shared-rules.md](shared-rules.md) §1); it is never taken from another place.

| Kind of fact | Source of truth | If the source does not give it |
| --- | --- | --- |
| Endpoint (method and path) | [SPEC] | No case. `[BLOCKED]` |
| Request field names, types, example bodies | [SPEC], the endpoint's section | `[NEEDS_CONFIRMATION]`. A case that sends an unknown field on purpose (mass assignment) says so in its Target |
| Success status | [SPEC] | `2xx` + `[NEEDS_CONFIRMATION]` |
| Error status | [SPEC] or [REQ] | The source the project names for exact codes, marked `[ASSUMPTION]`. If the project names none: `4xx` + `[NEEDS_CONFIRMATION]` |
| Response shape | [SPEC] | `[NEEDS_CONFIRMATION] response shape not specified` |
| Business rules, validation rules, states and transitions | [REQ] | `[NEEDS_CONFIRMATION]` |
| Security rules | [REQ], the security requirement list | `[NEEDS_CONFIRMATION]` |
| Test accounts and seed data | The system's documentation, as named in the project | Never invented. `[BLOCKED]` |
| Test technique and what to assert on | [REF], [ISTQB-FL], [OWASP-API], [RFC9110] | Agent judgement, marked `[ASSUMPTION]` |
| Targets, deliverables, evidence rules | [PROJECT] | Ask the human |
| Tool behaviour | The tool's official documentation, and `--help` of the installed version | `Not verified` |

**Never a source of truth for an expected result:**

- the system's code;
- responses observed from the running system;
- any AI-written derivative of the specification (an OpenAPI conversion, a summary, a table). Such a file is a reading aid only: every fact in it is cited from [SPEC] or [REQ].

**Conflicts:**

- The project's task description beats the project's `CLAUDE.md`, because `CLAUDE.md` is derived from it.
- [SPEC] against [REQ] is always `[NEEDS_CONFIRMATION]`. Never pick one silently.

