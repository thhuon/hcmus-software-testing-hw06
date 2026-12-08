# AI-driven API test generator – pseudocode

Readable pseudocode of the generator described in [DESIGN.md](DESIGN.md). It is not a program: the steps are run by an orchestrator agent, one sub-agent per sub-step or batch, and the student at the pause points. Each step cites where its rule comes from:

- `SKILL` = `skills/api-test-design/SKILL.md`;
- `SHARED` = `skills/shared-rules.md`;
- `ORCH` = `orchestration-rules.md`;
- `PROJECT` = `CLAUDE.md`.

```text
CONSTANTS
    MAX_INPUTS_PER_BATCH = 5           # SKILL › Batches; PROJECT › Pipeline per API (student 08/12/2026)
    MAX_CASES_PER_BATCH  = 15          # same source
    MAX_FIX_ROUNDS       = 2           # SHARED §3 Loop limit; SKILL › Self-verification, order of work step 3
    MAX_REGENERATIONS    = 2           # SHARED §3; SKILL › Audit (regenerating cases)
    CASE_COLUMNS = [ID, Endpoint, Category, Technique, Target, Preconditions, Auth,
                    Request data, Expected status, Expected assertions, Source, Flag]
                                       # SKILL › Case format (fixed)


FUNCTION generate(api):
    # ---- Inputs: the test basis only -------------------------------------------------
    basis    ← [API] sections of api.endpoints and of the support endpoints
               + [SRS] api.requirements, seed accounts, SEC-01..SEC-07
               + decisions (PROJECT › Source of truth; answers in api.folder/02_audit.md §2)
                                       # SKILL › Core rules; PROJECT › System under test
    excluded ← backend code, code-facts.md, earlier bug reports, spec/eshop-openapi.yaml
                                       # never passed to any sub-agent of this function

    case_file ← copy of skills/api-test-design/templates/generation.md
                into api.folder/01_generation.md          # SKILL › Project context
    next_id   ← api.pool + "-001"                         # PROJECT › Test-case ID

    # ---- Sub-step 1: input and output model (no cases) -------------------------------
    run_step(api, "model", section "1.1", scope = every endpoint, first_id = none)
                                       # SKILL › Generate › Input and output model
    update_header(case_file)
    PAUSE for human: review the model, the scope and the open questions
                                       # PROJECT › Orchestration, pause points; ORCH §8 phase 2
    record the human's answers in 02_audit.md §2; add them to basis

    # ---- Sub-step 2: equivalence classes and boundaries (no cases) -------------------
    run_step(api, "classes", section "1.2", scope = every input of the reviewed model, first_id = none)
                                       # SKILL › Generate › Equivalence classes and boundaries
    update_header(case_file)
    PAUSE for human: review the class table
                                       # PROJECT › Orchestration, pause points; ORCH §8 phase 3
    record the human's answers in 02_audit.md §2; add them to basis

    # ---- Shared conventions for all case batches -------------------------------------
    orchestrator writes case_file § 0: accounts, test data, default valid body,
        status code per kind of rejection ([SLIDE] p. 24, each one an [ASSUMPTION]),
        category rules, assertion forms per kind of case;
        extended later when a batch shows a rule the batches must share
        (pool C § 0: "added 09/12/2026 after the same error in batches 1.3.a and 1.3.g")
                                       # SKILL › Core rules (header kept by the orchestrator);
                                       # PROJECT › Source of truth (decision 1); as in apis/pool-c/01_generation.md § 0

    # ---- Sub-steps 3–6: cases, batch by batch ---------------------------------------
    case_substeps ← [
        ("domain",   section "1.3", items = classes of §1.2 per endpoint),   # SKILL › Domain cases
        ("states",   section "2",   items = state table rows),               # SKILL › State transitions
        ("security", section "3",   items = auth matrix + OWASP kinds + SEC-xx), # SKILL › Security
        ("schema",   section "4",   items = documented responses + failure modes not yet covered)
                                                                             # SKILL › Schema and error responses
    ]
    FOR EACH (name, section, items) IN case_substeps:
        batches ← plan_batches(items)
        FOR EACH batch IN batches:
            is_last ← (name = "schema" AND batch is the last one)
            ids     ← run_step(api, name, batch.subsection, scope = batch,
                               first_id = next_id, partial = NOT is_last)
            next_id ← the ID after the last of ids              # IDs continue across batches
            update_header(case_file)
            IF any case in ids has a [BLOCKED] flag:
                PAUSE for human: decide the blocked items       # ORCH §8 phase 4
    # the last sub-step also writes §5 coverage: checklist per endpoint + model coverage
                                       # SKILL › Coverage checklist per endpoint

    PAUSE for human: review all cases and the open markers
                                       # PROJECT › Orchestration, pause points; ORCH §8 phase 4

    # ---- Outputs ---------------------------------------------------------------------
    build_test_cases_xlsx(all APIs with a case file) → test-cases/HW06_Test_Cases.xlsx
                                       # SKILL › Test case workbook; PROJECT › Pipeline per API
    RETURN case_file, api.folder/checks/*, api.folder/agent-runs/*, workbook


FUNCTION plan_batches(items):
    # SKILL › Batches; ORCH §3.2
    group items by endpoint, then by input (or transition, or security item)
    cut each group so that a batch has ≤ MAX_INPUTS_PER_BATCH inputs
        and an expected ≤ MAX_CASES_PER_BATCH cases
    a small endpoint stays one batch
    RETURN batches, named a, b, c … (subsections 1.3.a, 1.3.b …; 3.a, 3.b …)


FUNCTION run_step(api, name, section, scope, first_id, partial = true):
    # ---- Launch one sub-agent --------------------------------------------------------
    brief ← step rules (SKILL section of the step) + SHARED + case format + § 0 conventions
            + the committed sections it builds on + scope + first_id
            + "read only: basis files; write only: <section>"
                                       # ORCH §3.3
    save brief verbatim → api.folder/agent-runs/<NN>_<name>_brief.md
                                       # PROJECT › Orchestration, sub-agent logging (option A)
    sub_agent ← launch fresh agent with brief
    sub_agent writes <section> of case_file (working copy only, no commit)
                                       # SKILL › Self-verification, order of work step 1

    # ---- Self-check loop -------------------------------------------------------------
    IF the step writes cases:
        round ← 0
        LOOP:
            log ← check_cases.py api.folder --spec [API] --generated-only
                    [--partial IF partial] --ids <first>..<last> --out checks/<name>_<time>.md
                                       # SKILL › Self-verification, mechanical check
            reading_check(section)     # SKILL › Self-verification, reading check (review-rubric.md)
            IF log.errors = 0 AND reading check passed: EXIT LOOP
            IF round = MAX_FIX_ROUNDS:
                FOR EACH error still open: add "[BLOCKED] check: <error>" to that case's Flag
                log ← check_cases.py … again   # final log; blocked errors do not count
                EXIT LOOP
            fix the errors in the draft; a fix that needs a fact the basis does not give
                becomes a marker, never a guess        # SHARED §1
            round ← round + 1
        sub_agent reports: command, log path, exit code, verbatim tables
                                       # SKILL › Every reply has exactly this shape, item 4
    ELSE:
        sub_agent reports "no cases – not run"

    # ---- Orchestrator review (counts toward the same fix-round limit) -----------------
    record ← extract_subagent_run.py <transcript> --out agent-runs/<NN>_<name>_output.md
                                     --brief agent-runs/<NN>_<name>_brief.md
                                       # PROJECT › Orchestration, sub-agent logging
    orchestrator:
        re-run check_cases.py on the same IDs; compare with the sub-agent's numbers
        check the scope (only <section> changed) and the access (files opened, from record)
        open the cited source of every expected status, body check and business rule
        apply the reading checklist; look for duplicates and classes without a case
        record findings (Item | Finding | Evidence | Action)
                                       # ORCH §7
        fix in the draft or return to a sub-agent with the same scope, within MAX_FIX_ROUNDS;
        what is still open becomes a marker for the human           # ORCH §7.5, §4.2

    # ---- Commit and lock -------------------------------------------------------------
    commit <section> of case_file + its final check log, one commit
                                       # SKILL › Self-verification, order of work step 4
    mark <section> locked: later changes only as corrections in 02_audit.md
                                       # SKILL › Core rules; order of work step 5
    add the prompt_log.md entry and the AI-02 row, linking the brief and the record
                                       # PROJECT › Orchestration; Rules for this homework
    RETURN the case IDs written (none for the model and the class table)


FUNCTION update_header(case_file):
    # SKILL › Core rules (header): kept by the orchestrator, never by a sub-agent
    write the case count per section, the open markers ([BLOCKED], [NEEDS_CONFIRMATION],
        [ASSUMPTION]) and the target, each number naming the check log it comes from


FUNCTION regenerate(step, new_input):
    # SHARED §3 Loop limit; SKILL › Audit
    REQUIRE new_input is a human decision, a corrected rule or a source fact not used before
    REQUIRE regenerations of this step < MAX_REGENERATIONS
    run_step(...) again with new_input; report the open issues before and after
    IF the open issues did not go down OR the limit is reached:
        give the rest to the human as [NEEDS_CONFIRMATION], with what was tried


# ---- Human steps after the generator (named only; not part of generate) ---------------

FUNCTION audit(cases):
    # SKILL › Audit; PROJECT › Pipeline per API (02_audit.md)
    the student confirms a label VALID / INVALID / INCOMPLETE, a reason and a correction
    for every generated case, and decides every spec gap

FUNCTION extend(cases):
    # SKILL › Extend; PROJECT › Pipeline per API (03_extension.md)
    the student writes or picks the cases the AI missed and gives "why the AI missed it"
```
