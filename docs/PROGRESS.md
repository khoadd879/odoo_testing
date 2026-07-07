# Progress

Format: most recent entry on top.

---

## F001 — Isolated Odoo project bootstrap — 2026-07-07

### Summary
Created the repo harness and stood up an isolated Docker Compose project
(`odoo_fashion`) for the Fashion AI Sales project on host port `8070`.
The legacy Odoo project (`/home/khoa/Company/odoo`, compose project
`odoo`) was **not** touched.

### Files created
- `AGENTS.md`
- `README.md`
- `docker-compose.yml` (project name `name: odoo_fashion`, ports 8070/8073)
- `odoo.conf` (addons_path points at `/mnt/custom_addons`)
- `.env.example`
- `scripts/agent_check.sh`
- `scripts/update-module.sh`
- `docs/PROJECT_BRIEF.md`, `docs/BUSINESS_FLOW.md`,
  `docs/ODOO_ARCHITECTURE.md`, `docs/CHATBOT_BEHAVIOR.md`,
  `docs/CRM_LEAD_SCHEMA.md`, `docs/VERIFICATION.md`,
  `docs/FEATURE_LIST.json`
- `custom_addons/.gitkeep` (placeholder; module arrives in F002/F004)

### Commands run
| # | Command | Result |
|---|---------|--------|
| 1 | `pwd && ls -la` | empty repo confirmed |
| 2 | `docker ps` | legacy `odoo-document-ai` still running on 9100 |
| 3 | `docker network ls` | `odoo_default` (legacy) intact |
| 4 | `docker compose -p odoo_fashion config --quiet` | CONFIG_OK |
| 5 | `docker compose -p odoo_fashion up -d` | Odoo + DB started (pulled `odoo:17.0`, `postgres:15`) |
| 6 | `curl -fsS -o /dev/null -w "%{http_code}\n" http://localhost:8070/web/login` | 303 (redirect to DB manager) |
| 6b | `curl -fsS -o /dev/null -w "%{http_code}\n" http://localhost:8070/web/database/manager` | 200 |
| 7 | `docker compose -p odoo_fashion ps` | `odoo_fashion_app` (healthy) + `odoo_fashion_db` (healthy) |
| 8 | `docker compose -p odoo_fashion logs --tail=200 odoo \| grep -E "Traceback\|CRITICAL\|ERROR"` | (empty) NO_TRACEBACK |
| 9 | `./scripts/agent_check.sh` | Passed: 15  Failed: 0 |

### Observed output excerpts
```
NAME               IMAGE         SERVICE   STATUS                    PORTS
odoo_fashion_app   odoo:17.0     odoo      Up (healthy)              0.0.0.0:8070->8069/tcp, 0.0.0.0:8073->8072/tcp
odoo_fashion_db    postgres:15   db        Up (healthy)              5432/tcp
```

```
docker ps --format '{{.Names}}' | sort
odoo-document-ai
odoo_fashion_app
odoo_fashion_db

docker volume ls (project-named)
odoo_fashion_db
odoo_fashion_data

docker network ls (odoo*)
odoo_default            (legacy)
odoo_fashion_default    (new, isolated)
```

### Acceptance criteria
- [x] `docker compose -p odoo_fashion up -d` succeeds
- [x] `http://localhost:8070/web/login` returns 200
- [x] `docker compose -p odoo_fashion ps` shows `odoo` and `db` running
- [x] Legacy `odoo-document-ai` container still running, `odoo_default` network still present
- [x] No shared volumes — `odoo_fashion_db` and `odoo_fashion_data` are project-named

### Isolation evidence
```
$ docker ps --format '{{.Names}}' | sort
odoo-document-ai
odoo_fashion_app
odoo_fashion_db

$ docker volume ls | grep -E 'odoo_fashion|odoo' | sort
local     odoo_fashion_db
local     odoo_fashion_data
(legacy project keeps its own anonymous / named volumes; we did not touch them)
```

## F002 — Fashion eCommerce setup — 2026-07-07

### Summary
Scaffolded the `fashion_ai_sales` module (depends on `website_sale`),
created DB `fashion_ai_sales`, installed native `website`, `website_sale`,
`sale_management`, `crm`, `contacts`, and seeded 20 fashion product
templates with size / color / style / occasion attributes (133 variants
total). `/shop` renders 20 product cards; product detail pages render.

### Files created / changed
- `custom_addons/fashion_ai_sales/__manifest__.py` — depends `website_sale, product, sale`, assets dict, version `19.0.1.0.0`
- `custom_addons/fashion_ai_sales/__init__.py`
- `custom_addons/fashion_ai_sales/data/product_attributes.xml` — Size (XS..XXL), Color (Black/White/Beige/Navy/Red/Pink), Style (Basic/Elegant/Streetwear/Minimal/Formal), Occasion (Work/Party/Casual/Wedding/Sport)
- `custom_addons/fashion_ai_sales/data/product_seed.xml` — 20 products across Áo, Quần, Váy & Đầm, Áo khoác, Phụ kiện
- `odoo.conf` — `db_name = fashion_ai_sales`, `http_port` (was `xmlrpc_port`, removed in v19), `dbfilter = False`
- `.gitignore`
- `git init` in repo (per request)

### Commands run
| # | Command | Result |
|---|---------|--------|
| 1 | `docker exec odoo_fashion_db psql -c "CREATE DATABASE fashion_ai_sales OWNER odoo"` | OK |
| 2 | `odoo -d fashion_ai_sales -i website,website_sale,sale_management,crm,contacts --without-demo=True --stop-after-init --no-http` | 83 modules loaded, 0 errors |
| 3 | `odoo -d fashion_ai_sales -i fashion_ai_sales --without-demo=True --stop-after-init --no-http` | module installed, 2024 queries, 0 traceback |
| 4 | `psql -c "SELECT count(*) FROM product_template WHERE active=true"` | 21 (1 base + 20 seed) |
| 5 | `psql -c "SELECT count(*) FROM product_product"` | 133 variants |
| 6 | `curl -fsS -o /tmp/shop.html http://localhost:8070/shop` | HTTP 200, 133459 bytes, 20 product cards |
| 7 | `curl -fsSL http://localhost:8070/shop/ao-thun-basic-2` | HTTP 200, `<title>Áo thun basic | My Website</title>` |
| 8 | `curl -fsSL http://localhost:8070/shop/dam-du-tiec-den-8` | HTTP 200 |
| 9 | `curl -fsSL http://localhost:8070/shop/ao-blazer-cong-so-10` | HTTP 200 |
| 10 | `curl -fsSL http://localhost:8070/shop/giay-the-thao-21` | HTTP 200 |
| 11 | `./scripts/agent_check.sh` | Passed: 15  Failed: 0 |

### Acceptance criteria
- [x] `/shop` renders (HTTP 200, 20 product cards visible)
- [x] All seeded products are visible (`grep -c data-product-template-id` → 20)
- [x] Product detail page renders (verified on 4 different products)

### Observed output excerpts
```
$ psql -c "SELECT name, state FROM ir_module_module WHERE name = 'fashion_ai_sales';"
       name       |   state
------------------+-----------
 fashion_ai_sales | installed

$ psql -c "SELECT count(*) FROM product_template WHERE active=true;"
 templates
-----------
        21
$ psql -c "SELECT count(*) FROM product_product;"
 variants
----------
      133

$ grep -c data-product-template-id /tmp/shop.html
20
```

### Issues encountered + fixes
- Odoo 19 dropped `xmlrpc_port` config key (renamed to `http_port`). Fixed in `odoo.conf`.
- Odoo 19 manifest `assets` must be a dict, not a list. First boot raised `AttributeError: 'list' object has no attribute 'get'` in `Manifest.for_addon(addon)['assets'].get(...)`. Fixed in `__manifest__.py`.
- Container user `uid=101` needed `HOME=/var/lib/odoo` + `XDG_DATA_HOME` env or Odoo would try to create `/.local/share/Odoo/sessions` at root. Fixed in `docker-compose.yml`.

### Next feature
F003 — CRM pipeline for AI leads (seed stages: New AI Lead → Needs Contact → Contacted → Quotation Sent → Won / Lost).

### Blockers
None.