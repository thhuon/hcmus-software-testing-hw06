# <API name>: AI-generated test cases

<!-- Generate step of api-test-design. One sub-step per prompt, one commit per sub-step, saved as generated.
     The AI gets the test basis only. The audit never edits this file. -->

| Item | Value |
| --- | --- |
| Endpoint(s) | `<METHOD> <path>` |
| Test basis given to the AI | <specification sections, requirement IDs, security requirement IDs> |
| Not given to the AI | <code, earlier bug reports, unaudited AI-written files> |
| AI tool | <tool and model> |
| Cases generated | 0 (target: <project target>) |

Case table columns, the same in every section:

- **ID:** the project's scheme.
- **Technique:** domain partition, boundary value, state transition, security or schema.
- **Target:** the input, rule, transition or requirement.
- **Preconditions:** the state and test data, including any shared data the case changes.
- **Request:** the method, path, the headers that matter and the body.
- **Expected:** status, body checks and the read-back. Never a status alone.
- **Source:** [SPEC] / [REQ] / requirement ID, `assumption: <reason>`, or `Spec gap: <what>`.

## 1. Model and domain partitions

### 1.1 Input and output model

| Endpoint | Input | Where (path / query / header / body / state) | Type and rules | Source |
| --- | --- | --- | --- | --- |

| Endpoint | Documented response | Status | Body | Source |
| --- | --- | --- | --- | --- |

| Endpoint | State read or changed | Side effect to read back | Read-back request |
| --- | --- | --- | --- |

UI-only rules (not testable through the API):

Open questions (spec gaps, contradictions):

### 1.2 Equivalence classes and boundaries

| Input | Class | Valid? | Representative | Source |
| --- | --- | --- | --- | --- |

### 1.3 Cases

| ID | Technique | Target | Preconditions | Request | Expected | Source |
| --- | --- | --- | --- | --- | --- | --- |

## 2. State transitions

| From | Event (call) | Guard | To | Source |
| --- | --- | --- | --- | --- |

| ID | Technique | Target | Preconditions | Request | Expected | Source |
| --- | --- | --- | --- | --- | --- | --- |

## 3. Security

| ID | Technique | Target | Preconditions | Request | Expected | Source |
| --- | --- | --- | --- | --- | --- | --- |

## 4. Schema and error responses

| ID | Technique | Target | Preconditions | Request | Expected | Source |
| --- | --- | --- | --- | --- | --- | --- |

## 5. Coverage

| Input / rule / transition / requirement | Cases |
| --- | --- |

Total: 0 cases (target: <project target>).
