"""One timeline entry. Unknown fields are left out rather than filled in."""

import reflex as rx

from portfolio.data.experience import Experience


def experience_card(item: Experience) -> rx.Component:
    meta = " · ".join(filter(None, (item.period, item.location)))
    children = [
        rx.el.h3(item.role),
        rx.el.p(
            rx.el.span(item.organisation, class_name="organisation"),
            *(
                [rx.el.span(item.kind, class_name="chip")]
                if item.kind != "Work"
                else []
            ),
            class_name="timeline-org",
        ),
    ]
    if meta:
        children.append(rx.el.p(meta, class_name="muted small"))
    if item.highlights:
        children.append(
            rx.el.ul(
                *[rx.el.li(point) for point in item.highlights],
                class_name="bullets",
            )
        )
    return rx.el.li(*children, class_name="timeline-item reveal")
