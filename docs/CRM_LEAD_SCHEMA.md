# CRM Lead Schema (AI context extension)

We **extend** `crm.lead` with `x_ai_*` fields. No custom lead model.

## Fields

| Field                          | Type                          | Notes |
|--------------------------------|-------------------------------|-------|
| `x_ai_source`                  | `Char`                        | Always `"AI Chatbot"` for chatbot-originated leads. |
| `x_ai_session_id`              | `Char`                        | Unique session id from the chatbot widget. |
| `x_ai_budget`                  | `Char`                        | Free-form budget string, e.g. `"1.5tr"`, `"under_2m"`. |
| `x_ai_occasion`                | `Selection`                   | `work`, `party`, `casual`, `wedding`, `sport`, `other`. |
| `x_ai_style`                   | `Char`                        | e.g. `elegant`, `streetwear`, `minimal`. |
| `x_ai_size`                    | `Char`                        | `XS`, `S`, `M`, `L`, `XL`, ... or free-form. |
| `x_ai_color`                   | `Char`                        | e.g. `black`, `white`, `beige`. |
| `x_ai_recommended_products`    | `Many2many product.product`   | Recommendations the chatbot made. |
| `x_ai_chat_summary`            | `Html`                        | Sanitized summary written into the lead description/chatter. |
| `x_ai_customer_intent`         | `Text`                        | `explore` / `buy` / `support` / `chitchat`. |
| `x_ai_followup_hint`           | `Text`                        | Optional hint from the assistant for sales. |

## Stage pipeline (seeded via `data/crm_stage_data.xml`)

```
New AI Lead -> Needs Contact -> Contacted -> Quotation Sent -> Won
                                                          \-> Lost
```

The `New AI Lead` stage is where chatbot-created leads land. The
sequence `crm.stage` is reused; we add a stage whose `sequence` falls
between the existing `New` and `Qualified` stages.

## Activity template

`mail.activity` for the lead:

- `activity_type_id`: `mail.mail_activity_data_call` (or `todo` if call
  type is not installed).
- `summary`: "Call/message AI fashion lead".
- `note`: bullet list with phone, need, recommended products, follow-up
  hint.
- `date_deadline`: today + 1 day.
- `user_id`: configurable per website (`x_ai_salesperson_id` on the
  website; falls back to the lead's default salesperson).

## Security
- `crm.lead` stays under the standard CRM access groups.
- New fields are readable to the CRM user group; not exposed to the
  portal/public user (no `sudo()` in controllers).
- The chatbot controller never queries leads with `sudo()`.

## Migration / upgrade
- Adding the fields is non-destructive: `_inherit = 'crm.lead'`.
- On module install, run `crm.stage` seed loader once.
- The `mail.activity` rule uses native fields only — no custom
  `mail.activity.type`.