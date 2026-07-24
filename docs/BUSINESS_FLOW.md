# eCommerce Business Flow

## Customer journey

1. Visitor lands on `/` and opens the catalog.
2. Visitor browses `/shop` or a website category.
3. Visitor opens a product and selects a valid size/color combination.
4. Visitor adds a variant to the cart.
5. Cart displays quantity, price, tax, and order total.
6. Visitor enters contact and delivery information.
7. Visitor selects an enabled delivery and payment method.
8. Odoo confirms the sale order.
9. Inventory and delivery workflows continue in native Odoo.
10. Customer can review the order through the portal when enabled.

## MVP rules

- Only published, saleable products appear publicly.
- Size and color are real variants because they can affect stock.
- Category and merchandising metadata must not create SKU variants.
- Every starter size/color variant is stock-tracked; the website cart
  caps quantity to available stock and rejects an out-of-stock variant.
- The storefront never invents stock, delivery dates, discounts, or
  payment status.
- Checkout, order creation, and stock reservation stay native.

## Edge cases to verify later

- guest checkout
- failed or cancelled payment
- invalid delivery address
- return/refund
- abandoned cart
