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
| `delivery` | checkout delivery methods |
| `payment` / `website_payment` | payment-provider flow |
| `portal` | customer order access |

## Custom module boundary

`custom_addons/fashion_ecommerce` contains no custom business model
and no custom cart, checkout, payment, or order controller.

It provides:

- an inherited `website.homepage` template;
- namespaced storefront SCSS;
- an owned hero image;
- website categories;
- Size and Color attributes;
- eight starter product templates.

## Product modeling

Only Size and Color use `create_variant=always`. A template such as
four sizes by two colors creates eight real `product.product` rows,
allowing stock to be tracked per sellable SKU. Merchandising concepts
such as collection, style, or occasion should use website categories,
tags, or future non-variant fields.

## Search decision

Odoo 19 core already provides the complete storefront, variants,
checkout, delivery, order, and stock flows. OCA 19 offers optional
extensions such as brand filters, legal acceptance, and stock
availability, but none is required for the clean bootstrap feature.
