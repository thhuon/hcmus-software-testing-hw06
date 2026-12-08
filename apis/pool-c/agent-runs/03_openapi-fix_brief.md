# Sub-agent brief – pool C, contract fixes: apply the confirmed fixes of the OpenAPI audit

Sent by the orchestrator (Claude Code, claude-opus-5-5) on 08/12/2026 to a fresh general-purpose sub-agent. Verbatim below.

---

You are a sub-agent. Do exactly one task: apply the **confirmed fixes of the pool C audit** to the OpenAPI file `spec/eshop-openapi.yaml`, and check that the file is still structurally valid.

Working directory: `/home/hg/source/software-testing/week06`. While you work, no other agent edits `spec/eshop-openapi.yaml`. Another sub-agent works on `apis/pool-b/`: never write there, nor to `apis/pool-a/`, `apis/pool-c/` or any other file than the OpenAPI file.

## Read these files, and nothing else

1. `skills/api-test-design/SKILL.md`, section "Contract (optional)" only.
2. `spec/openapi_audit.md`, read-only: §5 only (§5.1 the rows and their Fix cells, §5.4 the student's decisions). The decisions are binding.
3. `spec/eshop-openapi.yaml`: the file you change. The pool B fixes were applied to it in an earlier commit; the line numbers in §5.1 may have moved, so find each element by its path and name.
4. Only to check a line number a fix cites: `eshop-sut/api_specification.md` ([API]) and `eshop-sut/README.md` ([SRS]).

**Do not open or search** anything else: not `eshop-sut/backend/` or any code, not `code-facts.md`, not `bugs/`, not `apis/`, not other weeks' folders, not the web. Do not run the system or send any request.

## What to change

- Apply the Fix cell of every row of `spec/openapi_audit.md` §5.1 whose Fix starts with `Proposed:`, as written there, with the student's decisions of §5.4:
  - decision 1: the three support `GET`s (`GET /api/products`, `GET /api/products/{id}`, `GET /api/categories`) get `'2XX'` + `x-spec-gap`, and their assumed `200` body schema and `x-assumption` are removed (row 25). The `404` of `GET /api/products/{id}` stays (row 23 adds its error-body gap);
  - decision 3: `PUT /api/products/{id}` gets its own body `ProductUpdateInput`, with no required list (rows 9, 10);
  - decision 6: the `x-required-role` line is added once to the extension list of `info.description` (row 12). This is the only change allowed outside the pool C elements.
- Rows whose Fix is `–` are not changed.
- Change **only pool C elements**: `/api/products`, `/api/products/{id}`, `/api/categories`, `ProductId`, `ProductInput`, `Product`, `Category`, the new `ProductUpdateInput`, plus the one line of `info.description` above. Do not touch the pool A elements (forgot / reset password, `Email`, `StrongPassword`, `Otp`) or the pool B elements (checkout, cart, orders, login, `CartItem`, `CheckoutRequest`, `LoginRequest`, `LoginResponse`, `bearerAuth`). Row 13 of §5.1 asks for an `x-spec-gap` on the three FR-15 operations: write it there, not on the login operation.
- If removing a schema leaves it unused (for example `Category` once `GET /api/categories` has no body), keep it and report it; do not delete a schema the Fix cells do not name.
- Keep the file's style: 2-space indent, the existing extensions (`x-source`, `x-assumption`, `x-spec-gap`, `x-risk`), quoted strings where the file quotes them.
- Never fill a gap from code or observed responses. Add nothing the Fix cells and decisions do not ask for. If a Fix cell cannot be applied as written (ambiguous, or it would break the YAML), do not guess: leave it and report it as `[BLOCKED] <row> – <why>`.

## Check after the change

Run a structural check with Python (`yaml.safe_load`) and report its output verbatim:

- the file parses;
- every `$ref` resolves;
- every `operationId` is unique;
- the count of paths, operations and schemas before and after, and the schemas no `$ref` points to.

Then print `git diff --stat spec/eshop-openapi.yaml` and confirm every changed hunk belongs to a pool C element or to the one `info.description` line.

Do not commit. Do not edit `spec/openapi_audit.md`.

## What to return (your final message)

1. The list of files you opened.
2. One line per row of §5.1 with a Fix: row number, applied / not applied, the YAML lines it changed.
3. The structural check: the command and its output, verbatim; the `git diff --stat` output.
4. Every `[BLOCKED]` item, and anything you could not check: `Not verified: <what> – <why>`.
