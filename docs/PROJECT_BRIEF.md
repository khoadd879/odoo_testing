# Fashion AI Sales — Project Brief

## TL;DR
A standalone Odoo 17 project that runs a clothing eCommerce site with an
embedded AI sales chatbot. The chatbot recommends products from the real
Odoo catalog and converts high-intent visitors into CRM leads for the
sales team to follow up by phone or message.

## Why
- Validate that a chat-first sales funnel can run on top of stock Odoo
  (Website, eCommerce, Sales, CRM) without bespoke CRM/ecommerce code.
- Keep the existing Odoo project on this machine untouched.
- Have a clean, repeatable demo path for the sales team.

## Out of scope (this repo)
- Replacing the CRM, eCommerce, or Sales modules with custom ones.
- Patching Odoo core or OCA modules.
- Multi-tenant / multi-company plumbing.
- Production-grade observability, backups, secrets management.

## Success looks like
- Visitor hits `/shop`, chats with the assistant, sees real products.
- Visitor shares name + phone → a CRM lead appears with the chat
  context, recommended products, and a follow-up activity.
- Salesperson opens the lead, sees the context, creates a quotation.

## Repo boundaries
- Lives in `/home/khoa/Company/odoo_testing`.
- Compose project name `odoo_fashion`. Volumes `odoo_fashion_db`,
  `odoo_fashion_data`. Container names `odoo_fashion_db`,
  `odoo_fashion_app`. Host port `8070` for Odoo.
- Must not import, mount, or reference anything under
  `/home/khoa/Company/odoo/`.

## Feature index
See `docs/FEATURE_LIST.json` and `docs/PROGRESS.md`.