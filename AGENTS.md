# AGENTS.md — Fashion AI Sales

Harness file for coding agents working on the **Fashion AI Sales** project.
The repo is the single source of truth — agents must read the docs before
touching code and must update them when scope changes.

---

## 1. Project identity

| Field             | Value                                                      |
|-------------------|------------------------------------------------------------|
| Project name      | Fashion AI Sales                                           |
| Docker project    | `odoo_fashion`                                             |
| Host Odoo URL     | http://localhost:8070                                       |
| Odoo container    | internal `8069`, mapped to host `8070`                      |
| Longpolling       | internal `8072`, mapped to host `8073`                      |
| Postgres          | internal `5432`, mapped to host `5433` (only for local debug) |
| AI/FastAPI        | host `9001` → container `9000` (added in later feature)     |
| Custom addons     | `./custom_addons`                                           |
| Repo root         | `/home/khoa/Company/odoo_testing`                           |

**NEVER** touch the legacy project at `/home/khoa/Company/odoo`
(compose project name `odoo`, network `odoo_default`, host port 8069).
No `docker compose down`, no shared volumes, no shared filestore.

---

## 2. Repo layout (bootstrap state)

```
odoo_testing/
├── AGENTS.md                  ← this file
├── README.md
├── docker-compose.yml         ← compose project `odoo_fashion`
├── odoo.conf                  ← Odoo config (addons_path, db, ports)
├── .env.example
├── custom_addons/             ← Odoo custom modules live here
│   └── fashion_ai_sales/      ← F002..F009 module
├── docs/
│   ├── PROJECT_BRIEF.md
│   ├── BUSINESS_FLOW.md
│   ├── ODOO_ARCHITECTURE.md
│   ├── FEATURE_LIST.json
│   ├── CHATBOT_BEHAVIOR.md
│   ├── CRM_LEAD_SCHEMA.md
│   ├── VERIFICATION.md
│   └── PROGRESS.md
└── scripts/
    ├── agent_check.sh         ← mandatory pre-finish check
    └── update-module.sh       ← `./scripts/update-module.sh <module>`
```

---

## 3. Workflow rules (binding)

1. **Read first.** Before any code change, read `docs/PROGRESS.md` and the
   docs for the active feature.
2. **One active feature at a time.** A feature is the smallest
   unit that can be implemented and verified on its own.
3. **No silent completion.** A feature is only `done` when **all** of:
   - Code/config committed.
   - Compose stack running (`docker compose -p odoo_fashion ps`).
   - Module update succeeds if a module is involved.
   - `docs/PROGRESS.md` updated.
   - `docs/FEATURE_LIST.json` evidence updated.
   - Acceptance criteria checked off in this turn's evidence.
4. **Verify before claiming.** Run the actual commands and read the actual
   output. "Should work" is not evidence.
5. **Logs or it didn't happen.** When something fails, capture the log line
   (file + timestamp), root-cause it, and fix the smallest thing first.
6. **No scope creep.** Don't refactor unrelated code, don't preemptively
   build the next feature, don't auto-fix lints unrelated to the active
   feature.
7. **Project isolation.** Never run `docker compose down` on the legacy
   project, never delete a volume you didn't create in this repo, never
   edit `/home/khoa/Company/odoo/**`.

---

## 4. Definition of Done (DoD)

A feature is `done` iff:

- [ ] Code/config is in this repo.
- [ ] `docker compose -p odoo_fashion up -d` works (or already running).
- [ ] Module update succeeds (if a module change is part of the feature).
- [ ] No new traceback in `docker compose -p odoo_fashion logs odoo`.
- [ ] All acceptance criteria from `docs/FEATURE_LIST.json` pass.
- [ ] `docs/PROGRESS.md` has the latest entry for this feature.
- [ ] `docs/FEATURE_LIST.json` carries `status: done` and an `evidence`
      note pointing at the verification command + output snippet.

---

## 5. When stuck

1. Capture the failing command + full error output.
2. Write it under "Blockers" in `docs/PROGRESS.md` — do not retry blindly.
3. Try the smallest fix that addresses the root cause.
4. If you cannot unblock, hand back to the human with the captured
   evidence. **Do not** mark the feature done.

---

## 6. Commands the agent is allowed to run

| Purpose                            | Command                                                            |
|------------------------------------|--------------------------------------------------------------------|
| Start the stack                    | `docker compose -p odoo_fashion up -d`                             |
| Stop the stack (own project only)  | `docker compose -p odoo_fashion stop` (avoid `down` to keep data)  |
| Status                             | `docker compose -p odoo_fashion ps`                                |
| Logs                               | `docker compose -p odoo_fashion logs --tail=200 odoo`              |
| Update module                      | `./scripts/update-module.sh fashion_ai_sales`                      |
| Self-check                         | `./scripts/agent_check.sh`                                         |
| Odoo shell                         | `docker compose -p odoo_fashion exec odoo odoo-bin shell -d <db>`  |

**Forbidden** in this repo:

- `docker compose down` on anything that doesn't say `-p odoo_fashion`.
- Editing anything under `/home/khoa/Company/odoo/`.
- Removing anonymous volumes created by another compose project.
- Binding host ports below `8070` for Odoo, below `5433` for Postgres,
  or anything other than `9001` for the AI sidecar.

---

## 7. First-session checklist (this repo is empty)

Before touching Docker:

1. Confirm the working directory is `/home/khoa/Company/odoo_testing`
   (empty except for `AGENTS.md`).
2. Confirm `docker compose version` works.
3. Confirm ports `8070`, `8073`, `5433`, `9001` are free.
4. Confirm `odoo-document-ai` is still running and we are NOT in
   `/home/khoa/Company/odoo/`.

Then proceed with F001.