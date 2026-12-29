from hwmonitor.collectors.system import SystemCollector
from hwmonitor.ui.console_menu import ConsoleMenu
from hwmonitor.collectors.cpu import CpuCollector


def main() -> None:
    """Composition root: crea y conecta las piezas."""
    collectors = [SystemCollector(), CpuCollector()]
    ConsoleMenu(collectors).run()