from typing import Protocol

from hwmonitor.domain.models import HardwareReport

class Collector(Protocol):
    name: str

    def collect(self) -> HardwareReport: ...