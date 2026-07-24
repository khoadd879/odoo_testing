# Progress

Most recent entry first.

---

## E008 — Readable Vietnamese hero typography — done

### Scope

Improve the mechanical hero headline so its Vietnamese diacritics and
line breaks remain readable across desktop and mobile layouts.

### Delivered

- The headline is split into two semantic line spans, giving desktop
  layouts a stable two-line composition without accidental third-line
  wrapping.
- Heading line-height increased from `0.96` to `1.10`, negative letter
  spacing was reduced, word spacing was added, and the maximum desktop
  size was lowered from `7rem` to `6.2rem`.
- The mobile font scale and line-height now allow safe wrapping at
  narrow widths without overlapping Vietnamese accents.
- Module version advanced to `19.0.2.1.2`, and the public-page test now
  verifies that the controlled headline structure is rendered.

### Verification evidence — 2026-07-24

- `./scripts/update-module.sh fashion_ecommerce`: exit `0`; module
  upgraded to `19.0.2.1.2` and the homepage view loaded successfully.
- Public homepage returned `200` and contains two
  `tm-hero__headline-line` elements.
- Headless Chrome visual review passed at desktop `1680 × 1000` and
  mobile `390 × 844`; accents no longer overlap and no horizontal
  overflow is present.
- Odoo tests: nine test methods, `0 failed`, `0 errors`; test statistics
  report 11 tests.

### Blockers

None.

---

## E007 — Vehicle-based mechanical storefront theme — done

### Scope

Adopt Odoo 19's official Vehicle theme as the active website theme,
then adapt it to the existing Tisoha mechanical catalog without
replacing products, inventory, checkout, reports, or owner branding.

### Delivered

- `theme_vehicle` is an explicit storefront dependency and is activated
  reproducibly on both existing and fresh databases.
- The Vehicle palette is replaced with Tisoha charcoal, steel, white,
  and safety-amber colors while retaining the theme's Oswald typography,
  flat controls, and responsive layout foundation.
- The desktop and mobile headers, hero, navigation, buttons, category
  area, product cards, and footer now form one industrial visual system.
- The header renders the live Tisoha logo/wordmark and actual company
  phone instead of Odoo's placeholder contact number.
- Theme activation preserves `Tisoha Cơ Khí` as the website name and
  leaves all 24 mechanical SKUs and their stock records unchanged.
- Upgrade migrations `19.0.2.1.0` and `19.0.2.1.1` switch the theme and
  preserve the website identity safely.

### Verification evidence — 2026-07-24

- Module upgrade: exit `0`; Odoo installed `theme_common` and
  `theme_vehicle`, unloaded `theme_default`, loaded the Vehicle stream
  for website `1`, and applied version `19.0.2.1.1`.
- Odoo shell: active website theme is `theme_vehicle`; both theme
  modules are installed; storefront module version is `19.0.2.1.1`;
  the catalog still contains 24 active `TCK-*` products.
- Public HTTP: homepage and shop returned `200`; compiled CSS contains
  Oswald, the Tisoha `#f3a712` palette, and the mechanical hero; header
  HTML contains `tel:1234567890`.
- Headless Chrome visual review passed at desktop `1440 × 1000`, mobile
  `390 × 844`, and shop `1440 × 1000`.
- Odoo tests: nine test methods, `0 failed`, `0 errors`; the new test
  verifies the Vehicle theme, upstream theme, and palette asset.
- `./scripts/agent_check.sh`: `31 passed`, `0 failed`; both services are
  healthy and recent Odoo logs contain no traceback or module error.

### Blockers

None.

---

## E006 — Owner-supplied Tisoha logo — done

### Scope

Replace the generated mechanical mark with the exact transparent PNG
supplied by the owner and apply it consistently across Odoo.

### Delivered

- The supplied 40 × 40 transparent PNG is now the company/report logo,
  website logo, and favicon source.
- The website header continues to render `Tisoha Cơ Khí` beside the
  symbol on desktop and mobile.
- The obsolete generated SVG marks were removed so there is only one
  active logo source.
- Upgrade migration `19.0.2.0.1` intentionally applies the requested
  logo once; future upgrades recognize it as module-owned and continue
  preserving later administrator uploads.
- Source path, output paths, dimensions, processing mode, and SHA-256
  are recorded in `docs/ASSET_NOTES.md`.

### Verification evidence — 2026-07-24

- Module upgrade: exit `0`; Odoo ran migration `19.0.2.0.1` and logged
  that the owner-supplied logo was applied to company, website, favicon,
  and reports.
- Odoo shell: module installed at `19.0.2.0.1`; decoded company and
  website logo SHA-256 both equal
  `e7878d6d388c0f415a443e130a5c7b340d2c1c3b231f906014e65b4be5673a25`.
- Native website logo endpoint returned a transparent 40 × 40 PNG.
- Headless Chrome desktop and mobile screenshots confirmed the gold
  logo and adjacent `Tisoha Cơ Khí` wordmark render correctly.
- Odoo tests: eight test methods, `0 failed`, `0 errors`; identity tests
  compare company and website logo bytes to the project asset, and
  report tests render all three document families.
- `./scripts/agent_check.sh`: `30 passed`, `0 failed`; both services are
  healthy and recent Odoo logs contain no traceback or module error.

### Blockers

None.

---

## E005 — Tisoha mechanical storefront pivot — done

### Scope

Replace the customer-facing fashion demo with a coherent mechanical
supply store while preserving native Odoo workflows, historical records,
administrator-uploaded branding, and database upgrade safety.

### Delivered

- The visible identity is now `Tisoha Cơ Khí`, with an original
  steel/amber mechanical logo, symbol-plus-text header, industrial hero,
  category grid, metrics, and responsive storefront styling.
- Six internal and website categories cover hand tools, power tools,
  welding, measuring, cutting/abrasive consumables, and industrial
  safety.
- The active catalog contains 24 published, stock-tracked, purchasable
  products with unique `TCK-*` references, VND prices, descriptions,
  locally generated images, and PDF-safe JPEG derivatives.
- Every mechanical SKU begins with 10 units in `WH/Stock`, blocks
  overselling, and has a manual Buy rule with Min 5 and Max 20.
- The eight previous fashion templates and their replenishment rules
  are archived instead of deleted, preserving historical references.
- The sale, invoice, and delivery templates now use the industrial
  brand palette and mechanical copy.
- Technical identifiers such as `fashion_ecommerce` remain unchanged
  so the installed database and OEC.sh upgrade path remain safe.
- Image generation prompts, output paths, and demo-asset limitations
  are recorded in `docs/ASSET_NOTES.md`.

### Verification evidence — 2026-07-24

- Module upgrade: exit `0`; Odoo installed version `19.0.2.0.0` and ran
  the migration that archived `8` legacy templates, seeded `24`
  mechanical SKUs, and configured `24` manual Buy rules.
- Odoo shell: `CATALOG 24/24/24/24`, six expected public categories,
  six expected internal categories, `24/24` JPEG product images, and
  all 24 internal references are unique.
- Odoo shell: stock Min/Max/Total is `10/10/240`; exactly `24` active
  rules use Min `[5.0]`, Max `[20.0]`, trigger `manual`, and route `Buy`.
- Odoo shell: all `8` legacy templates exist only as archived,
  unpublished, non-saleable records.
- Public HTTP: homepage, shop, first product, and hero asset returned
  `200`; homepage HTML contains the mechanical headline, six category
  images, and the live `tm-header-wordmark`.
- Odoo tests: eight test methods, ten assertions groups, `0 failed`,
  `0 errors`. Coverage includes public pages, catalog migration,
  inventory/overselling, replenishment, identity, locale, and reports.
- `./scripts/agent_check.sh`: `30 passed`, `0 failed`; Odoo and
  PostgreSQL are healthy and recent service logs are clean.

### Blockers

No implementation blocker. Before real sales, replace demo
specifications and prices with approved supplier data, add vendors and
purchase costs, then configure delivery and payment providers under
E002/E003.

---

## E002D — Purchase and bulk replenishment rules — done

### Scope

Enable Odoo's native Purchase workflow and create maintainable
replenishment rules for the complete Tisoha starter catalog without
inventing vendors, costs, or automatic purchase orders.

### Delivered

- Native `purchase` and `purchase_stock` are installed through the
  storefront module dependency; the Purchase app and RFQ screens are
  available.
- All eight starter templates are enabled for purchasing.
- All 56 size/color variants have one active rule at `WH/Stock`:
  Min `5`, Max `20`, trigger `Manual`, route `Buy`.
- Rules are generated in one idempotent batch by the install hook and
  the `19.0.1.4.2` upgrade migration; no per-variant UI entry is needed.
- The manual trigger intentionally keeps replenishment as an operator
  proposal. No vendor, vendor price, or RFQ is invented.

### Verification evidence — 2026-07-24

- Module upgrade: exit `0`; Odoo ran
  `fashion_ecommerce: Running upgrade [19.0.1.4.2>] post-migrate` and
  logged `Enabled purchasing and configured 56 persistent manual Buy
  replenishment rules with min 5 and max 20`.
- Odoo shell: `fashion_ecommerce`, `purchase`, and `purchase_stock`
  are installed; all eight templates have `purchase_ok=True`.
- Odoo shell: exactly `56` rules cover `56` variants, with Min `[5.0]`,
  Max `[20.0]`, trigger `['manual']`, route `['Buy']`, and procurement
  action `['buy']`.
- All rule records are owned by administrator user `#2`. Calling
  Odoo's cleanup routine in a rolled-back simulation removed `0` rules
  and left all `56`, so they cannot be mistaken for temporary
  superuser-created replenishment rows.
- Native UI records exist for Purchase, Requests for Quotation, and
  Inventory Replenishment.
- A transaction-only stock simulation changed one variant from `10`
  to `4`; Odoo proposed `16` units to reach Max `20`. The transaction
  was rolled back and live stock returned to `10`.
- The starter products have `0` vendor price records and the database
  has `0` RFQs, proving that the safe setup did not invent purchasing
  data or create an order.
- Odoo tests: seven test methods, `0 failed`, `0 errors`; the new test
  covers dependency state, purchasability, all 56 rules, Buy routing,
  and the 4-to-20 replenishment calculation.
- `./scripts/agent_check.sh`: `29 passed`, `0 failed`; Odoo and
  PostgreSQL are healthy and recent Odoo service logs are clean.

### Blockers

No implementation blocker. Before creating a real RFQ from
Replenishment, an administrator must add the actual vendor, purchase
price, vendor lead time, and purchase unit to each applicable product.

---

## E002C — Polished Tisoha sales PDFs — done

### Scope

Replace the generic document appearance with a cohesive Tisoha PDF
system for quotations/sales orders, customer invoices, and delivery
slips while retaining Odoo's native calculations and document logic.

### Delivered

- A project-owned report layout inherits Odoo 19's standard external
  layout and adds a compact Tisoha logo header, charcoal/terracotta
  palette, bilingual document labels, contact details, and page footer.
- Sale-order, invoice, and delivery QWeb templates are inherited rather
  than copied, preserving native taxes, totals, sections, lots,
  packages, backorders, signatures, and payment information.
- Product rows include fashion thumbnails, clearer table headings,
  alternating rows, structured information cards, and emphasized
  totals.
- The Docker-safe internal report URL prevents missing PDF assets.
- Eight module-owned product images have PDF-compatible JPEG
  derivatives. The migration replaces an image only when it still
  exactly matches the original module WebP, preserving administrator
  uploads.

### Verification evidence — 2026-07-24

- Module upgrade: exit `0`; Odoo ran
  `fashion_ecommerce: Running upgrade [19.0.1.3.2>] post-migrate` and
  converted `8` owned images while preserving `0` administrator images.
- Odoo shell: module `installed` at `19.0.1.3.2`; active layout key is
  `fashion_ecommerce.external_layout_tisoha`; all four principal custom
  report views are active; colors are `#292421` and `#C98162`.
- Odoo shell: report URL is `http://127.0.0.1:8069`; all `8/8` starter
  product images have JPEG signatures.
- Actual wkhtmltopdf render: sale order `59,924` bytes, invoice `55,944`
  bytes, and delivery slip `57,003` bytes. Each is a one-page A4 PDF
  and contains its bilingual Tisoha document label.
- Visual review of rasterized first pages confirmed logo, colors,
  product thumbnails, totals, contact block, and pagination.
- Odoo tests: six test methods, `0 failed`, `0 errors`; the report test
  renders all three inherited QWeb documents and checks their branded
  classes and product thumbnails.
- `./scripts/agent_check.sh`: `29 passed`, `0 failed`; Odoo and
  PostgreSQL are healthy and recent Odoo service logs contain no
  traceback, critical entry, or module error.

### Blockers

None. Preview records were created inside a temporary transaction and
rolled back, so no sample customer, order, invoice, delivery, or stock
reservation remains in the database.

---

## E002B — Tisoha identity and stock guard — done

### Scope

Apply the supplied Tisoha company details and an original logo, enable
native variant inventory tracking, seed 10 units for every starter
variant, and prevent customers from ordering above available stock.

### Delivered

- The main company and website are named `Tisoha`; email, phone, and
  city are `tisoha@gmail.com`, `1234567890`, and `HCM`.
- An original Tisoha horizontal logo and square favicon are stored as
  editable SVG and production PNG assets. The raster wordmark uses the
  OFL-licensed Cormorant Garamond typeface; provenance is recorded in
  `docs/ASSET_NOTES.md`.
- All eight starter templates now track inventory, display
  availability, and have `allow_out_of_stock_order=False`.
- All 56 size/color variants have exactly 10 units in `WH/Stock`
  (560 units total).
- The `19.0.1.2.0` migration updates the existing database; the
  post-install hook and XML defaults reproduce the same behavior on a
  fresh database.

### Verification evidence — 2026-07-24

- Module upgrade: exit `0`; Odoo ran
  `fashion_ecommerce: Running upgrade [19.0.1.2.0>] post-migrate`.
- Odoo shell: `COMPANY Tisoha tisoha@gmail.com 1234567890 ... HCM VN
  VND`; company/website logo binaries and favicon are non-empty.
- Odoo shell: `CATALOG 8 56 8 0 8`; all eight templates are storable,
  zero allow overselling, and all eight display availability.
- Odoo shell: `STOCK 56 10.0 10.0 560.0 [10.0]`.
- Native cart guard: requesting 11 units allowed 10; the automated
  zero-stock case requested 1 and allowed 0 with a warning.
- Public HTTP: `/`, `/shop`, and the native website logo endpoint
  returned `200`; page title and header contain `Tisoha`.
- Odoo tests: five test methods, `0 failed`, `0 errors`.
- `./scripts/agent_check.sh`: 26 passed, 0 failed.
- `docker compose -p odoo_fashion ps`: Odoo and PostgreSQL healthy.

### Blockers

None. `HCM` is stored exactly as supplied; no street, district, or
postal code was invented.

---

## E002A — Starter catalog and landing photography — done

### Scope

Add licensed starter photography to all eight project-owned products
and the landing-page category grid without changing the final
commercial catalog scope in E002.

### Delivered

- Eight Pexels source photos were downloaded once, normalized to
  1200 × 1500 WebP assets, and stored locally in the module.
- Every starter `product.template` now uses its corresponding photo
  through native Odoo `image_1920`.
- Fresh installs load the images from `products.xml`; the
  `19.0.1.1.0` migration fills only empty images on an existing
  database, preserving administrator uploads.
- Four landing-page category cards now render responsive local photos
  with readable overlays, descriptive alt text, dimensions, and lazy
  loading.
- Source page, photographer, license, and production-use warning are
  recorded in `docs/ASSET_NOTES.md`.

### Verification evidence — 2026-07-24

- Module upgrade: exit `0`; Odoo ran
  `fashion_ecommerce: Running upgrade [19.0.1.1.0>] post-migrate`.
- Odoo shell: `MODULE_VERSION=19.0.1.1.0`,
  `PRODUCTS=8 WITH_IMAGES=8`; every product image contained non-empty
  binary data.
- Public HTTP: all eight static WebP assets and all eight native
  `/web/image/product.product/.../image_1024` URLs returned `200`.
- Landing HTML contains four distinct local category photo paths.
- Odoo tests: `0 failed`, `0 errors` across three test methods.
- `./scripts/agent_check.sh`: 24 passed, 0 failed.
- `docker compose -p odoo_fashion ps`: Odoo and PostgreSQL healthy.

### Blockers

None. E002 remains pending because these stock photos are placeholders;
final owned product photography, approved SKU data, and reproducible
variant stock are still required.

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
