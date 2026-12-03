"""Limits on model calls, so a public demo cannot burn the AI keys.

Counts AI calls in a sliding window: per signed-in person, and for the whole service. In memory,
which is right for one API instance; a multi-instance deployment would move this to the database
or a cache.
"""

import time
from collections import deque
from threading import Lock

from fastapi import HTTPException, status

PER_PERSON = 30  # AI calls per person per window
GLOBAL = 300  # AI calls for the whole service per window
WINDOW_S = 600  # ten minutes

_calls: dict[str, deque[float]] = {}
_all: deque[float] = deque()
_lock = Lock()


def _trim(q: deque[float], now: float) -> None:
    while q and now - q[0] > WINDOW_S:
        q.popleft()


def check_ai_quota(person_id: str) -> None:
    now = time.monotonic()
    with _lock:
        mine = _calls.setdefault(person_id, deque())
        _trim(mine, now)
        _trim(_all, now)
        if len(mine) >= PER_PERSON or len(_all) >= GLOBAL:
            raise HTTPException(
                status.HTTP_429_TOO_MANY_REQUESTS,
                "Too many AI requests in a short time. Please wait a few minutes and try again.",
            )
        mine.append(now)
        _all.append(now)


def reset() -> None:
    with _lock:
        _calls.clear()
        _all.clear()
