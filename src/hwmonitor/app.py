from hwmonitor.collectors.system import SystemCollector
from hwmonitor.ui.console_menu import ConsoleMenu
from hwmonitor.collectors.cpu import CpuCollector
from hwmonitor.collectors.memory import MemoryCollector
from hwmonitor.collectors.disk import DiskCollector
from hwmonitor.sensors.fake import FakeSensor
from hwmonitor.services.monitor import Monitor
from hwmonitor.ui.live_view import LiveView
import logging


def main() -> None:
    """Composition root: crea y conecta las piezas."""
    logging.basicConfig(
        filename="hwmonitor.log",
        encoding="utf-8",
        format="%(asctime)s %(levelname)s %(name)s: %(message)s",
    )
    collectors = [
        SystemCollector(), CpuCollector(), MemoryCollector(), DiskCollector()
    ]
    try:
        live = LiveView(Monitor([FakeSensor()]))
        ConsoleMenu(collectors, show_live=live.show).run()
    except (KeyboardInterrupt, EOFError):
        print("\nHasta luego.")