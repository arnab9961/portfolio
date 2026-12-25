"""Server-side validation of the contact form. Never trust the browser."""

import re
from dataclasses import dataclass

EMAIL_RE = re.compile(r"^[^@\s,;<>\"']+@[^@\s,;<>\"']+\.[A-Za-z]{2,}$")
CONTROL_CHARS = re.compile(r"[\x00-\x08\x0b\x0c\x0e-\x1f\x7f]")

LIMITS = {
    "name": (2, 80),
    "email": (5, 254),
    "subject": (3, 120),
    "message": (20, 4000),
}
MAX_LINKS = 3


@dataclass(frozen=True)
class ContactMessage:
    name: str
    email: str
    subject: str
    message: str


def _clean(value: object, multiline: bool = False) -> str:
    text = CONTROL_CHARS.sub("", str(value or ""))
    if multiline:
        return text.replace("\r\n", "\n").replace("\r", "\n").strip()
    # Collapsing all whitespace also blocks e-mail header injection.
    return " ".join(text.split())


def validate(data: dict) -> tuple[ContactMessage | None, dict[str, str]]:
    """Return the cleaned message, or per-field errors."""
    values = {
        field: _clean(data.get(field), multiline=field == "message")
        for field in LIMITS
    }
    errors: dict[str, str] = {}
    for field, (low, high) in LIMITS.items():
        length = len(values[field])
        if length == 0:
            errors[field] = "This field is required."
        elif length < low:
            errors[field] = f"Please enter at least {low} characters."
        elif length > high:
            errors[field] = f"Please keep this under {high} characters."

    if "email" not in errors and not EMAIL_RE.match(values["email"]):
        errors["email"] = "Please enter a valid email address."
    if "message" not in errors:
        links = len(re.findall(r"https?://|www\.", values["message"], re.IGNORECASE))
        if links > MAX_LINKS:
            errors["message"] = f"Please include no more than {MAX_LINKS} links."

    if errors:
        return None, errors
    return ContactMessage(**values), {}
