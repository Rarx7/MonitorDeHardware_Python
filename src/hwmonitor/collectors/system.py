import platform

from hwmonitor.domain.models import HardwareReport


class SystemCollector:
    name = "Sistema operativo"

    def collect(self) -> HardwareReport:
        return HardwareReport(
            title=self.name,
            fields={
                "Sistema": platform.system() or "No disponible",
                "Versión": platform.release() or "No disponible",
                "Compilación": platform.version() or "No disponible",
                "Arquitectura": platform.machine() or "No disponible",
            },
        )