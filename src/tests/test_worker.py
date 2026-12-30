from hwmonitor.gui.worker import collect_all


class BrokenCollector:
    name = "Roto"

    def collect(self):
        raise RuntimeError("fallo simulado")


def test_collect_all_survives_errors():
    reports = collect_all([BrokenCollector()])

    assert reports[0].fields == {"Estado": "No disponible"}