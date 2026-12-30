from collections.abc import Sequence

from PySide6.QtCore import Qt
from PySide6.QtWidgets import (
    QFormLayout, QGroupBox, QLabel, QPushButton,
    QScrollArea, QVBoxLayout, QWidget,
)

from hwmonitor.domain.collector import Collector
from hwmonitor.domain.models import HardwareReport
from hwmonitor.gui.worker import CollectWorker


class HardwarePage(QWidget):
    def __init__(self, collectors: Sequence[Collector]) -> None:
        super().__init__()
        self._button = QPushButton("Actualizar")
        self._scroll = QScrollArea()
        self._scroll.setWidgetResizable(True)

        layout = QVBoxLayout(self)
        layout.addWidget(self._button)
        layout.addWidget(self._scroll)

        self._worker = CollectWorker(collectors, self)
        self._worker.done.connect(self._show)
        self._worker.finished.connect(lambda: self._button.setEnabled(True))
        self._button.clicked.connect(self.refresh)
        self.refresh()

    def refresh(self) -> None:
        self._button.setEnabled(False)
        self._scroll.setWidget(QLabel("Leyendo hardware..."))
        self._worker.start()

    def shutdown(self) -> None:
        self._worker.wait()  # No cerrar con el hilo en marcha

    def _show(self, reports: list[HardwareReport]) -> None:
        content = QWidget()
        column = QVBoxLayout(content)

        for report in reports:
            box = QGroupBox(report.title)
            form = QFormLayout(box)
            for label, value in report.fields.items():
                text = QLabel(value)
                text.setWordWrap(True)
                text.setTextInteractionFlags(
                    Qt.TextInteractionFlag.TextSelectableByMouse
                )
                form.addRow(f"{label}:", text)
            column.addWidget(box)

        column.addStretch()
        self._scroll.setWidget(content)