"""Installation and migration helpers for the Tisoha mechanical store."""

import base64
import hashlib

from odoo.api import Environment
from odoo.tools import file_open


BRAND_NAME = "Tisoha"
WEBSITE_NAME = "Tisoha Cơ Khí"
BRAND_EMAIL = "tisoha@gmail.com"
BRAND_PHONE = "1234567890"
BRAND_CITY = "HCM"
BRAND_PRIMARY_COLOR = "#111820"
BRAND_SECONDARY_COLOR = "#F3A712"
BRAND_REPORT_HEADER = "Dụng cụ và thiết bị cho công việc chuyên nghiệp."
BRAND_REPORT_FOOTER = (
    "Tisoha Cơ Khí · HCM · tisoha@gmail.com · 1234567890"
)
REPORT_INTERNAL_URL = "http://127.0.0.1:8069"
INITIAL_VARIANT_STOCK = 10.0
REORDER_MIN_QTY = 5.0
REORDER_MAX_QTY = 20.0
PRODUCT_XMLIDS = (
    "fashion_ecommerce.product_wrench_set_14",
    "fashion_ecommerce.product_combination_pliers_8",
    "fashion_ecommerce.product_screwdriver_set_12",
    "fashion_ecommerce.product_machinist_hammer_500g",
    "fashion_ecommerce.product_hammer_drill_850w",
    "fashion_ecommerce.product_angle_grinder_900w",
    "fashion_ecommerce.product_cutoff_saw_355mm",
    "fashion_ecommerce.product_impact_wrench_550nm",
    "fashion_ecommerce.product_inverter_welder_250a",
    "fashion_ecommerce.product_mig_welder_250a",
    "fashion_ecommerce.product_auto_darkening_helmet",
    "fashion_ecommerce.product_flux_core_wire_08mm",
    "fashion_ecommerce.product_digital_caliper_150mm",
    "fashion_ecommerce.product_digital_multimeter",
    "fashion_ecommerce.product_tape_measure_5m",
    "fashion_ecommerce.product_laser_distance_40m",
    "fashion_ecommerce.product_cutting_disc_set_100mm",
    "fashion_ecommerce.product_flap_disc_100mm",
    "fashion_ecommerce.product_hss_drill_set_19",
    "fashion_ecommerce.product_hacksaw_blades_300mm",
    "fashion_ecommerce.product_safety_goggles",
    "fashion_ecommerce.product_cut_resistant_gloves",
    "fashion_ecommerce.product_corded_earplugs",
    "fashion_ecommerce.product_steel_toe_boots",
)
LEGACY_FASHION_PRODUCT_XMLIDS = (
    "fashion_ecommerce.product_linen_shirt",
    "fashion_ecommerce.product_essential_tee",
    "fashion_ecommerce.product_relaxed_blazer",
    "fashion_ecommerce.product_wide_leg_trousers",
    "fashion_ecommerce.product_everyday_chinos",
    "fashion_ecommerce.product_minimal_midi_dress",
    "fashion_ecommerce.product_softline_skirt",
    "fashion_ecommerce.product_canvas_tote",
)
LEGACY_LOGO_HASHES = {
    "c0b469ce0f583455e8c841b0ef3ed4a51b75ce1400425d1a992236fe8f16df26",
    "5c306f52c8d5fa76cf685265ae0873421971c391ade17d3d2750b0a6afb5ebe9",
    "77740deb30720b13da3f01235165a0c50b0561b1c5bf31f9ccb54a430a05c48b",
    "e7878d6d388c0f415a443e130a5c7b340d2c1c3b231f906014e65b4be5673a25",
}
LEGACY_FAVICON_HASHES = {
    "4b33c46de579bc34b6f04bac2593de3f376ba2da779214323aee956e881b93c2",
    "d247bed213aa29b70127e1728c0d2ab35c954d1b6b7ca49896bdf33faca73b6b",
    "e7878d6d388c0f415a443e130a5c7b340d2c1c3b231f906014e65b4be5673a25",
}


def _asset_as_base64(path: str) -> bytes:
    """Return a module asset encoded for an Odoo binary field."""
    with file_open(path, "rb") as asset_file:
        return base64.b64encode(asset_file.read())


def _binary_is_legacy_owned(value: bytes | bool, hashes: set[str]) -> bool:
    """Return whether a binary is empty or matches a previous module asset."""
    if not value:
        return True
    return hashlib.sha256(base64.b64decode(value)).hexdigest() in hashes


def configure_brand(
    env: Environment,
    *,
    preserve_custom_assets: bool = False,
) -> None:
    """Apply the Tisoha mechanical identity without losing custom logos."""
    vnd = env.ref("base.VND")
    vietnam = env.ref("base.vn")
    company = env.ref("base.main_company")
    website = env.ref("website.default_website")
    company_logo = _asset_as_base64(
        "fashion_ecommerce/static/src/img/brand/tisoha-logo.png"
    )
    website_mark = _asset_as_base64(
        "fashion_ecommerce/static/src/img/brand/tisoha-mark.png"
    )

    vnd.active = True
    company_values = {
        "name": BRAND_NAME,
        "email": BRAND_EMAIL,
        "phone": BRAND_PHONE,
        "street": False,
        "city": BRAND_CITY,
        "country_id": vietnam.id,
        "currency_id": vnd.id,
        "external_report_layout_id": env.ref(
            "fashion_ecommerce.external_layout_tisoha"
        ).id,
        "primary_color": BRAND_PRIMARY_COLOR,
        "secondary_color": BRAND_SECONDARY_COLOR,
        "report_header": BRAND_REPORT_HEADER,
        "report_footer": BRAND_REPORT_FOOTER,
    }
    website_values = {"name": WEBSITE_NAME}
    if (
        not preserve_custom_assets
        or _binary_is_legacy_owned(company.logo, LEGACY_LOGO_HASHES)
    ):
        company_values["logo"] = company_logo
    if (
        not preserve_custom_assets
        or _binary_is_legacy_owned(website.logo, LEGACY_LOGO_HASHES)
    ):
        website_values["logo"] = website_mark
    if (
        not preserve_custom_assets
        or _binary_is_legacy_owned(website.favicon, LEGACY_FAVICON_HASHES)
    ):
        website_values["favicon"] = website_mark

    company.write(company_values)
    website.write(website_values)
    env["ir.config_parameter"].sudo().set_param(
        "report.url",
        REPORT_INTERNAL_URL,
    )

    warehouse = env["stock.warehouse"].search([
        ("company_id", "=", company.id),
    ], limit=1)
    if warehouse:
        warehouse.name = WEBSITE_NAME


def archive_legacy_fashion_catalog(env: Environment) -> int:
    """Archive the replaced demo catalog while preserving order history."""
    templates = env["product.template"]
    for xmlid in LEGACY_FASHION_PRODUCT_XMLIDS:
        template = env.ref(xmlid, raise_if_not_found=False)
        if template:
            templates |= template
    if not templates:
        return 0

    variants = templates.product_variant_ids
    env["stock.warehouse.orderpoint"].with_context(
        active_test=False
    ).search([
        ("product_id", "in", variants.ids),
    ]).write({"active": False})
    templates.write({
        "is_published": False,
        "sale_ok": False,
        "purchase_ok": False,
        "active": False,
    })
    return len(templates)


def configure_inventory(env: Environment) -> None:
    """Track stock, disable overselling, and seed every mechanical SKU."""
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
        raise ValueError("The Tisoha mechanical store has no stock warehouse.")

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


def configure_reordering_rules(env: Environment) -> int:
    """Create one manual Buy replenishment rule for every starter variant."""
    company = env.ref("base.main_company")
    templates = env["product.template"].browse([
        env.ref(xmlid).id for xmlid in PRODUCT_XMLIDS
    ]).exists()
    templates.write({"purchase_ok": True})
    warehouse = env["stock.warehouse"].search([
        ("company_id", "=", company.id),
    ], limit=1)
    if not warehouse:
        raise ValueError("The Tisoha mechanical store has no stock warehouse.")

    buy_route = env.ref("purchase_stock.route_warehouse0_buy")
    rule_owner = env.ref("base.user_admin")
    variants = templates.product_variant_ids
    stock_location = warehouse.lot_stock_id
    orderpoint_model = (
        env["stock.warehouse.orderpoint"]
        .with_user(rule_owner)
        .with_context(active_test=False)
    )
    existing_orderpoints = orderpoint_model.search([
        ("product_id", "in", variants.ids),
        ("location_id", "=", stock_location.id),
        ("company_id", "=", company.id),
    ])
    existing_by_product = {
        orderpoint.product_id.id: orderpoint
        for orderpoint in existing_orderpoints
    }
    common_values = {
        "warehouse_id": warehouse.id,
        "location_id": stock_location.id,
        "company_id": company.id,
        "product_min_qty": REORDER_MIN_QTY,
        "product_max_qty": REORDER_MAX_QTY,
        "trigger": "manual",
        "route_id": buy_route.id,
        "qty_to_order_manual": 0.0,
        "snoozed_until": False,
        "active": True,
    }
    to_create = []
    for variant in variants:
        orderpoint = existing_by_product.get(variant.id)
        if orderpoint:
            update_values = dict(common_values)
            if orderpoint.create_uid == env.ref("base.user_root"):
                update_values["create_uid"] = rule_owner.id
            orderpoint.write(update_values)
            continue
        to_create.append({
            **common_values,
            "product_id": variant.id,
        })

    created_orderpoints = orderpoint_model.create(to_create)
    return len(existing_orderpoints | created_orderpoints)


def activate_vehicle_theme(env: Environment) -> bool:
    """Use Odoo's Vehicle theme without replacing Tisoha-owned pages."""
    website = env.ref("website.default_website")
    vehicle_theme = env.ref("base.module_theme_vehicle")
    if vehicle_theme.state != "installed":
        raise ValueError("The official Vehicle theme is not installed.")
    if website.theme_id == vehicle_theme:
        website.name = WEBSITE_NAME
        return False

    vehicle_theme._theme_remove(website)
    website.theme_id = vehicle_theme
    for theme in vehicle_theme._theme_get_stream_themes():
        theme.with_context(
            website_id=website.id,
            apply_new_theme=True,
        )._theme_load(website)
    website.name = WEBSITE_NAME
    return True


def post_init_hook(env: Environment) -> None:
    """Configure mechanical branding, inventory, and replenishment rules."""
    configure_brand(env)
    configure_inventory(env)
    configure_reordering_rules(env)
    activate_vehicle_theme(env)
