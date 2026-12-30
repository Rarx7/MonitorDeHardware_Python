import json
import subprocess
import sys


def query_powershell(command: str) -> list[dict]:
    """Ejecuta una consulta y devuelve una lista, vacía si no se puede leer."""
    if sys.platform != "win32":
        return []

    try:
        result = subprocess.run(
            ["powershell", "-NoProfile", "-Command", f"{command} | ConvertTo-Json"],
            capture_output=True, text=True, errors="replace",
            timeout=10, check=True, creationflags=subprocess.CREATE_NO_WINDOW,
            stdin=subprocess.DEVNULL,
        )
        data = json.loads(result.stdout)
    except (OSError, subprocess.SubprocessError, ValueError):
        return []

    return [data] if isinstance(data, dict) else data