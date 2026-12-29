from collections.abc import Callable

import psutil

from hwmonitor.collectors.cpu_name import read_cpu_name
from hwmonitor.domain.models import HardwareReport


class CpuCollector:
    name = "CPU"

    def __init__(self, read_name: Callable[[], str] = read_cpu_name) -> None:
        self._read_name = read_name

    def collect(self) -> HardwareReport:
        cores = psutil.cpu_count(logical=False)
        threads = psutil.cpu_count(logical=True)
        try:
            freq = psutil.cpu_freq()
        except (OSError, NotImplementedError):
            freq = None

        return HardwareReport(
            title=self.name,
            fields={
                "Modelo": self._read_name(),
                "Núcleos físicos": str(cores or "No disponible"),
                "Hilos": str(threads or "No disponible"),
                "Frecuencia máxima reportada": (
                    f"{freq.max:.0f} MHz" if freq and freq.max else "No disponible"
                ),
            },
        )