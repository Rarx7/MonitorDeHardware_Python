import psutil

from hwmonitor.collectors.formatting import format_bytes
from hwmonitor.domain.models import HardwareReport


class MemoryCollector:
    name = "Memoria RAM"

    def collect(self) -> HardwareReport:
        total = psutil.virtual_memory().total

        return HardwareReport(
            title=self.name,
            fields={"Total utilizable": format_bytes(total)},
        )