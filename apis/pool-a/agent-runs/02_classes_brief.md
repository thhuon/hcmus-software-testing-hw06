# Sub-agent brief – pool A, Generate sub-step 2: equivalence classes and boundaries

Sent by the orchestrator (Claude Code, claude-opus-5-5) on 08/12/2026 to a fresh general-purpose sub-agent. Verbatim below.

---

You are a sub-agent. Do exactly one task: write the **equivalence class and boundary table** of two REST API endpoints, into one section of one file. Write no test cases.

Working directory: `/home/hg/source/software-testing/week06`.

## Read these files, and nothing else

1. `skills/shared-rules.md`, section 1 only (facts and markers).
2. `skills/api-test-design/SKILL.md`, these sections only: the bullets under "**Core rules:**", and "Equivalence classes and boundaries" (with its "Boundaries by type" table).
3. `skills/SOURCES.md`, section "Source of truth by kind of fact".
4. `apis/pool-a/01_generation.md`: section `### 1.1 Input and output model` (the reviewed model: build only on it) and section `### 1.2` (where you write).
5. `apis/pool-a/02_audit.md`, section `## 2. Spec gaps`: the student's decisions on the model's open questions. They are binding.
6. The test basis, only to check a rule or a citation: `eshop-sut/api_specification.md` ([API]) and `eshop-sut/README.md` ([SRS]).

`CLAUDE.md` is loaded for you automatically; use only its section "Source of truth (student 08/12/2026)". **Do not open or search** anything else: not `eshop-sut/backend/` or any code, not `code-facts.md`, not `spec/`, not `bugs/`, not other `apis/` folders, not other weeks' folders, not the web. Do not run the system or send any request.

## Scope

- Endpoints under test: `POST /api/forgot-password` and `POST /api/reset-password`.
- Write classes for **every input of these two endpoints** in the §1.1 inputs table: the body fields and the state inputs (account exists, OTP issued for the e-mail, OTP already used, OTP age, the e-mail that requested the OTP).
- The support endpoints `POST /api/login` and `POST /api/register` are setup and read-back only: **no classes for them**. Say so in one line under the table.

## What to write

Fill **only** the table under `### 1.2 Equivalence classes and boundaries` of `apis/pool-a/01_generation.md` (columns `Input | Class | Valid? | Representative | Source`), plus at most two short lists under it:

- "Not classed" – inputs of §1.1 you give no class to, each with the reason;
- "Open questions" – anything you cannot decide from the sources and the student's decisions, each with its marker in the format of `skills/shared-rules.md` §1.

Do not change any other part of the file, the header included.

Rules:

1. **Classes come from the sources and the decisions only:**
   - FR-01 password rules ([SRS] FR-01 l. 34), the 6-digit OTP ([SRS] FR-03 l. 51, SEC-07 l. 284), OTP valid only for the e-mail that requested it ([SRS] FR-03 l. 60), OTP invalid after use ([SRS] SEC-07 l. 284);
   - the decisions in `02_audit.md` §2: the special-character list of FR-01 is exhaustive; no upper length boundary for `email` and `newPassword`; all body fields are required strings; a rejected reset does not consume the OTP; the OTP lifetime is not known.
2. **For each input, include where they apply:**
   - the presence and type classes: missing, `null`, wrong type (for example a number), empty string;
   - one invalid class per rule broken.
   Each invalid class breaks **one** rule only.
3. **Boundaries only where a source states a limit,** following the "Boundaries by type" table:
   - `newPassword` length minimum 8: boundary values 7 and 8 (2-value);
   - the OTP is "6 chữ số": length 5, 6 and 7 digits.
   - Do not invent other limits.
   - The length unit is characters. Write the multi-byte question as a marker only if a class needs it.
4. **Representative:**
   - one concrete value per class, which breaks only that class's rule;
   - e-mails of new test accounts use the reserved domain `example.com`;
   - an OTP value that must come from a call is written as "OTP returned by `POST /api/forgot-password` for <e-mail>".
5. **Valid?** is `Yes` or `No`. **Source** cites the rule's line (`[SRS] FR-01 l. 34`) or the decision (`02_audit.md` §2 Q9).
6. Write in English; quote Vietnamese text verbatim where the exact words matter. No test cases, no case IDs, no expected statuses. Do not commit. Do not edit any other file.

## What to return (your final message)

1. The list of files you opened.
2. The exact text you wrote into §1.2 (copy it in full).
3. Every marker you raised: marker, location, question.
4. Anything you could not check: `Not verified: <what> – <why>`.
