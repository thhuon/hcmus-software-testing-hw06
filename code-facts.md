# Facts taken from the system's code or from running it

**Read only from the audit step on** (audit, automation, runs, triage, bug reports). Never give this file to an agent in the generation steps, and never use a fact here as an expected result (`skills/shared-rules.md` §1, `CLAUDE.md` › Source of truth).

| Fact | Where it comes from | Used for |
| --- | --- | --- |
| Every start of the backend drops and re-seeds the database: `database.js` calls `initDatabase()` when it is loaded (l. 117), `server.js` loads it (l. 4), and `initDatabase()` drops every table (l. 15–20), creates them again and seeds categories, users and products (l. 23–101) | Verified on 08/12/2026 by reading `eshop-sut/backend/database.js` and `server.js` at upstream commit `85af3ba` (automation design of pool A) | Test data reset between runs: restart the backend |
| The database is SQLite, file `eshop-sut/backend/database.sqlite` | Moved from `CLAUDE.md` on 08/12/2026 (file name in the backend folder) | Locating the data when a run must be inspected |
| Observation, not a test result: the seed users are inserted with their password as given (`'Admin123!'`, `'Test1234!'`, `database.js` l. 92–93). How `POST /api/register` and `POST /api/reset-password` store a password was not read | Read on 08/12/2026, `database.js` l. 90–94 | SEC-01 ("Mật khẩu không được lưu dưới dạng plaintext") cannot be observed through the API (pool A §3 check table); the student decides whether this code observation goes into the report. It is not a bug of an automated test |
