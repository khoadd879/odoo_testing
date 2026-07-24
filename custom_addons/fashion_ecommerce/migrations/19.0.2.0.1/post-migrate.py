import logging

from odoo import SUPERUSER_ID, api
from odoo.addons.fashion_ecommerce.hooks import configure_brand


_logger = logging.getLogger(__name__)


def migrate(cr, version) -> None:
    """Apply the owner-supplied gold Tisoha logo to all brand surfaces."""
    if not version:
        return

    env = api.Environment(cr, SUPERUSER_ID, {})
    configure_brand(env, preserve_custom_assets=False)
    _logger.info(
        "Applied the owner-supplied Tisoha logo to company, website, "
        "favicon, and reports"
    )
