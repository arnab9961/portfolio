"""Environment-driven settings. Secrets are read here and never hardcoded."""

import os
from dataclasses import dataclass

from portfolio.data.profile import PROFILE


def _env(name: str, default: str = "") -> str:
    return os.environ.get(name, default).strip()


def site_url() -> str:
    """Public origin of the site, without a trailing slash."""
    return _env("SITE_URL", "http://localhost:3000").rstrip("/")


def contact_email() -> str:
    """Public email address; set CONTACT_EMAIL to an empty string to hide it."""
    return _env("CONTACT_EMAIL", PROFILE.email)


def profile_image() -> str:
    return _env("PROFILE_IMAGE", PROFILE.photo)


def cv_url() -> str:
    return _env("CV_URL") or PROFILE.cv_path


@dataclass(frozen=True)
class MailSettings:
    host: str
    port: int
    username: str
    password: str
    security: str  # "starttls", "ssl" or "none" (local testing only)
    sender: str
    recipient: str

    @property
    def configured(self) -> bool:
        return bool(self.host and self.sender and self.recipient)


def mail_settings() -> MailSettings:
    security = _env("SMTP_SECURITY", "starttls").lower()
    if security not in {"starttls", "ssl", "none"}:
        security = "starttls"
    try:
        port = int(_env("SMTP_PORT") or (465 if security == "ssl" else 587))
    except ValueError:
        port = 587
    username = _env("SMTP_USERNAME")
    return MailSettings(
        host=_env("SMTP_HOST"),
        port=port,
        username=username,
        password=os.environ.get("SMTP_PASSWORD", ""),
        security=security,
        sender=_env("SMTP_FROM") or username,
        recipient=_env("CONTACT_RECIPIENT") or contact_email(),
    )
