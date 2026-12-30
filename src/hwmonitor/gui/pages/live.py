from PySide6.QtCore import QTimer
from PySide6.QtWidgets import QGroupBox, QLabel, QVBoxLayout, QWidget

from hwmonitor.domain.models import Metric
from hwmonitor.services.monitor import Monitor


def format_metrics(metrics: list[Metric] | None) -> str:
    if not metrics:
        return "No disponible"
    return "\n".join(f"{m.label}: {m.value:.1f} {m.unit}" for m in metrics)


class LivePage(QWidget):
    def __init__(self, monitor: Monitor, interval_ms: int = 1000) -> None:
        super().__init__()
        self._monitor = monitor
        self._labels: dict[str, QLabel] = {}
        self._layout = QVBoxLayout(self)
        self._layout.addStretch()

        self._timer = QTimer(self)
        self._timer.setInterval(interval_ms)
        self._timer.timeout.connect(self._refresh)

    def showEvent(self, event) -> None:
        super().showEvent(event)
        self._refresh()
        self._timer.start()

    def hideEvent(self, event) -> None:
        self._timer.stop()  # No medimos si la pantalla no se ve
        super().hideEvent(event)

    def _refresh(self) -> None:
        for name, metrics in self._monitor.read_all():
            self._label_for(name).setText(format_metrics(metrics))

    def _label_for(self, name: str) -> QLabel:
        if name not in self._labels:
            box = QGroupBox(name)
            label = QLabel()
            QVBoxLayout(box).addWidget(label)
            # Insertar antes del espacio flexible del final
            self._layout.insertWidget(self._layout.count() - 1, box)
            self._labels[name] = label
        return self._labels[name]