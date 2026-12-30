from hwmonitor.domain.models import Metric
from hwmonitor.gui.widgets.metric_card import format_value


def test_format_value():
    assert format_value(Metric("Uso", 42.0, "%")) == "Uso: 42.0 %"