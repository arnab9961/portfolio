import reflex as rx

from portfolio.components.buttons import EXTERNAL, button_link
from portfolio.components.icons import icon
from portfolio.components.project_card import tags
from portfolio.components.section_heading import section
from portfolio.data.research import PUBLICATIONS, SELF, Publication


def _authors(publication: Publication) -> rx.Component:
    parts = []
    for index, name in enumerate(publication.authors):
        if index:
            parts.append(", ")
        parts.append(rx.el.strong(name) if name == SELF else name)
    return rx.el.p(*parts, class_name="muted small")


def publication_item(publication: Publication) -> rx.Component:
    children = []
    if publication.award:
        content = [icon("award", 15), rx.el.span(publication.award)]
        children.append(
            rx.el.a(*content, href=publication.award_url, class_name="award", **EXTERNAL)
            if publication.award_url
            else rx.el.p(*content, class_name="award")
        )
    links = [
        button_link(
            "Publication", publication.url, "text", "external_link", external=True,
            custom_attrs={"aria-label": f"Publication page: {publication.title}"},
        )
    ]
    if publication.pdf_url:
        links.append(
            button_link("PDF", publication.pdf_url, "text", "file_text", external=True)
        )
    return rx.el.li(
        rx.el.p(str(publication.year), class_name="publication-year"),
        rx.el.div(
            *children,
            rx.el.h3(publication.title),
            _authors(publication),
            rx.el.p(publication.venue, class_name="venue small"),
            rx.el.p(publication.summary),
            tags(publication.tags, "Topics"),
            rx.el.p("DOI: ", publication.doi, class_name="doi muted small"),
            rx.el.div(*links, class_name="card-actions"),
        ),
        class_name="publication reveal",
    )


def research_section() -> rx.Component:
    return section(
        "research",
        "Research",
        "Research and publications",
        rx.el.ol(
            *[publication_item(p) for p in PUBLICATIONS], class_name="publications"
        ),
    )
