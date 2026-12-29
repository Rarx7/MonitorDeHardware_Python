from hwmonitor.collectors.system import SystemCollector
from hwmonitor.ui.console_menu import ConsoleMenu
from hwmonitor.collectors.cpu import CpuCollector
from hwmonitor.collectors.memory import MemoryCollector


def main() -> None:
    """Composition root: crea y conecta las piezas."""
    collectors = [SystemCollector(), CpuCollector(), MemoryCollector()]
    ConsoleMenu(collectors).run()