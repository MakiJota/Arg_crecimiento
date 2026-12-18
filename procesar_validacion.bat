@echo off
rem Validacion SPOT: georreferencia las escenas bajadas y saca la muestra de cada aglomerado y anio (paso 26c).
rem Corre aparte de VS Code. Dejar esta ventana abierta; si se cierra, volver a abrirla: retoma donde iba.
title Procesando SPOT para la validacion
"%LOCALAPPDATA%\Programs\Git\usr\bin\bash.exe" -lc "cd \"$(cygpath '%~dp0')\" && bash scripts/26c_cadena_validacion.sh"
echo.
echo Terminado. Ver outputs\logs\otros\cadena_validacion.log
pause
