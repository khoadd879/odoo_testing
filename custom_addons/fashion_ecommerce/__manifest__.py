{
    "name": "Tisoha Mechanical Store",
    "version": "19.0.2.1.2",
    "category": "Website/eCommerce",
    "summary": "Mechanical tools storefront with reproducible inventory",
    "description": """
Tisoha Mechanical Store
=======================

Provides the project-owned storefront layer on top of native Odoo
eCommerce: homepage content, visual styling, website categories,
industrial product photography, and a reproducible mechanical catalog.
    """,
    "author": "Tisoha",
    "license": "LGPL-3",
    "depends": [
        "account",
        "purchase_stock",
        "sale",
        "stock",
        "theme_vehicle",
        "website_sale",
        "website_sale_stock",
    ],
    "data": [
        "data/theme_assets.xml",
        "data/website_data.xml",
        "data/product_categories.xml",
        "data/products.xml",
        "report/tisoha_report_templates.xml",
        "views/header.xml",
        "views/homepage.xml",
    ],
    "assets": {
        "web.assets_frontend": [
            "fashion_ecommerce/static/src/scss/storefront.scss",
        ],
        "web.report_assets_common": [
            "fashion_ecommerce/static/src/scss/report.scss",
        ],
    },
    "post_init_hook": "post_init_hook",
    "installable": True,
    "application": True,
    "auto_install": False,
}
