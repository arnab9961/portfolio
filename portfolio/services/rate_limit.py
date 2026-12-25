"""A small in-memory sliding-window limiter (the app runs as a single process)."""

import threading
import time
from collections import deque
from collections.abc import Callable


class RateLimiter:
    def __init__(
        self,
        limit: int,
        window_seconds: float,
        clock: Callable[[], float] = time.monotonic,
    ) -> None:
        self.limit = limit
        self.window = window_seconds
        self._clock = clock
        self._hits: dict[str, deque[float]] = {}
        self._lock = threading.Lock()

    def allow(self, key: str) -> bool:
        """Record a hit for ``key`` and say whether it is within the limit."""
        with self._lock:
            now = self._clock()
            for stale in [k for k, v in self._hits.items() if now - v[-1] >= self.window]:
                del self._hits[stale]
            hits = self._hits.setdefault(key, deque())
            while hits and now - hits[0] >= self.window:
                hits.popleft()
            if len(hits) >= self.limit:
                return False
            hits.append(now)
            return True


# Per visitor, and a site-wide ceiling in case addresses are rotated.
visitor_limiter = RateLimiter(limit=3, window_seconds=600)
global_limiter = RateLimiter(limit=30, window_seconds=3600)
