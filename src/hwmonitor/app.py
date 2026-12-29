from hwmonitor.collectors.fake import FakeCollector
from hwmonitor.ui.console_menu import ConsoleMenu


def main() -> None:
    """Composition root: crea y conecta las piezas."""
    ConsoleMenu([FakeCollector()]).run()