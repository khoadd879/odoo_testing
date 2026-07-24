# Tisoha Cơ Khí

Tisoha Cơ Khí is an Odoo 19 storefront for mechanical tools, workshop
equipment, welding, measuring, consumables, and industrial safety. It
uses native `website_sale` and `website_sale_stock`; the custom module
owns only project-specific branding, homepage content, styling,
categories, catalog data, Vietnam/VND defaults, and reproducible stock.
Every starter SKU begins with 10 units and the native cart prevents
orders above available stock.

The starter catalog contains 24 products across six categories with
locally stored, project-generated photography. Generation prompts and
production-use notes are recorded in `docs/ASSET_NOTES.md`; replace
demo specifications and images with supplier-approved data before
commercial launch.

## Quick start

```bash
docker compose -p odoo_fashion up -d db
./scripts/update-module.sh fashion_ecommerce --install
docker compose -p odoo_fashion up -d odoo
./scripts/agent_check.sh
```

Open <http://localhost:8070>.

## Layout

- `docker-compose.yml` — isolated Odoo 19/PostgreSQL stack
- `odoo.conf` — local database and server configuration
- `custom_addons/fashion_ecommerce/` — storefront module
- `docs/` — scope, architecture, feature status, and verification
- `scripts/` — module update and project health checks

The project must never mount or modify `/home/khoa/Company/odoo`.
