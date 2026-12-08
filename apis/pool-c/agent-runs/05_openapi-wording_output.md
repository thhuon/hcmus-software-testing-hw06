# Sub-agent run – pool C, contract fix: reword the x-source texts of the PUT body

Brief: [05_openapi-wording_brief.md](05_openapi-wording_brief.md). Model: claude-opus-5-5. Started 23:55 08/12/2026, finished 23:56 08/12/2026 (from the sub-agent transcript).
Written by `extract_subagent_run.py`: the commands and the report are copied from the transcript, not retyped.

## Tool calls of the sub-agent

1. `Bash: grep -n '^#' spec/openapi_audit.md | sed -n '1,80p'; grep -n 'ProductInput:\|ProductUpdateInput:' spec/eshop-openapi.yaml`
2. `Read: /home/hg/source/software-testing/week06/spec/openapi_audit.md`
3. `Read: /home/hg/source/software-testing/week06/spec/eshop-openapi.yaml`
4. `Bash: python3 - <<'EOF'`
5. `Bash: cat > /tmp/claude-1000/s/535116457231/scratchpad/check_openapi.py <<'EOF'`

## Final report (verbatim)

---

I reworded the three `x-source` texts in `ProductUpdateInput` (`name`, `price`, `category_id`), and the file still passes the structural check. Each text now states only the rule of the value and says that whether the field must be sent on PUT is open. The requirement ID and the rule words are kept. Nothing else changed. Nothing was committed, and `spec/openapi_audit.md` was not edited.

## 1. Files opened
- `/home/hg/source/software-testing/week06/spec/openapi_audit.md`: I listed its headings with grep to find §5.4, then read lines 226–240 (§5.4) only. Read-only.
- `/home/hg/source/software-testing/week06/spec/eshop-openapi.yaml`: I found the two schemas' line numbers with grep, then read lines 531–590 (`ProductInput`, `ProductUpdateInput`). This is the only file I edited.
- `/tmp/claude-1000/s/535116457231/scratchpad/check_openapi.py`: the check script I wrote; it is not part of the project.

## 2. git diff spec/eshop-openapi.yaml (full)
```
diff --git a/spec/eshop-openapi.yaml b/spec/eshop-openapi.yaml
index c31bc42..79adf84 100644
--- a/spec/eshop-openapi.yaml
+++ b/spec/eshop-openapi.yaml
@@ -563,13 +563,13 @@ components:
           type: string
           minLength: 1
           maxLength: 255
-          x-source: "[SRS] FR-15 (required, at most 255 characters)"
+          x-source: "[SRS] FR-15 (at most 255 characters); whether it must be sent on PUT is open (schema x-spec-gap)"
           x-assumption: "minLength 1: 'bắt buộc' read as not empty, as FR-14 l. 189 / FR-16 l. 208 state for category and imported names; whitespace-only names are not stated."
         price:
           type: number
           minimum: 0
           exclusiveMinimum: true
-          x-source: "[SRS] FR-15 (required, positive > 0)"
+          x-source: "[SRS] FR-15 (positive > 0); whether it must be sent on PUT is open (schema x-spec-gap)"
         description:
           type: string
           x-source: "[API] §3.3 (no rule in [SRS])"
@@ -578,7 +578,7 @@ components:
           x-source: "[API] §3.3 (no rule in [SRS])"
         category_id:
           type: integer
-          x-source: "[SRS] FR-15 (required, chosen from the existing list = an id from GET /api/categories)"
+          x-source: "[SRS] FR-15 (chosen from the existing list = an id from GET /api/categories); whether it must be sent on PUT is open (schema x-spec-gap)"
       x-source: "[API] §3.3 l. 91–99; [SRS] FR-15"
       x-spec-gap: "Full or partial update not stated, so no required list."
```

## 3. Structural check
The script loads the file with `yaml.safe_load`, follows every `$ref` within the file and counts `operationId`s per path method.

Command, run from `/home/hg/source/software-testing/week06`:
```
python3 /tmp/claude-1000/s/535116457231/scratchpad/check_openapi.py spec/eshop-openapi.yaml; echo "exit $?"
```
Output, verbatim:
```
parsed: dict openapi 3.0.3
refs: 16 unresolved: []
operationIds: 14 missing: 0 duplicates: []
ProductUpdateInput required: None
  name -> [SRS] FR-15 (at most 255 characters); whether it must be sent on PUT is open (schema x-spec-gap)
  price -> [SRS] FR-15 (positive > 0); whether it must be sent on PUT is open (schema x-spec-gap)
  category_id -> [SRS] FR-15 (chosen from the existing list = an id from GET /api/categories); whether it must be sent on PUT is open (schema x-spec-gap)
exit 0
```

## 4. Not verified
- Not verified: that the file passes full OpenAPI 3.0.3 schema validation or a linter – the brief asked only for the `yaml.safe_load` / `$ref` / `operationId` check, so I did not run a validator or linter.
- Decision needed: the `x-assumption` of `ProductUpdateInput.name` still reads "'bắt buộc' read as not empty". It was not in scope ("change nothing else"), so I left it. That text explains `minLength 1`, not whether the field must be sent on PUT. Whether it should change too is for you or the student to decide.

## Orchestrator review (orchestration-rules §7)

Written by the orchestrator after the run, not by the sub-agent.

| Item | Finding | Evidence | Action |
| --- | --- | --- | --- |
| Scope | Three `x-source` lines of `ProductUpdateInput` changed, nothing else | `git diff --stat`: 3 insertions, 3 deletions | None |
| Access | Only `spec/openapi_audit.md` (§5.4 range) and the YAML opened | Tool calls 1–5 | None |
| Check | Re-run: the YAML parses | `python3 -c "yaml.safe_load(…)"` | None |
| Question of the sub-agent | The `x-assumption` of `ProductUpdateInput.name` ("'bắt buộc' read as not empty") explains `minLength 1`, a rule of the value; it says nothing about whether the field must be sent | YAML, `name` of `ProductUpdateInput` | No change |
