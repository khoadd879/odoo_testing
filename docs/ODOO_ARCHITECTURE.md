# Odoo Architecture

## Native modules we depend on (do not replace)

| Module                    | What we get                                      |
|---------------------------|--------------------------------------------------|
| `website`                 | Public pages, theme, snippets, assets bundling   |
| `website_sale`            | `/shop`, cart, checkout, product variants         |
| `sale`                    | `sale.order`, quotations                          |
| `crm`                     | `crm.lead`, stages, activities                    |
| `mail`                    | Chatter, `mail.activity`                          |
| `product`                 | `product.template`, `product.product`, variants   |
| `contacts` (mail/portal)  | `res.partner` for customer records                |
| `website_form` (optional) | Form submission scaffolding, if helpful           |

## Custom module: `fashion_ai_sales`

Path: `custom_addons/fashion_ai_sales/`. Depends only on the native
modules above.

Owns **only** the things Odoo does not already provide:

- `controllers/main.py` — public `/chatbot/message` endpoint.
- `models/chat_session.py` — chat session + lead summary.
- `models/crm_lead.py` — `_inherit = 'crm.lead'` to add AI context fields.
- `services/recommend.py` — rule-based product recommendation from
  catalog (later, the LLM-backed recommender plugs in here).
- `views/chatbot_templates.xml` — chatbot widget snippet + assets.
- `views/crm_lead_inherit.xml` — fold-out AI context section on lead form.
- `data/crm_stage_data.xml` — AI-specific lead stages.
- `security/ir.model.access.csv` — access rules.

## Public chatbot widget

- Lives in `fashion_ai_sales/views/chatbot_templates.xml` as a
  `website.s_chart` snippet, registered via `__manifest__.py` assets.
- Bundled JS/CSS in `fashion_ai_sales/static/src/`.
- Posts JSON to `/chatbot/message` (CSRF exempted for public users via
  the controller decorator).

## Data model summary

```
crm.lead  +x_ai_source, x_ai_budget, x_ai_occasion, x_ai_style,
          +x_ai_size, x_ai_color,
          +x_ai_recommended_products (Many2many product.product),
          +x_ai_chat_summary (Html),
          +x_ai_customer_intent (Text),
          +x_ai_session_id (Char)
```

`x_ai_recommended_products` is the link between chatbot output and the
catalog, so sales can convert the lead into a quotation with one click.

## Why extend, not replace

`crm.lead` already has stage pipeline, activities, partner link, and
quotation conversion. Re-implementing any of this as a custom model
would duplicate logic, miss mail tracking, and break the standard Odoo
mobile app. Same logic for `sale.order` and `product.product`.