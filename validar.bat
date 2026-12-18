@echo off
rem Validacion SPOT: abre la herramienta de etiquetado en el navegador (paso 65).
rem Cada etiqueta se guarda al instante; cerrar esta ventana para terminar.
set "P=%LOCALAPPDATA%\miniforge3\envs\spot_georef"
set "PROJ_LIB=%P%\Library\share\proj"
set "GDAL_DATA=%P%\Library\share\gdal"
cd /d "%~dp0"
"%P%\python.exe" scripts\65_validacion.py servir
pause
