# hwmonitor

Monitor de hardware para Windows, con interfaz gráfica y de consola.

## Demo
![Equipo](docs/equipo.png)
![En vivo](docs/en_vivo.png)

## Funciones
- Datos del sistema operativo, CPU, memoria RAM y discos
- Uso de CPU y RAM, espacio y actividad de disco, tráfico de red

## Instalación (PowerShell, Python 3.10+)
```powershell
python -m venv .venv
.venv\Scripts\Activate.ps1
python -m pip install -e ".[dev]"
```

## Uso
- Interfaz gráfica: `hwmonitor-gui`
- Consola: `hwmonitor`

## Tests y ejecutable
```powershell
pytest
.\packaging\build.ps1
```

## Arquitectura
- `domain/`: modelos y contratos
- `collectors/` y `sensors/`: datos estáticos y en vivo
- `services/`: lectura de sensores
- `ui/` y `gui/`: consola e interfaz gráfica
- `bootstrap.py`: crea las piezas que comparten ambas

## Decisiones de diseño
- Las dos interfaces reutilizan la misma lógica.
- Las consultas lentas de hardware van en segundo plano.
- Un sensor roto no detiene a los demás.

## Limitaciones
- Sin temperaturas ni datos de GPU.
- Soporte completo solo en Windows.

Los errores se registran en `%LOCALAPPDATA%\hwmonitor\hwmonitor.log`.
Interfaz hecha con PySide6.

## Tests
![Tests](https://github.com/Rarx7/MonitorDeHardware_Python/actions/workflows/tests.yml/badge.svg)
