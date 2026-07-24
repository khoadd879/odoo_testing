# Tisoha Cơ Khí — Project Brief

## Goal

Operate a clean, mobile-friendly mechanical supply store on Odoo 19
using native eCommerce, inventory, sales, delivery, and purchasing.

## Success

- A visitor can browse `/shop`, filter by mechanical category, open a
  product, add a stock-tracked SKU to the cart, and use native checkout.
- Products, stock, orders, delivery, and payment remain standard Odoo
  records and workflows.
- The storefront has an industrial Tisoha Cơ Khí identity without
  forking Odoo core or replacing administrator-uploaded logos.
- The stack remains isolated from `/home/khoa/Company/odoo`.

## Current scope

- Odoo 19 Community, PostgreSQL 15
- `website_sale` and `website_sale_stock`
- official `theme_vehicle` foundation with Tisoha industrial overrides
- industrial homepage, header, storefront, and PDF styles
- six mechanical website and internal product categories
- 24 reproducible starter SKUs with codes, descriptions, prices, and
  local photography
- inventory tracking with 10 units per starter SKU
- manual Buy replenishment rules at Min 5 and Max 20
- native cart enforcement when a SKU is out of stock

The technical module/database/Compose identifiers retain the historical
`fashion_*` names so the installed database and external IDs can be
upgraded safely. They are implementation details and are not visible
to customers.

## Deferred

- real payment-provider credentials
- production shipping integrations
- supplier-approved specifications, purchase prices, and final catalog
- chatbot, AI recommendations, and CRM lead automation
- production proxy, TLS, backups, and monitoring
