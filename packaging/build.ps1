$ErrorActionPreference = "Stop"
Set-Location (Split-Path $PSScriptRoot -Parent)  # Raíz del proyecto

python -m PyInstaller `
    --name hwmonitor `
    --onefile `
    --windowed `
    --noconfirm `
    --clean `
    --paths src `
    src/hwmonitor/gui_app.py

if ($LASTEXITCODE -ne 0) { throw "Falló la construcción" }
Write-Host "Listo: dist\hwmonitor.exe"