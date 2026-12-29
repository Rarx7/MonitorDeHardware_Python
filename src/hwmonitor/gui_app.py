import sys

from PySide6.QtCore import Qt
from PySide6.QtWidgets import QApplication, QLabel

from hwmonitor.bootstrap import setup_logging
from hwmonitor.gui.main_window import MainWindow


def placeholder(text: str) -> QLabel:
    label = QLabel(text)
    label.setAlignment(Qt.AlignmentFlag.AlignCenter)
    return label


def main() -> None:
    setup_logging()
    app = QApplication(sys.argv)
    window = MainWindow([
        ("Equipo", placeholder("Datos del equipo")),
        ("En vivo", placeholder("Telemetría")),
        ("Acerca de", placeholder("hwmonitor 0.1.0")),
    ])
    window.show()
    sys.exit(app.exec())


if __name__ == "__main__":
    main()