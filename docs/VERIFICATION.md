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

## Completion gate

Do not mark E001 done unless:

- the stack is healthy;
- module installation succeeds;
- homepage/shop/product pages return HTTP 200;
- homepage contains the new copy and no chatbot DOM/route;
- product and variant counts match fresh database evidence;
- logs are clean;
- `agent_check.sh` exits 0.
