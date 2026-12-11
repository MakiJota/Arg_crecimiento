#!/bin/bash
# Corre las reglas del visor sobre los aglomerados con limite v18 y deja un GeoPackage por aglomerado (pasos 43-44).
# Para cada aglomerado: registra el limite v18 (24), arma las capas que lee el motor de reglas (04b, 11, 16, 20, 21, 15;
# sin Landsat ni MapBiomas, que el motor no usa), aplica las reglas (43) y escribe el GeoPackage (44).
# Salta cada paso si su salida ya esta, asi que se puede cortar y volver a correr.
#
# Uso: bash scripts/43_cadena_v18.sh reglas/reglas_cordoba_v18_2026-12-08.json [ciudad ciudad ...]
#      sin ciudades: las 31 de outputs/limite_final_v18/para_paso24.gpkg, de la mas chica a la mas grande
cd "$(dirname "$0")/.." || exit 1
R="C:/Users/edgardo/AppData/Local/Programs/R/R-4.5.1/bin/Rscript.exe"
CONFIG=$1; shift
[ -f "$CONFIG" ] || { echo "falta la configuracion: $CONFIG"; exit 1; }
SAL=outputs/gisd30_reglas/$(basename "$CONFIG" .json)
CIUD=${*:-"corrientes concordia santa_rosa viedma posadas la_plata resistencia catamarca san_luis comodoro_rivadavia rio_cuarto san_nicolas parana bahia_blanca santiago_del_estero jujuy formosa rosario salta mar_del_plata tucuman santa_fe rio_gallegos mendoza cordoba rawson ushuaia san_juan buenos_aires la_rioja neuquen"}
mkdir -p outputs/logs/gisd30_reglas/pasos_v18
paso() { s=$1; n=$2; shift 2; t0=$(date +%s); echo ">>> $s $n inicio $(date '+%d %H:%M')"; "$@" > outputs/logs/gisd30_reglas/pasos_v18/${s}_$n.log 2>&1; rc=$?
         echo ">>> $s $n fin rc=$rc $(( ($(date +%s)-t0)/60 )) min"; return $rc; }

# limites v18 que faltan en cajas.md
faltan=""; for c in $CIUD; do grep -q "^| ${c}_v18 |" cajas.md || faltan="$faltan,$c"; done; faltan=${faltan#,}
if [ -n "$faltan" ]; then
  paso registro 24 "$R" scripts/24_extension_revisada.R --aglomerados "$faltan" --entrada outputs/limite_final_v18/para_paso24.gpkg \
    --sufijo v18 --margen 2000 --etiqueta "v18 boundary" || { echo "fallo el registro (24)"; exit 1; }
fi

for c in $CIUD; do
  s=${c}_v18
  if [ -f "$SAL/$s.gpkg" ] && [ "$SAL/$s.gpkg" -nt "$SAL/$s/meta.json" ]; then echo ">>> $s ya esta"; continue; fi
  ok=1
  [ -f outputs/angel/$s/angel_2020.tif ]   || paso $s 04b "$R" scripts/04b_angel_sin_landsat.R --ciudades $s || ok=0
  [ $ok = 1 ] && { [ -f outputs/densidad/$s/ciudad.csv ] || paso $s 11 "$R" scripts/11_radios_ciudad.R --ciudades $s --marco-caja || ok=0; }
  [ $ok = 1 ] && { [ -f outputs/reglas/$s/reglas_2020.tif ] || paso $s 16 "$R" scripts/16_reglas.R --ciudades $s --sin-mapas || ok=0; }
  [ $ok = 1 ] && { [ -f outputs/overture/$s/aeropuertos.gpkg ] || paso $s 20 python scripts/20_overture_edificios.py --ciudades $s \
                     --temas edificios,uso,cobertura,agua,calles,aeropuertos || ok=0; }
  [ $ok = 1 ] && { [ -f outputs/etiquetas/$s/etiquetas.tif ] || paso $s 21 "$R" scripts/21_etiquetas.R --ciudades $s --rehacer || ok=0; }
  [ $ok = 1 ] && { grep -q "\"slug\":\"$s\"" docs/visor/datos_v18/indice.json 2>/dev/null \
                     || paso $s 15 "$R" scripts/15_visor_datos.R --revisados --salida datos_v18 --ciudades $s || ok=0; }
  [ $ok = 1 ] && { [ -f "$SAL/$s/meta.json" ] || paso $s 43 python -I scripts/43_reglas_exportar.py --config "$CONFIG" --ciudades $s || ok=0; }
  [ $ok = 1 ] && { paso $s 44 "$R" scripts/44_expansion_angel.R --entrada "$SAL" --ciudades $s || ok=0; }
  [ $ok = 1 ] && echo ">>> $s LISTO" || echo ">>> $s FALLO (ver outputs/logs/gisd30_reglas/pasos_v18/${s}_*.log)"
done
"$R" scripts/44_expansion_angel.R --entrada "$SAL" --solo-resumen > outputs/logs/gisd30_reglas/pasos_v18/resumen_44.log 2>&1
echo ">>> TERMINADO $(date '+%d %H:%M')"
