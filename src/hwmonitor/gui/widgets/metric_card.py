from PySide6.QtWidgets import QFrame, QLabel, QProgressBar, QVBoxLayout, QWidget

from hwmonitor.domain.models import Metric


def format_value(metric: Metric) -> str:
    return f"{metric.label}: {metric.value:.1f} {metric.unit}"


class MetricCard(QFrame):
    def __init__(self, title: str) -> None:
        super().__init__()
        self.setObjectName("card")
        self._rows: dict[str, tuple[QWidget, QLabel, QProgressBar | None]] = {}
        self._layout = QVBoxLayout(self)

        heading = QLabel(title)
        heading.setObjectName("cardTitle")
        self._empty = QLabel("No disponible")
        self._layout.addWidget(heading)
        self._layout.addWidget(self._empty)

    def set_metrics(self, metrics: list[Metric] | None) -> None:
        metrics = metrics or []
        if [m.label for m in metrics] != list(self._rows):
            self._rebuild(metrics)

        for metric in metrics:
            _, text, bar = self._rows[metric.label]
            text.setText(format_value(metric))
            if bar:
                bar.setValue(round(metric.value))

    def _rebuild(self, metrics: list[Metric]) -> None:
        for row, _, _ in self._rows.values():
            row.hide()
            row.deleteLater()
        self._rows.clear()
        self._empty.setVisible(not metrics)

        for metric in metrics:
            row = QWidget()
            layout = QVBoxLayout(row)
            layout.setContentsMargins(0, 0, 0, 0)
            text = QLabel()
            layout.addWidget(text)

            bar = None
            if metric.unit == "%":
                bar = QProgressBar()
                bar.setRange(0, 100)
                bar.setTextVisible(False)
                bar.setFixedHeight(10)
                layout.addWidget(bar)

            self._layout.addWidget(row)
            self._rows[metric.label] = (row, text, bar)