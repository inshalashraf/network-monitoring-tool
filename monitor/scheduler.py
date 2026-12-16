"""Dependency-free recurring execution for network checks."""

from threading import Event
from typing import Callable, Optional


def run_schedule(
    run_check: Callable[[], None],
    interval: float = 60.0,
    count: Optional[int] = 1,
    wait: Callable[[float], bool] = Event().wait,
) -> int:
    """Run a check immediately, then repeat every interval seconds.

    A count of None or 0 means run until interrupted. The wait callable is
    injectable so scheduling behaviour can be tested without sleeping.
    Returns the number of completed cycles.
    """
    if interval <= 0:
        raise ValueError("interval must be greater than zero")
    if count is not None and (
        not isinstance(count, int) or isinstance(count, bool) or count < 0
    ):
        raise ValueError("count must be a non-negative integer or None")

    completed = 0
    while count in (None, 0) or completed < count:
        run_check()
        completed += 1
        if count not in (None, 0) and completed >= count:
            break
        if wait(interval):
            break
    return completed
