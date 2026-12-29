import logging
import os
from pathlib import Path

from hwmonitor.collectors.cpu import CpuCollector
from hwmonitor.collectors.disk import DiskCollector
from hwmonitor.collectors.memory import MemoryCollector
from hwmonitor.collectors.system import SystemCollector
from hwmonitor.domain.collector import Collector
from hwmonitor.domain.sensor import Sensor
from hwmonitor.sensors.cpu_usage import CpuUsageSensor
from hwmonitor.sensors.disk_io import DiskIoSensor
from hwmonitor.sensors.disk_usage import DiskUsageSensor
from hwmonitor.sensors.memory_usage import MemoryUsageSensor
from hwmonitor.sensors.network import NetworkSensor


def setup_logging() -> None:
    base = Path(os.environ.get("LOCALAPPDATA") or Path.home())
    folder = base / "hwmonitor"
    folder.mkdir(parents=True, exist_ok=True)
    logging.basicConfig(
        filename=folder / "hwmonitor.log",
        encoding="utf-8",
        format="%(asctime)s %(levelname)s %(name)s: %(message)s",
    )


def build_collectors() -> list[Collector]:
    return [SystemCollector(), CpuCollector(), MemoryCollector(), DiskCollector()]


def build_sensors() -> list[Sensor]:
    factories = [
        CpuUsageSensor, MemoryUsageSensor,
        DiskUsageSensor, DiskIoSensor, NetworkSensor,
    ]
    sensors: list[Sensor] = []
    for factory in factories:
        try:
            sensors.append(factory())
        except Exception:
            logging.exception("No se pudo crear %s", factory.__name__)
    return sensors