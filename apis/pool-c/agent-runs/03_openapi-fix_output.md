# Sub-agent run – pool C, contract fixes: apply the confirmed fixes of the OpenAPI audit

Brief: [03_openapi-fix_brief.md](03_openapi-fix_brief.md). Model: claude-opus-5-5. Started 16:47 08/12/2026, finished 16:48 08/12/2026 (from the sub-agent transcript).
Written by `extract_subagent_run.py`: the commands and the report are copied from the transcript, not retyped.

## Tool calls of the sub-agent

1. `Bash: grep -n "^#" skills/api-test-design/SKILL.md | head -50; grep -n "^#" spec/openapi_audit.md; wc -l spec/eshop-openapi.yaml`
2. `Bash: sed -n 71,84p skills/api-test-design/SKILL.md; echo ======; sed -n 157,999p spec/openapi_audit.md`
3. `Bash: cat -n spec/eshop-openapi.yaml`
4. `Bash: git status --short | head; git log --oneline -3 -- spec/eshop-openapi.yaml; for n in 23 24 179 189 193 195 196 197 208 280; do printf "SRS %s: " $n; sed -n "${n}p" eshop-sut/README.md; done; for n in `
5. `Bash: mkdir -p /tmp/claude-1000/s/535116457231/scratchpad && cat > /tmp/claude-1000/s/535116457231/scratchpad/check_openapi.py <<'EOF'`
6. `Edit: /home/hg/source/software-testing/week06/spec/eshop-openapi.yaml`
7. `Edit: /home/hg/source/software-testing/week06/spec/eshop-openapi.yaml`
8. `Edit: /home/hg/source/software-testing/week06/spec/eshop-openapi.yaml`
9. `Edit: /home/hg/source/software-testing/week06/spec/eshop-openapi.yaml`
10. `Edit: /home/hg/source/software-testing/week06/spec/eshop-openapi.yaml`
11. `Edit: /home/hg/source/software-testing/week06/spec/eshop-openapi.yaml`
12. `Edit: /home/hg/source/software-testing/week06/spec/eshop-openapi.yaml`
13. `Edit: /home/hg/source/software-testing/week06/spec/eshop-openapi.yaml`
14. `Edit: /home/hg/source/software-testing/week06/spec/eshop-openapi.yaml`
15. `Bash: python3 - <<'EOF'`
16. `Bash: grep -nE "x-required-role\'|'2XX'|x-spec-gap|x-risk|x-assumption|ProductUpdateInput|^    Product:|Input breaks|^  /api/(products|categories)|^    (put|delete|get|post):" spec/eshop-openapi.yaml | sed `

## Final report (verbatim)

---

## Pool C fixes applied to the OpenAPI file

I applied every pool C fix the audit asked for. Nothing was blocked, and the structural check passes. Nothing was committed, and `spec/openapi_audit.md` was not edited.

### 1. Files opened
- `skills/api-test-design/SKILL.md` (section "Contract (optional)" only)
- `spec/openapi_audit.md` (§5 only, read-only)
- `spec/eshop-openapi.yaml` (the file I changed)
- `eshop-sut/README.md`, lines 23, 24, 179, 189, 193, 195–197, 208, 280 only. I opened these to check the cited line numbers, and all of them match.
- `eshop-sut/api_specification.md`, lines 32, 80, 84, 85, 87, 91, 93, 99, 103 only. All of them match.

I also wrote one check script, `/tmp/claude-1000/s/535116457231/scratchpad/check_openapi.py`, in the scratchpad.

### 2. Rows with a Fix (line numbers are in the new file)
- Row 1: applied. Three gap lines were added to the `x-spec-gap` of POST `/api/products` (l. 169–171) and PUT `/api/products/{id}` (l. 232–234): shared names, a `category_id` not in the list, fields outside the body.
- Row 4: applied. The `x-assumption` about `minLength 1` was added on `ProductInput.name` (l. 540).
- Row 7: applied. The "Optional: …" `x-assumption` was added on `ProductInput.description` (l. 549) and `ProductInput.imageUrl` (l. 553).
- Row 9: applied. The PUT request body now points to `'#/components/schemas/ProductUpdateInput'` (l. 244).
- Row 10: applied. New schema `ProductUpdateInput` (l. 559–583):
  - it has the five `ProductInput` properties with their rules, `x-source` and the name `x-assumption`;
  - it has no `required` list;
  - schema-level `x-source "[API] §3.3 l. 91–99; [SRS] FR-15"` and `x-spec-gap "Full or partial update not stated, so no required list."`.
- Row 12: applied. One line was added to the extension list of `info.description`: `` - `x-required-role`: the role the JWT must carry ([SRS] FR-12 l. 179, SEC-03 l. 280)`` (l. 20).
- Row 13: applied. The `role` / token-lifetime / seed-account line was added to the `x-spec-gap` of POST (l. 172), PUT (l. 235) and DELETE (l. 275). The login operation and `bearerAuth` were not touched.
- Row 15:
  - The new 400 description is on POST (l. 193) and PUT (l. 250).
  - PUT's `x-assumption` was replaced by the Fix text (l. 251).
  - The error-body `x-spec-gap` was added to the 400 of POST (l. 195) and PUT (l. 252).
  - POST's 400 `x-assumption` was left as it was, because the Fix only names PUT's.
- Row 16: applied. The error-body `x-spec-gap` was added on each 401: POST l. 199, PUT l. 256, DELETE l. 285.
- Row 17: applied. The SEC-03 `x-risk` and the error-body `x-spec-gap` were added on each 403: POST l. 203–204, PUT l. 260–261, DELETE l. 289–290.
- Row 18: applied. The error-body `x-spec-gap` was added on the 404 of PUT (l. 265) and DELETE (l. 294).
- Row 20: applied (l. 585–602). In `Product`:
  - the `allOf` was replaced by `type: object` with `id`, `name`, `price`, `description`, `imageUrl` and `category_id`, types only, with no length or range rules;
  - the `x-assumption` was kept;
  - `x-spec-gap "Response shape not stated in [API] §3.1–3.3."` was added.
- Row 23: applied. The error-body `x-spec-gap` was added on the 404 of GET `/api/products/{id}` (l. 221). The 404 itself stays.
- Row 25: applied. `'200'` became `'2XX'` on the three support GETs, each with an `x-spec-gap`, and their `content` schema and `x-assumption` were removed:
  - GET `/api/products`: l. 154–156, §3.1;
  - GET `/api/products/{id}`: l. 215–217, §3.2;
  - GET `/api/categories`: l. 303–305, §3.4.
- Rows 2, 3, 5, 6, 8, 11, 14, 19, 21, 22, 24, 26: Fix is `–`, so they were not changed.

**How I read three of the Fix cells** (please confirm):
- **`Product` keeps `required: [id]`.** I read the Row 20 wording "no other `required`" as keeping the one `required: [id]` the schema already had. If it means no `required` list at all, delete line 587 (`required: [id]`).
- **`ProductUpdateInput` property notes.** The property `x-source` texts are copied word for word from `ProductInput`, so they still say "required, …" because FR-15 says that. The two "Optional: …" `x-assumption`s of `description` and `imageUrl` were not copied, because they are about the required list, which the schema-level `x-spec-gap` covers. The name `minLength` `x-assumption` was copied, because it explains a rule.
- **Row 1 and decision 4 together.** The Row 1 gap "Status for a `category_id` not in GET /api/categories is not stated" now sits beside the 400 assumption from decision 4. Both are in the file, as the Fix cells ask.

### 3. Structural check
Command: `python3 /tmp/claude-1000/s/535116457231/scratchpad/check_openapi.py spec/eshop-openapi.yaml`. The script uses `yaml.safe_load`, resolves every local `$ref`, counts `operationId`s and finds schemas no `$ref` points to.

Before the change:
```
parse: OK
$ref: 20 total, 0 unresolved []
operationId: 14 operations, duplicates [], missing 0
paths: 10, operations: 14, schemas: 13
schemas no $ref points to: []
```
After the change:
```
parse: OK
$ref: 16 total, 0 unresolved []
operationId: 14 operations, duplicates [], missing 0
paths: 10, operations: 14, schemas: 14
schemas no $ref points to: ['Category', 'Product']
```

`git diff --stat spec/eshop-openapi.yaml`:
```
 spec/eshop-openapi.yaml | 112 ++++++++++++++++++++++++++++++++++--------------
 1 file changed, 79 insertions(+), 33 deletions(-)
```

All hunks are in pool C elements or the one `info.description` line. Old line numbers per hunk (`git diff -U0`):
- 19: `info.description`;
- 153–289: `/api/products`, `/api/products/{id}` and `/api/categories`, which ended at old l. 297;
- 531–556: `ProductInput`, the new `ProductUpdateInput` and `Product`.

No hunk touches pool A (forgot / reset password, `Email`, `StrongPassword`, `Otp`) or pool B (checkout, cart, orders, login, `CartItem`, `CheckoutRequest`, `LoginRequest`, `LoginResponse`, `bearerAuth`).

### 4. Blocked and not verified
- [BLOCKED]: none.
- **Two schemas are now unused**, as the brief expected. I kept both because no Fix cell names them for deletion:
  - `Category`: GET `/api/categories` no longer has a body.
  - `Product`: the support GETs no longer have a body.
- Not verified: OpenAPI 3.0 validation with a dedicated validator (such as openapi-spec-validator), because only the requested `yaml.safe_load` check was run. The custom extensions (`x-*`) and `exclusiveMinimum: true` follow OpenAPI 3.0.3 rules but were not checked by a tool.

## Orchestrator review (orchestration-rules §7)

Written by the orchestrator after the run, not by the sub-agent.

| Item | Finding | Evidence | Action |
| --- | --- | --- | --- |
| Scope | Only `spec/eshop-openapi.yaml` changed; every hunk is a pool C element or the one allowed `info.description` line (l. 20); nothing of pool A or pool B | `git diff -U0 spec/eshop-openapi.yaml` (29 hunks) | None |
| Access | Only permitted files opened: SKILL.md l. 71–84, `spec/openapi_audit.md` from l. 157 (§5), the YAML, single lines of [API] / [SRS]; `git status` / `git log` read-only | Tool calls 1–16 | None |
| Structural check | Re-run by the orchestrator: parses, 16 `$ref`, 0 unresolved, 14 `operationId`s, no duplicates, 14 schemas, unused `Product` and `Category` – same as the report | Orchestrator's Python check | None |
| Content | Each hunk matches the Fix cell of its row (1, 4, 7, 9, 10, 12, 13, 15–18, 20, 23, 25) and decisions 1, 3, 6 of §5.4; `Product` keeps its `x-assumption` and `required: [id]` ("no other `required`", row 20) | Diff vs `spec/openapi_audit.md` §5.1 | None |
| Unused schemas | `Product` and `Category` are no longer referenced: decision 1 removed the assumed bodies of the support `GET`s. Kept, as the brief asked | Check output | Raised with the student: keep as a reading aid, or delete |
| `ProductUpdateInput` | Its property `x-source` texts are copied from `ProductInput` and still say "required, …" (FR-15's words), next to the schema-level gap "no required list" | YAML l. 559–583 | Raised with the student (wording only) |
