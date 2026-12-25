import pytest

from portfolio.services.validation import validate

GOOD = {
    "name": "Test Visitor",
    "email": "visitor@example.com",
    "subject": "Hello there",
    "message": "This message is comfortably long enough.",
}


def test_accepts_a_good_message():
    message, errors = validate(GOOD)
    assert errors == {}
    assert message.email == "visitor@example.com"


def test_reports_every_missing_field():
    message, errors = validate({})
    assert message is None
    assert set(errors) == {"name", "email", "subject", "message"}


@pytest.mark.parametrize("email", ["nope", "a@b", "a b@c.com", "a@b.com, x@y.com"])
def test_rejects_bad_email(email):
    assert "email" in validate({**GOOD, "email": email})[1]


def test_newlines_cannot_inject_headers():
    message, _ = validate({**GOOD, "subject": "Hi\r\nBcc: victim@example.com"})
    assert "\n" not in message.subject and "\r" not in message.subject


def test_rejects_link_spam_and_oversize():
    assert "message" in validate({**GOOD, "message": "http://x.test " * 4})[1]
    assert "message" in validate({**GOOD, "message": "a" * 4001})[1]
