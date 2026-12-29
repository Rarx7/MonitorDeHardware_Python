# hwmonitor

Aplicación de consola en Python que muestra las especificaciones del equipo
y su telemetría en tiempo real.

## Funciones
- **Datos estáticos:** sistema operativo, CPU, módulos de RAM y discos
- **En vivo:** uso de CPU y RAM, espacio y actividad de disco, tráfico de red

## Requisitos
- Python 3.10 o superior
- Windows (soporte principal)

## Instalación y uso (PowerShell)
```powershell
python -m venv .venv
.venv\Scripts\Activate.ps1
pip install -e ".[dev]"
hwmonitor
```
En la telemetría, `Ctrl+C` vuelve al menú.

## Tests
```powershell
pytest
```

## Arquitectura
- `domain/`: modelos y contratos (`Collector`, `Sensor`)
- `collectors/`: datos estáticos
- `sensors/`: mediciones en vivo
- `services/`: ciclo de lectura
- `ui/`: menú y vista en vivo
- `app.py`: crea y conecta las piezas

## Decisiones de diseño
- **Strategy:** todos los sensores se usan de la misma forma.
- **Inyección de dependencias:** el reloj, la espera y las

## Tests
![Tests](https://github.com/Rarx7/MonitorDeHardware_Python/actions/workflows/tests.yml/badge.svg)
