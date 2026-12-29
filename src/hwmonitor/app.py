from hwmonitor.collectors.system import SystemCollector
from hwmonitor.ui.console_menu import ConsoleMenu
from hwmonitor.collectors.cpu import CpuCollector
from hwmonitor.collectors.memory import MemoryCollector
from hwmonitor.collectors.disk import DiskCollector


def main() -> None:
    """Composition root: crea y conecta las piezas."""
    collectors = [SystemCollector(), CpuCollector(), MemoryCollector(), DiskCollector()]
    ConsoleMenu(collectors).run()