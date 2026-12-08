# Review rubric – API test design

The shared rules (scoring, gate, output, process criteria) are in [../review-rubric-shared.md](../review-rubric-shared.md).

Sources: [SPEC], [REQ], [PROJECT], [ISTQB-FL], [OWASP-API], [RFC9110], [OAS].

## Contract (optional)

| # | M/S | Criterion | How to check |
| --- | --- | --- | --- |
| 1 | M | Every element is traced | Each operation, response and schema has `x-source`, `x-assumption` (with a reason) or `x-spec-gap` |
| 2 | M | No gap is filled from the code or from observed responses | Every schema field and status traces to [SPEC] / [REQ], or is marked as an assumption |
| 3 | M | The file is structurally valid | It parses, every `$ref` resolves, `operationId`s are unique. A linter run is noted, or the reason it did not run |
| 4 | M | Every element has an audit row | Contract audit: label, reason, fix commit. Labels are `(proposed)` until the human confirms |
| 5 | S | Only the endpoints the tests need | Endpoints under test plus setup and read-back endpoints; no test-harness headers |

## Generate: input and output model

| # | M/S | Criterion | How to check |
| --- | --- | --- | --- |
| 6 | M | Only the project's test basis was given to the AI | The generation file header lists the files. No code, old bug reports or unaudited AI files |
| 7 | M | Every input of every endpoint is in the model | Path, query, headers, auth, body fields, state inputs. Each rule has a source |
| 8 | M | The auth transport is stated per endpoint | Header and scheme with a source, or `[ASSUMPTION]`; sample malformed / forged tokens; how an expired token is obtained, or `[NEEDS_CONFIRMATION]` |
| 9 | M | UI-only rules and spec gaps are named | Listed in the model's open questions with markers, not turned into API cases |
| 10 | M | No cases in this sub-step; the human reviewed the model before the next one | Generation file §1.1 only; review recorded before the commit of §1.2 |

## Generate: equivalence classes and boundaries

| # | M/S | Criterion | How to check |
| --- | --- | --- | --- |
| 11 | M | Every input has a class table | Columns input, class, valid?, representative, source |
| 12 | M | Boundaries only where the test basis states a limit, by type | Every boundary value cites its source; no invented limits; string limits are tested on length (min−1 / min / max / max+1), with the length unit stated or marked |
| 13 | M | No cases in this sub-step; the human reviewed the class table before any case | Generation file §1.2 only |

## Generate: domain cases

| # | M/S | Criterion | How to check |
| --- | --- | --- | --- |
| 14 | M | One case per invalid class, single fault | Each negative case has exactly one invalid input |
| 15 | M | Batches stay within the limit and each has its check table | At most 5 inputs or 15 cases per batch (or the project's limit); every class of the batch points to a case |

## Generate: state transitions

| # | M/S | Criterion | How to check |
| --- | --- | --- | --- |
| 16 | M | The state table is sourced and has invalid transitions | Columns from, event, guard, to, source; refused calls and final states included |
| 17 | M | Each transition case has a precondition and a read-back | The case says how the object reaches its state and how the new state is read |
| 18 | S | Only transitions this API exposes | No transitions of other features' endpoints |

## Generate: security

| # | M/S | Criterion | How to check |
| --- | --- | --- | --- |
| 19 | M | Auth matrix per protected endpoint | No / malformed / expired or forged / wrong-role / right-role token |
| 20 | M | Object-, property- and function-level cases where the endpoint takes them | BOLA / IDOR, mass assignment, data exposure, admin function |
| 21 | M | Every security case cites a requirement ID | The project's security requirement ID or the protected requirement; OWASP code as a class only |

## Generate: schema and error responses

| # | M/S | Criterion | How to check |
| --- | --- | --- | --- |
| 22 | M | Schema cases only for documented responses | An undocumented response has one spec-gap case, no invented shape |
| 23 | M | Every case follows the fixed case format | 12 columns in order; Endpoint copied from the specification; Category, Technique and Auth from their lists; Expected status a code or class only; each assertion in one of the forms |
| 24 | M | Every expected result is sourced and not status-only | Status + body checks (+ read-back for state changes), each with a source or `Spec gap` |
| 25 | M | The coverage checklist is complete for every endpoint | Every endpoint × checklist item has case IDs, `N/A` with reason and source, or a marker; no case written only to fill a cell |
| 26 | M | The model coverage is complete | Every model row has a case or a reason; count against the project's target |

## Audit

| # | M/S | Criterion | How to check |
| --- | --- | --- | --- |
| 27 | M | Every AI case has one row | IDs of the audit file = IDs of the generation file |
| 28 | M | Each label has a sourced reason | Reason cites [SPEC] / [REQ] / requirement ID / standard |
| 29 | M | INVALID and INCOMPLETE cases have a correction or `Dropped: <reason>` | `Field: value` pairs with known field names; the workbook script runs without error |
| 30 | M | The generation file is unchanged after each part's commit (the header excepted) | For every committed sub-step or batch, `git log -p -- <generation file>` shows no later edit of that part; later changes are audit corrections |
| 31 | M | Spec gaps have the human's decision | Gap table: decision and reason, or still `(proposed)` and listed under Decisions needed |
| 32 | S | The checklist was applied | Reply names which checklist items were found |

## Extend

| # | M/S | Criterion | How to check |
| --- | --- | --- | --- |
| 33 | M | At least the project's number of added cases | Count in the extension file |
| 34 | M | The cases and "why" are the human's | "Why the AI missed it" given by the human; agent hints marked as hints |
| 35 | S | Focused where the project asks | Technique column against the project's focus |

## Test case workbook

| # | M/S | Criterion | How to check |
| --- | --- | --- | --- |
| 36 | M | Built by the script from the committed Markdown | The script ran without error; no hand edits |
| 37 | M | The printed counts match the report's test summary | Same numbers in the README / report |

## Self-verification checklist (every case, before the human reviews)

The agent goes through it after `check_cases.py` shows 0 errors. A case passes only when every row holds.

| # | Check | Fails when |
| --- | --- | --- |
| 1 | Precondition | The state or test data needed is not named, or shared data the case changes is not named |
| 2 | Input | Request data is not concrete enough to send as written: a placeholder with no rule for filling it, or "some invalid value" |
| 3 | Expected status | The code has no source and no marker, or 401 and 403 are swapped |
| 4 | Expected assertions | Only a status, or a check that cannot fail (`body exists`), or no read-back after a state change |
| 5 | One fault | A negative case has more than one invalid input |
| 6 | Matches the specification | A field name, type or response shape differs from the endpoint's section of the specification |
| 7 | Not a meaningless duplicate | Another case has the same equivalence class and the same expected result |
| 8 | Category and technique | They do not match what the case does |
| 9 | Source | The citation does not support the expected value when the cited place is opened |
| 10 | Marker | A value rests on an inference but carries no `[ASSUMPTION]`, `[NEEDS_CONFIRMATION]` or `[BLOCKED]` |

## Self-verification of the step

| # | M/S | Criterion | How to check |
| --- | --- | --- | --- |
| 38 | M | The self-verification ran before the commit and the review request, and its output is real | The log file `checks/…` exists and is committed with the step. The reply's "Self-verification (raw output)" section pastes its "Cases checked" line, Errors and Warnings tables verbatim, with the same numbers and exit code as the file. Every warning is fixed or explained; the reading checklist is done. No log, no score |
| 39 | M | The header of the generation file is current | Its case count and open-marker counts equal the file and the audit file's decisions after every sub-step and decision |
