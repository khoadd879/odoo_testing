# Business Flow

## Visitor journey (happy path)

1. **Landing.** Visitor arrives on `/` or `/shop` from an ad, social, or
   search. Sees product grid and the chatbot widget.
2. **Browse.** Visitor clicks through product detail pages (native
   `/shop/product/<slug>`). No chatbot intervention required.
3. **Chat.** Visitor opens the chatbot. The assistant greets in
   Vietnamese by default and asks what occasion they are shopping for.
4. **Qualify.** The assistant asks only what is missing: size, color,
   style, budget. Asks one short question at a time.
5. **Recommend.** The assistant proposes 2–4 products that exist in the
   Odoo catalog, each with name, price, and a one-line reason.
6. **Intent.** When the visitor signals buying intent ("can a sales
   person call me?", "I want to order", "is this available in store?"),
   the assistant asks for **name** and **phone number** (email optional).
7. **Lead.** The controller creates:
   - `res.partner` (if new) with phone, name.
   - `crm.lead` with AI context fields populated and stage `New AI Lead`.
   - `mail.activity` for the sales team: "Call/message AI fashion lead".
8. **Handoff.** The assistant thanks the visitor and confirms a sales
   person will reach out. Visitor may continue browsing.
9. **Sales follow-up.** A salesperson opens the lead, sees the full
   chat context and recommended products, then either:
   - Closes the activity after a call / message, or
   - Creates a quotation from the lead.

## Edge cases the assistant must handle

| Case | Behavior |
|------|----------|
| Visitor asks for an item not in the catalog | Apologize, offer closest match. **Never invent a product.** |
| Visitor refuses to share phone | Offer to keep chatting; do not create a lead. |
| Visitor gives name only | Still create the lead with `phone = False`; sales will ask for phone. |
| Same phone in last 24h | Reuse the existing open lead and append the new chat summary. |
| Visitor is rude or abusive | Stay polite, offer to escalate to a human. |

## Non-goals for the chatbot

- It is **not** a checkout. It does not place orders.
- It is **not** an admin tool. It cannot see other customers' data.
- It is **not** a payment handler. Sales closes the deal.