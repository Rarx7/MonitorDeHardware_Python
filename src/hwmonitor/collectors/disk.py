from collections.abc import Callable

from hwmonitor.collectors.formatting import format_bytes
from hwmonitor.collectors.powershell import query_powershell
from hwmonitor.domain.models import HardwareReport

QUERY = (
    "Get-PhysicalDisk | Select-Object FriendlyName, Size, "
    "@{n='MediaType';e={[string]$_.MediaType}}, "
    "@{n='BusType';e={[string]$_.BusType}}"
)


def read_disks() -> list[dict]:
    return query_powershell(QUERY)


class DiskCollector:
    name = "Discos"

    def __init__(self, read: Callable[[], list[dict]] = read_disks) -> None:
        self._read = read

    def collect(self) -> HardwareReport:
        fields = {
            f"Disco {number}": self._describe(disk)
            for number, disk in enumerate(self._read(), start=1)
        }
        return HardwareReport(
            title=self.name, fields=fields or {"Discos": "No disponible"}
        )

    def _describe(self, disk: dict) -> str:
        details = [disk.get("FriendlyName") or "Modelo desconocido"]
        if disk.get("Size"):
            details.append(format_bytes(int(disk["Size"])))
        details += [disk[k] for k in ("MediaType", "BusType") if disk.get(k)]
        return ", ".join(details)