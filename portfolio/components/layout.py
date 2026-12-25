"""Page shell: skip link, navigation, main landmark and footer."""

import reflex as rx

from portfolio.components.footer import footer
from portfolio.components.navbar import navbar


def layout(*children) -> rx.Component:
    return rx.el.div(
        rx.el.a("Skip to content", href="#main", class_name="skip-link"),
        navbar(),
        rx.el.main(*children, id="main"),
        footer(),
        id="top",
        class_name="page",
    )
