import time
from collections.abc import Callable


class RateMeter:
    """Convierte contadores acumulados en MB/s."""

    def __init__(
        self,
        read_counters: Callable[[], tuple[int, ...]],
        clock: Callable[[], float] = time.monotonic,
    ) -> None:
        self._read_counters = read_counters
        self._clock = clock
        self._last = read_counters()
        self._last_time = clock()

    def rates(self) -> list[float]:
        current, now = self._read_counters(), self._clock()
        elapsed = now - self._last_time
        rates = [
            max(c - p, 0) / elapsed / 1024**2 if elapsed > 0 else 0.0
            for c, p in zip(current, self._last)
        ]
        self._last, self._last_time = current, now
        return rates