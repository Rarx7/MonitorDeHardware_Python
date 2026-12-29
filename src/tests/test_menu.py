from hwmonitor.collectors.fake import FakeCollector
from hwmonitor.ui.console_menu import ConsoleMenu


def run_menu(*choices: str) -> str:
    inputs = iter(choices)
    output: list[str] = []
    ConsoleMenu(
        [FakeCollector()],
        read=lambda _: next(inputs),
        write=output.append,
    ).run()
    return "\n".join(output)


def test_shows_selected_report():
    assert "Modelo: CPU de prueba" in run_menu("1", "0")


def test_rejects_invalid_option():
    assert "Opción inválida." in run_menu("9", "0")