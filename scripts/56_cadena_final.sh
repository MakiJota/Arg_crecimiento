#!/bin/bash
# Corrida final del GISD30 corregido (2026-12-11): reglas de Jonathan sin quitar areas protegidas + nucleo denso (paso 55)
# + aeropuertos, despues paso 53 (censo, desde 2020) y paso 51 (adelante, sin demoliciones). Luego capas (44), reportes
# (49, 49b), version H del visor (54) y paginas del sitio (45). Reintenta una vez el paso 43 si falla.
cd "$(dirname "$0")/.." || exit 1
R="C:/Users/edgardo/AppData/Local/Programs/R/R-4.5.1/bin/Rscript.exe"
CFG=reglas/reglas_v21_final_2026-12-11.json; N=reglas_v21_final_2026-12-11
NC=${N}_censo; NF=${N}_censo_adelante; G=outputs/gisd30_reglas
L=outputs/logs/gisd30_reglas/final; mkdir -p $L
CIUD=${*:-"$(ls -d $G/reglas_v21_mias_sinprot_censo_adelante_2026-12-10/*/ | xargs -n1 basename | tr '\n' ' ')"}
for s in $CIUD; do
  [ -f $G/$N/$s/meta.json ] && { echo ">>> $s 43 ya esta"; continue; }
  for i in 1 2; do
    echo ">>> $s 43 intento $i $(date '+%d %H:%M')"
    timeout 3600 python -I scripts/43_reglas_exportar.py --config $CFG --ciudades $s --puerto 8796 --espera 3000 > $L/${s}_43.log 2>&1
    [ -f $G/$N/$s/meta.json ] && break
  done
  [ -f $G/$N/$s/meta.json ] && echo ">>> $s 43 LISTO" || echo ">>> $s 43 FALLO"
done
"$R" scripts/53_censo_relleno.R --entrada $N --salida $NC --desde-2020 > $L/53.log 2>&1; echo ">>> 53 rc=$?"
"$R" scripts/51_monotono.R --entrada $NC --salida $NF --modo adelante > $L/51.log 2>&1; echo ">>> 51 rc=$?"
rm -f "$G/${NF:?}"/*/flujos.json
for s in $(ls -d $G/$NF/*/ | xargs -n1 basename); do
  "$R" scripts/44_expansion_angel.R --entrada $G/$NF --ciudades $s > $L/${s}_44.log 2>&1 || "$R" scripts/44_expansion_angel.R --entrada $G/$NF --ciudades $s > $L/${s}_44b.log 2>&1
  echo ">>> $s 44 rc=$?"
done
"$R" scripts/49_reporte_crecimiento.R --entrada $G/$NF > $L/49.log 2>&1; echo ">>> 49 rc=$?"
"$R" scripts/49b_reporte_md.R --corrida $NF > $L/49b.log 2>&1; echo ">>> 49b rc=$?"
python scripts/54_versiones_visor.py --versiones "gisd30=reglas_v21_2026-12-10,Ref=reglas_cordoba_v18_2026-12-08,A=reglas_v21_2026-12-10,C=reglas_v21_prot30m_2026-12-10,H0=reglas_v21_mias_sinprot_censo_adelante_2026-12-10,H=$NF" > $L/54.log 2>&1; echo ">>> 54 rc=$?"
"$R" scripts/45_sitio_reglas.R --entrada $G/$NF > $L/45.log 2>&1; echo ">>> 45 rc=$?"
echo "FINAL_LISTO $(date '+%d %H:%M')"
