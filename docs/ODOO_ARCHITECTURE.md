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
| `theme_vehicle` | official responsive theme, Oswald typography, and flat control foundation |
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

- activation and industrial adaptation of Odoo's official Vehicle theme;
- inherited homepage and header templates;
- namespaced storefront SCSS;
- original Tisoha Cơ Khí logo/favicon assets and generated industrial
  hero/category/product imagery;
- six internal and six website categories;
- 24 single-SKU starter product templates with unique references;
- installation/migration helpers for company identity and reproducible
  initial SKU stock;
- installation/migration helpers for native Purchase and one manual
  Buy replenishment rule per starter SKU.
- inherited native sale, invoice, and delivery report templates.

## Product modeling

The starter catalog uses one `product.product` SKU per
`product.template`. Mechanical options such as voltage, diameter,
material, pack size, or model should create variants only when each
combination is separately stocked, purchased, priced, or delivered.
General classification remains in categories/tags so it does not
create unnecessary SKU combinations.

The starter records use Odoo 19's native `is_storable` field and
`website_sale_stock`'s `allow_out_of_stock_order=False`. Stock is
initialized through standard `stock.quant` inventory adjustments in
the main warehouse; no custom stock or cart model is introduced.

Replenishment uses Odoo 19's native `stock.warehouse.orderpoint`.
Each starter SKU at `WH/Stock` has Min 5, Max 20, a manual trigger,
and the standard `purchase_stock.route_warehouse0_buy` route. The
project does not implement a custom procurement scheduler or purchase
model. Manual mode is required until real vendor and cost data exists.

The technical names `fashion_ecommerce`, `fashion_store`, and
`odoo_fashion` are intentionally retained. Renaming an installed module
or its external IDs would add migration risk without customer-facing
benefit. The migration archives the eight previous fashion templates
and their replenishment rules instead of deleting them, preserving any
historical document references.

## Search decision

Odoo 19 core already provides the complete storefront, variants,
checkout, delivery, order, and stock flows. OCA 19 offers optional
extensions such as brand filters, legal acceptance, and stock
availability, but none is required for the clean bootstrap feature.
