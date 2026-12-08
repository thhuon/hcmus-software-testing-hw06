# Sub-agent run – pool B, Generate sub-step 6: schema and error responses, coverage

Brief: [09_schema-coverage_brief.md](09_schema-coverage_brief.md). Model: claude-opus-5-5. Started 00:25 09/12/2026, finished 00:28 09/12/2026 (from the sub-agent transcript).
Written by `extract_subagent_run.py`: the commands and the report are copied from the transcript, not retyped.

## Tool calls of the sub-agent

1. `Bash: grep -n '^#' skills/shared-rules.md && grep -n '^#\|^\*\*Core rules' skills/api-test-design/SKILL.md && grep -n '^#' skills/api-test-design/review-rubric.md skills/SOURCES.md && wc -l apis/pool-b/01_g`
2. `Bash: sed -n 5,32p skills/shared-rules.md && echo ----- && sed -n 114,140p skills/shared-rules.md && echo ----- && sed -n 44,57p skills/api-test-design/SKILL.md && echo ---- && sed -n 89,134p skills/api-tes`
3. `Bash: sed -n 94,110p skills/api-test-design/review-rubric.md && echo ---- && sed -n 29,80p skills/SOURCES.md && echo ---- && grep -n -A25 'Source of truth (student 08/12/2026)' CLAUDE.md | head -40`
4. `Read: /home/hg/source/software-testing/week06/apis/pool-b/01_generation.md`
5. `Bash: awk '/^## 2\. Spec gaps/{f=1} /^## 3/{f=0} f' apis/pool-b/02_audit.md`
6. `Read: /home/hg/source/software-testing/week06/apis/pool-b/01_generation.md`
7. `Read: /home/hg/source/software-testing/week06/apis/pool-b/01_generation.md`
8. `Bash: sed -n 1,12p eshop-sut/api_specification.md; echo ...; sed -n 108,148p eshop-sut/api_specification.md | cat -n | sed 's/^/+107 /'; grep -n -i 'content-type\|json' eshop-sut/api_specification.md | head`
9. `Edit: /home/hg/source/software-testing/week06/apis/pool-b/01_generation.md`
10. `Bash: cat > /tmp/claude-1000/s/535116457231/scratchpad/sec5.py <<'PYEOF'`
11. `Bash: TS=$(date +%Y%m%d-%H%M) && python3 skills/api-test-design/scripts/check_cases.py apis/pool-b --spec eshop-sut/api_specification.md --generated-only --out apis/pool-b/checks/09_final_${TS}.md; echo "ex`
12. `Bash: python3 - <<'EOF'`

## Final report (verbatim)

---

I wrote 4 cases (B-038..B-041) into §4 and filled both coverage tables in §5 of `apis/pool-b/01_generation.md`. The final check ends with 0 errors and exit code 0 after one fix round.

## 1. Files opened
- `skills/shared-rules.md` (§1, and the loop-limit part of §3)
- `skills/api-test-design/SKILL.md` (Core rules, Case format, Schema and error responses, Coverage checklist, Self-verification)
- `skills/api-test-design/review-rubric.md` (Self-verification checklist)
- `skills/SOURCES.md` ("Source of truth by kind of fact")
- `CLAUDE.md` (loaded automatically; I used only "Source of truth")
- `apis/pool-b/01_generation.md` (whole file)
- `apis/pool-b/02_audit.md` (§2 only)
- `eshop-sut/api_specification.md`: lines 1–12 and 108–148 (§4), plus a grep for `json` / `content-type`
- `eshop-sut/README.md`: a grep for `content-type` only (no match)

I wrote nothing outside §4 and §5 apart from the logs, and committed nothing.

## 2. Cases written
- **New cases:** B-038..B-041, so 4 cases, all `POST /api/checkout`, Validation & bad input, Error handling.
  - B-038: the body is a JSON array.
  - B-039: the body is a JSON string.
  - B-040: no body at all.
  - B-041: a valid JSON body sent with `Content-Type: text/plain`.
- **Schema:** no schema case. §4 says so in one line: [API] §4.3 l. 129–137 and §4.5 l. 142–143 document no response body (decision §1.1 Q8), and no error body schema is invented.
- **File total:** 41 cases, B-001..B-041. The `Total:` line now reads "41 cases, B-001..B-041 (target: ≥ 35, brief §6.1): §1.3 20, §2 4, §3 13, §4 4". The header row "Cases generated | 0" is the orchestrator's to update; I did not touch it.

## 3. Self-verification (raw output)

**Run 1**
- Command: `python3 skills/api-test-design/scripts/check_cases.py apis/pool-b --spec eshop-sut/api_specification.md --generated-only --out apis/pool-b/checks/09_final_20261209-0028.md`
- Exit code: 1, with 2 errors, both in my §5.1:
  - B-031 was listed in the row Happy path › "A valid request…", but it is an AuthN / AuthZ case.
  - B-019 was listed in the row Happy path › "The read-back of each side effect", but it is also an AuthN / AuthZ case.

**Fix round 1:** I removed B-031 and B-019 from the Cases column of those two rows and mentioned them in the note column instead.

**Run 2 (final)**
- Command: same, with `--out apis/pool-b/checks/09_final_20261209-0028b.md`
- Log file: `/home/hg/source/software-testing/week06/apis/pool-b/checks/09_final_20261209-0028b.md`
- Exit code: 0

Verbatim from the log:

```
Cases checked: 41 · errors: 0 · blocked errors: 0 · warnings: 33
## Errors

None.

## Blocked errors (for the human)

None.

## Warnings

| Where | Problem |
| --- | --- |
| B-001 | the body is not valid JSON |
| B-008 | the body is not valid JSON |
| B-009 | the body is not valid JSON |
| B-010 | the body is not valid JSON |
| B-011 | the body is not valid JSON |
| B-012 | the body is not valid JSON |
| B-013 | the body is not valid JSON |
| B-014 | the body is not valid JSON |
| B-015 | the body is not valid JSON |
| B-016 | the body is not valid JSON |
| B-017 | the body is not valid JSON |
| B-018 | the body is not valid JSON |
| B-019 | the body is not valid JSON |
| B-020 | the body is not valid JSON |
| B-021 | the body is not valid JSON |
| B-022 | the body is not valid JSON |
| B-023 | the body is not valid JSON |
| B-024 | the body is not valid JSON |
| B-025 | the body is not valid JSON |
| B-026 | the body is not valid JSON |
| B-027 | the body is not valid JSON |
| B-028 | the body is not valid JSON |
| B-029 | the body is not valid JSON |
| B-030 | the body is not valid JSON |
| B-031 | the body is not valid JSON |
| B-033 | the body is not valid JSON |
| B-034 | the body is not valid JSON |
| B-035 | the body is not valid JSON |
| B-036 | the body is not valid JSON |
| B-037 | the body is not valid JSON |
| B-038 | the body is not valid JSON |
| B-041 | the body is not valid JSON |
| B-001, B-035 | same endpoint, auth, request data and preconditions |
```

**Why the warnings are kept:**
- **B-038 and B-041 (mine), "not valid JSON":** the bodies hold the `<cart total>` placeholder, which §0 defines and setup fills in, so the warning is expected. B-008's body is invalid JSON on purpose; the other §1.3–§3 cases have the same placeholder.
- **B-001 and B-035, "same request":** both are earlier cases, not mine. They differ only in what they assert (B-035 checks the response body has no `password` or `token`).

**Reading checklist (B-038..B-041):** all 10 items pass, and I made no changes. Two points:
- On "one fault": each case changes only the body format or the media type.
- On "marker": B-038, B-039 and B-040 expect 400 because the body has no top-level `shipping_address`, which decision §1.1 Q7 makes required, plus the §0 mapping for invalid input. A server could instead read the object inside the array in B-038. If the orchestrator thinks Q7 does not settle that, B-038 needs a `[NEEDS_CONFIRMATION]`.

## 4. Markers raised
- **`[NEEDS_CONFIRMATION]`, B-041** (01_generation.md › §4 › B-041): must checkout refuse a valid JSON body sent as `Content-Type: text/plain`? [API] §4.3 l. 131 says only "Body (JSON)".
  - Options: a) refused with `4xx`, no order, cart kept (400 or 415, [RFC9110] §15.5.16) / b) parsed anyway, giving `2xx` and an order.
  - Recommended: a.
- **`[ASSUMPTION]` 400** on B-038, B-039 and B-040, as §0 prescribes ([SLIDE] p. 24 "malformed / invalid input").

The earlier open markers on B-028 and B-037 appear in §5.1 only by reference; I raised nothing new for them.

## 5. Not verified
- Not verified: what [RFC9110] §8.3 and §15.5.16 say (cited in B-041), and §9.2.2 (cited in §5.1 "repeated call") – the web was not allowed, so they are cited from memory. §9.2.2 is also cited in the skill itself.
- Not verified: how the check script matches checklist items or which column it reads IDs from – I was not allowed to open it. It reported no checklist error after round 1.

## Orchestrator review (orchestration-rules §7)

Written by the orchestrator after the run, not by the sub-agent.

| Item | Finding | Evidence | Action |
| --- | --- | --- | --- |
| Scope | Only §4 (4 cases + the no-schema line) and §5 (5.1, 5.2, `Total:` line) changed; two log files | `git diff -U0` (hunks in §4 and §5 only) | None |
| Access | Only permitted files opened; greps of [API] / [SRS] for `content-type` | Tool calls | None |
| Final check | Re-run by the orchestrator without `--partial`: 41 cases, 0 errors, 0 blocked, 33 warnings – same as the last log; every coverage category of `POST /api/checkout` and `GET /api/orders/:id` has a case or an N/A row | `check_cases.py apis/pool-b … --generated-only` | None |
| Warnings | 31 × "body is not valid JSON" from the `<cart total>` / id placeholders of `## 0` (B-008 on purpose); B-001 / B-035 share input on purpose (different assertions) | Log | Kept |
| Meaning | No schema case: [API] documents no checkout response (§1.1 Q8); 4 error-handling cases for body shapes and media type; B-038..B-040 expect `400` by Q7 (no top-level `shipping_address`) | §4 | None |
| New marker | B-041: must a JSON body sent as `text/plain` be refused | B-041 Flag | Raised with the student |
| Header | "Cases generated" and "Open markers" updated by the orchestrator: 41 cases; 3 open `[NEEDS_CONFIRMATION]` (B-028, B-037, B-041); `[ASSUMPTION]` in 20 cases | Header rows | Updated |
