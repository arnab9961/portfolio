import reflex as rx

from portfolio.components.experience_card import experience_card
from portfolio.components.section_heading import section
from portfolio.data.experience import EXPERIENCE


def experience_section() -> rx.Component:
    return section(
        "experience",
        "Experience",
        "Where I have worked",
        rx.el.ol(
            *[experience_card(item) for item in EXPERIENCE if item.published],
            class_name="timeline",
        ),
    )
