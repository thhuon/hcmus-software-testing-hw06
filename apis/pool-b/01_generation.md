# Pool B – FR-08 Checkout: AI-generated test cases

<!-- Generate step of api-test-design. One sub-step per prompt, one commit per sub-step, saved as generated.
     The AI gets the test basis only. The audit never edits this file.
     Case tables use the fixed case format of the skill (SKILL.md › Case format). -->

| Item | Value |
| --- | --- |
| Endpoint(s) | `POST /api/checkout` ([API] §4.3). Support for setup and read-back: `POST /api/login` ([API] §1.2), `GET /api/cart`, `POST /api/cart` ([API] §4.1–4.2), `GET /api/orders/my-orders`, `GET /api/orders/:id` ([API] §4.4–4.5) |
| Test basis given to the AI | [API] `eshop-sut/api_specification.md` §1.2, §4 (header note), §4.1–4.5; [SRS] `eshop-sut/README.md` §1 (seed accounts), FR-07 (cart), FR-08, FR-09 (coupon at checkout), FR-10 (initial state `pending`), FR-11 (own orders), SEC-01–SEC-07; source-of-truth rules in `CLAUDE.md` › Source of truth; the student's decisions on the open questions |
| Not given to the AI | Backend code (`eshop-sut/backend/`), `code-facts.md`, earlier bug reports (HW02–HW05 issues), `spec/eshop-openapi.yaml` and its audit |
| AI tool | Claude Code (claude-opus-5-5): orchestrator + one sub-agent per sub-step or batch; briefs and outputs in `agent-runs/` |
| Cases generated | 0 (target: ≥ 35, brief §6.1) |
| Open markers | `[BLOCKED]` 0 · `[NEEDS_CONFIRMATION]` 0 · `[ASSUMPTION]` 0 |

## 1. Model and domain partitions

### 1.1 Input and output model

<!-- Sub-step 1. No cases. Reviewed by the human before 1.2. -->

| Endpoint | Input | Where (path / query / header / body / state) | Type and rules | Source |
| --- | --- | --- | --- | --- |

| Endpoint | Documented response | Status | Body | Source |
| --- | --- | --- | --- | --- |

| Endpoint | State read or changed | Side effect to read back | Read-back request |
| --- | --- | --- | --- |

| Endpoint | Auth transport (header, scheme) | Sample malformed / forged token | How an expired token is obtained | Source / marker |
| --- | --- | --- | --- | --- |

UI-only rules (not testable through the API):

Open questions (each with its marker):

### 1.2 Equivalence classes and boundaries

<!-- Sub-step 2. No cases. Reviewed by the human before 1.3. -->

| Input | Class | Valid? | Representative | Source |
| --- | --- | --- | --- | --- |

### 1.3 Domain cases

<!-- Sub-step 3, one batch per prompt (at most 5 inputs or 15 cases per batch). Copy the batch block for each batch. -->

#### 1.3.a <endpoint> – <inputs of this batch>

| ID | Endpoint | Category | Technique | Target | Preconditions | Auth | Request data | Expected status | Expected assertions | Source | Flag |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |

| Class or item from §1.2 | Case IDs |
| --- | --- |

## 2. State transitions

| From | Event (call) | Guard | To | Source |
| --- | --- | --- | --- | --- |

| ID | Endpoint | Category | Technique | Target | Preconditions | Auth | Request data | Expected status | Expected assertions | Source | Flag |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |

## 3. Security

| ID | Endpoint | Category | Technique | Target | Preconditions | Auth | Request data | Expected status | Expected assertions | Source | Flag |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |

## 4. Schema and error responses

| ID | Endpoint | Category | Technique | Target | Preconditions | Auth | Request data | Expected status | Expected assertions | Source | Flag |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |

## 5. Coverage

### 5.1 Checklist per endpoint

Every endpoint × every checklist item of the skill: case IDs, `N/A – <reason and source>`, or a marker.

| Endpoint | Category | Checklist item | Cases | Not applicable / marker |
| --- | --- | --- | --- | --- |

### 5.2 Model coverage

| Input / rule / transition / requirement | Cases |
| --- | --- |

Total: 0 cases (target: ≥ 35, brief §6.1).
