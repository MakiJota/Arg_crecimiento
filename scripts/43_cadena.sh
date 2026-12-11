#!/bin/bash
# Corre las reglas del visor sobre los aglomerados con el limite final de una version y deja un GeoPackage por
# aglomerado (pasos 43-44). Generaliza 43_cadena_v18.sh a cualquier version del limite.
#
# Para cada aglomerado:
# - si su limite es igual al de v18 (mismos radios en outputs/limite_final_<ver>/para_paso24.gpkg y en el de v18),
#   reusa las capas ya armadas de <ciudad>_v18: las capas de entrada dependen solo del limite;
# - si cambio, registra el limite como <ciudad>_<ver> (24) y arma sus capas (04b, 11, 16, 20, 21, 15).
# Despues aplica las reglas (43) y escribe el GeoPackage (44). Salta cada paso si su salida ya esta.
# Las capas del visor van todas a docs/visor/datos_v18 (las de v18 y las nuevas), asi el visor las ve juntas.
#
# Antes: Rscript scripts/42_visor_limite_final.R --origen limite_final_<ver> --paso24
# Uso:   bash scripts/43_cadena.sh reglas/<config>.json v21 [ciudad ciudad ...]
cd "$(dirname "$0")/.." || exit 1
R="C:/Users/edgardo/AppData/Local/Programs/R/R-4.5.1/bin/Rscript.exe"
CONFIG=$1; VER=$2; shift 2
[ -f "$CONFIG" ] || { echo "falta la configuracion: $CONFIG"; exit 1; }
[ -n "$VER" ] || { echo "falta la version del limite (p. ej. v21)"; exit 1; }
P24=outputs/limite_final_$VER/para_paso24.gpkg
[ -f "$P24" ] || { echo "falta $P24: correr 42 --origen limite_final_$VER --paso24"; exit 1; }
SAL=outputs/gisd30_reglas/$(basename "$CONFIG" .json)
CIUD=${*:-"corrientes concordia santa_rosa viedma posadas la_plata resistencia catamarca san_luis comodoro_rivadavia rio_cuarto san_nicolas parana bahia_blanca santiago_del_estero jujuy formosa rosario salta mar_del_plata tucuman santa_fe rio_gallegos mendoza cordoba rawson ushuaia san_juan buenos_aires la_rioja neuquen"}
LOG=outputs/logs/gisd30_reglas/pasos_$VER; mkdir -p $LOG
paso() { s=$1; n=$2; shift 2; t0=$(date +%s); echo ">>> $s $n inicio $(date '+%d %H:%M')"; "$@" > $LOG/${s}_$n.log 2>&1; rc=$?
         echo ">>> $s $n fin rc=$rc $(( ($(date +%s)-t0)/60 )) min"; return $rc; }

# que aglomerados cambiaron respecto de v18: mismos codigos de radio en para_paso24 (en una linea: Rscript -e en
# Windows corta en el primer salto de linea)
CAMBIAN=$("$R" -e 'suppressMessages(library(sf)); a <- tail(commandArgs(TRUE), 2); l <- st_layers(a[1])$name; l <- l[!grepl("_dissolve$", l)]; for (x in l) if (!identical(sort(st_read(a[1], x, quiet = TRUE)$cod), sort(st_read(a[2], x, quiet = TRUE)$cod))) cat(x, "")' "$P24" outputs/limite_final_v18/para_paso24.gpkg 2>/dev/null)
echo ">>> cambian respecto de v18: $CAMBIAN"
cambia() { case " $CAMBIAN " in *" $1 "*) return 0;; esac; return 1; }

# limites nuevos que faltan en cajas.md
faltan=""; for c in $CIUD; do cambia $c && ! grep -q "^| ${c}_$VER |" cajas.md && faltan="$faltan,$c"; done; faltan=${faltan#,}
if [ -n "$faltan" ]; then
  paso registro 24 "$R" scripts/24_extension_revisada.R --aglomerados "$faltan" --entrada "$P24" \
    --sufijo $VER --margen 2000 --etiqueta "$VER boundary" || { echo "fallo el registro (24)"; exit 1; }
fi

for c in $CIUD; do
  if cambia $c; then s=${c}_$VER; else s=${c}_v18; fi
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
  [ $ok = 1 ] && echo ">>> $s LISTO" || echo ">>> $s FALLO (ver $LOG/${s}_*.log)"
done
"$R" scripts/44_expansion_angel.R --entrada "$SAL" --solo-resumen > $LOG/resumen_44.log 2>&1
echo ">>> TERMINADO $(date '+%d %H:%M')"
