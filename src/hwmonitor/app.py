from hwmonitor.collectors.system import SystemCollector
from hwmonitor.ui.console_menu import ConsoleMenu


def main() -> None:
    """Composition root: crea y conecta las piezas."""
    collectors = [SystemCollector()]
    ConsoleMenu(collectors).run()