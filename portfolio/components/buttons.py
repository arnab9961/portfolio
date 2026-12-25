"""Link-styled buttons and social links."""

import reflex as rx

from portfolio import config
from portfolio.components.icons import icon
from portfolio.data.profile import SOCIAL_LINKS, Link

EXTERNAL = {"target": "_blank", "rel": "noopener noreferrer"}


def button_link(
    label: str,
    href: str,
    variant: str = "secondary",
    icon_name: str = "",
    external: bool = False,
    **props,
) -> rx.Component:
    if external:
        props = {**EXTERNAL, **props}
    children = [icon(icon_name, 16)] if icon_name else []
    return rx.el.a(
        *children,
        rx.el.span(label),
        href=href,
        class_name=f"btn btn-{variant}",
        **props,
    )


def cv_button(variant: str = "secondary", label: str = "Download CV") -> rx.Component:
    return button_link(
        label,
        config.cv_url(),
        variant=variant,
        icon_name="download",
        download=config.cv_url().rsplit("/", 1)[-1],
    )


def social_link(link: Link, show_label: bool = False) -> rx.Component:
    children = [icon(link.icon, 18)]
    if show_label:
        children.append(rx.el.span(link.label))
    return rx.el.a(
        *children,
        href=link.url,
        class_name="social-link" if show_label else "icon-button",
        custom_attrs={"aria-label": f"{link.label} (opens in a new tab)"},
        **EXTERNAL,
    )


def social_row(show_label: bool = False) -> rx.Component:
    return rx.el.ul(
        *[rx.el.li(social_link(link, show_label)) for link in SOCIAL_LINKS],
        class_name="social-row",
    )
