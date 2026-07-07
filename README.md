# Fashion AI Sales

Standalone Odoo project that pairs a clothing eCommerce site with an
AI sales assistant. The assistant chats with visitors on the public
website, recommends real products from the Odoo catalog, and turns
high-intent visitors into CRM leads with a follow-up activity for the
sales team.

This repo is intentionally isolated from any other Odoo project on
this machine. See `AGENTS.md` for the binding workflow rules and
`docs/PROJECT_BRIEF.md` for the business context.

## Quick start

```bash
docker compose -p odoo_fashion up -d
./scripts/agent_check.sh
```

Open <http://localhost:8070>.

## Layout

- `docker-compose.yml` — compose project `odoo_fashion`, ports 8070/8073/5433
- `odoo.conf` — Odoo server config
- `custom_addons/` — custom Odoo modules (only `fashion_ai_sales` lives here)
- `docs/` — single source of truth for features, progress, schema
- `scripts/` — `agent_check.sh`, `update-module.sh`

## Status

Bootstrap (F001). See `docs/PROGRESS.md`.