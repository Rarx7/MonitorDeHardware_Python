import platform
import sys


def read_cpu_name() -> str:
    if sys.platform == "win32":
        import winreg

        path = r"HARDWARE\DESCRIPTION\System\CentralProcessor\0"
        try:
            with winreg.OpenKey(winreg.HKEY_LOCAL_MACHINE, path) as key:
                value, _ = winreg.QueryValueEx(key, "ProcessorNameString")
                return value.strip()
        except OSError:
            pass  # Si falla, usamos la alternativa genérica

    return platform.processor() or "No disponible"