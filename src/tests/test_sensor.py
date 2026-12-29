from dataclasses import FrozenInstanceError
from hwmonitor.sensors.rate import RateMeter

import pytest
from types import SimpleNamespace

from hwmonitor.sensors import cpu_usage, memory_usage

from hwmonitor.domain.models import Metric


def test_metric_is_immutable():
    metric = Metric(label="Uso", value=25.0, unit="%")

    with pytest.raises(FrozenInstanceError):
        metric.value = 50.0

def test_cpu_usage(monkeypatch):
    monkeypatch.setattr(cpu_usage.psutil, "cpu_percent", lambda interval: 42.0)

    assert cpu_usage.CpuUsageSensor().read() == [Metric("Uso", 42.0, "%")]


def test_memory_usage(monkeypatch):
    fake = SimpleNamespace(total=16 * 1024**3, available=4 * 1024**3, percent=75.0)
    monkeypatch.setattr(memory_usage.psutil, "virtual_memory", lambda: fake)

    metrics = memory_usage.MemoryUsageSensor().read()

    assert [m.value for m in metrics] == [75.0, 12.0, 4.0]

def test_rate_meter():
    counters = iter([(0,), (4 * 1024**2,)])
    times = iter([10.0, 12.0])
    meter = RateMeter(lambda: next(counters), clock=lambda: next(times))

    assert meter.rates() == [2.0]