"""Site footer with a year that stays current in the browser."""

from datetime import date

import reflex as rx

from portfolio.components.buttons import social_row
from portfolio.components.icons import icon
from portfolio.data.profile import PROFILE


class YearState(rx.State):
    year: int = date.today().year

    @rx.event
    def refresh(self):
        self.year = date.today().year


def footer() -> rx.Component:
    return rx.el.footer(
        rx.el.div(
            rx.el.div(
                rx.el.p(PROFILE.name, class_name="footer-name"),
                rx.el.p(PROFILE.headline, class_name="muted"),
            ),
            social_row(),
            rx.el.p(
                "© ",
                rx.el.span(YearState.year, on_mount=YearState.refresh),
                f" {PROFILE.name}",
                class_name="muted small",
            ),
            rx.el.a(
                rx.el.span("Back to top"),
                icon("arrow_up", 16),
                href="#top",
                class_name="back-to-top",
            ),
            class_name="container footer-grid",
        ),
        class_name="site-footer",
    )
