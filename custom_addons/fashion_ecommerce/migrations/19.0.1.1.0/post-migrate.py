import base64

from odoo import SUPERUSER_ID, api
from odoo.tools import file_open


PRODUCT_IMAGES = {
    "fashion_ecommerce.product_linen_shirt": "linen-shirt.webp",
    "fashion_ecommerce.product_essential_tee": "essential-tee.webp",
    "fashion_ecommerce.product_relaxed_blazer": "relaxed-blazer.webp",
    "fashion_ecommerce.product_wide_leg_trousers": "wide-leg-trousers.webp",
    "fashion_ecommerce.product_everyday_chinos": "everyday-chinos.webp",
    "fashion_ecommerce.product_minimal_midi_dress": "minimal-midi-dress.webp",
    "fashion_ecommerce.product_softline_skirt": "softline-skirt.webp",
    "fashion_ecommerce.product_canvas_tote": "canvas-tote.webp",
}


def migrate(cr, version) -> None:
    """Seed missing starter images without replacing administrator uploads."""
    if not version:
        return

    env = api.Environment(cr, SUPERUSER_ID, {})
    for xmlid, filename in PRODUCT_IMAGES.items():
        product = env.ref(xmlid)
        if product.image_1920:
            continue
        asset_path = f"fashion_ecommerce/static/src/img/products/{filename}"
        with file_open(asset_path, "rb") as image_file:
            product.image_1920 = base64.b64encode(image_file.read())
