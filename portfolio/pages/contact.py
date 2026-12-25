"""Contact details, plus a form that exists only when SMTP is configured."""

import reflex as rx

from portfolio import config
from portfolio.components.buttons import social_link
from portfolio.components.icons import icon
from portfolio.components.section_heading import section
from portfolio.data.profile import SOCIAL_LINKS
from portfolio.services.validation import LIMITS
from portfolio.state.contact import ContactState


def _field(name: str, label: str, multiline: bool = False, **props) -> rx.Component:
    control = rx.el.textarea if multiline else rx.el.input
    return rx.el.div(
        rx.el.label(label, html_for=f"contact-{name}"),
        control(
            id=f"contact-{name}",
            name=name,
            required=True,
            min_length=LIMITS[name][0],
            max_length=LIMITS[name][1],
            aria_invalid=ContactState.errors.contains(name),
            custom_attrs={"aria-describedby": f"error-{name}"},
            **props,
        ),
        rx.el.p(
            ContactState.errors.get(name, ""),
            id=f"error-{name}",
            class_name="field-error",
        ),
        class_name=f"field field-{name}",
    )


def contact_form() -> rx.Component:
    return rx.el.form(
        rx.el.div(
            _field("name", "Name", type="text", auto_complete="name"),
            _field("email", "Email", type="email", auto_complete="email"),
            class_name="field-row",
        ),
        _field("subject", "Subject", type="text"),
        _field("message", "Message", multiline=True, rows="6"),
        rx.el.div(
            rx.el.label("Leave this field empty", html_for="contact-website"),
            rx.el.input(
                id="contact-website",
                name="website",
                type="text",
                tab_index=-1,
                auto_complete="off",
            ),
            class_name="honeypot",
            custom_attrs={"aria-hidden": "true"},
        ),
        rx.el.button(
            rx.cond(ContactState.sending, "Sending…", "Send message"),
            type="submit",
            disabled=ContactState.sending,
            class_name="btn btn-primary",
        ),
        key=ContactState.form_key,
        on_submit=ContactState.submit,
        reset_on_submit=False,
        class_name="contact-form card",
    )


def contact_section() -> rx.Component:
    email = config.contact_email()
    methods = []
    if email:
        methods.append(
            rx.el.li(
                rx.el.a(
                    icon("mail"),
                    rx.el.span(email),
                    href=f"mailto:{email}",
                    class_name="social-link",
                )
            )
        )
    methods += [rx.el.li(social_link(link, show_label=True)) for link in SOCIAL_LINKS]

    return section(
        "contact",
        "Contact",
        "Get in touch",
        rx.el.div(
            rx.el.ul(*methods, class_name="contact-methods reveal"),
            rx.el.div(
                rx.cond(ContactState.enabled, contact_form()),
                rx.el.p(
                    ContactState.feedback,
                    class_name=rx.cond(
                        ContactState.succeeded, "feedback success", "feedback failure"
                    ),
                    role="status",
                    custom_attrs={"aria-live": "polite"},
                ),
            ),
            class_name=rx.cond(
                ContactState.enabled, "contact-grid with-form", "contact-grid"
            ),
        ),
        lead="For roles, collaboration or questions about my work, reach out directly.",
    )
