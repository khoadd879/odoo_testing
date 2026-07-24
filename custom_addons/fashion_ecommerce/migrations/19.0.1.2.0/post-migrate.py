import logging

from odoo import SUPERUSER_ID, api
from odoo.addons.fashion_ecommerce.hooks import (
    configure_brand,
    configure_inventory,
)


_logger = logging.getLogger(__name__)


def migrate(cr, version) -> None:
    """Apply Tisoha branding and initial variant inventory on upgrade."""
    if not version:
        return

    env = api.Environment(cr, SUPERUSER_ID, {})
    configure_brand(env)
    configure_inventory(env)
    _logger.info(
        "Configured Tisoha identity and 10 units for every starter variant"
    )
