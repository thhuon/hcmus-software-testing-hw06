# Sub-agent run – pool B, contract fixes: apply the confirmed fixes of the OpenAPI audit

Brief: [02_openapi-fix_brief.md](02_openapi-fix_brief.md). Model: claude-opus-5-5. Started 16:43 08/12/2026, finished 16:44 08/12/2026 (from the sub-agent transcript).
Written by `extract_subagent_run.py`: the commands and the report are copied from the transcript, not retyped.

## Tool calls of the sub-agent

1. `Bash: grep -n "^#" skills/api-test-design/SKILL.md | head -50; grep -n "^#" spec/openapi_audit.md; wc -l spec/eshop-openapi.yaml`
2. `Bash: sed -n 71,84p skills/api-test-design/SKILL.md; echo ======; sed -n 84,156p spec/openapi_audit.md`
3. `Read: /home/hg/source/software-testing/week06/spec/eshop-openapi.yaml`
4. `Bash: mkdir -p /tmp/claude-1000/s/535116457231/scratchpad && cd /home/hg/source/software-testing/week06 && cp spec/eshop-openapi.yaml /tmp/claude-1000/s/535116457231/scratchpad/before.yaml && cat > /tmp/cla`
5. `Edit: /home/hg/source/software-testing/week06/spec/eshop-openapi.yaml`
6. `Edit: /home/hg/source/software-testing/week06/spec/eshop-openapi.yaml`
7. `Edit: /home/hg/source/software-testing/week06/spec/eshop-openapi.yaml`
8. `Edit: /home/hg/source/software-testing/week06/spec/eshop-openapi.yaml`
9. `Edit: /home/hg/source/software-testing/week06/spec/eshop-openapi.yaml`
10. `Edit: /home/hg/source/software-testing/week06/spec/eshop-openapi.yaml`
11. `Edit: /home/hg/source/software-testing/week06/spec/eshop-openapi.yaml`
12. `Bash: python3 /tmp/claude-1000/s/535116457231/scratchpad/check.py spec/eshop-openapi.yaml; echo ---; git diff --stat spec/eshop-openapi.yaml; echo ---; git diff -U0 spec/eshop-openapi.yaml | grep '^@@'`
13. `Bash: grep -n -E "operationId: (checkout|getCart|addToCart|listMyOrders|getOrder)|^  /api/(orders|cart)|LoginRequest:|CheckoutRequest:|CartItem:|x-risk: \"SEC-04|cart-line|minimum 1 from|Error body not|'401`

## Final report (verbatim)

---

## 1. Files opened

- `skills/api-test-design/SKILL.md`: only the "Contract (optional)" section (l. 71–84). I also listed its headings with grep to find the section.
- `spec/openapi_audit.md`: only §4 (l. 84–156). I also listed its headings with grep. I did not edit it.
- `spec/eshop-openapi.yaml`: read in full, then edited.
- `eshop-sut/README.md`: only l. 167 and l. 183, to check the line numbers row 20 cites. l. 167 is the FR-11 display list "Mã đơn, Ngày đặt, Tổng tiền, Trạng thái hiện tại". l. 183 is FR-13, which names `total_amount` and `status`. Both match the citation.
- My own scratch files: `/tmp/claude-1000/s/535116457231/scratchpad/check.py` (the check script) and `/tmp/claude-1000/s/535116457231/scratchpad/before.yaml` (a copy of the file before the change).

Nothing else was opened. I did not commit.

## 2. Rows of §4.1 with a `Proposed:` Fix (line numbers are after the change)

- Row 2: applied. In the checkout `x-spec-gap`, item 4 is replaced with the Fix's wording, and the address-fallback and failed-checkout items are added (l. 114–116).
- Row 5: applied. `x-risk` added to `CheckoutRequest.shipping_address`, text as in the Fix (l. 503).
- Row 7: applied. The error-body `x-spec-gap` is added to the checkout `'401'` (l. 137).
- Row 9 (decision 1): applied. In `GET /api/cart`, `'200'` became `'2XX'`; its `content` (array of `CartItem`) and both `x-assumption`s are deleted; the Fix's `x-spec-gap` is added (l. 328–330).
- Row 10: applied. A `'401'` is added under `get` (l. 331–334) and under `post` (l. 357–360) of `/api/cart`, each with `x-source: "[API] §4; SEC-02"` and `x-assumption: "Status 401 from [SLIDE] p. 24."`. The Fix gives it in flow style `{ … }`; I wrote it in the file's block style with the same content.
- Row 14: applied. The `id` sentence is appended to the `CartItem` `x-spec-gap` (l. 521).
- Row 15: applied. The `x-source` line under `CartItem.quantity` is replaced by the Fix's `x-assumption` (l. 519).
- Row 17: applied. In `LoginRequest`, `x-source` is now `"[API] §1.2; [SRS] FR-02"` and the Fix's `x-assumption` is added (l. 480–481). `required: [email, password]` is unchanged.
- Row 20 (decision 3): applied. New path `/api/orders/my-orders`, `get`, `operationId: listMyOrders`, tag Support (l. 362–377). It has `x-source`, `security: bearerAuth`, a `'2XX'` with the Fix's `x-spec-gap` and the decision-3 `x-assumption`, and a `'401'` with its `x-assumption`.
- Row 21 (decision 3): applied. New path `/api/orders/{id}`, `get`, `operationId: getOrder`, tag Support (l. 379–401). It has a path parameter `id` (integer, required) with `x-assumption: "integer; [API] examples use numeric ids"`, plus `x-source` and `security: bearerAuth`. The `'2XX'` has the Fix's `x-spec-gap` and row 20's `x-assumption` (decision 3). The `'401'` has `x-assumption: "[SLIDE] p. 24"`, worded exactly as in the Fix.
- Row 22: applied. The coupon item is added to the checkout `x-spec-gap` (l. 117).

Rows whose Fix is `–` were not touched: 1, 3, 4, 6, 8, 11, 12, 13, 16, 18, 19.

The Fix cells of rows 20 and 21 do not give everything OpenAPI needs for an operation. I added only these:
- a `description` on each new response, which OpenAPI requires:
  - `"The user's own orders ([SRS] FR-11)"`
  - `"The order ([SRS] FR-11)"`
  - `"Missing or invalid token"`
- a short `summary` on each new operation, in the file's style;
- the `operationId`s `listMyOrders` and `getOrder` that you suggested.

## 3. Structural check

Command, the same before and after the change:
```
python3 /tmp/claude-1000/s/535116457231/scratchpad/check.py spec/eshop-openapi.yaml
```
The script loads the file with `yaml.safe_load`, follows every `$ref` through the loaded document, counts the `operationId`s and finds duplicates, and counts the paths and operations.

Before the change:
```
parses: OK
$refs: 21 total, 0 unresolved []
operationIds: 12 distinct, duplicates [], missing []
paths: 8, operations: 12
```

After the change:
```
parses: OK
$refs: 20 total, 0 unresolved []
operationIds: 14 distinct, duplicates [], missing []
paths: 10, operations: 14
```
There is one `$ref` fewer because row 9 deleted the `CartItem` array from the `GET /api/cart` response.

`git diff --stat spec/eshop-openapi.yaml`:
```
 spec/eshop-openapi.yaml | 74 ++++++++++++++++++++++++++++++++++++++++---------
 1 file changed, 61 insertions(+), 13 deletions(-)
```

Hunks (`git diff -U0`), each mapped to its pool B element:
- `@@ -114 +114,4 @@`: checkout `x-spec-gap` (rows 2, 22)
- `@@ -133,0 +137 @@`: checkout `'401'` (row 7)
- `@@ -324 +328 @@` and `@@ -326,8 +330,5 @@`: `GET /api/cart` responses (rows 9, 10)
- `@@ -355,0 +357,45 @@`: `POST /api/cart` `'401'` and the two new order paths (rows 10, 20, 21)
- `@@ -434 +480,2 @@`: `LoginRequest` (row 17)
- `@@ -455,0 +503 @@`: `CheckoutRequest.shipping_address` (row 5)
- `@@ -471 +519 @@`: `CartItem.quantity` (row 15)
- `@@ -473 +521 @@`: `CartItem` `x-spec-gap` (row 14)

Every hunk is a pool B element. Nothing of pool A, pool C or `info` changed.

## 4. Blocked and not verified

- No `[BLOCKED]` items.
- Not verified: whether the file is valid OpenAPI 3.0 – I had no OpenAPI validator, and you asked only for the `yaml.safe_load` check above. YAML parsing, `$ref` resolution and `operationId` uniqueness passed.
- Not verified: the section numbers the Fix cells cite in [API] (§4.1–4.5, §2.2, §3.2) – I copied them as written. Of the cited line numbers, I checked only [SRS] l. 167 and l. 183.

## Orchestrator review (orchestration-rules §7)

Written by the orchestrator after the run, not by the sub-agent.

| Item | Finding | Evidence | Action |
| --- | --- | --- | --- |
| Scope | Only `spec/eshop-openapi.yaml` changed; every hunk is a pool B element (checkout, cart, the two new order paths, `LoginRequest`, `CheckoutRequest`, `CartItem`); nothing of pool A, pool C or `info` | `git diff spec/eshop-openapi.yaml` (9 hunks) | None |
| Access | Only permitted files opened: SKILL.md l. 71–84, `spec/openapi_audit.md` l. 84–156, the YAML. The report says [SRS] l. 167 and l. 183 were checked; the first lines of the tool calls do not show it (it may sit in a later line of call 12 or 13) | Tool calls 1–13 | None (allowed file either way) |
| Structural check | Re-run by the orchestrator with its own script: parses, 20 `$ref`, 0 unresolved, 14 `operationId`s, no duplicates, 10 paths – same as the report | Orchestrator's Python check | None |
| Content | Each hunk matches the Fix cell of its row (2, 5, 7, 9, 10, 14, 15, 17, 20, 21, 22) and decisions 1 and 3 of §4.4; the only additions beyond the cells are the required `description`s, `summary`s and the two `operationId`s, as the report says | Diff vs `spec/openapi_audit.md` §4.1 | None |
