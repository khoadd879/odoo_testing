# Odoo Architecture

## Target

- Odoo: 19.0 Community
- PostgreSQL: 15
- Database: `fashion_store`
- Custom module: `fashion_ecommerce`

## Native modules

| Module | Responsibility |
|---|---|
| `website` | page rendering, editor, menus, assets, SEO |
| `website_sale` | catalog, product page, cart, checkout, sale orders |
| `website_sale_stock` | product availability and stock-aware storefront |
| `sale` | quotations and sales orders |
| `stock` | variant inventory and delivery operations |
| `purchase` | vendors, RFQs, purchase orders, and purchase prices |
| `purchase_stock` | Buy route, RFQ procurement, and incoming receipts |
| `delivery` | checkout delivery methods |
| `payment` / `website_payment` | payment-provider flow |
| `portal` | customer order access |

## Custom module boundary

`custom_addons/fashion_ecommerce` contains no custom business model
and no custom cart, checkout, payment, or order controller.

It provides:

- an inherited `website.homepage` template;
- namespaced storefront SCSS;
- original Tisoha logo/favicon assets and an owned hero image;
- website categories;
- Size and Color attributes;
- eight starter product templates.
- installation/migration helpers for company identity and reproducible
  initial variant stock.
- installation/migration helpers for native Purchase and one manual
  Buy replenishment rule per starter variant.

## Product modeling

Only Size and Color use `create_variant=always`. A template such as
four sizes by two colors creates eight real `product.product` rows,
allowing stock to be tracked per sellable SKU. Merchandising concepts
such as collection, style, or occasion should use website categories,
tags, or future non-variant fields.

The starter records use Odoo 19's native `is_storable` field and
`website_sale_stock`'s `allow_out_of_stock_order=False`. Stock is
initialized through standard `stock.quant` inventory adjustments in
the main warehouse; no custom stock or cart model is introduced.

Replenishment uses Odoo 19's native `stock.warehouse.orderpoint`.
Each starter variant at `WH/Stock` has Min 5, Max 20, a manual trigger,
and the standard `purchase_stock.route_warehouse0_buy` route. The
project does not implement a custom procurement scheduler or purchase
model. Manual mode is required until real vendor and cost data exists.

## Search decision

Odoo 19 core already provides the complete storefront, variants,
checkout, delivery, order, and stock flows. OCA 19 offers optional
extensions such as brand filters, legal acceptance, and stock
availability, but none is required for the clean bootstrap feature.
