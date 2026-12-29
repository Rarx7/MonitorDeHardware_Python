from hwmonitor.domain.models import HardwareReport


class FakeCollector:
    """Datos inventados para probar el menú."""

    name = "CPU (datos de prueba)"

    def collect(self) -> HardwareReport:
        return HardwareReport(
            title="CPU",
            fields={"Modelo": "CPU de prueba", "Núcleos": "4"},
        )