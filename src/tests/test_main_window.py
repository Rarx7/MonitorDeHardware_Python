import os

os.environ.setdefault("QT_QPA_PLATFORM", "offscreen")  # Sin pantalla real

from PySide6.QtWidgets import QApplication, QLabel, QPushButton, QStackedWidget

from hwmonitor.gui.main_window import MainWindow


def test_buttons_change_page():
    app = QApplication.instance() or QApplication([])
    window = MainWindow([("Uno", QLabel("1")), ("Dos", QLabel("2"))])

    window.findChildren(QPushButton)[1].click()

    assert window.findChild(QStackedWidget).currentIndex() == 1