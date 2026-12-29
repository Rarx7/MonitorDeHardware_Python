import psutil

from hwmonitor.domain.models import Metric


class MemoryUsageSensor:
    name = "Memoria RAM"

    def read(self) -> list[Metric]:
        memory = psutil.virtual_memory()
        gb = 1024**3

        return [
            Metric("Uso", memory.percent, "%"),
            Metric("En uso", (memory.total - memory.available) / gb, "GB"),
            Metric("Disponible", memory.available / gb, "GB"),
        ]