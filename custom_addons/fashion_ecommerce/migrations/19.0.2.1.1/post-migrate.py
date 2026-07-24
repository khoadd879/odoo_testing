import logging

from odoo import SUPERUSER_ID, api
from odoo.addons.fashion_ecommerce.hooks import activate_vehicle_theme


_logger = logging.getLogger(__name__)


def migrate(cr, version) -> None:
    """Restore the Tisoha website name after applying Vehicle defaults."""
    if not version:
        return

    env = api.Environment(cr, SUPERUSER_ID, {})
    activate_vehicle_theme(env)
    _logger.info("Preserved the Tisoha Cơ Khí website identity")
