# Verification

## E001 commands

```bash
docker compose -p odoo_fashion config
docker compose -p odoo_fashion up -d db
./scripts/update-module.sh fashion_ecommerce --install
docker compose -p odoo_fashion up -d odoo
docker compose -p odoo_fashion ps

curl -fsS -o /dev/null -w "%{http_code}\n" http://localhost:8070/
curl -fsS -o /dev/null -w "%{http_code}\n" http://localhost:8070/shop

docker compose -p odoo_fashion logs --tail=200 odoo
./scripts/agent_check.sh
```

Run module tests with the public server temporarily stopped so
`HttpCase` can bind its own HTTP port:

```bash
docker compose -p odoo_fashion stop odoo
docker compose -p odoo_fashion run --rm odoo \
  odoo -d fashion_store --config=/etc/odoo/odoo.conf \
  --addons-path=/usr/lib/python3/dist-packages/odoo/addons,/mnt/custom_addons \
  -u fashion_ecommerce --test-enable \
  --test-tags /fashion_ecommerce --stop-after-init
docker compose -p odoo_fashion up -d odoo
```

## Database checks

Use Odoo shell or PostgreSQL to verify:

- module `fashion_ecommerce` is installed;
- exactly eight project-owned `product.template` records exist;
- all eight are published;
- Size has four values and Color has five values;
- only Size and Color generate variants.
- the default company country is Vietnam and its currency is VND.

## E002A image checks

After upgrading `fashion_ecommerce`, use Odoo shell to confirm that all
eight project-owned templates have a non-empty `image_1920`. Then check
the public pages and native resized image endpoints:

```bash
curl -fsS http://localhost:8070/ | grep -F "products/linen-shirt.webp"
curl -fsS http://localhost:8070/shop | \
  grep -o '/web/image/product.product/[^"?]*' | sort -u
find custom_addons/fashion_ecommerce/static/src/img/products \
  -maxdepth 1 -type f -name '*.webp'
```

The expected result is four local category images on the homepage,
eight native product image URLs in the shop, and eight local WebP files.

## E002B brand and inventory checks

After upgrading to `19.0.1.2.0`, use Odoo shell to verify that:

- the company and website name are `Tisoha`;
- company email, phone, and city match the supplied values;
- the company logo, website logo, and favicon are non-empty;
- all eight templates have `is_storable=True`,
  `allow_out_of_stock_order=False`, and `show_availability=True`;
- exactly 56 project variants exist and each has 10 units in
  `WH/Stock`, for a total of 560.

The `TestStorefront.test_seed_inventory_blocks_overselling` test also
calls Odoo's native website-sale quantity validator. It verifies both
quantity capping (11 requested, 10 allowed) and rejection at zero stock
(1 requested, 0 allowed).

## E002C sales PDF checks

After upgrading to `19.0.1.3.2`, confirm that:

- `base.main_company.external_report_layout_id.key` is
  `fashion_ecommerce.external_layout_tisoha`;
- `report.url` is `http://127.0.0.1:8069`;
- all eight starter `image_1920` values start with a JPEG signature;
- the four principal Tisoha report views are active.

Render actual PDFs with these native report actions:

- `sale.action_report_saleorder`;
- `account.account_invoices`;
- `stock.action_report_delivery`.

Use `pdfinfo` to confirm A4 output and `pdftotext` to check the labels
`BÁO GIÁ / SALES ORDER`, `HÓA ĐƠN / INVOICE`, and
`PHIẾU GIAO HÀNG / DELIVERY`. Rasterize the first page for a visual
check of the logo, product thumbnails, totals, contact block, and page
footer. Create preview records in a temporary transaction and roll it
back after rendering.

## E002D Purchase and replenishment checks

After upgrading to `19.0.1.4.2`, use Odoo shell to confirm that:

- `purchase` and `purchase_stock` are installed;
- the Purchase root menu and RFQ action exist;
- all eight starter templates have `purchase_ok=True`;
- exactly 56 active `stock.warehouse.orderpoint` records cover the 56
  starter variants at the main `WH/Stock` location;
- every rule has Min 5, Max 20, trigger `manual`, route `Buy`, and a
  resolved stock rule whose action is `buy`;
- the rule creator is the administrator rather than superuser `#1`,
  so native cleanup does not delete these persistent manual rules;
- current stock remains 10 per variant and current suggested quantity
  is zero;
- no vendor price record or RFQ was invented.

For calculation evidence, use a temporary transaction to set one
variant to 4 units, invalidate the orderpoint quantity fields, and
confirm `qty_to_order=16`. Roll back the transaction and verify the
live quantity is 10 again.

The operator paths are:

- **Inventory → Operations → Replenishment** for proposals;
- **Purchase → Orders → Requests for Quotation** for RFQs;
- **Inventory → Operations → Receipts** for incoming goods.

Do not click **Order** until the product has an approved vendor,
purchase price, purchase unit, and lead time.

## Completion gate

Do not mark E001 done unless:

- the stack is healthy;
- module installation succeeds;
- homepage/shop/product pages return HTTP 200;
- homepage contains the new copy and no chatbot DOM/route;
- product and variant counts match fresh database evidence;
- logs are clean;
- `agent_check.sh` exits 0.
