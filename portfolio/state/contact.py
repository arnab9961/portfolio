"""Contact form state. Success is shown only after the SMTP server accepts."""

import asyncio
import logging
import time

import reflex as rx

from portfolio import config
from portfolio.services import mailer
from portfolio.services.rate_limit import global_limiter, visitor_limiter
from portfolio.services.validation import validate

logger = logging.getLogger("portfolio.contact")

MIN_SECONDS_TO_FILL = 3


class ContactState(rx.State):
    enabled: bool = False
    sending: bool = False
    errors: dict[str, str] = {}
    feedback: str = ""
    succeeded: bool = False
    form_key: int = 0  # bumping this remounts, and so clears, the form
    _opened_at: float = 0.0

    @rx.event
    def load(self):
        self.enabled = config.mail_settings().configured
        self.errors = {}
        self.feedback = ""
        self._opened_at = time.monotonic()

    def _fail(self, text: str) -> None:
        self.succeeded = False
        self.feedback = text

    @rx.event
    async def submit(self, form_data: dict):
        if self.sending:
            return
        self.errors = {}
        self.feedback = ""
        settings = config.mail_settings()
        if not settings.configured:
            self._fail("The contact form is not available right now.")
            return

        # Honeypot: people never see this field, naive bots fill it in.
        if str(form_data.get("website", "")).strip():
            logger.info("contact: rejected (honeypot)")
            self._fail("Your message could not be sent.")
            return
        if time.monotonic() - self._opened_at < MIN_SECONDS_TO_FILL:
            self._fail("That was quick. Please wait a moment and send again.")
            return

        message, errors = validate(form_data)
        if message is None:
            self.errors = errors
            self._fail("Please correct the highlighted fields.")
            return

        visitor = self.router.session.client_ip or self.router.session.client_token
        if not (visitor_limiter.allow(visitor) and global_limiter.allow("all")):
            self._fail("Too many messages for now. Please try again later.")
            return

        self.sending = True
        yield
        try:
            await asyncio.to_thread(mailer.send, message, settings)
        except Exception:
            logger.exception("contact: delivery failed")
            self._fail(
                "Your message could not be delivered. Please try again later or "
                "use one of the links on this page."
            )
        else:
            logger.info("contact: message delivered")
            self.succeeded = True
            self.feedback = "Thank you. Your message has been sent."
            self.form_key += 1
        finally:
            self.sending = False
