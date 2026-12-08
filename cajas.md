# Cajas de las ciudades

Recuadros para recortar Landsat y GISD30 y explorar resultados por ciudad. Los usan `02_landsat_bbox.R`, `04_angel_atlas.R` y
`05_per_muni.R`. Los scripts leen ESTA tabla: para agregar una ciudad se agrega una fila.

- **slug**: nombre de la carpeta en `outputs/<fuente>/<slug>/`.
- **contorno**: carpeta de `plataforma/datos/` con el perimetro de analisis del aglomerado
  (EPH + la ciudad continua de 2022 que lo desborda, simplificado a ~200 m; ver
  `07_limites_aglomerados.R` y `raw/boundaries/aglomerados.gpkg`). Define
  que manchas de la extension urbana son "la ciudad" (las que tocan el contorno). Vacio:
  la ciudad es la mancha mas grande.
- **caja**: `lat0,lon0,lat1,lon1`, esquina suroeste y noreste, grados WGS84.
- **origen**: las cajas propias se conservan tal cual. Las demas son el recuadro del
  perimetro mas 10 km de cada lado: mejor una caja grande que cortar la ciudad, y el
  circulo de 1 km2 de Angel necesita margen alrededor. Si el contorno tiene varias partes
  (dos ciudades, como Ushuaia y Rio Grande) la caja las cubre a todas.

Tandil no es un aglomerado EPH: no tiene contorno ni radios en el proyecto.

| slug | contorno | lat0 | lon0 | lat1 | lon1 | origen | partes |
|---|---|---|---|---|---|---|---|
| bahia_blanca | bahia_blanca__cerri | -38.9112 | -62.5414 | -38.4945 | -61.9973 | perimetro + 10 km | 2 |
| buenos_aires | gran_buenos_aires | -35.2099 | -59.3021 | -33.9121 | -57.9078 | perimetro + 10 km | 44 |
| catamarca | gran_catamarca | -28.6462 | -65.9777 | -28.1717 | -65.5800 | perimetro + 10 km | 1 |
| comodoro_rivadavia | comodoro_rivadavia__rada_tilly | -46.0351 | -67.7503 | -45.6501 | -67.2392 | perimetro + 10 km | 5 |
| concordia | concordia | -31.5436 | -58.2118 | -31.2278 | -57.8785 | perimetro + 10 km | 2 |
| cordoba | gran_cordoba | -31.6148 | -64.5521 | -30.9060 | -63.9379 | perimetro + 10 km | 7 |
| corrientes | corrientes | -27.6795 | -58.9579 | -27.3149 | -58.5620 | perimetro + 10 km | 2 |
| formosa | formosa | -26.3669 | -58.4264 | -25.8947 | -57.7511 | perimetro + 10 km | 1 |
| jujuy | jujuy__palpala | -24.3761 | -65.6728 | -23.9513 | -65.0589 | perimetro + 10 km | 1 |
| la_plata | gran_la_plata | -35.2279 | -58.2926 | -34.6903 | -57.5996 | perimetro + 10 km | 1 |
| la_rioja | la_rioja | -30.2756 | -67.0769 | -29.0091 | -66.3087 | perimetro + 10 km | 1 |
| mar_del_plata | mar_del_plata__batan | -38.2168 | -57.8503 | -37.7220 | -57.3718 | perimetro + 10 km | 5 |
| mendoza | gran_mendoza | -33.1561 | -69.1150 | -32.5664 | -68.4452 | perimetro + 10 km | 4 |
| neuquen | neuquen__plottier | -39.0933 | -68.5090 | -38.6784 | -67.7799 | perimetro + 10 km | 13 |
| parana | gran_parana | -31.9350 | -60.6831 | -31.6121 | -60.2402 | perimetro + 10 km | 3 |
| posadas | posadas | -27.7127 | -56.1522 | -27.2622 | -55.7104 | perimetro + 10 km | 2 |
| rawson | rawson__trelew | -43.4323 | -65.6404 | -43.1122 | -64.9049 | perimetro + 10 km | 3 |
| resistencia | gran_resistencia | -27.6287 | -59.2011 | -27.2754 | -58.7977 | perimetro + 10 km | 2 |
| rio_cuarto | rio_cuarto | -33.2637 | -64.5219 | -32.9111 | -64.1437 | perimetro + 10 km | 2 |
| rio_gallegos | rio_gallegos | -51.7569 | -69.4703 | -51.5107 | -69.0334 | perimetro + 10 km | 1 |
| rosario | gran_rosario | -33.2569 | -61.0940 | -32.5346 | -60.3880 | perimetro + 10 km | 12 |
| salta | salta | -25.1367 | -65.9613 | -24.5643 | -65.0146 | caja propia (Jonathan) |  |
| san_juan | gran_san_juan | -31.8155 | -68.8095 | -31.2767 | -68.2436 | perimetro + 10 km | 4 |
| san_luis | san_luis__el_chorrillo | -33.4324 | -66.5129 | -33.0571 | -66.0967 | perimetro + 10 km | 3 |
| san_nicolas | san_nicolas__villa_constitucion | -33.5333 | -60.4822 | -33.0865 | -60.0588 | perimetro + 10 km | 1 |
| santa_fe | gran_santa_fe | -31.9109 | -61.0837 | -31.3921 | -60.2007 | perimetro + 10 km | 3 |
| santa_rosa | santa_rosa__toay | -36.8053 | -64.5083 | -36.4442 | -64.0560 | perimetro + 10 km | 1 |
| santiago_del_estero | santiago_del_estero__la_banda | -28.0079 | -64.4628 | -27.5572 | -64.0800 | perimetro + 10 km | 2 |
| tandil |  | -37.4760 | -59.3611 | -37.2073 | -58.9167 | caja propia (Jonathan) |  |
| tucuman | gran_tucuman__tafi_viejo | -27.2052 | -65.8582 | -26.5490 | -64.7727 | caja propia (Jonathan) |  |
| ushuaia | ushuaia__rio_grande | -54.9409 | -68.5534 | -53.6286 | -67.4932 | perimetro + 10 km | 3 |
| viedma | viedma__carmen_de_patagones | -40.9386 | -63.1547 | -40.6795 | -62.8298 | perimetro + 10 km | 2 |
| salta_rev | salta_rev | -25.6316 | -65.9069 | -24.3346 | -64.6664 | perimetro revisado + 10 km | 2 |
| salta_v18 | salta_v18 | -25.2760 | -65.7721 | -24.5116 | -65.0072 | perimetro v18 + 2 km | 1 |
| rosario_v18 | gran_rosario_v18 | -33.3181 | -61.1268 | -32.4177 | -60.4528 | perimetro v18 + 2 km | 1 |
| neuquen_v18 | neuquen__plottier_v18 | -40.3395 | -69.4392 | -38.3378 | -67.3340 | perimetro v18 + 2 km | 1 |
| cordoba_v18 | gran_cordoba_v18 | -32.0221 | -64.8003 | -30.7490 | -63.7770 | perimetro v18 + 2 km | 1 |
| tucuman_v18 | gran_tucuman__tafi_viejo_v18 | -27.3929 | -65.8011 | -26.4936 | -64.7914 | perimetro v18 + 2 km | 1 |
| santa_rosa_v18 | santa_rosa__toay_v18 | -36.8267 | -64.5323 | -36.3786 | -64.0299 | perimetro v18 + 2 km | 1 |
| corrientes_v18 | corrientes_v18 | -27.6972 | -58.9053 | -27.3437 | -58.5318 | perimetro v18 + 2 km | 1 |
| concordia_v18 | concordia_v18 | -31.5795 | -58.2331 | -31.1505 | -57.9161 | perimetro v18 + 2 km | 2 |
| viedma_v18 | viedma__carmen_de_patagones_v18 | -41.0707 | -63.3628 | -40.5782 | -62.7685 | perimetro v18 + 2 km | 1 |
| posadas_v18 | posadas_v18 | -27.7562 | -56.0802 | -27.2670 | -55.5065 | perimetro v18 + 2 km | 1 |
| la_plata_v18 | gran_la_plata_v18 | -35.3116 | -58.2459 | -34.7601 | -57.5754 | perimetro v18 + 2 km | 1 |
| resistencia_v18 | gran_resistencia_v18 | -27.8500 | -59.2530 | -27.0365 | -58.8146 | perimetro v18 + 2 km | 1 |
| catamarca_v18 | gran_catamarca_v18 | -28.7255 | -66.0885 | -28.0608 | -65.5244 | perimetro v18 + 2 km | 1 |
| san_luis_v18 | san_luis__el_chorrillo_v18 | -33.5816 | -66.6620 | -33.0247 | -65.9383 | perimetro v18 + 2 km | 1 |
| comodoro_rivadavia_v18 | comodoro_rivadavia__rada_tilly_v18 | -46.0224 | -68.0413 | -45.4246 | -67.2196 | perimetro v18 + 2 km | 1 |
| rio_cuarto_v18 | rio_cuarto_v18 | -33.4174 | -64.6514 | -32.7854 | -63.9755 | perimetro v18 + 2 km | 1 |
| san_nicolas_v18 | san_nicolas__villa_constitucion_v18 | -33.7052 | -60.5448 | -33.1203 | -59.7814 | perimetro v18 + 2 km | 1 |
| parana_v18 | gran_parana_v18 | -31.9550 | -60.7080 | -31.2755 | -60.0327 | perimetro v18 + 2 km | 25 |
| bahia_blanca_v18 | bahia_blanca__cerri_v18 | -38.9522 | -62.6401 | -38.3389 | -61.7863 | perimetro v18 + 2 km | 1 |
| santiago_del_estero_v18 | santiago_del_estero__la_banda_v18 | -28.2170 | -64.6536 | -27.4862 | -63.9542 | perimetro v18 + 2 km | 1 |
| jujuy_v18 | jujuy__palpala_v18 | -24.5049 | -65.7813 | -23.8942 | -64.9209 | perimetro v18 + 2 km | 1 |
| formosa_v18 | formosa_v18 | -26.3973 | -58.6649 | -25.7340 | -57.8160 | perimetro v18 + 2 km | 1 |
| mar_del_plata_v18 | mar_del_plata__batan_v18 | -38.3364 | -58.0755 | -37.4755 | -57.1650 | perimetro v18 + 2 km | 1 |
| santa_fe_v18 | gran_santa_fe_v18 | -32.1121 | -61.2793 | -31.1262 | -60.2687 | perimetro v18 + 2 km | 3 |
| rio_gallegos_v18 | rio_gallegos_v18 | -52.4151 | -70.0065 | -51.5639 | -68.3207 | perimetro v18 + 2 km | 1 |
| mendoza_v18 | gran_mendoza_v18 | -33.3323 | -69.3660 | -32.2427 | -68.2618 | perimetro v18 + 2 km | 1 |
| rawson_v18 | rawson__trelew_v18 | -43.8277 | -66.1269 | -42.7993 | -64.2801 | perimetro v18 + 2 km | 1 |
| ushuaia_v18 | ushuaia__rio_grande_v18 | -54.9126 | -68.6536 | -53.4416 | -66.8815 | perimetro v18 + 2 km | 16 |
| san_juan_v18 | gran_san_juan_v18 | -32.1540 | -69.2743 | -30.5543 | -68.1680 | perimetro v18 + 2 km | 1 |
| buenos_aires_v18 | gran_buenos_aires_v18 | -35.2340 | -59.3878 | -33.8757 | -57.9847 | perimetro v18 + 2 km | 33 |
| la_rioja_v18 | la_rioja_v18 | -30.5546 | -67.2519 | -28.7053 | -65.9109 | perimetro v18 + 2 km | 1 |
