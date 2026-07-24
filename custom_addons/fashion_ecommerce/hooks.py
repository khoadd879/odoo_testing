"""Installation and migration helpers for the Tisoha storefront."""

import base64

from odoo.api import Environment
from odoo.tools import file_open


BRAND_NAME = "Tisoha"
BRAND_EMAIL = "tisoha@gmail.com"
BRAND_PHONE = "1234567890"
BRAND_CITY = "HCM"
BRAND_PRIMARY_COLOR = "#292421"
BRAND_SECONDARY_COLOR = "#C98162"
BRAND_REPORT_HEADER = "Modern essentials, made for every day."
BRAND_REPORT_FOOTER = "Tisoha · HCM · tisoha@gmail.com · 1234567890"
REPORT_INTERNAL_URL = "http://127.0.0.1:8069"
INITIAL_VARIANT_STOCK = 10.0
PRODUCT_XMLIDS = (
    "fashion_ecommerce.product_linen_shirt",
    "fashion_ecommerce.product_essential_tee",
    "fashion_ecommerce.product_relaxed_blazer",
    "fashion_ecommerce.product_wide_leg_trousers",
    "fashion_ecommerce.product_everyday_chinos",
    "fashion_ecommerce.product_minimal_midi_dress",
    "fashion_ecommerce.product_softline_skirt",
    "fashion_ecommerce.product_canvas_tote",
)


def _asset_as_base64(path: str) -> bytes:
    """Return a module asset encoded for an Odoo binary field."""
    with file_open(path, "rb") as asset_file:
        return base64.b64encode(asset_file.read())


def configure_brand(env: Environment) -> None:
    """Apply the supplied Tisoha identity to the main company and website."""
    vnd = env.ref("base.VND")
    vietnam = env.ref("base.vn")
    company = env.ref("base.main_company")
    website = env.ref("website.default_website")
    logo = _asset_as_base64(
        "fashion_ecommerce/static/src/img/brand/tisoha-logo.png"
    )
    favicon = _asset_as_base64(
        "fashion_ecommerce/static/src/img/brand/tisoha-mark.png"
    )

    vnd.active = True
    company.write({
        "name": BRAND_NAME,
        "email": BRAND_EMAIL,
        "phone": BRAND_PHONE,
        "street": False,
        "city": BRAND_CITY,
        "country_id": vietnam.id,
        "currency_id": vnd.id,
        "logo": logo,
        "external_report_layout_id": env.ref(
            "fashion_ecommerce.external_layout_tisoha"
        ).id,
        "primary_color": BRAND_PRIMARY_COLOR,
        "secondary_color": BRAND_SECONDARY_COLOR,
        "report_header": BRAND_REPORT_HEADER,
        "report_footer": BRAND_REPORT_FOOTER,
    })
    website.write({
        "name": BRAND_NAME,
        "logo": logo,
        "favicon": favicon,
    })
    env["ir.config_parameter"].sudo().set_param(
        "report.url",
        REPORT_INTERNAL_URL,
    )

    warehouse = env["stock.warehouse"].search([
        ("company_id", "=", company.id),
    ], limit=1)
    if warehouse:
        warehouse.name = BRAND_NAME


def configure_inventory(env: Environment) -> None:
    """Track stock, disable overselling, and seed every variant with 10."""
    company = env.ref("base.main_company")
    templates = env["product.template"].browse([
        env.ref(xmlid).id for xmlid in PRODUCT_XMLIDS
    ]).exists()
    templates.write({
        "is_storable": True,
        "allow_out_of_stock_order": False,
        "show_availability": True,
        "available_threshold": 5.0,
    })

    warehouse = env["stock.warehouse"].search([
        ("company_id", "=", company.id),
    ], limit=1)
    if not warehouse:
        raise ValueError("The Tisoha company has no stock warehouse.")

    variants = templates.product_variant_ids
    stock_location = warehouse.lot_stock_id
    quant_domain = [
        ("product_id", "in", variants.ids),
        ("location_id", "=", stock_location.id),
        ("lot_id", "=", False),
        ("package_id", "=", False),
        ("owner_id", "=", False),
    ]
    existing_quants = env["stock.quant"].search(quant_domain)
    quant_by_product = {
        quant.product_id.id: quant for quant in existing_quants
    }
    quants_to_apply = env["stock.quant"]
    inventory_quants = env["stock.quant"].with_context(inventory_mode=True)

    for variant in variants:
        quant = quant_by_product.get(variant.id)
        if quant:
            quant.with_context(
                inventory_mode=True
            ).inventory_quantity = INITIAL_VARIANT_STOCK
        else:
            quant = inventory_quants.create({
                "product_id": variant.id,
                "location_id": stock_location.id,
                "inventory_quantity": INITIAL_VARIANT_STOCK,
            })
        quants_to_apply |= quant

    quants_to_apply.action_apply_inventory()


def post_init_hook(env: Environment) -> None:
    """Configure Tisoha branding and reproducible starter inventory."""
    configure_brand(env)
    configure_inventory(env)
