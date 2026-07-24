import logging

from odoo import SUPERUSER_ID, api
from odoo.addons.fashion_ecommerce.hooks import (
    REORDER_MAX_QTY,
    REORDER_MIN_QTY,
    configure_reordering_rules,
)


_logger = logging.getLogger(__name__)


def migrate(cr, version) -> None:
    """Enable purchasing and create replenishment rules for all variants."""
    if not version:
        return

    env = api.Environment(cr, SUPERUSER_ID, {})
    rule_count = configure_reordering_rules(env)
    _logger.info(
        "Enabled purchasing and configured %d persistent manual Buy "
        "replenishment rules with min %.0f and max %.0f",
        rule_count,
        REORDER_MIN_QTY,
        REORDER_MAX_QTY,
    )
