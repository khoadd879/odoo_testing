# Progress

Most recent entry first.

---

## E001 — Clean Odoo 19 storefront foundation — done

### Scope

Reset only the isolated `odoo_fashion` project after verified backups,
remove the previous AI/CRM module from the active repo, and create a
native Odoo 19 eCommerce foundation.

### Backup evidence — 2026-07-24

Backup directory:
`/home/khoa/Company/odoo_testing_backups/20260724_092700`

| Archive | Size | SHA-256 |
|---|---:|---|
| `repository-full.tar.gz` | 332 KB | `7a1735aa177bbf6421861e83de8e2e75e4a868cc1da5c517140a483dd1bdbf85` |
| `odoo_fashion_db.tar.gz` | 35 MB | `3903c625fd1475d62fff60f120513615be365a996edf240957c9892a30b6bea4` |
| `odoo_fashion_data.tar.gz` | 3.3 MB | `d63ccf7915cec05f336d66ac75617076386cb7d064ec8a237c73c5e298965f2c` |

All three archives passed `gzip -t`; tar listings confirmed repository,
PostgreSQL data, and Odoo filestore content.

### Reset evidence

- `docker volume rm odoo_fashion_db odoo_fashion_data` removed exactly
  the two project-owned volumes.
- A following filtered `docker volume ls` returned no matching volume.
- The previous `fashion_ai_sales` module and root tests were moved into
  the timestamped backup directory.

### Delivered

- New module: `custom_addons/fashion_ecommerce`
- Native dependencies: `website_sale`, `website_sale_stock`
- New homepage, responsive SCSS, owned hero asset, four categories,
  size/color attributes, and eight published starter products.
- Default company locale is Vietnam with VND storefront prices.
- Odoo 19 and PostgreSQL 15 are healthy under `odoo_fashion`.

### Verification evidence — 2026-07-24

- Module install: exit `0`; `fashion_ecommerce` loaded successfully.
- Odoo shell: `MODULE_STATE=installed`, `PRODUCT_TEMPLATES=8`,
  `PUBLISHED=8`, `VARIANTS=56`.
- Locale: `COMPANY_COUNTRY=VN`, `COMPANY_CURRENCY=VND`,
  `VND_ACTIVE=True`.
- Public HTTP: `/`, `/shop`, hero asset, and a product detail returned
  `200`; shop contained eight cards and prices ending in `₫`.
- Frontend CSS: bundle compiled successfully and contains `fe-home`
  plus `hero-fashion.webp`.
- Odoo tests: three test methods, `0 failed`, `0 errors`.
- `./scripts/agent_check.sh`: `21 passed`, `0 failed`.
- `docker compose -p odoo_fashion ps`: Odoo and PostgreSQL healthy.

### Blockers

None open. Resolved during verification:

- `PermissionError: '/.local'` at `2026-07-24 02:41:06`: Compose forced
  the wrong numeric Odoo user. Removed the override and recreated only
  the incomplete `fashion_store` database.
- `no such option: --admin-passwd`: Odoo 19 no longer accepts that CLI
  option. Removed it; the master password remains in `odoo.conf`.
- `Incompatible units: 'vh' and 'px'`: Sass evaluated a CSS `min()`.
  Replaced it with `82vh`; the final asset bundle compiles cleanly.
