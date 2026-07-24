import base64
import logging

from odoo import SUPERUSER_ID, api
from odoo.addons.fashion_ecommerce.hooks import configure_brand
from odoo.tools import file_open


_logger = logging.getLogger(__name__)

PRODUCT_IMAGE_BASENAMES = {
    "fashion_ecommerce.product_linen_shirt": "linen-shirt",
    "fashion_ecommerce.product_essential_tee": "essential-tee",
    "fashion_ecommerce.product_relaxed_blazer": "relaxed-blazer",
    "fashion_ecommerce.product_wide_leg_trousers": "wide-leg-trousers",
    "fashion_ecommerce.product_everyday_chinos": "everyday-chinos",
    "fashion_ecommerce.product_minimal_midi_dress": "minimal-midi-dress",
    "fashion_ecommerce.product_softline_skirt": "softline-skirt",
    "fashion_ecommerce.product_canvas_tote": "canvas-tote",
}


def _convert_owned_product_images_to_jpeg(env) -> tuple[int, int]:
    """Replace only unchanged module WebP images with PDF-safe JPEG files."""
    converted = 0
    preserved = 0
    asset_root = "fashion_ecommerce/static/src/img/products"

    for xmlid, basename in PRODUCT_IMAGE_BASENAMES.items():
        product = env.ref(xmlid)
        with file_open(f"{asset_root}/{basename}.webp", "rb") as image_file:
            original_webp = image_file.read()
        current_image = (
            base64.b64decode(product.image_1920)
            if product.image_1920
            else b""
        )
        if current_image != original_webp:
            preserved += 1
            continue

        with file_open(f"{asset_root}/{basename}.jpg", "rb") as image_file:
            product.image_1920 = base64.b64encode(image_file.read())
        converted += 1

    return converted, preserved


def migrate(cr, version) -> None:
    """Activate report branding and migrate owned images to JPEG."""
    if not version:
        return

    env = api.Environment(cr, SUPERUSER_ID, {})
    configure_brand(env)
    converted, preserved = _convert_owned_product_images_to_jpeg(env)
    _logger.info(
        "Activated Tisoha reports; converted %d owned product images to "
        "JPEG and preserved %d administrator images",
        converted,
        preserved,
    )
