# Facts taken from the system's code or from running it

**Read only from the audit step on** (audit, automation, runs, triage, bug reports). Never give this file to an agent in the generation steps, and never use a fact here as an expected result (`skills/shared-rules.md` §1, `CLAUDE.md` › Source of truth).

| Fact | Where it comes from | Used for |
| --- | --- | --- |
| Every start of the backend drops and re-seeds the database. Seed data are created by `eshop-sut/backend/database.js` | Moved from `CLAUDE.md` on 08/12/2026. It was written when the project was set up from the earlier homework, and the line did not record its own source: `Not verified` in this project until it is checked against `database.js` in the automation step | Test data reset between runs (restart the backend) |
| The database is SQLite, file `eshop-sut/backend/database.sqlite` | Moved from `CLAUDE.md` on 08/12/2026 (file name in the backend folder) | Locating the data when a run must be inspected |
