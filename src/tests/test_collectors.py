from hwmonitor.collectors import system
from hwmonitor.collectors import cpu
from types import SimpleNamespace
from hwmonitor.collectors import memory
from hwmonitor.collectors.disk import DiskCollector


def test_system_report(monkeypatch):
    monkeypatch.setattr(system.platform, "system", lambda: "Windows")
    monkeypatch.setattr(system.platform, "release", lambda: "11")
    monkeypatch.setattr(system.platform, "version", lambda: "10.0.22631")
    monkeypatch.setattr(system.platform, "machine", lambda: "")

    report = system.SystemCollector().collect()

    assert report.fields["Sistema"] == "Windows"
    assert report.fields["Arquitectura"] == "No disponible"

def test_cpu_report_with_missing_data(monkeypatch):
    monkeypatch.setattr(cpu.psutil, "cpu_count", lambda logical: None)
    monkeypatch.setattr(cpu.psutil, "cpu_freq", lambda: None)

    report = cpu.CpuCollector(read_name=lambda: "CPU falsa").collect()

    assert report.fields["Modelo"] == "CPU falsa"
    assert report.fields["Núcleos físicos"] == "No disponible"
    assert report.fields["Frecuencia máxima reportada"] == "No disponible"

def test_memory_report(monkeypatch):
    monkeypatch.setattr(
        memory.psutil,
        "virtual_memory",
        lambda: SimpleNamespace(total=16 * 1024**3),
    )

    module = {"Manufacturer": "Marca", "PartNumber": "ABC ",
              "Capacity": 8 * 1024**3, "ConfiguredClockSpeed": 3200}

    report = memory.MemoryCollector(read_modules=lambda: [module]).collect()

    assert report.fields["Módulo 1"] == "Marca ABC, 8.0 GB, 3200 MT/s"

def test_disk_report():
    fake = {"FriendlyName": "Disco X", "Size": 500 * 1024**3,
            "MediaType": "SSD", "BusType": "NVMe"}

    report = DiskCollector(read=lambda: [fake]).collect()

    assert report.fields["Disco 1"] == "Disco X, 500.0 GB, SSD, NVMe"