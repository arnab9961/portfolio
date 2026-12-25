"""Project cards. Buttons and screenshots appear only when the data has them."""

import reflex as rx

from portfolio.components.buttons import button_link
from portfolio.components.icons import icon
from portfolio.data.projects import Project


def project_media(project: Project) -> rx.Component:
    """A real screenshot, or a plain labelled panel that does not pretend to be one."""
    if project.image:
        return rx.el.img(
            src=project.image,
            alt=project.image_alt or f"Screenshot of {project.title}",
            loading="lazy",
            decoding="async",
            width="640",
            height="360",
            class_name="project-media",
        )
    return rx.el.div(
        icon(project.icon, 30),
        rx.el.span(project.category),
        class_name="project-media project-media-plain",
    )


def tags(items: tuple[str, ...], label: str = "Technology") -> rx.Component:
    return rx.el.ul(
        *[rx.el.li(item, class_name="chip") for item in items],
        class_name="chips",
        custom_attrs={"aria-label": label},
    )


def project_links(project: Project) -> list[rx.Component]:
    links = []
    if project.repo_url:
        links.append(
            button_link(
                "GitHub", project.repo_url, "text", "github", external=True,
                custom_attrs={"aria-label": f"{project.title} on GitHub"},
            )
        )
    if project.demo_url:
        links.append(
            button_link(
                "Live demo", project.demo_url, "text", "external_link", external=True,
                custom_attrs={"aria-label": f"{project.title} live demo"},
            )
        )
    return links


def project_card(project: Project) -> rx.Component:
    return rx.el.article(
        project_media(project),
        rx.el.div(
            rx.el.h3(project.title),
            rx.el.p(project.summary, class_name="muted"),
            tags(project.stack),
            rx.el.div(
                rx.el.a(
                    rx.el.span("View details"),
                    icon("arrow_right", 16),
                    href=f"/work/{project.slug}",
                    class_name="btn btn-text",
                    custom_attrs={"aria-label": f"View details: {project.title}"},
                ),
                *project_links(project),
                class_name="card-actions",
            ),
            class_name="card-body",
        ),
        class_name="card project-card reveal",
    )


def compact_project(project: Project) -> rx.Component:
    return rx.el.li(
        rx.el.div(
            rx.el.h4(project.title),
            rx.el.p(project.summary, class_name="muted small"),
        ),
        rx.el.div(
            rx.el.a(
                "Details",
                href=f"/work/{project.slug}",
                class_name="btn btn-text",
                custom_attrs={"aria-label": f"Details: {project.title}"},
            ),
            *project_links(project),
            class_name="card-actions",
        ),
        class_name="compact-row reveal",
    )
