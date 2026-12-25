from portfolio.services.rate_limit import RateLimiter


def test_limit_applies_per_key_and_expires():
    now = [0.0]
    limiter = RateLimiter(limit=2, window_seconds=10, clock=lambda: now[0])
    assert limiter.allow("a") and limiter.allow("a")
    assert not limiter.allow("a")
    assert limiter.allow("b")
    now[0] = 11
    assert limiter.allow("a")
