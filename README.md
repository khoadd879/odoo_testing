# Fashion eCommerce

Clean Odoo 19 storefront built on native `website_sale` and
`website_sale_stock`. The custom module owns only project-specific
branding, homepage content, styling, product categories, attributes,
Vietnam/VND defaults, and a reproducible starter catalog.

The starter catalog includes locally optimized Pexels photography.
Source, photographer, license, and production-use notes are recorded in
`docs/ASSET_NOTES.md`; replace these placeholders with owned product
photography before commercial launch.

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
