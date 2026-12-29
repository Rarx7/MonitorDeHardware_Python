import psutil

from hwmonitor.domain.models import Metric


class DiskUsageSensor:
    name = "Espacio en disco"

    def read(self) -> list[Metric]:
        metrics = []
        for part in psutil.disk_partitions():
            try:
                usage = psutil.disk_usage(part.mountpoint)
            except OSError:
                continue  # Por ejemplo, una lectora sin disco
            metrics.append(Metric(f"{part.mountpoint} usado", usage.percent, "%"))
        return metrics