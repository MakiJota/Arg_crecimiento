# Validación SPOT · resultados para el traspaso

Generado por `scripts/68e_resultados_entrega.py` (2026-12-29 19:27). Junta las etiquetas de `Rpipe/validacion/` y los informes de los pasos 68d, 68b, 68 y 67k, pegados tal cual salieron. Exploratorio: no son cifras del proyecto ni entran en `CIFRAS_CANONICAS.json`. Para rehacerlo: correr esos pasos y después este.

Cómo leerlo, en corto:

- **Error total** = km² mal dichos construidos + km² omitidos, dentro del marco SPOT (las celdas del límite que tienen imagen SPOT ese año). Es el número a bajar. Cada punto pesa por su estrato (Olofsson 2014; Stehman 2014).
- **Lo que dice el mapa en %** puede pasar de 100: el mapa llama construido más de lo que hay. Pasa en San Juan (suelo desnudo seco) y en casos con pocos puntos.
- **Puntos acertados** no pondera: compara capas en los mismos puntos, no estima el mapa.
- La **mezcla** aprendió de estas mismas etiquetas: en las tablas de 68d tiene ventaja. La medida justa es la de 68b, que deja una ciudad afuera.
- Los **polígonos** se usan solo para entrenar; nunca para exactitud ni superficie (no son muestra al azar).

## Etiquetas y polígonos por aglomerado y año

Desde `Rpipe/validacion/<slug>/` (puntos.csv, etiquetas.csv, poligonos.csv; polígonos borrados no cuentan).

| Aglomerado | Año | Puntos | Construido | No construido | Dudoso | Sin etiquetar | Polígonos constr. | Polígonos no constr. | Celdas en polígonos | Quién |
|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---|
| comodoro_rivadavia_v18 | 1990 | 500 | 0 | 0 | 0 | 500 | 0 | 0 | 0 | - |
| comodoro_rivadavia_v18 | 2000 | 500 | 0 | 0 | 0 | 500 | 0 | 0 | 0 | - |
| cordoba_v21 | 1990 | 802 | 294 | 508 | 0 | 0 | 25 | 51 | 403.982 | JC |
| cordoba_v21 | 2000 | 500 | 0 | 0 | 0 | 500 | 0 | 0 | 0 | - |
| corrientes_v18 | 1990 | 1.000 | 534 | 466 | 0 | 0 | 12 | 9 | 102.689 | JC |
| corrientes_v18 | 2000 | 500 | 223 | 277 | 0 | 0 | 17 | 16 | 114.657 | JC |
| jujuy_v21 | 1990 | 500 | 87 | 113 | 0 | 300 | 23 | 37 | 556.272 | JC |
| jujuy_v21 | 2000 | 500 | 0 | 0 | 0 | 500 | 0 | 0 | 0 | - |
| la_plata_v18 | 1990 | 500 | 0 | 0 | 0 | 500 | 0 | 0 | 0 | - |
| la_plata_v18 | 2000 | 277 | 0 | 0 | 0 | 277 | 0 | 0 | 0 | - |
| mar_del_plata_v18 | 1990 | 500 | 162 | 338 | 0 | 0 | 6 | 5 | 70.445 | JC |
| mar_del_plata_v18 | 2000 | 500 | 42 | 45 | 3 | 410 | 40 | 28 | 113.599 | JC |
| mendoza_v21 | 1990 | 500 | 0 | 0 | 0 | 500 | 0 | 0 | 0 | - |
| posadas_v18 | 1990 | 500 | 104 | 120 | 1 | 275 | 15 | 33 | 250.563 | JC |
| posadas_v18 | 2000 | 500 | 0 | 0 | 0 | 500 | 0 | 0 | 0 | - |
| rosario_v21 | 1990 | 500 | 283 | 217 | 0 | 0 | 26 | 24 | 201.232 | JC |
| rosario_v21 | 2000 | 500 | 30 | 14 | 0 | 456 | 26 | 19 | 127.609 | JC |
| salta_v21 | 1990 | 1.000 | 369 | 630 | 1 | 0 | 19 | 23 | 215.975 | JC |
| salta_v21 | 2000 | 202 | 85 | 117 | 0 | 0 | 44 | 45 | 356.784 | JC |
| san_juan_v18 | 1990 | 500 | 153 | 347 | 0 | 0 | 13 | 18 | 128.934 | JC |
| san_juan_v18 | 2000 | 500 | 115 | 385 | 0 | 0 | 3 | 12 | 122.090 | JC |
| santa_rosa_v18 | 1990 | 500 | 228 | 272 | 0 | 0 | 6 | 16 | 227.933 | JC |
| santa_rosa_v18 | 2000 | 500 | 95 | 90 | 0 | 315 | 15 | 31 | 473.157 | JC |
| santiago_del_estero_v18 | 1990 | 500 | 0 | 0 | 0 | 500 | 0 | 0 | 0 | - |
| tucuman_v21 | 1990 | 600 | 214 | 386 | 0 | 0 | 6 | 4 | 26.306 | JC |
| **Total** | | **13.381** | **3.018** | **4.325** | **5** | **6.033** | **296** | **371** | **3.492.227** | |

---

## Tablas por aglomerado y año (error, % y km²)

De `Rpipe/explorar_wsf/TABLAS_SPOT.md` (paso `68d_tablas_spot.py`).


Generado por `scripts/68d_tablas_spot.py` (2026-12-29 16:41), con la misma estimación de la herramienta SPOT (paso 65). Exploratorio: no son cifras del proyecto.

- **Según las etiquetas**: km² construidos en el marco SPOT, estimados por estratos a partir de las etiquetas, con su rango del 95 %.
- **Dice el mapa**: km² que la capa da como construidos en el marco. **Mal dicho construido**: de esos, los km² que las etiquetas dicen que no están construidos. **Omitido**: km² construidos (según las etiquetas) que la capa no tiene. Los tres son estimaciones ponderadas por estrato; con pocos puntos un caso puede dar un omitido negativo, que es ruido, no un resultado.
- **Puntos acertados**: puntos etiquetados en los que la capa coincide con la etiqueta (construido y no construido), sin ponderar.
- **Error total** = mal dicho construido + omitido.
- La **mezcla** aprendió de estas mismas etiquetas (su parte logística vio todas las ciudades), así que acá tiene ventaja. En 2010 y 2020 es solo el voto.

### Todos los casos juntos

Según las etiquetas, 2.072,8 km² construidos en todos los marcos juntos.

| Capa | Mal dicho construido km² | Omitido km² | Error total km² | Puntos acertados |
|---|---|---|---|---|
| GISD30 | 175,9 | 971,8 | **1.147,8** | 4.242 / 7.343 (57,8 %) |
| WSF (crudo) | 236,1 | 735,8 | **971,8** | 5.778 / 7.343 (78,7 %) |
| H | 201,4 | 763,7 | **965,1** | 5.826 / 7.343 (79,3 %) |
| h_v4 | 103,6 | 869,4 | **973,0** | 5.943 / 7.343 (80,9 %) |
| h_v7 | 84,3 | 881,9 | **966,2** | 6.020 / 7.343 (82,0 %) |
| Mezcla | 166,8 | 559,9 | **726,7** | 6.054 / 7.343 (82,4 %) |

### Una fila por aglomerado · error total km² (mal dicho construido + omitido)

Menos es mejor; en negrita, el menor de la fila. † = el omitido salió negativo (pocos puntos): ese error total queda subestimado y no compite por el mejor.

| Aglomerado · año | Puntos | Según las etiquetas km² | GISD30 | WSF (crudo) | H | h_v4 | h_v7 | Mezcla |
|---|---|---|---|---|---|---|---|---|
| Cordoba 1990 | 802 | 286,4 | 106,7 | 136,0 | 75,3 | 83,7 | 81,8 | **55,0** |
| Corrientes 1990 | 1.000 | 90,9 | 57,5 | 63,1 | **55,7** | 58,7 | 58,5 | 56,9 |
| Corrientes 2000 | 500 | 58,4 | 21,8 | 18,4 | 22,3 | 22,3 | 21,0 | **14,9** |
| Jujuy 1990 | 200 | 41,1 | 28,1 | **12,9** | 16,1 | 19,7 | 20,6 | 13,0 |
| Mar Del Plata 1990 | 500 | 172,7 | 108,8 | 111,5 | 107,5 | 107,7 | 107,3 | **104,4** |
| Mar Del Plata 2000 | 87 | 272,4 | 195,3 | 156,2 | 187,6 | 173,9 | 170,2 | **146,6** |
| Posadas 1990 | 224 | 49,3 | 28,5 | 18,8 | 13,7 | 12,7 | 14,4 | **10,2** |
| Rosario 1990 | 500 | 267,4 | 122,5 | 114,2 | 110,2 | 123,5 | 124,7 | **98,3** |
| Rosario 2000 | 44 | 190,8 | 24,0 | -16,4 † | **8,9** | 16,8 | 19,1 | -36,5 † |
| Salta 1990 | 999 | 93,6 | 64,9 | 70,5 | 48,4 | 44,7 | 43,6 | **38,2** |
| Salta 2000 | 202 | 202,9 | 163,7 | 109,3 | 133,0 | 133,5 | 132,4 | **104,7** |
| San Juan 1990 | 500 | 91,6 | 66,9 | 83,2 | 52,4 | 50,9 | 49,6 | **38,7** |
| San Juan 2000 | 500 | 31,9 | 40,4 | 36,9 | 31,8 | 21,5 | **20,5** | 23,1 † |
| Santa Rosa 1990 | 500 | 53,8 | 47,1 | 41,2 | 45,1 | 44,2 | 44,3 | **35,7** |
| Santa Rosa 2000 | 185 | 39,2 | 18,3 | 8,0 | 13,8 | 16,6 | 16,7 | **5,4** |
| Tucuman 1990 | 600 | 130,3 | 53,2 | 7,9 † | 43,3 | 42,5 | **41,4** | 18,2 † |

### Una fila por aglomerado · error total en % de lo construido según las etiquetas

(mal dicho construido + omitido) / construido según las etiquetas × 100. Menos es mejor; en negrita, el menor. † = omitido negativo (pocos puntos), queda subestimado y no compite.

| Aglomerado · año | Puntos | Según las etiquetas km² | GISD30 | WSF (crudo) | H | h_v4 | h_v7 | Mezcla |
|---|---|---|---|---|---|---|---|---|
| Cordoba 1990 | 802 | 286,4 | 37 % | 47 % | 26 % | 29 % | 29 % | **19 %** |
| Corrientes 1990 | 1.000 | 90,9 | 63 % | 69 % | **61 %** | 65 % | 64 % | 63 % |
| Corrientes 2000 | 500 | 58,4 | 37 % | 32 % | 38 % | 38 % | 36 % | **26 %** |
| Jujuy 1990 | 200 | 41,1 | 68 % | **31 %** | 39 % | 48 % | 50 % | 32 % |
| Mar Del Plata 1990 | 500 | 172,7 | 63 % | 65 % | 62 % | 62 % | 62 % | **60 %** |
| Mar Del Plata 2000 | 87 | 272,4 | 72 % | 57 % | 69 % | 64 % | 62 % | **54 %** |
| Posadas 1990 | 224 | 49,3 | 58 % | 38 % | 28 % | 26 % | 29 % | **21 %** |
| Rosario 1990 | 500 | 267,4 | 46 % | 43 % | 41 % | 46 % | 47 % | **37 %** |
| Rosario 2000 | 44 | 190,8 | 13 % | -9 % † | **5 %** | 9 % | 10 % | -19 % † |
| Salta 1990 | 999 | 93,6 | 69 % | 75 % | 52 % | 48 % | 47 % | **41 %** |
| Salta 2000 | 202 | 202,9 | 81 % | 54 % | 66 % | 66 % | 65 % | **52 %** |
| San Juan 1990 | 500 | 91,6 | 73 % | 91 % | 57 % | 56 % | 54 % | **42 %** |
| San Juan 2000 | 500 | 31,9 | 127 % | 116 % | 100 % | 68 % | **64 %** | 72 % † |
| Santa Rosa 1990 | 500 | 53,8 | 88 % | 77 % | 84 % | 82 % | 82 % | **66 %** |
| Santa Rosa 2000 | 185 | 39,2 | 47 % | 20 % | 35 % | 42 % | 43 % | **14 %** |
| Tucuman 1990 | 600 | 130,3 | 41 % | 6 % † | 33 % | 33 % | **32 %** | 14 % † |

### Una fila por aglomerado · lo que dice el mapa en % de lo construido según las etiquetas

km² del mapa / construido según las etiquetas × 100: 100 % = acierta el total, menos = se queda corto. En negrita, el más cercano a 100 %.

| Aglomerado · año | Puntos | Según las etiquetas km² | GISD30 | WSF (crudo) | H | h_v4 | h_v7 | Mezcla |
|---|---|---|---|---|---|---|---|---|
| Cordoba 1990 | 802 | 286,4 | 69 % | 96 % | 84 % | 75 % | 73 % | **99 %** |
| Corrientes 1990 | 1.000 | 90,9 | 40 % | 39 % | **46 %** | 41 % | 39 % | 45 % |
| Corrientes 2000 | 500 | 58,4 | 74 % | 74 % | **88 %** | 77 % | 74 % | 87 % |
| Jujuy 1990 | 200 | 41,1 | 37 % | **76 %** | 69 % | 59 % | 56 % | 76 % |
| Mar Del Plata 1990 | 500 | 172,7 | 60 % | 54 % | **63 %** | 55 % | 54 % | 63 % |
| Mar Del Plata 2000 | 87 | 272,4 | 48 % | 43 % | 49 % | 43 % | 42 % | **52 %** |
| Posadas 1990 | 224 | 49,3 | 56 % | 67 % | 86 % | 76 % | 72 % | **88 %** |
| Rosario 1990 | 500 | 267,4 | 55 % | 59 % | 63 % | 56 % | 55 % | **65 %** |
| Rosario 2000 | 44 | 190,8 | 92 % | 109 % | **103 %** | 91 % | 90 % | 119 % |
| Salta 1990 | 999 | 93,6 | 53 % | **98 %** | 73 % | 61 % | 60 % | 90 % |
| Salta 2000 | 202 | 202,9 | 32 % | 53 % | 43 % | 37 % | 36 % | **56 %** |
| San Juan 1990 | 500 | 91,6 | **107 %** | 121 % | 118 % | 93 % | 90 % | 125 % |
| San Juan 2000 | 500 | 31,9 | 143 % | 175 % | 138 % | 109 % | **107 %** | 182 % |
| Santa Rosa 1990 | 500 | 53,8 | 31 % | 46 % | 35 % | 32 % | 31 % | **47 %** |
| Santa Rosa 2000 | 185 | 39,2 | 58 % | 80 % | 65 % | 58 % | 58 % | **87 %** |
| Tucuman 1990 | 600 | 130,3 | 78 % | 121 % | 109 % | **94 %** | 90 % | 117 % |

### Una fila por aglomerado · km² que dice el mapa

Comparar con *Según las etiquetas*; en negrita, el más cercano.

| Aglomerado · año | Puntos | Según las etiquetas km² | GISD30 | WSF (crudo) | H | h_v4 | h_v7 | Mezcla |
|---|---|---|---|---|---|---|---|---|
| Cordoba 1990 | 802 | 286,4 | 197,4 | 275,3 | 241,3 | 215,3 | 210,1 | **282,1** |
| Corrientes 1990 | 1.000 | 90,9 | 36,1 | 35,7 | **42,2** | 37,1 | 35,6 | 40,7 |
| Corrientes 2000 | 500 | 58,4 | 43,1 | 43,3 | **51,5** | 45,0 | 43,3 | 50,9 |
| Jujuy 1990 | 200 | 41,1 | 15,3 | **31,4** | 28,5 | 24,1 | 23,0 | 31,4 |
| Mar Del Plata 1990 | 500 | 172,7 | 103,1 | 94,1 | **108,9** | 95,0 | 93,2 | 108,4 |
| Mar Del Plata 2000 | 87 | 272,4 | 130,3 | 116,9 | 134,8 | 116,5 | 114,7 | **141,1** |
| Posadas 1990 | 224 | 49,3 | 27,5 | 33,2 | 42,3 | 37,5 | 35,4 | **43,3** |
| Rosario 1990 | 500 | 267,4 | 147,9 | 156,7 | 168,3 | 149,9 | 146,0 | **173,4** |
| Rosario 2000 | 44 | 190,8 | 176,1 | 207,2 | **197,4** | 174,1 | 171,7 | 227,4 |
| Salta 1990 | 999 | 93,6 | 49,7 | **91,5** | 67,9 | 57,1 | 56,0 | 84,2 |
| Salta 2000 | 202 | 202,9 | 65,6 | 108,4 | 88,0 | 74,2 | 72,4 | **112,9** |
| San Juan 1990 | 500 | 91,6 | **98,0** | 110,7 | 108,5 | 84,8 | 82,5 | 114,2 |
| San Juan 2000 | 500 | 31,9 | 45,5 | 55,9 | 44,1 | 34,9 | **34,2** | 58,0 |
| Santa Rosa 1990 | 500 | 53,8 | 16,6 | 24,6 | 18,9 | 17,0 | 16,9 | **25,3** |
| Santa Rosa 2000 | 185 | 39,2 | 22,8 | 31,3 | 25,5 | 22,7 | 22,6 | **33,9** |
| Tucuman 1990 | 600 | 130,3 | 102,1 | 157,1 | 142,6 | **121,9** | 117,6 | 152,4 |

### Una fila por aglomerado · puntos acertados

Parte de los puntos etiquetados en que la capa coincide, sin ponderar; en negrita, el mayor.

| Aglomerado · año | Puntos | Según las etiquetas km² | GISD30 | WSF (crudo) | H | h_v4 | h_v7 | Mezcla |
|---|---|---|---|---|---|---|---|---|
| Cordoba 1990 | 802 | 286,4 | 67,1 % | 86,4 % | 85,7 % | 86,2 % | 87,2 % | **88,2 %** |
| Corrientes 1990 | 1.000 | 90,9 | 66,7 % | 66,4 % | 67,3 % | 68,4 % | 69,3 % | **70,9 %** |
| Corrientes 2000 | 500 | 58,4 | 71,6 % | **72,2 %** | 65,6 % | 67,4 % | 70,4 % | 69,8 % |
| Jujuy 1990 | 200 | 41,1 | 42,5 % | 83,0 % | **94,5 %** | 92,5 % | 92,5 % | 94,5 % |
| Mar Del Plata 1990 | 500 | 172,7 | 60,6 % | 77,2 % | 72,2 % | 75,8 % | **77,4 %** | 77,4 % |
| Mar Del Plata 2000 | 87 | 272,4 | 54,0 % | **89,7 %** | 77,0 % | 80,5 % | 86,2 % | 87,4 % |
| Posadas 1990 | 224 | 49,3 | 37,9 % | 83,9 % | **93,3 %** | 93,3 % | 92,0 % | 92,4 % |
| Rosario 1990 | 500 | 267,4 | 64,0 % | 70,4 % | **72,4 %** | 71,8 % | 70,8 % | 72,4 % |
| Rosario 2000 | 44 | 190,8 | 79,5 % | **97,7 %** | 93,2 % | 93,2 % | 93,2 % | 95,5 % |
| Salta 1990 | 999 | 93,6 | 54,2 % | 86,5 % | 88,4 % | 91,1 % | **91,8 %** | 91,8 % |
| Salta 2000 | 202 | 202,9 | 39,1 % | 91,1 % | 92,6 % | 92,6 % | 94,1 % | **94,6 %** |
| San Juan 1990 | 500 | 91,6 | 50,8 % | 80,6 % | 81,2 % | 82,6 % | **85,0 %** | 84,8 % |
| San Juan 2000 | 500 | 31,9 | 49,2 % | 77,0 % | 75,6 % | 81,0 % | **83,8 %** | 80,6 % |
| Santa Rosa 1990 | 500 | 53,8 | 51,4 % | 75,4 % | 79,0 % | 79,6 % | 79,0 % | **80,6 %** |
| Santa Rosa 2000 | 185 | 39,2 | 46,5 % | 95,1 % | 96,8 % | 95,7 % | 95,1 % | **97,3 %** |
| Tucuman 1990 | 600 | 130,3 | 56,8 % | 76,3 % | 80,2 % | 83,0 % | 84,3 % | **84,7 %** |

### Detalle por caso (en inglés)

### cordoba_v21 1990

802 labelled points. **Labels say 286,4 km² built** (most likely between 243,5 and 329,3 km²), in a SPOT frame of 6.029,2 km².

| Layer | Map says | Wrongly built | Missed | Points right |
|---|---|---|---|---|
| GISD30 | 197,4 km² | 8,9 | 97,8 | 538 / 802 |
| WSF (crudo) | 275,3 km² | 62,4 | 73,6 | 693 / 802 |
| H | 241,3 km² | 15,1 | 60,2 | 687 / 802 |
| h_v4 | 215,3 km² | 6,3 | 77,4 | 691 / 802 |
| h_v7 | 210,1 km² | 2,7 | 79,0 | 699 / 802 |
| Mezcla | 282,1 km² | 25,4 | 29,6 | 707 / 802 |

### corrientes_v18 1990

1,000 labelled points. **Labels say 90,9 km² built** (most likely between 72,5 and 109,4 km²), in a SPOT frame of 702,8 km².

| Layer | Map says | Wrongly built | Missed | Points right |
|---|---|---|---|---|
| GISD30 | 36,1 km² | 1,3 | 56,2 | 667 / 1,000 |
| WSF (crudo) | 35,7 km² | 3,9 | 59,2 | 664 / 1,000 |
| H | 42,2 km² | 3,5 | 52,2 | 673 / 1,000 |
| h_v4 | 37,1 km² | 2,4 | 56,3 | 684 / 1,000 |
| h_v7 | 35,6 km² | 1,6 | 56,9 | 693 / 1,000 |
| Mezcla | 40,7 km² | 3,4 | 53,5 | 709 / 1,000 |

### corrientes_v18 2000

500 labelled points. **Labels say 58,4 km² built** (most likely between 42,4 and 74,4 km²), in a SPOT frame of 702,6 km².

| Layer | Map says | Wrongly built | Missed | Points right |
|---|---|---|---|---|
| GISD30 | 43,1 km² | 3,3 | 18,5 | 358 / 500 |
| WSF (crudo) | 43,3 km² | 1,7 | 16,8 | 361 / 500 |
| H | 51,5 km² | 7,7 | 14,6 | 328 / 500 |
| h_v4 | 45,0 km² | 4,5 | 17,8 | 337 / 500 |
| h_v7 | 43,3 km² | 3,0 | 18,1 | 352 / 500 |
| Mezcla | 50,9 km² | 3,7 | 11,2 | 349 / 500 |

### jujuy_v21 1990

200 labelled points. **Labels say 41,1 km² built** (most likely between 21,6 and 60,7 km²), in a SPOT frame of 1.482,7 km².

| Layer | Map says | Wrongly built | Missed | Points right |
|---|---|---|---|---|
| GISD30 | 15,3 km² | 1,2 | 27,0 | 85 / 200 |
| WSF (crudo) | 31,4 km² | 1,6 | 11,3 | 166 / 200 |
| H | 28,5 km² | 1,7 | 14,4 | 189 / 200 |
| h_v4 | 24,1 km² | 1,3 | 18,4 | 185 / 200 |
| h_v7 | 23,0 km² | 1,2 | 19,4 | 185 / 200 |
| Mezcla | 31,4 km² | 1,6 | 11,4 | 189 / 200 |

### mar_del_plata_v18 1990

500 labelled points. **Labels say 172,7 km² built** (most likely between 110,2 and 235,2 km²), in a SPOT frame of 1.790,1 km².

| Layer | Map says | Wrongly built | Missed | Points right |
|---|---|---|---|---|
| GISD30 | 103,1 km² | 19,6 | 89,2 | 303 / 500 |
| WSF (crudo) | 94,1 km² | 16,4 | 95,1 | 386 / 500 |
| H | 108,9 km² | 21,9 | 85,7 | 361 / 500 |
| h_v4 | 95,0 km² | 15,0 | 92,7 | 379 / 500 |
| h_v7 | 93,2 km² | 13,9 | 93,4 | 387 / 500 |
| Mezcla | 108,4 km² | 20,0 | 84,4 | 387 / 500 |

### mar_del_plata_v18 2000

87 labelled points. **Labels say 272,4 km² built** (most likely between -42,8 and 587,7 km²), in a SPOT frame of 1.921,8 km².

| Layer | Map says | Wrongly built | Missed | Points right |
|---|---|---|---|---|
| GISD30 | 130,3 km² | 26,6 | 168,7 | 47 / 87 |
| WSF (crudo) | 116,9 km² | 0,3 | 155,9 | 78 / 87 |
| H | 134,8 km² | 25,0 | 162,6 | 67 / 87 |
| h_v4 | 116,5 km² | 9,0 | 164,9 | 70 / 87 |
| h_v7 | 114,7 km² | 6,2 | 163,9 | 75 / 87 |
| Mezcla | 141,1 km² | 7,6 | 139,0 | 76 / 87 |

### posadas_v18 1990

224 labelled points. **Labels say 49,3 km² built** (most likely between 29,0 and 69,5 km²), in a SPOT frame of 992,1 km².

| Layer | Map says | Wrongly built | Missed | Points right |
|---|---|---|---|---|
| GISD30 | 27,5 km² | 3,4 | 25,2 | 85 / 224 |
| WSF (crudo) | 33,2 km² | 1,4 | 17,4 | 188 / 224 |
| H | 42,3 km² | 3,4 | 10,3 | 209 / 224 |
| h_v4 | 37,5 km² | 0,5 | 12,2 | 209 / 224 |
| h_v7 | 35,4 km² | 0,3 | 14,1 | 206 / 224 |
| Mezcla | 43,3 km² | 2,1 | 8,1 | 207 / 224 |

### rosario_v21 1990

500 labelled points. **Labels say 267,4 km² built** (most likely between 204,2 and 330,6 km²), in a SPOT frame of 2.424,3 km².

| Layer | Map says | Wrongly built | Missed | Points right |
|---|---|---|---|---|
| GISD30 | 147,9 km² | 1,5 | 121,0 | 320 / 500 |
| WSF (crudo) | 156,7 km² | 1,8 | 112,5 | 352 / 500 |
| H | 168,3 km² | 5,5 | 104,6 | 362 / 500 |
| h_v4 | 149,9 km² | 3,0 | 120,5 | 359 / 500 |
| h_v7 | 146,0 km² | 1,6 | 123,1 | 354 / 500 |
| Mezcla | 173,4 km² | 2,2 | 96,1 | 362 / 500 |

### rosario_v21 2000

44 labelled points. **Labels say 190,8 km² built** (most likely between 180,8 and 200,9 km²), in a SPOT frame of 2.618,2 km².

| Layer | Map says | Wrongly built | Missed | Points right |
|---|---|---|---|---|
| GISD30 | 176,1 km² | 4,6 | 19,3 | 35 / 44 |
| WSF (crudo) | 207,2 km² | 0,0 | -16,4 | 43 / 44 |
| H | 197,4 km² | 7,7 | 1,2 | 41 / 44 |
| h_v4 | 174,1 km² | 0,0 | 16,8 | 41 / 44 |
| h_v7 | 171,7 km² | 0,0 | 19,1 | 41 / 44 |
| Mezcla | 227,4 km² | 0,0 | -36,5 | 42 / 44 |

### salta_v21 1990

999 labelled points. **Labels say 93,6 km² built** (most likely between 71,3 and 116,0 km²), in a SPOT frame of 2.681,0 km².

| Layer | Map says | Wrongly built | Missed | Points right |
|---|---|---|---|---|
| GISD30 | 49,7 km² | 10,5 | 54,4 | 541 / 999 |
| WSF (crudo) | 91,5 km² | 34,2 | 36,3 | 864 / 999 |
| H | 67,9 km² | 11,3 | 37,1 | 883 / 999 |
| h_v4 | 57,1 km² | 4,1 | 40,6 | 910 / 999 |
| h_v7 | 56,0 km² | 3,0 | 40,6 | 917 / 999 |
| Mezcla | 84,2 km² | 14,4 | 23,8 | 917 / 999 |

### salta_v21 2000

202 labelled points. **Labels say 202,9 km² built** (most likely between 12,1 and 393,7 km²), in a SPOT frame of 2.662,5 km².

| Layer | Map says | Wrongly built | Missed | Points right |
|---|---|---|---|---|
| GISD30 | 65,6 km² | 13,2 | 150,5 | 79 / 202 |
| WSF (crudo) | 108,4 km² | 7,4 | 101,9 | 184 / 202 |
| H | 88,0 km² | 9,0 | 124,0 | 187 / 202 |
| h_v4 | 74,2 km² | 2,4 | 131,1 | 187 / 202 |
| h_v7 | 72,4 km² | 1,0 | 131,5 | 190 / 202 |
| Mezcla | 112,9 km² | 7,4 | 97,3 | 191 / 202 |

### san_juan_v18 1990

500 labelled points. **Labels say 91,6 km² built** (most likely between 57,9 and 125,3 km²), in a SPOT frame of 6.406,5 km².

| Layer | Map says | Wrongly built | Missed | Points right |
|---|---|---|---|---|
| GISD30 | 98,0 km² | 36,7 | 30,2 | 254 / 500 |
| WSF (crudo) | 110,7 km² | 51,1 | 32,0 | 403 / 500 |
| H | 108,5 km² | 34,6 | 17,7 | 406 / 500 |
| h_v4 | 84,8 km² | 22,1 | 28,9 | 413 / 500 |
| h_v7 | 82,5 km² | 20,3 | 29,4 | 425 / 500 |
| Mezcla | 114,2 km² | 30,6 | 8,1 | 424 / 500 |

### san_juan_v18 2000

500 labelled points. **Labels say 31,9 km² built** (most likely between 12,8 and 51,0 km²), in a SPOT frame of 4.900,8 km².

| Layer | Map says | Wrongly built | Missed | Points right |
|---|---|---|---|---|
| GISD30 | 45,5 km² | 27,0 | 13,4 | 246 / 500 |
| WSF (crudo) | 55,9 km² | 30,5 | 6,4 | 385 / 500 |
| H | 44,1 km² | 22,0 | 9,8 | 378 / 500 |
| h_v4 | 34,9 km² | 12,3 | 9,3 | 405 / 500 |
| h_v7 | 34,2 km² | 11,4 | 9,1 | 419 / 500 |
| Mezcla | 58,0 km² | 24,6 | -1,5 | 403 / 500 |

### santa_rosa_v18 1990

500 labelled points. **Labels say 53,8 km² built** (most likely between 1,2 and 106,4 km²), in a SPOT frame of 1.753,0 km².

| Layer | Map says | Wrongly built | Missed | Points right |
|---|---|---|---|---|
| GISD30 | 16,6 km² | 4,9 | 42,2 | 257 / 500 |
| WSF (crudo) | 24,6 km² | 6,0 | 35,2 | 377 / 500 |
| H | 18,9 km² | 5,1 | 40,0 | 395 / 500 |
| h_v4 | 17,0 km² | 3,7 | 40,5 | 398 / 500 |
| h_v7 | 16,9 km² | 3,7 | 40,6 | 395 / 500 |
| Mezcla | 25,3 km² | 3,6 | 32,1 | 403 / 500 |

### santa_rosa_v18 2000

185 labelled points. **Labels say 39,2 km² built** (most likely between 20,5 and 57,8 km²), in a SPOT frame of 1.750,0 km².

| Layer | Map says | Wrongly built | Missed | Points right |
|---|---|---|---|---|
| GISD30 | 22,8 km² | 1,0 | 17,4 | 86 / 185 |
| WSF (crudo) | 31,3 km² | 0,1 | 8,0 | 176 / 185 |
| H | 25,5 km² | 0,1 | 13,7 | 179 / 185 |
| h_v4 | 22,7 km² | 0,1 | 16,5 | 177 / 185 |
| h_v7 | 22,6 km² | 0,1 | 16,6 | 176 / 185 |
| Mezcla | 33,9 km² | 0,1 | 5,3 | 180 / 185 |

### tucuman_v21 1990

600 labelled points. **Labels say 130,3 km² built** (most likely between 99,9 and 160,8 km²), in a SPOT frame of 3.607,0 km².

| Layer | Map says | Wrongly built | Missed | Points right |
|---|---|---|---|---|
| GISD30 | 102,1 km² | 12,5 | 40,7 | 341 / 600 |
| WSF (crudo) | 157,1 km² | 17,3 | -9,4 | 458 / 600 |
| H | 142,6 km² | 27,8 | 15,5 | 481 / 600 |
| h_v4 | 121,9 km² | 17,0 | 25,5 | 498 / 600 |
| h_v7 | 117,6 km² | 14,4 | 27,1 | 506 / 600 |
| Mezcla | 152,4 km² | 20,1 | -1,9 | 508 / 600 |


---

## Combinaciones y modelos, dejando una ciudad afuera

De `Rpipe/explorar_wsf/COMBINAR.md` (paso `68b_combinar.py`).


Generated by `scripts/68b_combinar.py` (2026-12-27 15:36). Exploratory, not project figures.

7,343 labelled SPOT points (3,018 built), 16 city·year cases, 42,425 km² of SPOT frame in all. Each point weighs its stratum's km² in the frame divided by the labelled points in that stratum, so errors read as km² of the frame (Olofsson et al. 2014). **Total error** = km² wrongly built + km² missed; that is the number to bring down. Models are scored leaving one city out: trained on the other cities, measured on the one left out. Drawn polygons are not used (not a random sample, no stratum weight). The logistic model calls a cell built from p ≥ 0.50. The **mix** is the viewer's test layer (step 68c): the vote inside H or GISD30, the logistic model outside; its inside/outside split was chosen after seeing these results, so its gain is a little optimistic.

### All cases, weighted

| Layer | Wrongly built km² | Missed km² | Total error km² | Weighted accuracy | Unweighted right |
|---|---|---|---|---|---|
| mix (vote in city + logistic outside) | 160.4 | 690.0 | **850.5** | 98.00 % | 82.4 % |
| model: logistic | 152.4 | 717.5 | **869.8** | 97.95 % | 82.6 % |
| voto(h_v7,W_edge,H) | 123.2 | 793.9 | **917.1** | 97.84 % | 82.3 % |
| h_v7 | 86.5 | 853.4 | **939.9** | 97.78 % | 82.0 % |
| W_edge&h_v7 | 75.4 | 866.8 | **942.2** | 97.78 % | 82.1 % |
| h_v4 | 106.0 | 845.8 | **951.7** | 97.76 % | 80.9 % |
| model: boosting | 222.9 | 740.8 | **963.7** | 97.73 % | 82.3 % |
| H | 201.4 | 763.7 | **965.1** | 97.73 % | 79.3 % |
| W_edge|h_v7 | 309.1 | 663.5 | **972.6** | 97.71 % | 82.1 % |
| W_edge | 298.0 | 676.9 | **974.9** | 97.70 % | 82.2 % |
| voto(h_v7,W_edge,W_gaps) | 297.3 | 677.9 | **975.2** | 97.70 % | 82.1 % |
| W_gaps | 295.2 | 685.7 | **980.9** | 97.69 % | 81.8 % |
| model: tree depth 5 | 237.7 | 743.4 | **981.1** | 97.69 % | 81.3 % |
| W_census | 324.3 | 662.4 | **986.7** | 97.67 % | 80.9 % |
| W_water | 321.4 | 670.2 | **991.6** | 97.66 % | 81.0 % |
| W_edge-quitas7 | 261.4 | 736.4 | **997.7** | 97.65 % | 81.8 % |
| model: tree depth 3 | 246.4 | 754.9 | **1,001.4** | 97.64 % | 80.4 % |
| W | 246.3 | 813.5 | **1,059.8** | 97.50 % | 78.7 % |
| GISD30 | 175.9 | 971.8 | **1,147.8** | 97.29 % | 57.8 % |

### Total error km² by case (best layers)

| Case | Frame km² | mix (vote in city + logistic outside) | model: logistic | voto(h_v7,W_edge,H) | h_v7 | W_edge&h_v7 | h_v4 | W_edge | H |
|---|---|---|---|---|---|---|---|---|---|
| cordoba_v21 1990 | 6,029 | 56.1 | 58.3 | 72.6 | 78.8 | 80.2 | 81.0 | 108.2 | 75.3 |
| corrientes_v18 1990 | 703 | 56.1 | 56.8 | 56.1 | 58.5 | 58.4 | 58.7 | 57.6 | 55.7 |
| corrientes_v18 2000 | 703 | 28.9 | 29.8 | 20.9 | 21.9 | 22.4 | 22.9 | 21.3 | 22.3 |
| jujuy_v21 1990 | 1,483 | 16.1 | 16.4 | 16.1 | 17.1 | 17.4 | 17.1 | 23.6 | 16.1 |
| mar_del_plata_v18 1990 | 1,790 | 107.1 | 107.1 | 107.1 | 104.1 | 105.1 | 104.7 | 108.7 | 107.5 |
| mar_del_plata_v18 2000 | 1,922 | 168.9 | 174.0 | 168.9 | 169.5 | 168.9 | 172.4 | 167.7 | 187.6 |
| posadas_v18 1990 | 992 | 3.8 | 5.4 | 14.0 | 14.0 | 15.4 | 13.3 | 5.2 | 13.7 |
| rosario_v21 1990 | 2,424 | 103.2 | 116.5 | 114.6 | 126.3 | 130.1 | 125.5 | 105.8 | 110.2 |
| rosario_v21 2000 | 2,618 | 5.0 | 5.0 | 5.0 | 12.1 | 12.1 | 12.1 | 3.9 | 8.9 |
| salta_v21 1990 | 2,681 | 40.3 | 39.9 | 44.0 | 44.1 | 43.1 | 44.7 | 57.8 | 48.4 |
| salta_v21 2000 | 2,662 | 129.5 | 129.1 | 129.5 | 128.5 | 128.5 | 130.0 | 130.0 | 133.0 |
| san_juan_v18 1990 | 6,406 | 44.8 | 43.0 | 44.8 | 44.6 | 42.8 | 46.4 | 76.9 | 52.4 |
| san_juan_v18 2000 | 4,901 | 26.2 | 27.3 | 26.2 | 22.0 | 21.5 | 22.7 | 27.3 | 31.8 |
| santa_rosa_v18 1990 | 1,753 | 33.4 | 33.2 | 44.3 | 44.7 | 44.7 | 44.6 | 36.2 | 45.1 |
| santa_rosa_v18 2000 | 1,750 | 7.0 | 7.0 | 13.8 | 15.1 | 15.1 | 15.1 | 7.0 | 13.8 |
| tucuman_v21 1990 | 3,607 | 24.3 | 21.0 | 39.3 | 38.4 | 36.3 | 40.3 | 37.8 | 43.3 |

### The depth-3 tree, fitted on all cases (readable as rules)

```
|--- f_W_edge <= 0.44
|   |--- log_dens <= 5.11
|   |   |--- calle <= 27.50
|   |   |   |--- class: False
|   |   |--- calle >  27.50
|   |   |   |--- class: False
|   |--- log_dens >  5.11
|   |   |--- log_dens <= 5.37
|   |   |   |--- class: True
|   |   |--- log_dens >  5.37
|   |   |   |--- class: False
|--- f_W_edge >  0.44
|   |--- log_dens <= 6.30
|   |   |--- log_dens <= 3.52
|   |   |   |--- class: True
|   |   |--- log_dens >  3.52
|   |   |   |--- class: False
|   |--- log_dens >  6.30
|   |   |--- f_wsf <= 0.62
|   |   |   |--- class: True
|   |   |--- f_wsf >  0.62
|   |   |   |--- class: True
```

Features: binary layers (GISD30, H, h_v4, h_v7, W = WSF of the year, W_gaps, W_edge, W_census); `f_*` = share of that layer within ~150 m; `edif`, `calle` = Overture building and street cover (%); `dist_edif` = metres to the nearest Overture building; `agua` = water or wetland; `log_dens` = log(1 + census people/km²); `vacio` = no building and no street in 3×3; `wsf_otro` = WSF built in another epoch; `anio` = 2000.

---

## WSF como base de las reglas

De `Rpipe/explorar_wsf/WSF_REGLAS.md` (paso `68_wsf_reglas.py`).


Generated by `scripts/68_wsf_reglas.py` (2026-12-27 12:20). Exploratory, not project figures.

**Question.** What if H-like rules start from WSF Evolution instead of GISD30? Two bases: **W** = WSF Evolution of the year; **U** = WSF or GISD30. Each column adds one rule to the previous one:

1. **+gaps**: an open cell that a morphological closing of radius 2 cells (~60 m) fills becomes built (like rule 2).
2. **+edge**: an open cell with ≥ 60% built within 150 m becomes built (like rule 1).
3. **+census**: open cells of tracts with ≥ 2,000 people/km² in that census become built, except where Overture has no building and no street in 3×3 cells (h_v4's guard; like step 53).
4. **−water**: water (Overture ≥ 25 %) and ESA wetland removed (like h_v4).
5. No demolitions: built in 1990 stays built in 2000. All inside the final boundary (v21).

These rules are written here, close to H's but not the same engine (no Angel city mask, no rule 0, no rule 3). GISD30, H, h_v4 and h_v7 are the published layers, on the same points.

**Caveat.** The sample was stratified on GISD30 and H (step 65), not on WSF, so the points are not a random sample of the map: the % compares layers on the same points; it is not the map's accuracy.

### All labelled points

7,343 points, 3,018 built. Right = built and not built both counted. Wrongly built = the layer says built, the label says not built. Missed = the label says built, the layer does not.

| Layer | Right | Wrongly built | Missed |
|---|---|---|---|
| GISD30 | 57.8 % (4,242) | 1,584 | 1,517 |
| H | 79.3 % (5,826) | 793 | 724 |
| h_v4 | 80.9 % (5,943) | 539 | 861 |
| h_v7 | 82.0 % (6,020) | 385 | 938 |
| W base | 78.7 % (5,778) | 519 | 1,046 |
| W +gaps | 81.8 % (6,008) | 676 | 659 |
| W +edge | 82.2 % (6,034) | 700 | 609 |
| W +census | 80.9 % (5,939) | 921 | 483 |
| W −water | 81.0 % (5,945) | 885 | 513 |
| U base | 67.8 % (4,978) | 1,774 | 591 |
| U +gaps | 70.7 % (5,190) | 1,920 | 233 |
| U +edge | 70.9 % (5,209) | 1,949 | 185 |
| U +census | 69.5 % (5,105) | 2,149 | 89 |
| U −water | 70.8 % (5,201) | 2,016 | 126 |

### By city and year (right, %)

| City · year | Points | GISD30 | H | h_v4 | h_v7 | W base | W +gaps | W +edge | W +census | W −water | U base | U +gaps | U +edge | U +census | U −water |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| cordoba_v21 1990 | 802 | 67.1 | 85.7 | 86.2 | 87.2 | 86.4 | 89.9 | 90.1 | 89.2 | 89.0 | 78.7 | 81.9 | 82.0 | 81.0 | 81.7 |
| corrientes_v18 1990 | 1000 | 66.7 | 67.3 | 68.4 | 69.3 | 66.4 | 72.7 | 73.7 | 73.1 | 73.0 | 72.4 | 78.7 | 79.2 | 77.8 | 79.4 |
| corrientes_v18 2000 | 500 | 71.6 | 65.6 | 67.4 | 70.4 | 72.2 | 71.4 | 72.2 | 69.8 | 70.0 | 76.6 | 75.2 | 76.2 | 73.0 | 74.6 |
| jujuy_v21 1990 | 200 | 42.5 | 94.5 | 92.5 | 92.5 | 83.0 | 90.0 | 90.0 | 90.5 | 90.0 | 59.0 | 63.5 | 63.5 | 64.0 | 70.0 |
| mar_del_plata_v18 1990 | 500 | 60.6 | 72.2 | 75.8 | 77.4 | 77.2 | 75.6 | 75.4 | 72.2 | 72.8 | 63.8 | 62.4 | 62.2 | 59.2 | 61.0 |
| mar_del_plata_v18 2000 | 87 | 54.0 | 77.0 | 80.5 | 86.2 | 89.7 | 89.7 | 90.8 | 88.5 | 88.5 | 66.7 | 67.8 | 66.7 | 64.4 | 66.7 |
| posadas_v18 1990 | 224 | 37.9 | 93.3 | 93.3 | 92.0 | 83.9 | 92.0 | 92.0 | 94.6 | 93.8 | 53.1 | 60.3 | 61.6 | 63.4 | 62.5 |
| rosario_v21 1990 | 500 | 64.0 | 72.4 | 71.8 | 70.8 | 70.4 | 78.0 | 79.2 | 81.0 | 80.8 | 72.8 | 78.8 | 80.2 | 80.8 | 81.6 |
| rosario_v21 2000 | 44 | 79.5 | 93.2 | 93.2 | 93.2 | 97.7 | 97.7 | 97.7 | 97.7 | 97.7 | 88.6 | 90.9 | 90.9 | 90.9 | 90.9 |
| salta_v21 1990 | 999 | 54.2 | 88.4 | 91.1 | 91.8 | 86.5 | 90.8 | 91.1 | 89.4 | 89.5 | 68.2 | 70.9 | 71.1 | 69.7 | 71.0 |
| salta_v21 2000 | 202 | 39.1 | 92.6 | 92.6 | 94.1 | 91.1 | 92.1 | 92.1 | 90.6 | 89.6 | 62.9 | 63.4 | 63.4 | 62.4 | 61.9 |
| san_juan_v18 2000 | 500 | 49.2 | 75.6 | 81.0 | 83.8 | 77.0 | 78.2 | 77.6 | 74.6 | 74.2 | 50.6 | 51.4 | 51.0 | 48.6 | 49.8 |
| san_juan_v18 1990 | 500 | 50.8 | 81.2 | 82.6 | 85.0 | 80.6 | 83.2 | 82.6 | 80.8 | 80.8 | 58.0 | 60.8 | 60.0 | 58.6 | 59.6 |
| santa_rosa_v18 1990 | 500 | 51.4 | 79.0 | 79.6 | 79.0 | 75.4 | 78.2 | 78.6 | 78.6 | 79.0 | 67.2 | 71.2 | 71.2 | 71.2 | 72.0 |
| santa_rosa_v18 2000 | 185 | 46.5 | 96.8 | 95.7 | 95.1 | 95.1 | 96.2 | 96.8 | 96.8 | 96.8 | 73.5 | 76.2 | 76.8 | 76.8 | 77.8 |
| tucuman_v21 1990 | 600 | 56.8 | 80.2 | 83.0 | 84.3 | 76.3 | 76.5 | 77.2 | 73.3 | 74.8 | 66.7 | 68.2 | 68.7 | 65.0 | 67.2 |

### Built-up km² inside the final boundary

| City · year | GISD30 | H | h_v4 | h_v7 | W base | W −water | U base | U −water |
|---|---|---|---|---|---|---|---|---|
| cordoba_v21 1990 | 197.4 | 241.3 | 215.3 | 210.1 | 275.4 | 330.8 | 294.0 | 347.0 |
| corrientes_v18 1990 | 36.1 | 42.3 | 37.1 | 35.6 | 35.7 | 43.4 | 40.6 | 48.0 |
| corrientes_v18 2000 | 43.1 | 51.6 | 45.0 | 43.3 | 43.3 | 51.0 | 48.5 | 56.5 |
| jujuy_v21 1990 | 22.4 | 37.6 | 31.6 | 30.4 | 55.2 | 71.3 | 59.6 | 74.6 |
| mar_del_plata_v18 1990 | 114.0 | 120.0 | 104.6 | 102.6 | 104.2 | 119.5 | 125.2 | 144.8 |
| mar_del_plata_v18 2000 | 130.6 | 134.9 | 116.5 | 114.7 | 117.0 | 130.0 | 143.2 | 163.4 |
| posadas_v18 1990 | 27.5 | 42.3 | 37.5 | 35.4 | 33.2 | 47.1 | 38.7 | 51.8 |
| rosario_v21 1990 | 152.5 | 173.4 | 154.4 | 150.4 | 163.2 | 199.4 | 181.5 | 213.4 |
| rosario_v21 2000 | 176.1 | 197.4 | 174.1 | 171.7 | 207.2 | 238.1 | 222.4 | 253.5 |
| salta_v21 1990 | 49.7 | 67.9 | 57.1 | 56.0 | 91.5 | 111.9 | 102.5 | 124.4 |
| salta_v21 2000 | 65.6 | 88.0 | 74.2 | 72.4 | 108.6 | 128.7 | 122.2 | 146.1 |
| san_juan_v18 1990 | 98.0 | 108.6 | 84.8 | 82.5 | 110.8 | 144.3 | 142.4 | 178.0 |
| san_juan_v18 2000 | 116.6 | 128.0 | 101.8 | 99.5 | 138.0 | 165.0 | 171.3 | 208.5 |
| santa_rosa_v18 1990 | 16.6 | 18.9 | 17.0 | 16.9 | 24.6 | 29.8 | 26.5 | 31.2 |
| santa_rosa_v18 2000 | 22.8 | 25.5 | 22.7 | 22.6 | 31.3 | 35.8 | 33.7 | 38.2 |
| tucuman_v21 1990 | 102.1 | 142.7 | 121.9 | 117.6 | 157.1 | 190.7 | 168.1 | 201.0 |

---

## h_v7: puntaje y motivos de cada quita

De `Rpipe/final_rules/HV7.md` (paso `67k_hv7.py`).


Generated by `scripts/67k_hv7.py` (2026-12-22 02:13). h_v7 = h_v4 (step 67e) minus the cells it calls built that GISD30 has as open land in a patch of 10 ha or more (4-connected) and that have no WSF cell within 3x3 cells (~45 m). Cells GISD30 already had as built are never removed. What is removed in a year is also removed in every earlier year (no demolitions). Scored on the SPOT labels (unsure left out); “right” counts built and not built.

| City · year | Points | GISD30 | H | h_v4 | h_v7 | Points h_v7 changes vs h_v4 | of those really not built |
|---|---|---|---|---|---|---|---|
| cordoba_v21 1990 | 802 | 67.1 % | 85.7 % | 86.2 % | 87.2 % | 18 | 13 |
| corrientes_v18 1990 | 1000 | 66.7 % | 67.3 % | 68.4 % | 69.3 % | 59 | 34 |
| corrientes_v18 2000 | 500 | 71.6 % | 65.6 % | 67.4 % | 70.4 % | 31 | 23 |
| jujuy_v21 1990 | 200 | 42.5 % | 94.5 % | 92.5 % | 92.5 % | 0 | 0 |
| mar_del_plata_v18 1990 | 500 | 60.6 % | 72.2 % | 75.8 % | 77.4 % | 22 | 15 |
| mar_del_plata_v18 2000 | 87 | 54.0 % | 77.0 % | 80.5 % | 86.2 % | 5 | 5 |
| posadas_v18 1990 | 224 | 37.9 % | 93.3 % | 93.3 % | 92.0 % | 5 | 1 |
| rosario_v21 1990 | 500 | 64.0 % | 72.4 % | 71.8 % | 70.8 % | 21 | 8 |
| rosario_v21 2000 | 44 | 79.5 % | 93.2 % | 93.2 % | 93.2 % | 0 | 0 |
| salta_v21 1990 | 999 | 54.2 % | 88.4 % | 91.1 % | 91.8 % | 19 | 13 |
| salta_v21 2000 | 202 | 39.1 % | 92.6 % | 92.6 % | 94.1 % | 3 | 3 |
| san_juan_v18 2000 | 500 | 49.2 % | 75.6 % | 81.0 % | 83.8 % | 18 | 16 |
| san_juan_v18 1990 | 500 | 50.8 % | 81.2 % | 82.6 % | 85.0 % | 12 | 12 |
| santa_rosa_v18 1990 | 500 | 51.4 % | 79.0 % | 79.6 % | 79.0 % | 3 | 0 |
| santa_rosa_v18 2000 | 185 | 46.5 % | 96.8 % | 95.7 % | 95.1 % | 1 | 0 |
| tucuman_v21 1990 | 600 | 56.8 % | 80.2 % | 83.0 % | 84.3 % | 14 | 11 |
| **All** | 7343 | 57.8 % | 79.3 % | 80.9 % | 82.0 % | 231 | 154 |

### By reason (labelled points H calls built and h_v7 removes)

| Reason | Points removed | of those really not built |
|---|---|---|
| no WSF within 165 m | 64 | 56 (88 %) |
| water / wetland | 65 | 36 (55 %) |
| census fill with no Overture building or street | 66 | 48 (73 %) |
| Angel rural built-up (< 25 % within 1 km2) | 130 | 71 (55 %) |
| park or green, no building or street, >= 1 ha | 61 | 39 (64 %) |
| open land >= 10 ha in GISD30, no WSF within ~45 m | 231 | 154 (67 %) |
| carried back from a later year | 5 | 4 (80 %) |

### km² by agglomeration

| Agglomeration | H 1990 | h_v4 1990 | h_v7 1990 | H 2020 | h_v4 2020 | h_v7 2020 | 2020 removed: open land |
|---|---|---|---|---|---|---|---|
| bahia_blanca_v18 | 77.3 | 66.6 | 65.8 | 126.4 | 111.3 | 108.5 | 2.8 |
| comodoro_rivadavia_v18 | 32.0 | 27.1 | 26.3 | 63.6 | 55.8 | 53.5 | 2.3 |
| concordia_v18 | 25.1 | 20.3 | 19.1 | 44.8 | 35.0 | 34.2 | 0.7 |
| corrientes_v18 | 42.3 | 37.0 | 35.6 | 69.3 | 57.1 | 56.6 | 0.4 |
| formosa_v18 | 29.5 | 24.9 | 24.1 | 64.2 | 53.4 | 52.7 | 0.6 |
| buenos_aires_v21 | 1598.0 | 1491.4 | 1463.0 | 2285.2 | 2052.5 | 2036.4 | 16.1 |
| catamarca_v18 | 26.8 | 21.5 | 21.3 | 67.7 | 57.2 | 55.6 | 1.6 |
| cordoba_v21 | 241.3 | 215.3 | 210.1 | 462.8 | 394.9 | 391.0 | 3.9 |
| la_plata_v18 | 148.9 | 128.1 | 124.6 | 290.3 | 247.4 | 244.1 | 3.4 |
| mendoza_v21 | 171.7 | 140.0 | 134.8 | 335.8 | 277.3 | 269.1 | 8.2 |
| parana_v18 | 39.4 | 32.9 | 31.9 | 80.6 | 66.5 | 65.3 | 1.2 |
| resistencia_v18 | 63.1 | 53.2 | 51.1 | 103.8 | 86.4 | 85.0 | 1.4 |
| rosario_v21 | 173.3 | 154.4 | 150.4 | 300.3 | 260.8 | 258.7 | 2.1 |
| san_juan_v18 | 108.5 | 84.8 | 82.5 | 189.0 | 153.2 | 147.1 | 6.1 |
| santa_fe_v21 | 94.3 | 77.8 | 75.5 | 185.8 | 147.6 | 145.4 | 2.3 |
| tucuman_v21 | 142.7 | 121.9 | 117.6 | 257.2 | 212.0 | 209.2 | 2.8 |
| jujuy_v21 | 37.6 | 31.6 | 30.4 | 89.3 | 71.6 | 70.1 | 1.6 |
| la_rioja_v18 | 25.6 | 22.0 | 21.9 | 66.5 | 57.9 | 56.6 | 1.3 |
| mar_del_plata_v18 | 120.0 | 104.7 | 102.6 | 180.7 | 152.5 | 150.6 | 1.9 |
| neuquen_v21 | 92.6 | 72.5 | 70.9 | 179.1 | 137.9 | 136.3 | 1.6 |
| posadas_v18 | 42.3 | 37.5 | 35.4 | 95.8 | 83.4 | 82.1 | 1.3 |
| rawson_v21 | 39.0 | 23.5 | 22.8 | 64.8 | 42.9 | 41.9 | 0.9 |
| rio_cuarto_v18 | 33.4 | 30.1 | 28.0 | 54.7 | 47.1 | 46.1 | 1.1 |
| rio_gallegos_v18 | 13.9 | 12.4 | 12.4 | 29.2 | 24.7 | 24.4 | 0.3 |
| salta_v21 | 67.9 | 57.1 | 56.0 | 158.4 | 125.2 | 123.0 | 2.2 |
| san_luis_v18 | 20.0 | 17.8 | 17.6 | 57.5 | 50.0 | 48.8 | 1.2 |
| san_nicolas_v18 | 51.0 | 41.8 | 39.7 | 78.2 | 62.3 | 60.7 | 1.6 |
| santa_rosa_v18 | 18.9 | 17.0 | 16.9 | 41.9 | 38.8 | 38.3 | 0.4 |
| santiago_del_estero_v18 | 75.5 | 59.1 | 57.1 | 133.7 | 103.4 | 101.8 | 1.6 |
| ushuaia_v18 | 17.2 | 14.6 | 14.3 | 35.4 | 30.3 | 28.9 | 1.4 |
| viedma_v18 | 15.0 | 14.3 | 13.6 | 22.8 | 20.4 | 20.0 | 0.5 |
