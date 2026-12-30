import sys
from PySide6.QtCore import Qt
from PySide6.QtWidgets import QApplication, QLabel
from hwmonitor.bootstrap import setup_logging
from hwmonitor.gui.main_window import MainWindow
from hwmonitor.bootstrap import build_collectors
from hwmonitor.gui.pages.hardware import HardwarePage
from hwmonitor.bootstrap import build_sensors
from hwmonitor.gui.pages.live import LivePage
from hwmonitor.services.monitor import Monitor
from hwmonitor.gui.style import STYLE

def placeholder(text: str) -> QLabel:
    label = QLabel(text)
    label.setAlignment(Qt.AlignmentFlag.AlignCenter)
    return label


def main() -> None:
    setup_logging()
    app = QApplication(sys.argv)
    app.setStyle("Fusion")
    app.setStyleSheet(STYLE)
    hardware = HardwarePage(build_collectors())
    live = LivePage(Monitor(build_sensors()))
    app.aboutToQuit.connect(hardware.shutdown)
    window = MainWindow([
        ("Equipo", hardware),
        ("En vivo", live),
        ("Acerca de", placeholder("hwmonitor 0.1.0")),
    ])
    window.show()
    sys.exit(app.exec())


if __name__ == "__main__":
    main()