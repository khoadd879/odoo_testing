import base64
from typing import Any

from odoo import Command
from odoo.addons.fashion_ecommerce.hooks import (
    LEGACY_FASHION_PRODUCT_XMLIDS,
    PRODUCT_XMLIDS,
)
from odoo.tests import HttpCase, tagged
from odoo.tools import file_open


@tagged("post_install", "-at_install")
class TestStorefront(HttpCase):
    """Smoke tests for the public storefront."""

    def _seed_products(self) -> Any:
        """Return the 24 mechanical templates owned by this module."""
        return self.env["product.template"].browse([
            self.env.ref(xmlid).id for xmlid in PRODUCT_XMLIDS
        ])

    def test_homepage_and_shop_are_public(self) -> None:
        homepage = self.url_open("/")
        self.assertEqual(homepage.status_code, 200)
        self.assertIn("Thiết bị chuẩn", homepage.text)
        self.assertIn("tm-hero__headline-line", homepage.text)
        self.assertIn("TISOHA CƠ KHÍ", homepage.text)
        self.assertIn("Tisoha", homepage.text)
        self.assertIn("categories/hand-tools.webp", homepage.text)
        self.assertIn("categories/safety.webp", homepage.text)

        shop = self.url_open("/shop")
        self.assertEqual(shop.status_code, 200)
        self.assertIn("Bộ cờ lê vòng miệng 14 chi tiết", shop.text)

    def test_seed_catalog_is_published(self) -> None:
        products = self._seed_products()
        self.assertEqual(len(products), 24)
        self.assertTrue(all(products.mapped("is_published")))
        self.assertTrue(all(products.mapped("image_1920")))
        self.assertEqual(len(set(products.mapped("default_code"))), 24)
        self.assertTrue(all(
            base64.b64decode(image).startswith(b"\xff\xd8\xff")
            for image in products.mapped("image_1920")
        ))

    def test_mechanical_categories_and_legacy_catalog(self) -> None:
        expected_categories = {
            "Dụng cụ cầm tay",
            "Dụng cụ điện",
            "Thiết bị hàn",
            "Đo lường",
            "Vật tư cắt & mài",
            "Bảo hộ lao động",
        }
        products = self._seed_products()
        self.assertEqual(
            set(products.public_categ_ids.mapped("name")),
            expected_categories,
        )
        self.assertEqual(
            set(products.categ_id.mapped("name")),
            expected_categories,
        )

        for xmlid in LEGACY_FASHION_PRODUCT_XMLIDS:
            legacy_product = self.env.ref(
                xmlid,
                raise_if_not_found=False,
            )
            if legacy_product:
                self.assertFalse(legacy_product.active)
                self.assertFalse(legacy_product.is_published)
                self.assertFalse(legacy_product.sale_ok)

    def test_tisoha_brand_identity(self) -> None:
        company = self.env.ref("base.main_company")
        website = self.env.ref("website.default_website")

        self.assertEqual(company.name, "Tisoha")
        self.assertEqual(company.email, "tisoha@gmail.com")
        self.assertEqual(company.phone, "1234567890")
        self.assertFalse(company.street)
        self.assertEqual(company.city, "HCM")
        self.assertTrue(company.logo)
        self.assertEqual(website.name, "Tisoha Cơ Khí")
        self.assertTrue(website.logo)
        self.assertTrue(website.favicon)
        with file_open(
            "fashion_ecommerce/static/src/img/brand/tisoha-mark.png",
            "rb",
        ) as logo_file:
            expected_logo = logo_file.read()
        self.assertEqual(base64.b64decode(company.logo), expected_logo)
        self.assertEqual(base64.b64decode(website.logo), expected_logo)

    def test_vehicle_theme_is_active(self) -> None:
        website = self.env.ref("website.default_website")
        vehicle_theme = self.env.ref("base.module_theme_vehicle")
        theme_common = self.env.ref("base.module_theme_common")
        theme_asset = self.env.ref(
            "fashion_ecommerce.primary_variables_scss"
        )

        self.assertEqual(vehicle_theme.state, "installed")
        self.assertEqual(theme_common.state, "installed")
        self.assertEqual(website.theme_id, vehicle_theme)
        self.assertEqual(
            theme_asset.path,
            "fashion_ecommerce/static/src/scss/primary_variables.scss",
        )

    def test_polished_sales_reports_render(self) -> None:
        company = self.env.ref("base.main_company")
        expected_layout = self.env.ref(
            "fashion_ecommerce.external_layout_tisoha"
        )
        self.assertEqual(company.external_report_layout_id, expected_layout)
        self.assertEqual(company.primary_color, "#111820")
        self.assertEqual(company.secondary_color, "#F3A712")

        customer = self.env["res.partner"].create({
            "name": "Khách hàng mẫu Tisoha",
            "email": "customer@example.com",
            "phone": "0900000000",
            "city": "HCM",
            "country_id": self.env.ref("base.vn").id,
        })
        product = self.env.ref(
            "fashion_ecommerce.product_wrench_set_14"
        ).product_variant_ids[0]
        order = self.env["sale.order"].create({
            "partner_id": customer.id,
            "order_line": [
                Command.create({
                    "product_id": product.id,
                    "product_uom_qty": 1.0,
                }),
            ],
        })
        order.action_confirm()
        invoice = self.env["account.move"].create({
            "move_type": "out_invoice",
            "partner_id": customer.id,
            "invoice_line_ids": [
                Command.create({
                    "product_id": product.id,
                    "quantity": 1.0,
                    "price_unit": product.lst_price,
                }),
            ],
        })

        reports = (
            ("sale.action_report_saleorder", order.ids, b"tisoha-sale-report"),
            (
                "account.account_invoices",
                invoice.ids,
                b"tisoha-invoice-report",
            ),
            (
                "stock.action_report_delivery",
                order.picking_ids.ids,
                b"tisoha-delivery-report",
            ),
        )
        for report_ref, record_ids, expected_class in reports:
            html, _report_type = self.env[
                "ir.actions.report"
            ]._render_qweb_html(report_ref, record_ids)
            self.assertIn(b"tisoha-report-header", html)
            self.assertIn(expected_class, html)
            self.assertIn(b"tisoha-product-thumb", html)

    def test_seed_inventory_blocks_overselling(self) -> None:
        products = self._seed_products()
        variants = products.product_variant_ids
        company = self.env.ref("base.main_company")
        website = self.env.ref("website.default_website")
        warehouse = self.env["stock.warehouse"].search([
            ("company_id", "=", company.id),
        ], limit=1)

        self.assertEqual(len(variants), 24)
        self.assertTrue(all(products.mapped("is_storable")))
        self.assertFalse(any(products.mapped("allow_out_of_stock_order")))
        self.assertTrue(all(products.mapped("show_availability")))
        quantities = variants.with_context(
            location=warehouse.lot_stock_id.id
        ).mapped("qty_available")
        self.assertEqual(set(quantities), {10.0})

        product = variants[0]
        order = self.env["sale.order"].create({
            "partner_id": company.partner_id.id,
            "website_id": website.id,
        })
        allowed_quantity, warning = order._verify_updated_quantity(
            None,
            product.id,
            11.0,
            product.uom_id.id,
        )
        self.assertEqual(allowed_quantity, 10.0)
        self.assertTrue(warning)

        quant = self.env["stock.quant"].search([
            ("product_id", "=", product.id),
            ("location_id", "=", warehouse.lot_stock_id.id),
            ("lot_id", "=", False),
            ("package_id", "=", False),
            ("owner_id", "=", False),
        ], limit=1)
        quant.with_context(inventory_mode=True).inventory_quantity = 0.0
        quant.action_apply_inventory()
        allowed_quantity, warning = order._verify_updated_quantity(
            None,
            product.id,
            1.0,
            product.uom_id.id,
        )
        self.assertEqual(allowed_quantity, 0.0)
        self.assertTrue(warning)

    def test_bulk_manual_reordering_rules(self) -> None:
        products = self._seed_products()
        variants = products.product_variant_ids
        company = self.env.ref("base.main_company")
        warehouse = self.env["stock.warehouse"].search([
            ("company_id", "=", company.id),
        ], limit=1)
        buy_route = self.env.ref("purchase_stock.route_warehouse0_buy")
        orderpoints = self.env["stock.warehouse.orderpoint"].search([
            ("product_id", "in", variants.ids),
            ("location_id", "=", warehouse.lot_stock_id.id),
            ("company_id", "=", company.id),
        ])

        self.assertEqual(
            self.env["ir.module.module"].search([
                ("name", "=", "purchase"),
            ]).state,
            "installed",
        )
        self.assertEqual(
            self.env["ir.module.module"].search([
                ("name", "=", "purchase_stock"),
            ]).state,
            "installed",
        )
        self.assertEqual(len(orderpoints), 24)
        self.assertEqual(set(orderpoints.product_id.ids), set(variants.ids))
        self.assertTrue(all(products.mapped("purchase_ok")))
        self.assertEqual(set(orderpoints.mapped("product_min_qty")), {5.0})
        self.assertEqual(set(orderpoints.mapped("product_max_qty")), {20.0})
        self.assertEqual(set(orderpoints.mapped("trigger")), {"manual"})
        self.assertEqual(orderpoints.route_id, buy_route)
        self.assertEqual(set(orderpoints.rule_ids.mapped("action")), {"buy"})
        self.assertTrue(all(orderpoints.mapped("active")))
        self.assertNotIn(
            self.env.ref("base.user_root"),
            orderpoints.create_uid,
        )

        product = variants[0]
        quant = self.env["stock.quant"].search([
            ("product_id", "=", product.id),
            ("location_id", "=", warehouse.lot_stock_id.id),
            ("lot_id", "=", False),
            ("package_id", "=", False),
            ("owner_id", "=", False),
        ], limit=1)
        quant.with_context(inventory_mode=True).inventory_quantity = 4.0
        quant.action_apply_inventory()
        orderpoint = orderpoints.filtered(
            lambda rule: rule.product_id == product
        )
        orderpoint.invalidate_recordset([
            "qty_on_hand",
            "qty_forecast",
            "qty_to_order",
            "qty_to_order_computed",
        ])
        self.assertEqual(orderpoint.qty_on_hand, 4.0)
        self.assertEqual(orderpoint.qty_forecast, 4.0)
        self.assertEqual(orderpoint.qty_to_order, 16.0)

    def test_vietnamese_store_locale(self) -> None:
        company = self.env.ref("base.main_company")
        self.assertEqual(company.country_id, self.env.ref("base.vn"))
        self.assertEqual(company.currency_id, self.env.ref("base.VND"))
        self.assertTrue(self.env.ref("base.VND").active)
