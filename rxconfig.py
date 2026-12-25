"""Reflex configuration. Any value can also be set with a REFLEX_* variable."""

import os

import reflex as rx

config = rx.Config(
    app_name="portfolio",
    # Used for absolute URLs in sitemap.xml.
    deploy_url=os.environ.get("SITE_URL", "http://localhost:3000").rstrip("/"),
    default_color_mode="system",
    show_built_with_reflex=False,
    telemetry_enabled=False,
    plugins=[rx.plugins.SitemapPlugin(trailing_slash="always")],
)
