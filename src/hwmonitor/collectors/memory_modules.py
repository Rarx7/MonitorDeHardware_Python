import json
import subprocess
import sys

QUERY = (
    "Get-CimInstance Win32_PhysicalMemory | "
    "Select-Object Manufacturer, PartNumber, Speed, ConfiguredClockSpeed, Capacity | "
    "ConvertTo-Json"
)


def read_memory_modules() -> list[dict]:
    """Devuelve un diccionario por módulo, o una lista vacía si no se puede leer."""
    if sys.platform != "win32":
        return []

    try:
        result = subprocess.run(
            ["powershell", "-NoProfile", "-Command", QUERY],
            capture_output=True, text=True, errors="replace",
            timeout=10, check=True,
        )
        data = json.loads(result.stdout)
    except (OSError, subprocess.SubprocessError, ValueError):
        return []

    # Con un solo módulo, PowerShell devuelve un objeto y no una lista
    return [data] if isinstance(data, dict) else data