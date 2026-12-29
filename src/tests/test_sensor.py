from dataclasses import FrozenInstanceError

import pytest

from hwmonitor.domain.models import Metric


def test_metric_is_immutable():
    metric = Metric(label="Uso", value=25.0, unit="%")

    with pytest.raises(FrozenInstanceError):
        metric.value = 50.0