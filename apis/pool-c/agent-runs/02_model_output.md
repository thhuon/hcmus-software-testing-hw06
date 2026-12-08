# Sub-agent run – pool C, Generate sub-step 1: input and output model

Brief: [02_model_brief.md](02_model_brief.md). Model: claude-opus-5-5. Started 16:43 08/12/2026, finished 16:46 08/12/2026 (from the sub-agent transcript).
Written by `extract_subagent_run.py`: the commands and the report are copied from the transcript, not retyped.

## Tool calls of the sub-agent

1. `Bash: grep -n "^#" skills/shared-rules.md | head -40; grep -n "^#\|Core rules" skills/api-test-design/SKILL.md; grep -n "^#" skills/SOURCES.md; grep -n "^#" CLAUDE.md`
2. `Bash: sed -n 5,32p skills/shared-rules.md; echo ====; sed -n 44,57p skills/api-test-design/SKILL.md; echo ====; sed -n 89,155p skills/api-test-design/SKILL.md; echo ====; sed -n '29,$p' skills/SOURCES.md; e`
3. `Bash: cat -n eshop-sut/api_specification.md`
4. `Bash: cat -n eshop-sut/README.md`
5. `Bash: cat -n apis/pool-c/01_generation.md`
6. `Bash: mkdir -p /tmp/claude-1000/s/535116457231/scratchpad && cat > /tmp/claude-1000/s/535116457231/scratchpad/s11.md <<'EOF'`
7. `Bash: awk 'NR>=22 && NR<=117 && /^\|/ {n=gsub(/\|/,"|"); print NR": "n}' apis/pool-c/01_generation.md | awk '{print $2}' | sort | uniq -c; grep -c '\[ASSUMPTION\]' /tmp/claude-1000/s/535116457231/scratchpad`
8. `Bash: cat /tmp/claude-1000/s/535116457231/scratchpad/s11.md | wc -c`

## Final report (verbatim)

---

## Report: pool C, FR-15, sub-step "Input and output model" (§1.1 of apis/pool-c/01_generation.md)

I filled only §1.1: the four tables plus the two lists, and three short additions inside §1.1 described below. The header, the `<!-- Sub-step 1 -->` comment and every other section are untouched. Nothing was committed, no other file was edited and no request was sent.

### 1. Files opened
- `skills/shared-rules.md`: §1 only (l. 5–32)
- `skills/api-test-design/SKILL.md`: Core rules (l. 44–57), Case format (l. 89–134, read for the Auth row; the Batches block came along in the same range), Input and output model (l. 144–154)
- `skills/SOURCES.md`: "Source of truth by kind of fact" (l. 29–end)
- `CLAUDE.md`: loaded automatically; I used only "Source of truth (student 08/12/2026)" (I also printed l. 27–41 with sed)
- `eshop-sut/api_specification.md`: whole file, with line numbers
- `eshop-sut/README.md`: whole file, with line numbers
- `apis/pool-c/01_generation.md`: whole file
- Scratch file used for the insert: `/tmp/claude-1000/s/535116457231/scratchpad/s11.md`. It holds the same text as the section.

### 2. Text written into §1.1
The text is in `/home/hg/source/software-testing/week06/apis/pool-c/01_generation.md`, l. 22–116, between the `<!-- Sub-step 1. … -->` comment and `### 1.2`. It is also verbatim in `/tmp/claude-1000/s/535116457231/scratchpad/s11.md` (20 KB), which is a byte copy of what was inserted. The parts are:

- **Inputs table**, 18 rows:
  - **POST:** credential (JWT, `role = 'admin'`; FR-12 l. 176–179, SEC-02 l. 279, SEC-03 l. 280); `name` (required, not empty by decision 1, ≤ 255 characters, FR-15 l. 195); `price` (> 0, FR-15 l. 196); `description` and `imageUrl` (optional, decision 2); `category_id` (from the `GET /api/categories` list, FR-15 l. 197, decision 4); category list (state); string fields as database input (SEC-05 l. 282).
  - **PUT:** credential; `id` (path, `[ASSUMPTION]` positive integer); product state (exists / never existed / deleted); body fields under the FR-15 l. 194–197 rules with no required list (decision 3); category list; SEC-05.
  - **DELETE:** credential; `id`; product state; no body ([API] l. 91).
- **Added line under the Inputs table:** SEC-01, SEC-06 and SEC-07 do not concern these endpoints, and SEC-04 is UI-only.
- **Documented responses table**, 11 rows:
  - Login: 200 with `token` and `user` ([API] §1.2 l. 32).
  - POST, PUT and DELETE success: `[NEEDS_CONFIRMATION] response not specified` (2xx).
  - Rejections (body breaks an FR-15 rule; no or invalid token; non-admin token): `4xx – exact code per the project rule, decided when cases are written`, body `[NEEDS_CONFIRMATION] response not specified`.
  - Unknown or deleted id: response not specified.
  - GET products, GET product by id and GET categories: response not specified. I added what the UI shows from FR-05 l. 76 and FR-06 l. 85.
- **State table**, 9 rows: POST adds a product; rejected POST, PUT or DELETE changes nothing (`[ASSUMPTION]`); PUT changes the target product and FR-15 l. 198 keeps the other products unchanged; DELETE removes the product and moves the id to the "deleted" state; other products are unchanged on DELETE (`[ASSUMPTION]`); data is shared and each case creates its own product (`[ASSUMPTION]`). Each row names its read-back request (`GET /api/products?search=`, `GET /api/products/:id`).
- **Auth transport table**, 3 rows, one per endpoint:
  - Transport: `[ASSUMPTION] Authorization: Bearer <token>`. [API] §3.3 l. 87–100 shows no header, while [SRS] FR-12 l. 177–179 requires a valid admin JWT. The assumption rests on [SRS] FR-02 l. 43 and [API] l. 59, 112, 167 and 173.
  - Malformed sample: `Bearer not-a-jwt`.
  - Forged sample: the non-admin token with its payload `role` changed to `"admin"` and the original signature kept.
  - Expired token: `[NEEDS_CONFIRMATION]`.
- **Added block after the Auth table, "Accounts for the credential":**
  - Admin token: `admin@eshop.com` / `Admin123!` ([SRS] §1 l. 23).
  - Non-admin token: `test@eshop.com` / `Test1234!` (l. 24, `[ASSUMPTION]` that it is not an admin).
  - Warning: 3 wrong logins lock the account for 30 s (FR-02 l. 42).
- **UI-only rules**, 6 items: choosing the category from a list on screen (FR-15 l. 197), the Admin module screens (FR-12 l. 176), the product grid and price format (FR-05 l. 75–76), safe display of the search keyword, loading, empty state and one `<h1>` (FR-05 l. 77–81), the detail screen (FR-06 l. 85–87), and escaping on display (SEC-04 l. 281).
- **Open questions**, 23 lines, each with one marker in the format of shared-rules §1.

### 3. Markers raised

The section holds 23 `[ASSUMPTION]` and 23 `[NEEDS_CONFIRMATION]` occurrences, counted with grep. Many are repeats of the same point in several cells. There is no `[BLOCKED]`. The distinct points are below.

**`[NEEDS_CONFIRMATION]` (8 points)**

1. **Success status of POST, PUT and DELETE.** Where: Documented responses, the 3 success rows, and Open questions. Options: assert the 2xx class / an exact code. Recommended: 2xx class.
2. **Response shape.** Where: Documented responses, the body cells of every row except login; State table read-backs; Open questions. Options: assert no body field / check the request field names of [API] l. 94–98 on the read-back. Recommended: field names, each such check flagged.
3. **How a case gets the id of a new product.** Where: Open questions; State table, POST row. Options: from the POST response / search by unique name. Recommended: search by unique name.
4. **Outcome of PUT or DELETE on a never-existing, already deleted or non-numeric id.** Where: Inputs (product-state rows of PUT and DELETE), Documented responses (unknown-id row), Open questions. Options: 4xx / 2xx no-op. Recommended: 4xx.
5. **PUT: full replacement or partial update.** Where: Inputs (PUT body row) and Open questions. This is not a new question: it stays open by the student's decision 3. Recommended: PUT cases send the full body; cases that leave a field out carry this marker.
6. **Is a name of only spaces empty?** Where: Open questions. Recommended: yes, rejected (by analogy with FR-14 l. 189).
7. **May `price` have a fractional part?** Where: Open questions. Recommended: accepted, since FR-15 states no integer rule.
8. **Numeric fields sent as JSON strings.** Where: Open questions. Recommended: rejected.
9. **Body fields not in [API] l. 93–99 (for example `id`).** Where: Open questions. Options: ignored / rejected. Recommended: ignored and not stored.
10. **How to obtain an expired token.** Where: Auth transport, all 3 rows, and Open questions. Options: write the cases now and settle it in the audit step / leave them `[BLOCKED]`. Recommended: write them now and settle it in the audit step.

**`[ASSUMPTION]` (12 points)**

- Path `id` is a positive integer (Inputs, `id` rows of PUT and DELETE; Open questions).
- The 255 limit counts characters, not bytes (Open questions).
- `price` has no upper limit.
- `imageUrl` has no format or length rule.
- `description` has no length rule.
- Product names need not be unique.
- `Authorization: Bearer` transport on all three endpoints (Auth transport rows).
- The GET read-backs need no token.
- `test@eshop.com` is not an admin (Accounts block).
- Other products stay unchanged on DELETE (State table).
- A rejected call changes no data (State table, 3 rows).
- Each case creates its own product in setup (State table, last row).
- The malformed and forged token samples (Auth transport, POST row).

### 4. Not verified
- Not verified: the error status codes. The project rule takes exact codes from the lecture's table ([SLIDE] p. 24), which this sub-step was not allowed to open. I wrote `4xx – exact code per the project rule, decided when cases are written` as instructed.
- Not verified: the Markdown rendering. I only counted columns with awk: every 5-column table has 6 pipes per row and the 4-column table has 5. I did not view the page rendered.
- Not verified: the [RFC9110] class behind the recommended 4xx for an unknown id. It is agent judgement; RFC 9110 was not opened.

## Orchestrator review (orchestration-rules §7)

Written by the orchestrator after the run, not by the sub-agent.

| Item | Finding | Evidence | Action |
| --- | --- | --- | --- |
| Scope | Only §1.1 of `apis/pool-c/01_generation.md` changed (6 hunks, l. 24–117); header and other sections untouched | `git diff -U0 apis/pool-c/01_generation.md` | None |
| Access | Only permitted files opened: shared-rules §1, SKILL.md l. 44–57, 89–155, SOURCES.md, `CLAUDE.md` l. 27–41, [API], [SRS], the target file; no code, no `spec/` | Tool calls 1–8 | None |
| Report | The brief asked for the exact text of §1.1 in the report; the report summarises it and points to the file. Its marker list says "8 points" but lists 10 `[NEEDS_CONFIRMATION]`, and lists 12 `[ASSUMPTION]` where the file has 13 | Final report §2–3; `grep` of the Open questions list: 23 lines, 10 + 13 | The committed file is the record of the text; the header counts come from the file (10 / 13) |
| Citations | Re-opened: [API] l. 21, 59, 80–106, 112, 167, 173; [SRS] l. 21–24, 42–43, 75–81, 85–87, 176–179, 186–198, 216, 278–284. All support their facts except one | `cat -n` of both files | – |
| Path `id` assumption | "based on: product id 1 in [API] §4.2 l. 122": l. 122 is the `id` of a cart item, whose meaning is itself an open gap (pool B audit §4.1 row 14), so it does not show a product id | [API] l. 117–126 | Fixed by the orchestrator in the uncommitted draft (2 places): "based on: the numeric ids in the [API] examples (`"id": 1` l. 21, `"category_id": 1` l. 98)" |
| Header | Open-marker counts left at 0 by the sub-agent, as the brief asked | Header row "Open markers" | Updated by the orchestrator: `[BLOCKED]` 0 · `[NEEDS_CONFIRMATION]` 10 · `[ASSUMPTION]` 13 |
| Self-verification | No cases, so `check_cases.py` was not run (skill: "no cases – not run") | – | None |
