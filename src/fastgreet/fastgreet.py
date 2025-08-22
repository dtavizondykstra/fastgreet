# src/fastgreet/fastgreet.py
from datetime import datetime, timezone


def greet(name: str) -> str:
    """
    Return a friendly greeting with an ISO timestamp.
    """
    now = datetime.now(timezone.utc).isoformat(timespec="seconds")
    return f"Hello, {name}! (UTC: {now})"


def farewell(name: str) -> str:
    """
    Return a friendly farewell with an ISO timestamp.
    """
    now = datetime.now(timezone.utc).isoformat(timespec="seconds")
    return f"Goodbye, {name}! (UTC: {now})"
