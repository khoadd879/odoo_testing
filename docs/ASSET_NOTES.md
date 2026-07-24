# Asset notes

## Tisoha logo

- Output:
  `custom_addons/fashion_ecommerce/static/src/img/brand/tisoha-logo.svg`
  and `.png`
- Favicon/monogram:
  `custom_addons/fashion_ecommerce/static/src/img/brand/tisoha-mark.svg`
  and `.png`
- Design: original project artwork; charcoal serif wordmark with a
  terracotta circular `T` monogram
- Typeface used for the raster export: Cormorant Garamond Medium by
  Christian Thalmann / the Cormorant Project Authors
- Typeface source:
  <https://github.com/CatharsisFonts/Cormorant>
- License:
  [SIL Open Font License 1.1](https://github.com/CatharsisFonts/Cormorant/blob/master/OFL.txt)

No existing company or fashion-brand logo was copied. The editable SVG
sources and production PNG exports are stored locally, so the website
does not depend on a third-party logo or font service at runtime.

## Homepage hero

- Tool mode: built-in image generation
- Output:
  `custom_addons/fashion_ecommerce/static/src/img/hero-fashion.webp`
- Format: WebP, 1710 × 920, 65 KB
- Usage: homepage hero background

Final prompt:

> Use case: photorealistic-natural. Asset type: Odoo fashion eCommerce
> homepage hero image. Primary request: contemporary fashion editorial
> featuring two adult models wearing refined everyday clothing, one
> tailored neutral outfit and one relaxed dark outfit. Scene/backdrop:
> minimal warm ivory studio with subtle architectural curves.
> Style/medium: premium photorealistic fashion campaign photography,
> natural fabric texture, realistic skin and restrained retouching.
> Composition/framing: wide landscape composition; models grouped on
> the right half; generous clean negative space on the left for website
> headline and call-to-action; full outfits visible. Lighting/mood: soft
> directional daylight, confident and welcoming, quiet luxury. Color
> palette: ivory, charcoal, warm taupe, muted terracotta accents.
> Constraints: original non-branded clothing; no text; no logos; no
> trademarks; no watermark; no extra people; no distorted hands or
> limbs.

## Starter catalog photography

These locally stored WebP files are starter/demo photography sourced
from Pexels. Pexels states that its photos may be used for free,
modified, and used on eCommerce websites. Attribution is not required,
but it is recorded here for traceability:
<https://www.pexels.com/license/>.

| Local asset | Storefront use | Photographer | Source page |
|---|---|---|---|
| `products/linen-shirt.webp` | Áo sơ mi Linen | Bùi Hoàng Long | <https://www.pexels.com/photo/shirt-of-standing-man-17251247/> |
| `products/essential-tee.webp` | Áo thun Essential | Daniel & Hannah Snipes | <https://www.pexels.com/photo/minimalist-fashion-flat-lay-of-white-t-shirt-37704838/> |
| `products/relaxed-blazer.webp` | Blazer Relaxed | Serge Ans Kwadzo | <https://www.pexels.com/photo/photo-of-a-woman-wearing-blazer-11506072/> |
| `products/wide-leg-trousers.webp` | Quần tây Ống suông | Yaroslav Chaadaev | <https://www.pexels.com/photo/model-posing-in-wide-leg-pants-8948833/> |
| `products/everyday-chinos.webp` | Quần Kaki Everyday | Michael Burrows | <https://www.pexels.com/photo/person-wearing-khaki-pants-7129354/> |
| `products/minimal-midi-dress.webp` | Đầm Midi Tối giản | Sarah | <https://www.pexels.com/photo/model-in-yellow-sleeveless-midi-dress-with-a-straw-shopping-bag-in-front-of-window-18683806/> |
| `products/softline-skirt.webp` | Chân váy Softline | Narmin Aslanli | <https://www.pexels.com/photo/model-in-sweater-and-midi-skirt-19097370/> |
| `products/canvas-tote.webp` | Túi Tote Canvas | Daniel & Hannah Snipes | <https://www.pexels.com/photo/woman-with-handmade-canvas-and-leather-tote-bag-35685407/> |

Processing: each source was auto-oriented, center-cropped to 4:5,
resized to 1200 × 1500, stripped of metadata, and encoded as WebP at
quality 82. The same local assets are reused on the landing-page
category cards so the storefront has no runtime dependency on Pexels.

Each WebP also has a same-name `.jpg` derivative at 1200 × 1500,
quality 88. Odoo uses the JPEG derivatives for native product image
fields because the wkhtmltopdf build does not render WebP reliably.
The JPEG files are format conversions of the listed sources and carry
the same provenance and placeholder warning.

These are visual placeholders, not evidence of the exact item offered
for sale and not an endorsement by any pictured person. Replace them
with approved, owned photography before the commercial catalog is
published under E002.
