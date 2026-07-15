## Project Orchestrator

Use the installed `$project-orchestrator` Skill whenever work creates, extends, migrates, refactors, or takes over a software project.

Before implementation:

1. Read `PROJECT_STATE.md`, `DEVELOPMENT_RULES.md`, and every project specification they index.
2. Audit existing code and uncommitted changes before proposing structure changes.
3. Ask one material question at a time unless the active phase is explicitly automatic.
4. Do not implement unless `PROJECT_STATE.md` records `Execution Approved: yes`.

For each approved milestone, follow: read contract → implement → test → self-check → update decisions and state → report.

Require separate approval for production, payment, destructive data, external messaging, permissions, and credentials.
