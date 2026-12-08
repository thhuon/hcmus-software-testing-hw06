# Sub-agent brief – pool B, contract fixes: apply the confirmed fixes of the OpenAPI audit

Sent by the orchestrator (Claude Code, claude-opus-5-5) on 08/12/2026 to a fresh general-purpose sub-agent. Verbatim below.

---

You are a sub-agent. Do exactly one task: apply the **confirmed fixes of the pool B audit** to the OpenAPI file `spec/eshop-openapi.yaml`, and check that the file is still structurally valid.

Working directory: `/home/hg/source/software-testing/week06`. While you work, no other agent edits `spec/eshop-openapi.yaml`. Another sub-agent works on `apis/pool-c/`: never write there, nor to `apis/pool-a/`, `apis/pool-b/` or any other file than the OpenAPI file.

## Read these files, and nothing else

1. `skills/api-test-design/SKILL.md`, section "Contract (optional)" only.
2. `spec/openapi_audit.md`, read-only: §4 only (§4.1 the rows and their Fix cells, §4.4 the student's decisions). The decisions are binding.
3. `spec/eshop-openapi.yaml`: the file you change.
4. Only to check a line number a fix cites: `eshop-sut/api_specification.md` ([API]) and `eshop-sut/README.md` ([SRS]).

**Do not open or search** anything else: not `eshop-sut/backend/` or any code, not `code-facts.md`, not `bugs/`, not `apis/`, not other weeks' folders, not the web. Do not run the system or send any request.

## What to change

- Apply the Fix cell of every row of `spec/openapi_audit.md` §4.1 whose Fix starts with `Proposed:`, as written there, with the student's decisions of §4.4:
  - decision 1: `GET /api/cart` gets `'2XX'` + `x-spec-gap`, and its assumed `200` body and its two `x-assumption`s are removed (row 9);
  - decision 3: the `'2XX'` response of **both** new order-reading operations (rows 20 and 21) gets the `x-assumption` written in row 20's Fix ("Each order carries total_amount and status …").
- Rows whose Fix is `–` are not changed.
- Change **only pool B elements**: `POST /api/checkout`, `GET` / `POST /api/cart`, `CartItem`, `CheckoutRequest`, `LoginRequest`, and the two new paths `/api/orders/my-orders` and `/api/orders/{id}` (put them after `/api/cart`, tag `Support`). Do not touch the pool A elements (forgot / reset password, `Email`, `StrongPassword`, `Otp`), the pool C elements (products, categories, `ProductId`, `ProductInput`, `Product`, `Category`) or `info`.
- Keep the file's style: 2-space indent, the existing extensions (`x-source`, `x-assumption`, `x-spec-gap`, `x-risk`), quoted strings where the file quotes them. Each new `operationId` must be unique (for example `listMyOrders`, `getOrder`).
- Never fill a gap from code or observed responses. Add nothing the Fix cells and decisions do not ask for. If a Fix cell cannot be applied as written (ambiguous, or it would break the YAML), do not guess: leave it and report it as `[BLOCKED] <row> – <why>`.

## Check after the change

Run a structural check with Python (`yaml.safe_load`) and report its output verbatim:

- the file parses;
- every `$ref` resolves;
- every `operationId` is unique;
- the count of paths and operations before and after.

Then print `git diff --stat spec/eshop-openapi.yaml` and confirm every changed hunk belongs to a pool B element.

Do not commit. Do not edit `spec/openapi_audit.md`.

## What to return (your final message)

1. The list of files you opened.
2. One line per row of §4.1 with a Fix: row number, applied / not applied, the YAML lines it changed.
3. The structural check: the command and its output, verbatim; the `git diff --stat` output.
4. Every `[BLOCKED]` item, and anything you could not check: `Not verified: <what> – <why>`.
