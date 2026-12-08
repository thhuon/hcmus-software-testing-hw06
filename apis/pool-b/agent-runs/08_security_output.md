# Sub-agent run – pool B, Generate sub-step 5: security

Brief: [08_security_brief.md](08_security_brief.md). Model: claude-opus-5-5. Started 00:19 09/12/2026, finished 00:23 09/12/2026 (from the sub-agent transcript).
Written by `extract_subagent_run.py`: the commands and the report are copied from the transcript, not retyped.

## Tool calls of the sub-agent

1. `Bash: grep -n "^#" skills/shared-rules.md | head -50; grep -n "^#\|^\*\*Core rules" skills/api-test-design/SKILL.md | head -60; grep -n "^#" skills/api-test-design/review-rubric.md; grep -n "^#" skills/SOUR`
2. `Bash: sed -n 1,32p skills/shared-rules.md; echo ----; sed -n 96,140p skills/shared-rules.md`
3. `Bash: sed -n 44,57p skills/api-test-design/SKILL.md; echo ----; sed -n 89,134p skills/api-test-design/SKILL.md; echo ----; sed -n 196,208p skills/api-test-design/SKILL.md; echo -----; sed -n 244,286p skills`
4. `Bash: sed -n 94,110p skills/api-test-design/review-rubric.md; echo ----; sed -n '29,$p' skills/SOURCES.md`
5. `Bash: sed -n 1,210p apis/pool-b/01_generation.md`
6. `Read: /home/hg/.claude/projects/-home-hg-source-software-testing/87a5de8a-ca6c-478c-b71d-78bfc51e9117/tool-results/b46nl5so3.txt`
7. `Bash: sed -n '209,$p' apis/pool-b/01_generation.md`
8. `Read: /home/hg/.claude/projects/-home-hg-source-software-testing/87a5de8a-ca6c-478c-b71d-78bfc51e9117/tool-results/bdjsub7mq.txt`
9. `Bash: sed -n '19,$p' apis/pool-b/02_audit.md; echo -----; sed -n 270,290p eshop-sut/README.md`
10. `Bash: grep -n "SEC-0" eshop-sut/README.md | head; sed -n 160,180p eshop-sut/README.md; sed -n 218,224p eshop-sut/README.md; sed -n 20,26p eshop-sut/README.md; echo ----; sed -n 108,150p eshop-sut/api_specif`
11. `Bash: grep -n "user_id\|userId\|\"id\"\|role" eshop-sut/api_specification.md; sed -n 9,33p eshop-sut/api_specification.md; sed -n 40,44p eshop-sut/README.md; sed -n 102,108p eshop-sut/README.md`
12. `Bash: sed -n 150,163p eshop-sut/api_specification.md; ls apis/pool-b/checks/; head -40 apis/pool-b/checks/07_states_20261209-0018.md`
13. `Bash: sed -n 150,163p eshop-sut/api_specification.md`
14. `Bash: grep -n "admin@eshop.com\|test@eshop.com" eshop-sut/README.md; grep -n "Lấy chi tiết\|orders/:id\'\|my-orders\|\"password\"\|JWT \'token\'" eshop-sut/api_specification.md`
15. `Bash: mkdir -p /tmp/claude-1000/s/535116457231/scratchpad && cat > /tmp/claude-1000/s/535116457231/scratchpad/sec.py << 'PYEOF'`
16. `Bash: TS=$(date +%Y%m%d-%H%M) && python3 skills/api-test-design/scripts/check_cases.py apis/pool-b --spec eshop-sut/api_specification.md --generated-only --partial --ids B-025..B-037 --out apis/pool-b/check`
17. `Bash: python3 - << 'EOF'`
18. `Bash: python3 - << 'EOF'`

## Final report (verbatim)

---

## 1. Files opened

- `skills/shared-rules.md`: §1, and §3 (the loop-limit bullets)
- `skills/api-test-design/SKILL.md`: "Core rules", "Case format (fixed)", "Security", "Self-verification before review"
- `skills/api-test-design/review-rubric.md`: "Self-verification checklist"
- `skills/SOURCES.md`: "Source of truth by kind of fact"
- `apis/pool-b/01_generation.md`: header, §0, §1.1, §1.2, §1.3 (B-001..B-020), §2 (B-021..B-024), and the empty §3/§4/§5 skeleton
- `apis/pool-b/02_audit.md`: §2 Spec gaps
- `eshop-sut/README.md` [SRS], only to check citations: l. 20–24, 40–44, 102–108, 160–180, 218–224, 270–284
- `eshop-sut/api_specification.md` [API], only to check citations: l. 9–33, 108–150, 150–163, 165–185
- I tried once to read an earlier check log (`apis/pool-b/checks/07_states_…`). The permission system refused it, and I did not open it.

## 2. Cases written

**B-025..B-037: 13 cases**, all in `## 3. Security` of `/home/hg/source/software-testing/week06/apis/pool-b/01_generation.md`. Nothing else in the file was changed.

- **Auth matrix, `POST /api/checkout`, 401:**
  - B-025: no `Authorization` header
  - B-026: malformed token
  - B-027: forged token
  - B-028: expired token
  - B-029: `Bearer` followed by an empty token
  - B-030: the buyer's token without the `Bearer` scheme
- **B-031:** admin token, 2xx (§1.1 Q12).
- **B-032:** object level on the path id. The buyer calls `GET /api/orders/:id` on the other user's order and gets 403. The refusal must not contain `total_amount` or `shipping_address`.
- **B-033:** an extra `"user_id"` field holding the other user's id. The field name is the one [API] §5.1 l. 161 uses for a client user id, and the id comes from the register response, [API] §1.1 l. 21. The field is ignored: the buyer has 1 order and the other user has 0.
- **B-034:** an extra `"id"` field holding the id of the other user's existing order. It is ignored: the buyer gets a new order, and the other user's order keeps its total and stays `pending`.
- **B-035:** data exposure. The checkout response has no `password` and no `token` field.
- **B-036:** SQL metacharacters in `shipping_address` (`"123 Le Loi' OR '1'='1"`). Expected 2xx, `no internal detail`, and the read-back shows the order stored normally.
- **B-037:** HTML / script in `shipping_address`. Expected 2xx with a `[NEEDS_CONFIRMATION]`. Only "the request succeeds and the order is stored" is checked, because the stored address has no documented read-back field (§1.1 Q9).

Check table, as written under the case table:

| Security kind or SEC requirement | Case IDs or not applicable (reason and source) |
| --- | --- |
| Auth matrix › no token | B-025 (status and side effects); B-024 (sequence: refused, then a valid checkout) |
| Auth matrix › malformed token | B-026; `Bearer` with an empty token B-029 and a token without the `Bearer` scheme B-030 (02_audit.md §2 (§1.2 Q1)) |
| Auth matrix › expired or forged token | expired B-028; forged B-027 |
| Auth matrix › valid token of the wrong role | Not applicable: checkout refuses no role; any valid token may check out (02_audit.md §2 (§1.1 Q12); [SRS] FR-08 l. 104) |
| Auth matrix › valid token of the right role | user (buyer) token: B-001 and every `2xx` case of §1.3 and §2; admin token: B-031 (02_audit.md §2 (§1.1 Q12)) |
| Object level › path id | B-032 (`GET /api/orders/:id` of the other user's order; [SRS] FR-11 l. 166) |
| Object level › body id | B-034 (`"id"` of the other user's order in the checkout body) |
| Object level › user id sent by the client | B-033 (`"user_id"` of the other user in the checkout body) |
| Object level › another user's cart | B-019 (checkout reads only the token user's cart, 02_audit.md §2 (§1.1 Q15)) |
| Property level › mass assignment | `total_amount` B-002..B-007; cart `price` B-018; `"status": "delivered"` B-014; `"user_id"` B-033; `"id"` B-034. A `role` field is not written: [SRS] SEC-06 l. 283 sets that rule for the profile update API, not for checkout |
| Property level › data exposure | B-035 (no `password`, no `token` in the checkout response); B-032 (no order field in the refusal) |
| Function level (a user calls an admin function) | Not applicable: checkout is not an admin function ([SRS] FR-12 l. 176–179 lists `/api/admin/*` and the product, category and coupon writes); any valid token may check out (02_audit.md §2 (§1.1 Q12)) |
| Authentication flows (one-time codes, lockout, account disclosure) | Not applicable: checkout takes no credential besides the token, no one-time code and no e-mail; the OTP rules ([SRS] SEC-07 l. 284) and the lockout ([SRS] FR-02 l. 42) belong to the password-reset and login endpoints |
| Injection › SQL metacharacters | `shipping_address`: B-036 (02_audit.md §2 (§1.2 Q5)). `total_amount`: no separate case, every value of it is ignored, a string included (02_audit.md §2 (§1.1 Q2); B-005). No other string input in [API] §4.3 l. 133–136 |
| Injection › HTML / script | `shipping_address`: B-037, `[NEEDS_CONFIRMATION]` on whether the API may refuse it ([SRS] SEC-04 l. 281, FR-18 l. 222) |
| SEC-01 (password not stored as plaintext) | Not applicable: checkout takes and stores no password, and how passwords are stored is not observable through this endpoint ([SRS] SEC-01 l. 278). B-035 checks only that no password is returned |
| SEC-02 (valid JWT required) | B-025, B-026, B-027, B-028, B-029, B-030; B-024 (sequence) |
| SEC-03 (admin API checks `role = 'admin'`) | Not applicable: checkout is not an admin API ([SRS] SEC-03 l. 280; FR-12 l. 176–179; 02_audit.md §2 (§1.1 Q12)) |
| SEC-04 (escape user data on display) | B-037 checks the API side only (stored as sent, request succeeds); the escaping itself is a UI rule ([SRS] SEC-04 l. 281; FR-18 l. 222), not testable through the API |
| SEC-05 (parameterized queries) | B-036 |
| SEC-06 (profile update must not change `role`) | Not applicable: rule of the profile update API ([SRS] SEC-06 l. 283; [API] §2.2), not of checkout |
| SEC-07 (OTP entropy, expiry, single use) | Not applicable: rule of the password-reset OTP ([SRS] SEC-07 l. 284; FR-03), not of checkout |

## 3. Self-verification (raw output)

The command was the same for every run; only `--out` changed:
`python3 skills/api-test-design/scripts/check_cases.py apis/pool-b --spec eshop-sut/api_specification.md --generated-only --partial --ids B-025..B-037 --out <log>`

| Run | Log file | Exit code |
| --- | --- | --- |
| 1 (first draft) | `/home/hg/source/software-testing/week06/apis/pool-b/checks/08_security_20261209-0022.md` | 1 |
| 2 (after fix round 1) | `/home/hg/source/software-testing/week06/apis/pool-b/checks/08_security_20261209-0023.md` | 1 |
| 3 (after fix round 2, final) | `/home/hg/source/software-testing/week06/apis/pool-b/checks/08_security_20261209-0023b.md` | 0 |

Verbatim from the last run's log:

Cases checked: 13 · errors: 0 · blocked errors: 0 · warnings: 13

## Errors

None.

## Blocked errors (for the human)

None.

## Warnings

| Where | Problem |
| --- | --- |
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
| B-001, B-035 | same endpoint, auth, request data and preconditions |

**Why the warnings stay:**
- **"Body is not valid JSON" (12 cases):** the bodies hold setup placeholders such as `<cart total>`, `<other user id>` and `<other order id>`. Each is defined in the case's Preconditions, the same way as in B-001..B-024.
- **B-001 / B-035:** the input is the same valid input on purpose. The expected result is different: B-035 adds the data-exposure checks `body.password absent` and `body.token absent`. So it is not the same class with the same result (rubric item 7).

**Errors fixed in the two rounds (both in B-031):**
- Run 1 error: `assertion not in a known form: read-back: GET /api/orders/my-orders → body length == <admin orders be…`. Round 1 replaced the placeholder with `<admin orders after>`, defined in Preconditions. Run 2 reported the same error: the `body length ==` form takes only a literal number.
- Round 2: the admin is a shared seed account, so its order count is not a fixed number. The check became `body length >= 1`, and the Preconditions say why. The fixed-number check of that case is now `read-back: GET /api/cart → body length == 0`, together with `some … total_amount == <cart total>` and `some … status == "pending"`.

**Reading checklist:** every case passed items 1–10 after the fixes above. One weakness: B-031's order read-backs (`>= 1`, `some`) could also be met by older admin orders. Only the emptied cart proves this checkout succeeded. I kept it that way because the seed admin account is shared and no source gives a way to reset it.

## 4. Markers raised

- **`[NEEDS_CONFIRMATION]`, B-028:** how do we get an expired token for the buyer? [API] and [SRS] give no token lifetime, and §1.1 Q11 leaves it to the audit.
  - Options: a) wait out the lifetime named at the audit; b) build a token whose expiry is already past.
  - Recommended: a (it needs no signing key).
- **`[NEEDS_CONFIRMATION]`, B-037:** may `POST /api/checkout` refuse a `shipping_address` that holds HTML or script? SEC-04 l. 281 and FR-18 l. 222 cover escaping at display only.
  - Options: a) accept it and store it as sent; b) reject it with 4xx.
  - Recommended: a.
- **`[ASSUMPTION]` 401 based on [SLIDE] p. 24 "missing / invalid auth":** B-025, B-026, B-027, B-028, B-029, B-030. This is the §0 convention.
- **`[ASSUMPTION]` 403 based on [SLIDE] p. 17, with 404 as the alternative:** B-032. This is the §0 convention.
- **`[ASSUMPTION]` `body.password` and `body.token` absent from the checkout response, based on [OWASP-API] API3:** B-035.

## 5. Not verified

- **Not verified:** whether the checkout response is nested (for example a `user` object), which could let a password or token hide below the top level in B-035. The response shape is not specified ([API] §4.3), and generation is black-box.
- **Not verified:** how B-029's header `Authorization="Bearer "` will be sent. The quotes only mark the trailing space, and the Target says so. The automation step must send `Bearer` plus one space and no token.
- **Not verified:** how the Markdown renders the `<script>` payload of B-037. The raw file holds the exact value, but a Markdown viewer may hide it.
- **Not verified:** any run of the cases. Running the system was out of scope.

Nothing was committed, and no other file was edited besides the three check logs listed above.

## Orchestrator review (orchestration-rules §7)

Written by the orchestrator after the run, not by the sub-agent.

| Item | Finding | Evidence | Action |
| --- | --- | --- | --- |
| Scope | Only `## 3. Security` filled (13 cases + check table); three log files | `git diff -U0` (one hunk in §3); `git status` | None |
| Access | The sub-agent tried once to read an earlier check log of pool B (outside the brief's file list); the permission system refused it and it was not opened (sub-agent's report §1). Every other call stayed within the brief | Report §1; tool calls | Noted; no effect on the output |
| Self-check | Re-run by the orchestrator on B-025..B-037: 13 cases, 0 errors, 0 blocked, 13 warnings (placeholders; B-001 / B-035 share input on purpose, B-035 adds the data-exposure checks) – same as the last log | `check_cases.py … --ids B-025..B-037` | None |
| Citations | `"user_id"` field name of B-033 taken from [API] §5.1 l. 161 (re-opened: `"user_id": 1`); SEC-01..SEC-07 rows cite l. 278–284 | [API], [SRS] | None |
| Meaning | Every kind of the skill's "Security" section and every SEC requirement has a case, a pointer to an earlier case, or an N/A with its source; the auth matrix gives `401` per `## 0`; B-031 (admin token) reads back with `>= 1` because the seed admin's order count is not fixed – the emptied cart is the exact check | §3 check table; B-031 | None |
| B-032, B-033 | B-033's last read-back (`GET /api/orders/my-orders → body length == 0`) is the other user's list; the assertion form cannot name the token (same as B-019); B-032 needs the other user's order id, whose field is named at the audit (§1.1 Q9) | B-032, B-033 rows | Carried to the automation step |
| New markers | `[NEEDS_CONFIRMATION]` on B-028 (how to obtain an expired token) and B-037 (may the API refuse an address holding HTML) | Flags | Raised with the student at the end of the case sub-steps |
