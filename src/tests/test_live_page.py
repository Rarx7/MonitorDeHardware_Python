from hwmonitor.domain.models import Metric
from hwmonitor.gui.pages.live import format_metrics


def test_format_metrics():
    assert format_metrics([Metric("Uso", 42.0, "%")]) == "Uso: 42.0 %"
    assert format_metrics(None) == "No disponible"