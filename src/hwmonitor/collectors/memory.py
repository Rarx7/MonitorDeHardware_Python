from collections.abc import Callable

import psutil

from hwmonitor.collectors.formatting import format_bytes
from hwmonitor.collectors.memory_modules import read_memory_modules
from hwmonitor.domain.models import HardwareReport


class MemoryCollector:
    name = "Memoria RAM"

    def __init__(
        self, read_modules: Callable[[], list[dict]] = read_memory_modules
    ) -> None:
        self._read_modules = read_modules

    def collect(self) -> HardwareReport:
        fields = {"Total utilizable": format_bytes(psutil.virtual_memory().total)}

        modules = self._read_modules()
        if not modules:
            fields["Módulos"] = "No disponible"
        for number, module in enumerate(modules, start=1):
            fields[f"Módulo {number}"] = self._describe(module)

        return HardwareReport(title=self.name, fields=fields)

    def _describe(self, module: dict) -> str:
        maker = (module.get("Manufacturer") or "").strip() or "Fabricante desconocido"
        part = (module.get("PartNumber") or "").strip() or "modelo desconocido"
        capacity = module.get("Capacity")
        speed = module.get("ConfiguredClockSpeed") or module.get("Speed")

        details = [f"{maker} {part}"]
        if capacity:
            details.append(format_bytes(int(capacity)))
        if speed:
            details.append(f"{speed} MT/s")
        return ", ".join(details)