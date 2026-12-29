from typing import Protocol

from hwmonitor.domain.models import Metric


class Sensor(Protocol):
    name: str

    def read(self) -> list[Metric]: ...