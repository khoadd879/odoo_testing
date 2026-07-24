from odoo.tests import HttpCase, tagged


@tagged("post_install", "-at_install")
class TestStorefront(HttpCase):
    """Smoke tests for the public storefront."""

    def test_homepage_and_shop_are_public(self) -> None:
        homepage = self.url_open("/")
        self.assertEqual(homepage.status_code, 200)
        self.assertIn("Trang phục đẹp", homepage.text)
        self.assertIn("products/linen-shirt.webp", homepage.text)
        self.assertIn("products/canvas-tote.webp", homepage.text)

        shop = self.url_open("/shop")
        self.assertEqual(shop.status_code, 200)
        self.assertIn("Áo sơ mi Linen", shop.text)

    def test_seed_catalog_is_published(self) -> None:
        products = self.env["product.template"].search([
            ("id", "in", [
                self.env.ref("fashion_ecommerce.product_linen_shirt").id,
                self.env.ref("fashion_ecommerce.product_essential_tee").id,
                self.env.ref("fashion_ecommerce.product_relaxed_blazer").id,
                self.env.ref("fashion_ecommerce.product_wide_leg_trousers").id,
                self.env.ref("fashion_ecommerce.product_everyday_chinos").id,
                self.env.ref("fashion_ecommerce.product_minimal_midi_dress").id,
                self.env.ref("fashion_ecommerce.product_softline_skirt").id,
                self.env.ref("fashion_ecommerce.product_canvas_tote").id,
            ]),
        ])
        self.assertEqual(len(products), 8)
        self.assertTrue(all(products.mapped("is_published")))
        self.assertTrue(all(products.mapped("image_1920")))

    def test_vietnamese_store_locale(self) -> None:
        company = self.env.ref("base.main_company")
        self.assertEqual(company.country_id, self.env.ref("base.vn"))
        self.assertEqual(company.currency_id, self.env.ref("base.VND"))
        self.assertTrue(self.env.ref("base.VND").active)
