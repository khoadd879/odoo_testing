# Tisoha eCommerce — Project Brief

## Goal

Build a clean, mobile-friendly storefront for the Tisoha fashion brand
on Odoo 19 using native eCommerce capabilities before adding
automation or AI.

## Success

- A visitor can browse `/shop`, open a product, select size/color, add
  it to the cart, and complete the native checkout flow.
- Products, stock, orders, delivery, and payment remain standard Odoo
  records and workflows.
- The storefront has project-owned branding and content without
  forking Odoo core.
- The stack remains isolated from `/home/khoa/Company/odoo`.

## Initial scope

- Odoo 19 Community, PostgreSQL 15
- `website_sale` and `website_sale_stock`
- branded homepage and storefront styles
- website categories
- size and color product variants
- eight reproducible starter products
- inventory tracking with 10 units per starter variant
- native cart enforcement when a variant is out of stock

## Deferred

- real payment-provider credentials
- production shipping integrations
- final product photography and complete commercial catalog
- chatbot, AI recommendations, and CRM lead automation
- production proxy, TLS, backups, and monitoring
