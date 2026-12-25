"""Head metadata, canonical links, structured data and robots.txt."""

import json
import logging
from pathlib import Path

import reflex as rx

from portfolio import config
from portfolio.data.profile import PROFILE, SOCIAL_LINKS

SOCIAL_IMAGE = "/images/og-image.png"
ASSETS = Path(__file__).resolve().parent.parent / "assets"


def page_meta(path: str, title: str, description: str) -> list:
    # The static server redirects /work/x to /work/x/, so advertise the latter.
    url = f"{config.site_url()}{path.rstrip('/')}/"
    image = f"{config.site_url()}{SOCIAL_IMAGE}"
    return [
        rx.el.link(rel="canonical", href=url),
        {"property": "og:type", "content": "website"},
        {"property": "og:title", "content": title},
        {"property": "og:description", "content": description},
        {"property": "og:site_name", "content": PROFILE.name},
        {"property": "og:url", "content": url},
        {"property": "og:image:width", "content": "1200"},
        {"property": "og:image:height", "content": "630"},
        {"name": "twitter:card", "content": "summary_large_image"},
        {"name": "twitter:title", "content": title},
        {"name": "twitter:description", "content": description},
        {"name": "twitter:image", "content": image},
    ]


def social_image_url() -> str:
    return f"{config.site_url()}{SOCIAL_IMAGE}"


def person_schema() -> rx.Component:
    data = {
        "@context": "https://schema.org",
        "@type": "Person",
        "name": PROFILE.name,
        "jobTitle": "AI Engineer",
        "url": config.site_url(),
        "sameAs": [link.url for link in SOCIAL_LINKS],
    }
    return rx.el.script(json.dumps(data), type="application/ld+json")


def head_components() -> list[rx.Component]:
    return [
        rx.el.link(rel="icon", href="/favicon.ico", sizes="any"),
        rx.el.link(rel="icon", type="image/png", href="/icons/favicon-32.png"),
        rx.el.link(rel="apple-touch-icon", href="/icons/apple-touch-icon.png"),
        rx.el.link(
            rel="preload",
            href="/fonts/inter-latin-wght-normal.woff2",
            custom_attrs={"as": "font"},
            type="font/woff2",
            cross_origin="anonymous",
        ),
        person_schema(),
    ]


def write_robots() -> None:
    """robots.txt needs the absolute sitemap URL, so it is generated at build time."""
    content = f"User-agent: *\nAllow: /\n\nSitemap: {config.site_url()}/sitemap.xml\n"
    target = ASSETS / "robots.txt"
    if target.exists() and target.read_text(encoding="utf-8") == content:
        return
    try:
        target.write_text(content, encoding="utf-8")
    except OSError:  # read-only deployment: the build already wrote the file
        logging.getLogger("portfolio.seo").warning("robots.txt is not writable")
