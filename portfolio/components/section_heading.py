"""Consistent section wrapper and heading."""

import reflex as rx


def section_heading(eyebrow: str, title: str, lead: str = "") -> rx.Component:
    children = [
        rx.el.p(eyebrow, class_name="eyebrow"),
        rx.el.h2(title, id=f"{eyebrow.lower()}-title"),
    ]
    if lead:
        children.append(rx.el.p(lead, class_name="lead"))
    return rx.el.header(*children, class_name="section-heading reveal")


def section(
    section_id: str, eyebrow: str, title: str, *children, lead: str = ""
) -> rx.Component:
    return rx.el.section(
        rx.el.div(
            section_heading(eyebrow, title, lead),
            *children,
            class_name="container",
        ),
        id=section_id,
        class_name="section",
        custom_attrs={"aria-labelledby": f"{eyebrow.lower()}-title"},
    )
