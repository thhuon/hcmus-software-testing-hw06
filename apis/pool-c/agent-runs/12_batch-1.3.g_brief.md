# Sub-agent brief – pool C, Generate sub-step 3, batch 1.3.g

Sent by the orchestrator (Claude Code, claude-opus-5-5) on 09/12/2026 to a fresh general-purpose sub-agent. Verbatim below.

---

You are a sub-agent. Do exactly one task: write **one batch of domain test cases** (batch 1.3.g) for a REST API, into one subsection of one file, and check it with the project's script before you return.

Working directory: `/home/hg/source/software-testing/week06`. Another sub-agent works on another pool at the same time: write only to the subsection named below and to `apis/pool-c/checks/`.

## Read these files, and nothing else

1. `skills/shared-rules.md`, section 1 (facts and markers) and the last bullet of section 3 (fix rounds after a self-check).
2. `skills/api-test-design/SKILL.md`, these sections only: the bullets under "**Core rules:**", "Case format (fixed)", "Batches", "Domain cases", "Self-verification before review".
3. `skills/api-test-design/review-rubric.md`, section "Self-verification checklist (every case, before the human reviews)".
4. `skills/SOURCES.md`, section "Source of truth by kind of fact".
5. `apis/pool-c/01_generation.md`: section `## 0` (conventions shared by all batches: binding), `### 1.1` (model), `### 1.2` (class table: build only on it), and every `#### 1.3.x` batch already written (to continue the IDs and avoid duplicates).
6. `apis/pool-c/02_audit.md`, section `## 2. Spec gaps`: the student's decisions. Binding.
7. The test basis, only to check a citation: `eshop-sut/api_specification.md` ([API]) and `eshop-sut/README.md` ([SRS]).

`CLAUDE.md` is loaded for you automatically; use only its section "Source of truth (student 08/12/2026)". **Do not open or search** anything else: not `eshop-sut/backend/` or any code, not `code-facts.md`, not `spec/`, not `bugs/`, not other `apis/` folders, not other weeks' folders, not the web. Do not run the system or send any request to it.

## Scope of this batch

- Endpoint: `PUT /api/products/:id` and `DELETE /api/products/:id`.
- Classes of §1.2 to cover: **PUT, DELETE path `id`** (positive integer, ≤ 0, fractional, non-numeric) and **PUT, DELETE product with this `id`** (exists, never existed, deleted earlier), for **both** endpoints: one case per invalid class per endpoint. The valid "exists" class of PUT points to C-036; DELETE needs its own success case (the setup product is deleted and no longer found, `## 0` DELETE success). Every other input is valid: admin token and, for PUT, the default valid body of `## 0`.
- Status per `## 0`: malformed path ids `400` (with its marker, 404 the alternative), never existed / deleted `404`. A deleted id needs a setup that creates and deletes a product first; name both calls in Preconditions.
- Rejection read-backs per `## 0` (PUT: a setup product keeps its name; DELETE: the setup product is still found). For a never-existed or malformed id, where no product is touched, read back that a setup product created for the case is unchanged.
- First case ID: **C-071**; continue `C-NNN` without gaps. At most **15 cases** in this batch. If the classes need more, stop at 15 and list the classes left in your report.

## What to write

Write subsection `#### 1.3.g PUT and DELETE /api/products/:id – path id, product state` of `apis/pool-c/01_generation.md`, right after the last `#### 1.3.x` batch and before `## 2. State transitions`.
- Do not change any other part of the file: not the header, not `## 0`, not §1.1, §1.2, not the earlier batches.

The subsection has:
1. The case table, in the fixed case format: `ID | Endpoint | Category | Technique | Target | Preconditions | Auth | Request data | Expected status | Expected assertions | Source | Flag`.
2. The batch check table `Class or item from §1.2 | Case IDs`. Every class in this batch's scope gets one row. A valid class may share a case with other valid classes.

Rules:
- **One case per invalid class, every other input valid** (single fault). Several valid classes may share one case.
- **Accounts, test data, default body, status codes, Flags, Category, assertions:** exactly as `## 0` says, including the read-back Flag of decision §1.1 Q2 and the 1-character name rule (§1.2 Q4). Use no other code, account or password.
- **Every Source** holds at least one code in brackets and the decision it rests on, for example `[SRS] FR-15 l. 195; 02_audit.md §2 (§1.1 Q7)`.
- **Technique:** `Domain partition` (the path id has no stated boundary: §1.2, "Not classed").
- **Preconditions** name the setup calls (admin login, `GET /api/categories`, setup products) and the shared data the case changes (a new product).
- **Read-back paths:** keep the placeholder (`?search=<name>`, `?search=<setup name>`, `/api/products/:id`) with no space in the path, and say in Target what `<name>` is (a fix round of batch 1.3.a came from spaces in the path).
- **Request data:** in the fixed format. Keep placeholders such as `<category id>` and `<run id>` as written in `## 0`; write a 255- or 256-character name as the exact rule that builds it (prefix + padding character + total length), not as the full string.
- In English; no expected result that §0, §1.1, §1.2 and the decisions do not give. A missing fact becomes a marker (shared rules §1), never a guess.

## Self-verification (required, before you return)

1. Run:

   ```bash
   python3 skills/api-test-design/scripts/check_cases.py apis/pool-c --spec eshop-sut/api_specification.md --generated-only --partial --ids <first ID>..<last ID> --out apis/pool-c/checks/12_1.3.g_<YYYYMMDD-HHMM>.md
   ```

2. Fix every error in your subsection. Fix or justify every warning: an unknown field on purpose must say so in Target. Then go through the self-verification checklist for every case.
3. **At most two fix rounds,** each followed by a new run with a new `--out` file. An error still open after them: put `[BLOCKED] check: <the error>` in that case's Flag and run once more. Keep every log file.

Do not commit. Do not edit any other file (the log files under `apis/pool-c/checks/` excepted).

## What to return (your final message)

1. The files you opened.
2. The case IDs written (first..last) and the number of cases.
3. **Self-verification (raw output):** for each run, the command, the log file and the exit code. For the last run, paste verbatim its "Cases checked" line and its Errors, Blocked errors and Warnings tables. Under them, give the reason for each warning kept, and the checklist items that failed and how you fixed them.
4. Every marker you raised: marker, case ID, question.
5. Anything you could not check: `Not verified: <what> – <why>`.
