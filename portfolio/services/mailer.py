"""Deliver a contact message over SMTP. Raises on any failure."""

import smtplib
import ssl
from email.message import EmailMessage

from portfolio.config import MailSettings
from portfolio.services.validation import ContactMessage


def build_email(message: ContactMessage, settings: MailSettings) -> EmailMessage:
    email = EmailMessage()
    email["Subject"] = f"[Portfolio] {message.subject}"
    email["From"] = settings.sender
    email["To"] = settings.recipient
    email["Reply-To"] = message.email
    email.set_content(
        f"From: {message.name} <{message.email}>\n\n{message.message}\n"
    )
    return email


def send(message: ContactMessage, settings: MailSettings, timeout: float = 15) -> None:
    context = ssl.create_default_context()
    if settings.security == "ssl":
        client = smtplib.SMTP_SSL(
            settings.host, settings.port, timeout=timeout, context=context
        )
    else:
        client = smtplib.SMTP(settings.host, settings.port, timeout=timeout)
    with client:
        if settings.security == "starttls":
            client.starttls(context=context)
        if settings.username:
            client.login(settings.username, settings.password)
        client.send_message(build_email(message, settings))
