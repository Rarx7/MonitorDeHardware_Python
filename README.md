# hwmonitor

Aplicación de consola en Python que muestra las especificaciones del equipo:
sistema operativo, CPU, memoria RAM y discos.

## Requisitos
- Python 3.10 o superior
- Windows (soporte principal)

## Instalación (PowerShell)
```powershell
python -m venv .venv
.venv\Scripts\Activate.ps1
pip install -e ".[dev]"
```

## Uso
```powershell
hwmonitor
```

## Tests
```powershell
pytest
```

## Arquitectura
```
collectors ──► domain ◄── ui
```
- `domain/`: modelo `HardwareReport` y contrato `Collector`
- `collectors/`: obtienen los datos
- `ui/`: menú de consola
- `app.py`: crea y conecta las piezas

## Decisiones de diseño
- **Strategy:** el menú usa todos los recolectores de la misma forma.
- **Inyección de dependencias:** permite probar sin leer hardware real.
- **Tolerancia a fallos:** un recolector roto no cierra la app; el detalle
  queda en `hwmonitor.log`.

## Cómo agregar un recolector
1. Crear una clase con `name` y `collect()`.
2. Registrarla en `app.py`.

## Limitaciones
- En otros sistemas operativos no se muestran módulos de RAM ni discos.
- La frecuencia de CPU es la que informa el sistema, no la turbo.

## Próximos pasos
- Telemetría en vivo (uso de CPU y RAM)
- Soporte para Linux
- Información de GPU