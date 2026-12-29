import psutil

from hwmonitor.domain.models import Metric
from hwmonitor.sensors.rate import RateMeter


def read_network_bytes() -> tuple[int, int]:
    io = psutil.net_io_counters()
    return io.bytes_recv, io.bytes_sent


class NetworkSensor:
    name = "Red"

    def __init__(self) -> None:
        self._meter = RateMeter(read_network_bytes)

    def read(self) -> list[Metric]:
        down, up = self._meter.rates()
        return [Metric("Descarga", down, "MB/s"), Metric("Subida", up, "MB/s")]