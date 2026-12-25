"""The single-page portfolio: hero followed by every section."""

import reflex as rx

from portfolio import config
from portfolio.components.buttons import button_link, cv_button, social_row
from portfolio.components.layout import layout
from portfolio.data.profile import PROFILE
from portfolio.pages.about import about_section
from portfolio.pages.contact import contact_section
from portfolio.pages.experience import experience_section
from portfolio.pages.projects import projects_section
from portfolio.pages.research import research_section
from portfolio.pages.skills import education_section, skills_section


def hero() -> rx.Component:
    text = rx.el.div(
        rx.el.p(PROFILE.location, class_name="eyebrow"),
        rx.el.h1(PROFILE.name, id="hero-title"),
        rx.el.p(
            *[
                rx.el.span(part.strip(), class_name="headline-part")
                for part in PROFILE.headline.split("|")
            ],
            class_name="headline",
        ),
        rx.el.p(PROFILE.tagline, class_name="tagline"),
        rx.el.div(
            button_link("Explore Projects", "/#projects", "primary", "arrow_down"),
            cv_button("secondary"),
            button_link("Contact Me", "/#contact", "secondary", "mail"),
            class_name="hero-actions",
        ),
        social_row(show_label=True),
        class_name="hero-text",
    )
    children = [text]
    photo = config.profile_image()
    if photo:
        children.append(
            rx.el.img(
                src=photo,
                alt=f"Portrait of {PROFILE.name}",
                width="640",
                height="800",
                fetch_priority="high",
                class_name="hero-photo",
            )
        )
    return rx.el.section(
        rx.el.div(*children, class_name="container hero-grid"),
        id="home",
        class_name="hero",
        custom_attrs={"aria-labelledby": "hero-title"},
    )


def index() -> rx.Component:
    return layout(
        hero(),
        about_section(),
        experience_section(),
        projects_section(),
        research_section(),
        skills_section(),
        education_section(),
        contact_section(),
    )
