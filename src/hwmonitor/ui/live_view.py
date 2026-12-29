import os
from collections.abc import Callable

from hwmonitor.services.monitor import Monitor, Snapshot


def clear_screen() -> None:
    os.system("cls" if os.name == "nt" else "clear")


class LiveView:
    def __init__(
        self,
        monitor: Monitor,
        write: Callable[[str], None] = print,
        clear: Callable[[], None] = clear_screen,
    ) -> None:
        self._monitor = monitor
        self._write = write
        self._clear = clear

    def show(self) -> None:
        try:
            self._monitor.run(self._render)
        except KeyboardInterrupt:
            return  # Vuelve al menú

    def _render(self, snapshot: Snapshot) -> None:
        self._clear()
        self._write("=== Telemetría en vivo (Ctrl+C para volver) ===")
        for name, metrics in snapshot:
            self._write(f"\n{name}")
            if not metrics:
                self._write("  No disponible")
                continue
            for m in metrics:
                self._write(f"  {m.label}: {m.value:.1f} {m.unit}")