"""Sticky navigation with theme toggle, CV button and mobile menu."""

import reflex as rx

from portfolio.components.buttons import cv_button
from portfolio.components.icons import icon
from portfolio.data.profile import PROFILE
from portfolio.state.nav import NavState

NAV_ITEMS = (
    ("Home", "home"),
    ("About", "about"),
    ("Experience", "experience"),
    ("Projects", "projects"),
    ("Research", "research"),
    ("Skills", "skills"),
    ("Contact", "contact"),
)


def _links(**props) -> rx.Component:
    return rx.el.ul(
        *[
            rx.el.li(rx.el.a(label, href=f"/#{anchor}", **props))
            for label, anchor in NAV_ITEMS
        ]
    )


def theme_toggle() -> rx.Component:
    # Both icons are rendered and CSS picks one, so there is no flash on load.
    return rx.el.button(
        rx.el.span(icon("moon"), class_name="only-light"),
        rx.el.span(icon("sun"), class_name="only-dark"),
        on_click=rx.toggle_color_mode,
        type="button",
        class_name="icon-button",
        id="theme-toggle",
        custom_attrs={"aria-label": "Switch between light and dark theme"},
        title="Switch theme",
    )


def navbar() -> rx.Component:
    return rx.el.header(
        # Escape closes the mobile menu; only listens while it is open.
        rx.cond(
            NavState.menu_open,
            rx.window_event_listener(on_key_down=NavState.handle_key),
        ),
        rx.el.div(
            rx.el.a(
                rx.el.span(PROFILE.monogram, class_name="monogram"),
                rx.el.span(PROFILE.short_name, class_name="brand-name"),
                href="/#home",
                class_name="brand",
                custom_attrs={"aria-label": f"{PROFILE.name}, home"},
            ),
            rx.el.nav(
                _links(),
                class_name="nav-desktop",
                custom_attrs={"aria-label": "Primary"},
            ),
            rx.el.div(
                theme_toggle(),
                rx.el.div(cv_button("small"), class_name="nav-cv"),
                rx.el.button(
                    rx.cond(NavState.menu_open, icon("x", 20), icon("menu", 20)),
                    on_click=NavState.toggle_menu,
                    type="button",
                    class_name="icon-button menu-button",
                    id="menu-button",
                    aria_expanded=NavState.menu_open,
                    custom_attrs={
                        "aria-controls": "mobile-menu",
                        "aria-label": "Menu",
                    },
                ),
                class_name="nav-actions",
            ),
            class_name="container nav-bar",
        ),
        rx.el.nav(
            rx.el.div(
                _links(on_click=NavState.close_menu),
                cv_button("primary"),
                class_name="container",
            ),
            id="mobile-menu",
            class_name=rx.cond(NavState.menu_open, "nav-mobile open", "nav-mobile"),
            custom_attrs={"aria-label": "Mobile"},
        ),
        class_name="site-header",
    )
