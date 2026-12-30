from PySide6.QtCore import Qt, QTimer
from PySide6.QtWidgets import QGridLayout, QScrollArea, QVBoxLayout, QWidget

from hwmonitor.gui.widgets.metric_card import MetricCard
from hwmonitor.services.monitor import Monitor


class LivePage(QWidget):
    def __init__(self, monitor: Monitor, interval_ms: int = 1000) -> None:
        super().__init__()
        self._monitor = monitor
        self._cards: dict[str, MetricCard] = {}

        content = QWidget()
        self._grid = QGridLayout(content)
        self._grid.setAlignment(Qt.AlignmentFlag.AlignTop)

        scroll = QScrollArea()
        scroll.setWidgetResizable(True)
        scroll.setWidget(content)
        QVBoxLayout(self).addWidget(scroll)

        self._timer = QTimer(self)
        self._timer.setInterval(interval_ms)
        self._timer.timeout.connect(self._refresh)

    def showEvent(self, event) -> None:
        super().showEvent(event)
        self._refresh()
        self._timer.start()

    def hideEvent(self, event) -> None:
        self._timer.stop()
        super().hideEvent(event)

    def _refresh(self) -> None:
        for name, metrics in self._monitor.read_all():
            self._card_for(name).set_metrics(metrics)

    def _card_for(self, name: str) -> MetricCard:
        if name not in self._cards:
            card = MetricCard(name)
            row, column = divmod(len(self._cards), 2)  # Dos columnas
            self._grid.addWidget(card, row, column)
            self._cards[name] = card
        return self._cards[name]