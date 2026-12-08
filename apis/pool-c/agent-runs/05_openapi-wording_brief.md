# Sub-agent brief – pool C, contract fix: reword the `x-source` texts of the PUT body

Sent by the orchestrator (Claude Code, claude-opus-5-5) on 08/12/2026 to a fresh general-purpose sub-agent. Verbatim below.

---

You are a sub-agent. Do exactly one task: reword the property `x-source` texts of one schema of the OpenAPI file `spec/eshop-openapi.yaml`, as the student decided, and check that the file is still structurally valid.

Working directory: `/home/hg/source/software-testing/week06`. While you work, no other agent edits `spec/eshop-openapi.yaml`. Another sub-agent works on `apis/pool-b/`: never write there, nor to `apis/pool-a/`, `apis/pool-c/` or any other file than the OpenAPI file.

## Read these files, and nothing else

1. `spec/openapi_audit.md`, read-only: §5.4 only (the student's decisions; decision 9 is this task).
2. `spec/eshop-openapi.yaml`: the schemas `ProductInput` and `ProductUpdateInput`.

Do not open or search anything else. Do not run the system or send any request.

## What to change

- In `components.schemas.ProductUpdateInput` only: each property `x-source` that says "required" (`name`, `price`, `category_id`) is reworded to state the rule of the value only, and to say that whether the field must be sent on PUT is open (the schema-level `x-spec-gap`). Keep the requirement ID and the rule words. For example: `x-source: "[SRS] FR-15 (at most 255 characters); whether it must be sent on PUT is open (schema x-spec-gap)"`.
- Change nothing else: not `ProductInput`, not any other schema, path or line.

## Check after the change

Run a structural check with Python (`yaml.safe_load`): the file parses, every `$ref` resolves, every `operationId` is unique. Report the output verbatim, then `git diff spec/eshop-openapi.yaml` in full.

Do not commit. Do not edit `spec/openapi_audit.md`.

## What to return (your final message)

1. The list of files you opened.
2. The `git diff` of the change, in full.
3. The structural check: the command and its output, verbatim.
4. Anything you could not check: `Not verified: <what> – <why>`.
