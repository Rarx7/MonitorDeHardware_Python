from collections.abc import Mapping
from dataclasses import dataclass


@dataclass(frozen=True)
class HardwareReport:
    title: str
    fields: Mapping[str, str]


@dataclass(frozen=True)
class Metric:
    label: str
    value: float
    unit: str