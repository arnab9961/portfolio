"""Project showcase and the generated detail pages."""

from collections.abc import Callable

import reflex as rx

from portfolio.components.buttons import button_link
from portfolio.components.icons import icon
from portfolio.components.layout import layout
from portfolio.components.project_card import (
    compact_project,
    project_card,
    project_media,
    tags,
)
from portfolio.components.section_heading import section
from portfolio.data.projects import FEATURED, MORE_WORK, Project


def projects_section() -> rx.Component:
    children = [
        rx.el.div(*[project_card(p) for p in FEATURED], class_name="card-grid")
    ]
    if MORE_WORK:
        children += [
            rx.el.h3("More work", class_name="subheading reveal"),
            rx.el.ul(
                *[compact_project(p) for p in MORE_WORK], class_name="compact-list"
            ),
        ]
    return section(
        "projects",
        "Projects",
        "Selected work",
        *children,
        lead="Assistants, retrieval systems, speech and vision, and the software around them.",
    )


def _detail(project: Project) -> rx.Component:
    body = [
        rx.el.a(
            icon("arrow_left", 16),
            rx.el.span("All projects"),
            href="/#projects",
            class_name="btn btn-text back-link",
        ),
        rx.el.p(project.category, class_name="eyebrow"),
        rx.el.h1(project.title),
        rx.el.p(project.summary, class_name="lead"),
        project_media(project),
        rx.el.h2("Overview"),
        *[rx.el.p(text) for text in project.overview],
    ]
    if project.highlights:
        body += [
            rx.el.h2("Highlights"),
            rx.el.ul(*[rx.el.li(h) for h in project.highlights], class_name="bullets"),
        ]
    if project.metrics:
        body += [
            rx.el.h2("Results"),
            rx.el.dl(
                *[
                    rx.el.div(rx.el.dt(label), rx.el.dd(value))
                    for value, label in project.metrics
                ],
                class_name="metrics",
            ),
            rx.el.p(project.metrics_note, class_name="muted small"),
        ]
    body += [rx.el.h2("Technology"), tags(project.stack)]
    if project.note:
        body.append(rx.el.p(project.note, class_name="notice"))
    actions = []
    if project.repo_url:
        actions.append(
            button_link("View on GitHub", project.repo_url, "primary", "github", external=True)
        )
    if project.demo_url:
        actions.append(
            button_link("Open live demo", project.demo_url, "secondary", "external_link", external=True)
        )
    if actions:
        body.append(rx.el.div(*actions, class_name="hero-actions"))
    return layout(
        rx.el.article(
            rx.el.div(*body, class_name="container narrow prose"),
            class_name="section detail",
        )
    )


def detail_page(project: Project) -> Callable[[], rx.Component]:
    def page() -> rx.Component:
        return _detail(project)

    page.__name__ = f"work_{project.slug.replace('-', '_')}"
    return page


def not_found() -> rx.Component:
    return layout(
        rx.el.section(
            rx.el.div(
                rx.el.p("404", class_name="eyebrow"),
                rx.el.h1("Page not found"),
                rx.el.p("That address does not exist on this site.", class_name="lead"),
                button_link("Back to the home page", "/", "primary", "arrow_left"),
                class_name="container narrow",
            ),
            class_name="section detail",
        )
    )
