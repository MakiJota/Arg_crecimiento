# Radios censales por aglomerado (límites finales v21)

Panel de radios censales 2022 (polígonos CEUR-CONICET) dentro de los límites finales v21 de los
31 aglomerados EPH: población, viviendas y hogares de los cuatro censos, y construido corregido
(corrida final de GISD30 por reglas, `reglas_v21_final_2026-12-11_censo_adelante`).

Archivos:

- `radios_panel.csv`: un radio 2022 por fila. `cod` y `prov` son texto con ceros a la izquierda:
  no leer con autodetección de tipos.
  - Identidad: `cod, aglomerado, aglomerado_nombre, prov, prov_nombre, km2`.
  - Censo (90 = 1991, 00 = 2001, 10 = 2010, 20 = 2022): `pop_*` personas, `homes_*` viviendas,
    `hh_*` hogares. **`hh_10` está vacío**: los hogares 2010 por radio vienen del REDATAM
    (`censo2010_redatam_html.tar.gz`, OneDrive `5_fuentes_crudas`), que no estaba en la máquina
    donde se armó. Se completa corriendo el paso 59 con `--redatam2010 <ruta>`.
  - Calidad del pase de cada censo anterior al radio 2022: `wmax_*`, `nfuen_*`, `exacto_*`,
    `tipo_*` (igual / subdivision / agregacion / mixto). En `subdivision` y `mixto` el valor del
    radio es una estimación por área; los totales por aglomerado son exactos.
  - Construido (m² de terreno real y píxeles de 30 m): `built_90..built_20`.
  - Construido nuevo por período (`90_00, 00_10, 10_20, 90_20`): `tot_new_*` y su partición
    `infill_*`, `extension_*`, `leapfrog_*` (suman `tot_new_*`).
- `radios_poblacion_nativos.csv`: cada censo sobre sus propios radios, sin reasignar.
- `control_*.csv`: los controles de los pasos 59 y 60.

Se genera con `scripts/59_radios_poblacion.R`, `60_radios_construido.R` y `61_radios_panel.R`.
La versión con geometría (`radios_panel.gpkg`) no va al repositorio: se rearma con el paso 61.
