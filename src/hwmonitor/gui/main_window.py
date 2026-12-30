from collections.abc import Sequence

from PySide6.QtWidgets import (
    QButtonGroup, QHBoxLayout, QMainWindow, QPushButton,
    QStackedWidget, QVBoxLayout, QWidget,
)


class MainWindow(QMainWindow):
    def __init__(self, pages: Sequence[tuple[str, QWidget]]) -> None:
        super().__init__()
        self.setWindowTitle("hwmonitor")
        self.resize(800, 500)

        stack = QStackedWidget()
        sidebar = QVBoxLayout()
        buttons = QButtonGroup(self)  # Solo un botón marcado a la vez

        for index, (title, page) in enumerate(pages):
            stack.addWidget(page)
            button = QPushButton(title)
            button.setCheckable(True)
            button.setChecked(index == 0)
            buttons.addButton(button, index)
            sidebar.addWidget(button)

        buttons.idClicked.connect(stack.setCurrentIndex)
        sidebar.addStretch()

        layout = QHBoxLayout()
        layout.addLayout(sidebar)
        layout.addWidget(stack, stretch=1)

        container = QWidget()
        container.setLayout(layout)
        self.setCentralWidget(container)