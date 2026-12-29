from collections.abc import Callable, Sequence

from hwmonitor.domain.collector import Collector
from hwmonitor.domain.models import HardwareReport

import logging

logger = logging.getLogger(__name__)

class ConsoleMenu:
    def __init__(
        self,
        collectors: Sequence[Collector],
        read: Callable[[str], str] = input,
        write: Callable[[str], None] = print,
        show_live: Callable[[], None] | None = None,
    ) -> None:
        self._options = {str(i): c for i, c in enumerate(collectors, start=1)}
        self._read = read
        self._write = write
        self._show_live = show_live
        self._live_key = str(len(collectors) + 1)

    def run(self) -> None:
        while True:
            self._show_options()
            choice = self._read("Elegí una opción: ").strip()

            if choice == "0":
                return

            if self._show_live and choice == self._live_key:
                self._show_live()
                continue

            collector = self._options.get(choice)
            if collector is None:
                self._write("Opción inválida.")
                continue

            try:
                report = collector.collect()
            except Exception:
                logger.exception("Falló el recolector %s", collector.name)
                self._write("No se pudo leer la información. Revisá hwmonitor.log.")
                continue

            self._show_report(report)

    def _show_options(self) -> None:
        self._write("\n=== Monitor de Hardware ===")
        for key, collector in self._options.items():
            self._write(f"{key}. {collector.name}")
        if self._show_live:
            self._write(f"{self._live_key}. Telemetría en vivo")
        self._write("0. Salir")

    def _show_report(self, report: HardwareReport) -> None:
        self._write(f"\n--- {report.title} ---")
        for label, value in report.fields.items():
            self._write(f"{label}: {value}")