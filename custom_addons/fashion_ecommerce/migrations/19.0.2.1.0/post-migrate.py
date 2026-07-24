import logging

from odoo import SUPERUSER_ID, api
from odoo.addons.fashion_ecommerce.hooks import activate_vehicle_theme


_logger = logging.getLogger(__name__)


def migrate(cr, version) -> None:
    """Activate the official Vehicle theme for the Tisoha website."""
    if not version:
        return

    env = api.Environment(cr, SUPERUSER_ID, {})
    changed = activate_vehicle_theme(env)
    _logger.info(
        "Tisoha Vehicle theme is active%s",
        " after replacing the previous website theme" if changed else "",
    )
