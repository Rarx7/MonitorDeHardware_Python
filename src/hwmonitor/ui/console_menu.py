from collections.abc import Callable, Sequence

from hwmonitor.domain.collector import Collector
from hwmonitor.domain.models import HardwareReport


class ConsoleMenu:
    def __init__(
        self,
        collectors: Sequence[Collector],
        read: Callable[[str], str] = input,
        write: Callable[[str], None] = print,
    ) -> None:
        self._options = {str(i): c for i, c in enumerate(collectors, start=1)}
        self._read = read
        self._write = write

    def run(self) -> None:
        while True:
            self._show_options()
            choice = self._read("Elegí una opción: ").strip()

            if choice == "0":
                return

            collector = self._options.get(choice)
            if collector is None:
                self._write("Opción inválida.")
                continue

            self._show_report(collector.collect())

    def _show_options(self) -> None:
        self._write("\n=== Monitor de Hardware ===")
        for key, collector in self._options.items():
            self._write(f"{key}. {collector.name}")
        self._write("0. Salir")

    def _show_report(self, report: HardwareReport) -> None:
        self._write(f"\n--- {report.title} ---")
        for label, value in report.fields.items():
            self._write(f"{label}: {value}")