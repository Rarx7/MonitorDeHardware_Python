from hwmonitor.collectors.system import SystemCollector
from hwmonitor.ui.console_menu import ConsoleMenu
from hwmonitor.collectors.cpu import CpuCollector
from hwmonitor.collectors.memory import MemoryCollector
from hwmonitor.collectors.disk import DiskCollector
from hwmonitor.sensors.cpu_usage import CpuUsageSensor
from hwmonitor.sensors.memory_usage import MemoryUsageSensor
from hwmonitor.services.monitor import Monitor
from hwmonitor.ui.live_view import LiveView
from hwmonitor.sensors.disk_io import DiskIoSensor
from hwmonitor.sensors.disk_usage import DiskUsageSensor
from hwmonitor.sensors.network import NetworkSensor
from hwmonitor.domain.sensor import Sensor
from hwmonitor.bootstrap import build_collectors, build_sensors, setup_logging
from hwmonitor.services.monitor import Monitor
from hwmonitor.ui.console_menu import ConsoleMenu
from hwmonitor.ui.live_view import LiveView


import logging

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

def main() -> None:
    setup_logging()
    try:
        live = LiveView(Monitor(build_sensors()))
        ConsoleMenu(build_collectors(), show_live=live.show).run()
    except (KeyboardInterrupt, EOFError):
        print("\nHasta luego.")