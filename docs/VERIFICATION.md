# Verification

## Standard commands

```bash
docker compose -p odoo_fashion config
docker compose -p odoo_fashion up -d
./scripts/update-module.sh fashion_ecommerce
docker compose -p odoo_fashion ps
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

## Mechanical storefront checks

After upgrading to `19.0.2.0.1`, verify:

- the website name is `Tisoha Cơ Khí`;
- the industrial hero and header wordmark render;
- six internal and six public mechanical categories exist;
- exactly 24 project-owned mechanical templates are active, published,
  saleable, purchasable, storable, and have unique internal references;
- all 24 native product images contain JPEG data;
- the eight legacy fashion templates are archived and unpublished;
- 24 SKUs each have exactly 10 units in `WH/Stock`;
- 24 manual Buy rules use Min 5 and Max 20;
- native cart validation caps requested quantity to available stock and
  rejects an out-of-stock SKU;
- the Tisoha sale, invoice, and delivery QWeb documents render.

Public smoke checks:

```bash
curl -fsS -o /dev/null -w "%{http_code}\n" http://localhost:8070/
curl -fsS -o /dev/null -w "%{http_code}\n" http://localhost:8070/shop
curl -fsS -o /dev/null -w "%{http_code}\n" \
  http://localhost:8070/shop/tck-ct-001-bo-co-le-vong-mieng-14-chi-tiet-10
curl -fsS http://localhost:8070/ | grep -F "Thiết bị chuẩn"
curl -fsS http://localhost:8070/ | grep -F \
  "mechanical/categories/hand-tools.webp"
find custom_addons/fashion_ecommerce/static/src/img/mechanical/products \
  -maxdepth 1 -type f -name '*.webp' | wc -l
```

Expected: three HTTP `200` responses, six category photographs, 24
local WebP product assets, VND prices, and no chatbot DOM.

## Completion gate

Do not mark the mechanical pivot done unless:

- the module update and all module tests exit `0`;
- the Odoo/PostgreSQL stack is healthy;
- homepage, shop, product, and static assets return HTTP `200`;
- database category, catalog, stock, and replenishment counts match;
- recent Odoo service logs contain no traceback or critical entry;
- `./scripts/agent_check.sh` exits `0`.
