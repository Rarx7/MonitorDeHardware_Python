from hwmonitor.sensors.fake import FakeSensor
from hwmonitor.services.monitor import Monitor
from hwmonitor.ui.live_view import LiveView

class BrokenSensor:
    name = "Roto"

    def read(self):
        raise OSError("fallo simulado")


def test_broken_sensor_does_not_stop_others():
    snapshot = Monitor([BrokenSensor(), FakeSensor()]).read_all()

    assert snapshot[0] == ("Roto", None)
    assert snapshot[1][1]

def test_live_view_renders_and_stops_with_ctrl_c():
    output: list[str] = []

    def stop(_):
        raise KeyboardInterrupt

    monitor = Monitor([FakeSensor()], sleep=stop)
    LiveView(monitor, write=output.append, clear=lambda: None).show()

    assert any("Uso:" in line for line in output)