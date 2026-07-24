# Asset notes

## Tisoha Cơ Khí identity

- Horizontal logo:
  `custom_addons/fashion_ecommerce/static/src/img/brand/tisoha-logo.svg`
  and `.png`
- Mark/favicon:
  `custom_addons/fashion_ecommerce/static/src/img/brand/tisoha-mark.svg`
  and `.png`
- Design: original project artwork combining a hexagonal mechanical
  form, stylized `T`, charcoal steel, and safety amber.
- Header behavior: the native website logo is followed by the live
  website name and the line `DỤNG CỤ & THIẾT BỊ`. This means an
  administrator can upload a symbol-only logo and retain the text
  wordmark beside it.

No third-party company logo or trademark was copied. Upgrade migrations
replace only an empty or known module-owned legacy logo; a logo uploaded
by an administrator is preserved.

## Generated mechanical photography

Tool mode: built-in image generation. All active images are stored
inside the module and have no runtime dependency on an image host.

### Homepage hero

- Output:
  `custom_addons/fashion_ecommerce/static/src/img/mechanical/hero-mechanical.webp`
- Format: WebP, 1710 × 920, approximately 102 KB
- Final prompt:

> Create a premium photorealistic wide hero for a Vietnamese mechanical
> tools eCommerce website. Show two adult Southeast Asian workshop
> professionals on the right, wearing realistic dark workwear and
> safety equipment in a clean industrial workshop. Include subtle steel
> shelving and mechanical tools, with generous darker negative space on
> the left for Vietnamese headline text. Use charcoal, gunmetal, and
> restrained safety-amber highlights, cinematic directional light,
> authentic materials, and a trustworthy professional mood. No text,
> logos, trademarks, watermark, distorted hands, or unsafe tool use.

### Category and product set

Six generated 2 × 2 product sheets were cropped into the active
category images and 24 individual product photographs. The final common
prompt was:

> Create a premium photorealistic 2 × 2 studio product grid for a
> mechanical supply eCommerce catalog. Place one complete isolated
> product in each equal square on a dark concrete or gunmetal surface,
> centered with consistent three-quarter commercial lighting, realistic
> metal and polymer texture, subtle safety-amber accents, and enough
> margin for a clean square crop. No people, text, labels, brands,
> trademarks, watermark, duplicate objects across cells, or clipped
> products.

The six subject prompts supplied to that common prompt were:

1. hand tools — wrench set, combination pliers, screwdriver set, and
   machinist hammer;
2. power tools — hammer drill, angle grinder, cut-off saw, and impact
   wrench;
3. welding — inverter welder, MIG welder, auto-darkening helmet, and
   flux-core wire;
4. measuring — digital caliper, digital multimeter, tape measure, and
   laser distance meter;
5. cutting/abrasive consumables — cutting disc set, flap disc, HSS drill
   bit set, and hacksaw blade pack;
6. safety — clear goggles, cut-resistant gloves, corded earplugs, and
   steel-toe work boots.

Outputs:

- six 1200 × 1200 WebP category images under
  `static/src/img/mechanical/categories/`;
- 24 individual 1200 × 1200 WebP storefront images and same-name JPEG
  report-safe derivatives under
  `static/src/img/mechanical/products/`.

The active file stems are:

`wrench-set-14`, `combination-pliers-8`, `screwdriver-set-12`,
`machinist-hammer-500g`, `hammer-drill-850w`, `angle-grinder-900w`,
`cutoff-saw-355mm`, `impact-wrench-550nm`, `inverter-welder-250a`,
`mig-welder-250a`, `auto-darkening-helmet`, `flux-core-wire-08mm`,
`digital-caliper-150mm`, `digital-multimeter`, `tape-measure-5m`,
`laser-distance-40m`, `cutting-disc-set-100mm`, `flap-disc-100mm`,
`hss-drill-set-19`, `hacksaw-blades-300mm`, `safety-goggles`,
`cut-resistant-gloves`, `corded-earplugs`, and `steel-toe-boots`.

The images are representative demo assets, not proof of exact
dimensions, certifications, included accessories, or supplier models.
Before commercial launch, an operator must reconcile every image and
description with the real item, supplier datasheet, warranty, and
safety certification.

## Archived legacy imagery

Previous fashion hero/product assets remain in the repository only for
safe database-upgrade compatibility. Their products are archived,
unpublished, and absent from the active homepage/catalog. They can be
removed in a later cleanup migration after historical databases no
longer need the older external IDs.
