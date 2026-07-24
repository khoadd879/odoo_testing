# eCommerce Business Flow

## Customer journey

1. Visitor lands on `/` and opens the catalog.
2. Visitor browses `/shop` or a website category.
3. Visitor opens a mechanical product and reviews its specification.
4. Visitor adds the required SKU and quantity to the cart.
5. Cart displays quantity, price, tax, and order total.
6. Visitor enters contact and delivery information.
7. Visitor selects an enabled delivery and payment method.
8. Odoo confirms the sale order.
9. Inventory and delivery workflows continue in native Odoo.
10. Customer can review the order through the portal when enabled.

## MVP rules

- Only published, saleable products appear publicly.
- Each starter product is currently one stock-tracked SKU with a unique
  internal reference such as `TCK-CT-001`.
- Brand, voltage, diameter, material, or pack size become variants only
  when they are truly separate stocked and purchased SKUs.
- Every starter SKU is stock-tracked; the website cart
  caps quantity to available stock and rejects an out-of-stock variant.
- The storefront never invents stock, delivery dates, discounts, or
  payment status.
- Checkout, order creation, and stock reservation stay native.

## Replenishment and purchasing

1. Every starter SKU has a rule at `WH/Stock` with
   Min `5`, Max `20`, trigger `Manual`, and route `Buy`.
2. While forecast stock is at least 5, Odoo proposes no purchase.
3. When forecast stock falls below 5, **Inventory → Operations →
   Replenishment** calculates enough quantity to return to 20.
4. The stock or purchasing operator reviews the proposed quantity and
   vendor, then clicks **Order** only when the data is correct.
5. Odoo creates an RFQ in **Purchase → Orders → Requests for
   Quotation**. Purchasing confirms it after checking vendor, price,
   quantity, and expected date.
6. The warehouse receives the goods from **Inventory → Operations →
   Receipts** and validates the actual received quantity.
7. Validating the receipt increases on-hand stock; vendor billing and
   payment continue through native Purchase and Accounting.

No vendor or purchase price is seeded. Until real vendor information
is added, the rules remain safe replenishment proposals and must not
be ordered.

## Warehouse and fulfillment

1. Sales or the online store confirms a valid customer order.
2. Odoo reserves available stock and creates the delivery operation.
3. Warehouse staff open **Inventory → Operations → Deliveries**, pick
   the exact SKU and quantity, pack it, and hand it to the carrier.
4. Warehouse staff validate the delivery only when the goods physically
   leave stock.
5. Sales/accounting creates or posts the customer invoice according to
   the agreed payment policy; COD remains unpaid until money is received.
6. Returns use Odoo's native return transfer so the physical quantity
   and accounting document can be handled separately and audibly.

## Edge cases to verify later

- guest checkout
- failed or cancelled payment
- invalid delivery address
- return/refund
- abandoned cart
- partial vendor receipt and backorder
- vendor return and purchase refund
