import psutil

from hwmonitor.domain.models import Metric


class CpuUsageSensor:
    name = "CPU"

    def __init__(self) -> None:
        # La primera llamada no tiene referencia previa y devuelve 0.0
        psutil.cpu_percent(interval=None)

    def read(self) -> list[Metric]:
        return [Metric("Uso", psutil.cpu_percent(interval=None), "%")]