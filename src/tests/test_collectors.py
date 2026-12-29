from hwmonitor.collectors import system


def test_system_report(monkeypatch):
    monkeypatch.setattr(system.platform, "system", lambda: "Windows")
    monkeypatch.setattr(system.platform, "release", lambda: "11")
    monkeypatch.setattr(system.platform, "version", lambda: "10.0.22631")
    monkeypatch.setattr(system.platform, "machine", lambda: "")

    report = system.SystemCollector().collect()

    assert report.fields["Sistema"] == "Windows"
    assert report.fields["Arquitectura"] == "No disponible"