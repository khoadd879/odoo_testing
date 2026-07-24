"""Installation hooks for the dedicated Vietnamese storefront database."""


def post_init_hook(env):
    """Apply locale defaults once when the module is first installed."""
    vnd = env.ref("base.VND")
    vietnam = env.ref("base.vn")
    company = env.ref("base.main_company")

    vnd.active = True
    company.write({
        "country_id": vietnam.id,
        "currency_id": vnd.id,
    })
