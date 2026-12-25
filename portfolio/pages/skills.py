"""Skills and education."""

import reflex as rx

from portfolio.components.icons import icon
from portfolio.components.section_heading import section
from portfolio.data.profile import CERTIFICATIONS, EDUCATION, LANGUAGES
from portfolio.data.skills import SKILL_GROUPS


def skills_section() -> rx.Component:
    return section(
        "skills",
        "Skills",
        "Tools I work with",
        rx.el.div(
            *[
                rx.el.div(
                    rx.el.h3(icon(name, 18), rx.el.span(title)),
                    rx.el.ul(
                        *[rx.el.li(item, class_name="chip") for item in items],
                        class_name="chips",
                    ),
                    class_name="card skill-card reveal",
                )
                for title, name, items in SKILL_GROUPS
            ],
            class_name="skill-grid",
        ),
    )


def education_section() -> rx.Component:
    return section(
        "education",
        "Education",
        "Education",
        rx.el.div(
            rx.el.h3(EDUCATION.degree),
            rx.el.p(EDUCATION.institution, class_name="organisation"),
            rx.el.p(f"{EDUCATION.period} · {EDUCATION.grade}", class_name="muted"),
            class_name="education reveal",
        ),
        rx.el.dl(
            rx.el.div(rx.el.dt("Certification"), *[rx.el.dd(c) for c in CERTIFICATIONS]),
            rx.el.div(rx.el.dt("Languages"), rx.el.dd(", ".join(LANGUAGES))),
            class_name="facts reveal",
        ),
    )
