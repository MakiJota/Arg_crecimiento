#!/usr/bin/env bash
# Paso 26c · Cadena para la validacion SPOT: por cada aglomerado y anio, en orden de menos a mas escenas,
# georreferencia (paso 26b, ~90 min por escena) y saca la muestra (paso 65: 70 puntos en 1990, 30 en 2000).
# Cada caso aparece en la herramienta (validar.bat) apenas termina. Si uno falla, sigue con el resto.
# Uso (desde Rpipe/):  bash scripts/26c_cadena_validacion.sh [slug:anio ...]
set -u
cd "$(dirname "$0")/.."
P="$LOCALAPPDATA/miniforge3/envs/spot_georef"
export PROJ_LIB="$P/Library/share/proj" GDAL_DATA="$P/Library/share/gdal" PYTHONUNBUFFERED=1   # log en vivo
PY="$P/python.exe"
LOG=outputs/logs/otros/cadena_validacion.log
CASOS=("$@")
if [ ${#CASOS[@]} -eq 0 ]; then
  CASOS=(corrientes_v18:1990 rosario_v21:1990 santa_rosa_v18:1990 san_juan_v18:1990 mar_del_plata_v18:1990
         tucuman_v21:1990 cordoba_v21:1990 neuquen_v21:1990
         corrientes_v18:2000 salta_v21:2000 san_juan_v18:2000 mar_del_plata_v18:2000 santa_rosa_v18:2000
         rosario_v21:2000 tucuman_v21:2000 cordoba_v21:2000 neuquen_v21:2000)
fi
for c in "${CASOS[@]}"; do
  slug=${c%%:*}; anio=${c##*:}
  echo "$(date '+%d %H:%M') $slug $anio inicio" >> "$LOG"
  if ! "$PY" scripts/26b_spot_preparar.py --slug "$slug" --anio "$anio" >> "outputs/logs/otros/spot26b_${slug}_${anio}.log" 2>&1; then
    echo "$(date '+%d %H:%M') $slug $anio FALLO 26b" >> "$LOG"; continue
  fi
  if "$PY" -c "import sqlite3,sys,os; p='outputs/spot_validacion/$slug/validacion.sqlite'; sys.exit(0 if os.path.exists(p) and sqlite3.connect(p).execute('select count(*) from puntos where anio=$anio').fetchone()[0] else 1)"; then
    echo "$(date '+%d %H:%M') $slug $anio ya tenia muestra" >> "$LOG"
  elif "$PY" scripts/65_validacion.py muestra --slug "$slug" --anio "$anio" >> "outputs/logs/otros/spot65_${slug}_${anio}.log" 2>&1; then
    echo "$(date '+%d %H:%M') $slug $anio LISTO (en la herramienta)" >> "$LOG"
  else
    echo "$(date '+%d %H:%M') $slug $anio FALLO 65" >> "$LOG"
  fi
done
echo "$(date '+%d %H:%M') CADENA TERMINADA" >> "$LOG"
