"""Application entry point: routes, metadata and global assets."""

import logging
import os

import reflex as rx

from portfolio import seo
from portfolio.data.profile import PROFILE
from portfolio.data.projects import PROJECTS
from portfolio.pages.home import index
from portfolio.pages.projects import detail_page, not_found
from portfolio.state.contact import ContactState

logging.basicConfig(
    level=os.environ.get("LOG_LEVEL", "INFO").upper(),
    format="%(asctime)s %(levelname)s %(name)s: %(message)s",
)

seo.write_robots()

app = rx.App(
    stylesheets=["/styles/theme.css"],
    head_components=seo.head_components(),
    html_lang="en",
)


def _add(component, route: str, title: str, description: str, **kwargs) -> None:
    app.add_page(
        component,
        route=route,
        title=title,
        description=description,
        image=seo.social_image_url(),
        meta=seo.page_meta(route, title, description),
        **kwargs,
    )


_add(index, "/", PROFILE.seo_title, PROFILE.seo_description, on_load=ContactState.load)

for project in PROJECTS:
    _add(
        detail_page(project),
        f"/work/{project.slug}",
        f"{project.title} – {PROFILE.name}",
        project.summary,
    )

app.add_page(not_found, route="404", title=f"Page not found – {PROFILE.name}")
