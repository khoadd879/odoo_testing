import logging

from odoo import SUPERUSER_ID, api
from odoo.addons.fashion_ecommerce.hooks import (
    INITIAL_VARIANT_STOCK,
    archive_legacy_fashion_catalog,
    configure_brand,
    configure_inventory,
    configure_reordering_rules,
)


_logger = logging.getLogger(__name__)

PUBLIC_CATEGORY_NAMES = {
    "fashion_ecommerce.public_category_tops": ("Dụng cụ cầm tay", 10),
    "fashion_ecommerce.public_category_bottoms": ("Dụng cụ điện", 20),
    "fashion_ecommerce.public_category_dresses": ("Thiết bị hàn", 30),
    "fashion_ecommerce.public_category_accessories": ("Đo lường", 40),
    "fashion_ecommerce.public_category_consumables": (
        "Vật tư cắt & mài",
        50,
    ),
    "fashion_ecommerce.public_category_safety": ("Bảo hộ lao động", 60),
}


def _configure_public_categories(env) -> None:
    """Update categories retained from the previous starter catalog."""
    for xmlid, (name, sequence) in PUBLIC_CATEGORY_NAMES.items():
        category = env.ref(xmlid)
        category.write({
            "name": name,
            "sequence": sequence,
        })


def migrate(cr, version) -> None:
    """Replace the fashion demo catalog with the mechanical storefront."""
    if not version:
        return

    env = api.Environment(cr, SUPERUSER_ID, {})
    archived_count = archive_legacy_fashion_catalog(env)
    _configure_public_categories(env)
    configure_brand(env, preserve_custom_assets=True)
    configure_inventory(env)
    rule_count = configure_reordering_rules(env)
    _logger.info(
        "Mechanical storefront ready: archived %d legacy fashion templates, "
        "seeded %d mechanical SKUs with %.0f units, and configured %d "
        "manual Buy replenishment rules",
        archived_count,
        rule_count,
        INITIAL_VARIANT_STOCK,
        rule_count,
    )
