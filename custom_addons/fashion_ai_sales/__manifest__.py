# -*- coding: utf-8 -*-
{
    "name": "Fashion AI Sales",
    "version": "19.0.1.0.0",
    "summary": "AI sales chatbot for the fashion eCommerce site (F002 bootstrap).",
    "description": """
Fashion AI Sales
================

Adds the custom module that powers the Fashion AI Sales project:
  * Fashion-specific product attributes (size, color, style, occasion).
  * Seed catalog of clothing and accessories.
  * (later features) chatbot widget, AI lead capture, sales activity.

This module only contains the parts Odoo does not already provide.
CRM, eCommerce, sales orders, mail activities, and res.partner are
used native.
    """,
    "author": "Fashion AI Sales project",
    "license": "LGPL-3",
    "category": "Website/eCommerce",
    "depends": [
        "website_sale",
        "product",
        "sale",
    ],
    "data": [
        "data/product_attributes.xml",
        "data/product_seed.xml",
    ],
    "assets": {},
    "installable": True,
    "application": True,
}