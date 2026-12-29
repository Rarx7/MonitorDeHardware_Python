import random

from hwmonitor.domain.models import Metric


class FakeSensor:
    name = "Sensor de prueba"

    def read(self) -> list[Metric]:
        return [Metric("Uso", random.uniform(0, 100), "%")]