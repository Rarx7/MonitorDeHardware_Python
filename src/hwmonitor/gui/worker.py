import logging
from collections.abc import Sequence

from PySide6.QtCore import QObject, QThread, Signal

from hwmonitor.domain.collector import Collector
from hwmonitor.domain.models import HardwareReport

logger = logging.getLogger(__name__)


def collect_all(collectors: Sequence[Collector]) -> list[HardwareReport]:
    reports = []
    for collector in collectors:
        try:
            reports.append(collector.collect())
        except Exception:
            logger.exception("Falló el recolector %s", collector.name)
            reports.append(
                HardwareReport(collector.name, {"Estado": "No disponible"})
            )
    return reports


class CollectWorker(QThread):
    done = Signal(object)

    def __init__(
        self, collectors: Sequence[Collector], parent: QObject | None = None
    ) -> None:
        super().__init__(parent)
        self._collectors = collectors

    def run(self) -> None:
        self.done.emit(collect_all(self._collectors))