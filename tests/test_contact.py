"""Mail delivery and the submit handler, against a local fake SMTP server."""

import asyncio
import time
from types import MethodType, SimpleNamespace

import pytest

from portfolio.services import rate_limit
from portfolio.state import contact
from tests.fake_smtp import FakeSMTP

FORM = {
    "name": "Test Visitor",
    "email": "visitor@example.com",
    "subject": "Hello there",
    "message": "This message is comfortably long enough.",
    "website": "",
}


@pytest.fixture(autouse=True)
def fresh_limiters(monkeypatch):
    monkeypatch.setattr(contact, "visitor_limiter", rate_limit.RateLimiter(3, 600))
    monkeypatch.setattr(contact, "global_limiter", rate_limit.RateLimiter(30, 3600))


@pytest.fixture
def smtp(monkeypatch):
    server = FakeSMTP().start()
    monkeypatch.setenv("SMTP_HOST", "127.0.0.1")
    monkeypatch.setenv("SMTP_PORT", str(server.server_address[1]))
    monkeypatch.setenv("SMTP_SECURITY", "none")
    monkeypatch.setenv("SMTP_FROM", "portfolio@localhost.test")
    monkeypatch.setenv("CONTACT_RECIPIENT", "inbox@localhost.test")
    yield server
    server.shutdown()
    server.server_close()


def submit(data, opened_seconds_ago=60):
    state = SimpleNamespace(
        sending=False,
        errors={},
        feedback="",
        succeeded=False,
        form_key=0,
        _opened_at=time.monotonic() - opened_seconds_ago,
        router=SimpleNamespace(
            session=SimpleNamespace(client_ip="203.0.113.5", client_token="t")
        ),
    )
    state._fail = MethodType(contact.ContactState._fail, state)

    async def run():
        async for _ in contact.ContactState.submit.fn(state, data):
            pass

    asyncio.run(run())
    return state


def test_delivers_and_reports_success(smtp):
    state = submit(FORM)
    assert state.succeeded and state.form_key == 1
    assert "Reply-To: visitor@example.com" in smtp.messages[0]


def test_delivery_failure_is_never_reported_as_success(smtp, monkeypatch):
    monkeypatch.setenv("SMTP_PORT", "1")
    state = submit(FORM)
    assert not state.succeeded and "could not be delivered" in state.feedback
    assert not state.sending


def test_unconfigured_form_refuses(monkeypatch):
    monkeypatch.delenv("SMTP_HOST", raising=False)
    assert not submit(FORM).succeeded


@pytest.mark.parametrize(
    "data, age",
    [({**FORM, "website": "http://spam.test"}, 60), (FORM, 0), ({**FORM, "email": "x"}, 60)],
)
def test_spam_and_invalid_input_send_nothing(smtp, data, age):
    assert not submit(data, age).succeeded
    assert smtp.messages == []


def test_rate_limit(smtp):
    results = [submit(FORM).succeeded for _ in range(4)]
    assert results == [True, True, True, False]
    assert len(smtp.messages) == 3
