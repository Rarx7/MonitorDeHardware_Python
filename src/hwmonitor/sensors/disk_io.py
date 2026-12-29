import psutil

from hwmonitor.domain.models import Metric
from hwmonitor.sensors.rate import RateMeter


def read_disk_bytes() -> tuple[int, int]:
    io = psutil.disk_io_counters()
    if io is None:
        raise OSError("No hay contadores de disco")
    return io.read_bytes, io.write_bytes


class DiskIoSensor:
    name = "Actividad de disco"

    def __init__(self) -> None:
        self._meter = RateMeter(read_disk_bytes)

    def read(self) -> list[Metric]:
        read, write = self._meter.rates()
        return [Metric("Lectura", read, "MB/s"), Metric("Escritura", write, "MB/s")]