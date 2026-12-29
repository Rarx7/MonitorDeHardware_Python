import time
from collections.abc import Callable, Sequence

from hwmonitor.domain.models import Metric
from hwmonitor.domain.sensor import Sensor

Snapshot = list[tuple[str, list[Metric]]]


class Monitor:
    def __init__(
        self,
        sensors: Sequence[Sensor],
        sleep: Callable[[float], None] = time.sleep,
        interval: float = 1.0,
    ) -> None:
        self._sensors = sensors
        self._sleep = sleep
        self._interval = interval

    def read_all(self) -> Snapshot:
        return [(sensor.name, sensor.read()) for sensor in self._sensors]

    def run(self, on_update: Callable[[Snapshot], None]) -> None:
        while True:
            on_update(self.read_all())
            self._sleep(self._interval)