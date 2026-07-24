{
    "name": "Fashion eCommerce",
    "version": "19.0.1.1.0",
    "category": "Website/eCommerce",
    "summary": "Clean Odoo 19 fashion storefront foundation",
    "description": """
Fashion eCommerce
=================

Provides the project-owned storefront layer on top of native Odoo
eCommerce: homepage content, visual styling, website categories,
product attributes, and a small reproducible catalog.
    """,
    "author": "Fashion eCommerce project",
    "license": "LGPL-3",
    "depends": [
        "website_sale",
        "website_sale_stock",
    ],
    "data": [
        "data/website_data.xml",
        "data/product_attributes.xml",
        "data/product_categories.xml",
        "data/products.xml",
        "views/homepage.xml",
    ],
    "assets": {
        "web.assets_frontend": [
            "fashion_ecommerce/static/src/scss/storefront.scss",
        ],
    },
    "post_init_hook": "post_init_hook",
    "installable": True,
    "application": True,
    "auto_install": False,
}
