import reflex as rx

from portfolio.components.icons import icon
from portfolio.components.section_heading import section
from portfolio.data.profile import (
    ABOUT_PARAGRAPHS,
    FOCUS_AREAS,
    PHILOSOPHY,
    PROFILE,
)


def about_section() -> rx.Component:
    return section(
        "about",
        "About",
        "Engineering that makes AI usable",
        rx.el.div(
            rx.el.div(
                *[rx.el.p(text) for text in PROFILE.introduction],
                *[rx.el.p(text) for text in ABOUT_PARAGRAPHS],
                rx.el.blockquote(PHILOSOPHY),
                class_name="prose reveal",
            ),
            rx.el.ul(
                *[
                    rx.el.li(
                        rx.el.span(icon(name, 20), class_name="focus-icon"),
                        rx.el.div(
                            rx.el.h3(title),
                            rx.el.p(text, class_name="muted small"),
                        ),
                        class_name="focus-item reveal",
                    )
                    for name, title, text in FOCUS_AREAS
                ],
                class_name="focus-list",
            ),
            class_name="about-grid",
        ),
    )
