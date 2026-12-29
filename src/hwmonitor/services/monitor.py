import time
from collections.abc import Callable, Sequence

from hwmonitor.domain.models import Metric
from hwmonitor.domain.sensor import Sensor

Snapshot = list[tuple[str, list[Metric] | None]]

import logging

logger = logging.getLogger(__name__)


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
        self._failed: set[str] = set()

    def read_all(self) -> Snapshot:
        return [(sensor.name, self._read(sensor)) for sensor in self._sensors]

    def _read(self, sensor: Sensor) -> list[Metric] | None:
        try:
            metrics = sensor.read()
        except Exception:
            # Se registra una sola vez, no cada segundo
            if sensor.name not in self._failed:
                logger.exception("Falló el sensor %s", sensor.name)
                self._failed.add(sensor.name)
            return None

        self._failed.discard(sensor.name)
        return metrics

    def run(self, on_update: Callable[[Snapshot], None]) -> None:
        while True:
            on_update(self.read_all())
            self._sleep(self._interval)