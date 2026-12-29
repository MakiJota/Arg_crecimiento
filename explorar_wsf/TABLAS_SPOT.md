# Resultados SPOT por aglomerado y año etiquetado

Generado por `scripts/68d_tablas_spot.py` (2026-12-29 16:41), con la misma estimación de la herramienta SPOT (paso 65). Exploratorio: no son cifras del proyecto.

- **Según las etiquetas**: km² construidos en el marco SPOT, estimados por estratos a partir de las etiquetas, con su rango del 95 %.
- **Dice el mapa**: km² que la capa da como construidos en el marco. **Mal dicho construido**: de esos, los km² que las etiquetas dicen que no están construidos. **Omitido**: km² construidos (según las etiquetas) que la capa no tiene. Los tres son estimaciones ponderadas por estrato; con pocos puntos un caso puede dar un omitido negativo, que es ruido, no un resultado.
- **Puntos acertados**: puntos etiquetados en los que la capa coincide con la etiqueta (construido y no construido), sin ponderar.
- **Error total** = mal dicho construido + omitido.
- La **mezcla** aprendió de estas mismas etiquetas (su parte logística vio todas las ciudades), así que acá tiene ventaja. En 2010 y 2020 es solo el voto.

## Todos los casos juntos

Según las etiquetas, 2.072,8 km² construidos en todos los marcos juntos.

| Capa | Mal dicho construido km² | Omitido km² | Error total km² | Puntos acertados |
|---|---|---|---|---|
| GISD30 | 175,9 | 971,8 | **1.147,8** | 4.242 / 7.343 (57,8 %) |
| WSF (crudo) | 236,1 | 735,8 | **971,8** | 5.778 / 7.343 (78,7 %) |
| H | 201,4 | 763,7 | **965,1** | 5.826 / 7.343 (79,3 %) |
| h_v4 | 103,6 | 869,4 | **973,0** | 5.943 / 7.343 (80,9 %) |
| h_v7 | 84,3 | 881,9 | **966,2** | 6.020 / 7.343 (82,0 %) |
| Mezcla | 166,8 | 559,9 | **726,7** | 6.054 / 7.343 (82,4 %) |

## Una fila por aglomerado · error total km² (mal dicho construido + omitido)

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

## Una fila por aglomerado · error total en % de lo construido según las etiquetas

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

## Una fila por aglomerado · lo que dice el mapa en % de lo construido según las etiquetas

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

## Una fila por aglomerado · km² que dice el mapa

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

## Una fila por aglomerado · puntos acertados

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

## Detalle por caso (en inglés)

## cordoba_v21 1990

802 labelled points. **Labels say 286,4 km² built** (most likely between 243,5 and 329,3 km²), in a SPOT frame of 6.029,2 km².

| Layer | Map says | Wrongly built | Missed | Points right |
|---|---|---|---|---|
| GISD30 | 197,4 km² | 8,9 | 97,8 | 538 / 802 |
| WSF (crudo) | 275,3 km² | 62,4 | 73,6 | 693 / 802 |
| H | 241,3 km² | 15,1 | 60,2 | 687 / 802 |
| h_v4 | 215,3 km² | 6,3 | 77,4 | 691 / 802 |
| h_v7 | 210,1 km² | 2,7 | 79,0 | 699 / 802 |
| Mezcla | 282,1 km² | 25,4 | 29,6 | 707 / 802 |

## corrientes_v18 1990

1,000 labelled points. **Labels say 90,9 km² built** (most likely between 72,5 and 109,4 km²), in a SPOT frame of 702,8 km².

| Layer | Map says | Wrongly built | Missed | Points right |
|---|---|---|---|---|
| GISD30 | 36,1 km² | 1,3 | 56,2 | 667 / 1,000 |
| WSF (crudo) | 35,7 km² | 3,9 | 59,2 | 664 / 1,000 |
| H | 42,2 km² | 3,5 | 52,2 | 673 / 1,000 |
| h_v4 | 37,1 km² | 2,4 | 56,3 | 684 / 1,000 |
| h_v7 | 35,6 km² | 1,6 | 56,9 | 693 / 1,000 |
| Mezcla | 40,7 km² | 3,4 | 53,5 | 709 / 1,000 |

## corrientes_v18 2000

500 labelled points. **Labels say 58,4 km² built** (most likely between 42,4 and 74,4 km²), in a SPOT frame of 702,6 km².

| Layer | Map says | Wrongly built | Missed | Points right |
|---|---|---|---|---|
| GISD30 | 43,1 km² | 3,3 | 18,5 | 358 / 500 |
| WSF (crudo) | 43,3 km² | 1,7 | 16,8 | 361 / 500 |
| H | 51,5 km² | 7,7 | 14,6 | 328 / 500 |
| h_v4 | 45,0 km² | 4,5 | 17,8 | 337 / 500 |
| h_v7 | 43,3 km² | 3,0 | 18,1 | 352 / 500 |
| Mezcla | 50,9 km² | 3,7 | 11,2 | 349 / 500 |

## jujuy_v21 1990

200 labelled points. **Labels say 41,1 km² built** (most likely between 21,6 and 60,7 km²), in a SPOT frame of 1.482,7 km².

| Layer | Map says | Wrongly built | Missed | Points right |
|---|---|---|---|---|
| GISD30 | 15,3 km² | 1,2 | 27,0 | 85 / 200 |
| WSF (crudo) | 31,4 km² | 1,6 | 11,3 | 166 / 200 |
| H | 28,5 km² | 1,7 | 14,4 | 189 / 200 |
| h_v4 | 24,1 km² | 1,3 | 18,4 | 185 / 200 |
| h_v7 | 23,0 km² | 1,2 | 19,4 | 185 / 200 |
| Mezcla | 31,4 km² | 1,6 | 11,4 | 189 / 200 |

## mar_del_plata_v18 1990

500 labelled points. **Labels say 172,7 km² built** (most likely between 110,2 and 235,2 km²), in a SPOT frame of 1.790,1 km².

| Layer | Map says | Wrongly built | Missed | Points right |
|---|---|---|---|---|
| GISD30 | 103,1 km² | 19,6 | 89,2 | 303 / 500 |
| WSF (crudo) | 94,1 km² | 16,4 | 95,1 | 386 / 500 |
| H | 108,9 km² | 21,9 | 85,7 | 361 / 500 |
| h_v4 | 95,0 km² | 15,0 | 92,7 | 379 / 500 |
| h_v7 | 93,2 km² | 13,9 | 93,4 | 387 / 500 |
| Mezcla | 108,4 km² | 20,0 | 84,4 | 387 / 500 |

## mar_del_plata_v18 2000

87 labelled points. **Labels say 272,4 km² built** (most likely between -42,8 and 587,7 km²), in a SPOT frame of 1.921,8 km².

| Layer | Map says | Wrongly built | Missed | Points right |
|---|---|---|---|---|
| GISD30 | 130,3 km² | 26,6 | 168,7 | 47 / 87 |
| WSF (crudo) | 116,9 km² | 0,3 | 155,9 | 78 / 87 |
| H | 134,8 km² | 25,0 | 162,6 | 67 / 87 |
| h_v4 | 116,5 km² | 9,0 | 164,9 | 70 / 87 |
| h_v7 | 114,7 km² | 6,2 | 163,9 | 75 / 87 |
| Mezcla | 141,1 km² | 7,6 | 139,0 | 76 / 87 |

## posadas_v18 1990

224 labelled points. **Labels say 49,3 km² built** (most likely between 29,0 and 69,5 km²), in a SPOT frame of 992,1 km².

| Layer | Map says | Wrongly built | Missed | Points right |
|---|---|---|---|---|
| GISD30 | 27,5 km² | 3,4 | 25,2 | 85 / 224 |
| WSF (crudo) | 33,2 km² | 1,4 | 17,4 | 188 / 224 |
| H | 42,3 km² | 3,4 | 10,3 | 209 / 224 |
| h_v4 | 37,5 km² | 0,5 | 12,2 | 209 / 224 |
| h_v7 | 35,4 km² | 0,3 | 14,1 | 206 / 224 |
| Mezcla | 43,3 km² | 2,1 | 8,1 | 207 / 224 |

## rosario_v21 1990

500 labelled points. **Labels say 267,4 km² built** (most likely between 204,2 and 330,6 km²), in a SPOT frame of 2.424,3 km².

| Layer | Map says | Wrongly built | Missed | Points right |
|---|---|---|---|---|
| GISD30 | 147,9 km² | 1,5 | 121,0 | 320 / 500 |
| WSF (crudo) | 156,7 km² | 1,8 | 112,5 | 352 / 500 |
| H | 168,3 km² | 5,5 | 104,6 | 362 / 500 |
| h_v4 | 149,9 km² | 3,0 | 120,5 | 359 / 500 |
| h_v7 | 146,0 km² | 1,6 | 123,1 | 354 / 500 |
| Mezcla | 173,4 km² | 2,2 | 96,1 | 362 / 500 |

## rosario_v21 2000

44 labelled points. **Labels say 190,8 km² built** (most likely between 180,8 and 200,9 km²), in a SPOT frame of 2.618,2 km².

| Layer | Map says | Wrongly built | Missed | Points right |
|---|---|---|---|---|
| GISD30 | 176,1 km² | 4,6 | 19,3 | 35 / 44 |
| WSF (crudo) | 207,2 km² | 0,0 | -16,4 | 43 / 44 |
| H | 197,4 km² | 7,7 | 1,2 | 41 / 44 |
| h_v4 | 174,1 km² | 0,0 | 16,8 | 41 / 44 |
| h_v7 | 171,7 km² | 0,0 | 19,1 | 41 / 44 |
| Mezcla | 227,4 km² | 0,0 | -36,5 | 42 / 44 |

## salta_v21 1990

999 labelled points. **Labels say 93,6 km² built** (most likely between 71,3 and 116,0 km²), in a SPOT frame of 2.681,0 km².

| Layer | Map says | Wrongly built | Missed | Points right |
|---|---|---|---|---|
| GISD30 | 49,7 km² | 10,5 | 54,4 | 541 / 999 |
| WSF (crudo) | 91,5 km² | 34,2 | 36,3 | 864 / 999 |
| H | 67,9 km² | 11,3 | 37,1 | 883 / 999 |
| h_v4 | 57,1 km² | 4,1 | 40,6 | 910 / 999 |
| h_v7 | 56,0 km² | 3,0 | 40,6 | 917 / 999 |
| Mezcla | 84,2 km² | 14,4 | 23,8 | 917 / 999 |

## salta_v21 2000

202 labelled points. **Labels say 202,9 km² built** (most likely between 12,1 and 393,7 km²), in a SPOT frame of 2.662,5 km².

| Layer | Map says | Wrongly built | Missed | Points right |
|---|---|---|---|---|
| GISD30 | 65,6 km² | 13,2 | 150,5 | 79 / 202 |
| WSF (crudo) | 108,4 km² | 7,4 | 101,9 | 184 / 202 |
| H | 88,0 km² | 9,0 | 124,0 | 187 / 202 |
| h_v4 | 74,2 km² | 2,4 | 131,1 | 187 / 202 |
| h_v7 | 72,4 km² | 1,0 | 131,5 | 190 / 202 |
| Mezcla | 112,9 km² | 7,4 | 97,3 | 191 / 202 |

## san_juan_v18 1990

500 labelled points. **Labels say 91,6 km² built** (most likely between 57,9 and 125,3 km²), in a SPOT frame of 6.406,5 km².

| Layer | Map says | Wrongly built | Missed | Points right |
|---|---|---|---|---|
| GISD30 | 98,0 km² | 36,7 | 30,2 | 254 / 500 |
| WSF (crudo) | 110,7 km² | 51,1 | 32,0 | 403 / 500 |
| H | 108,5 km² | 34,6 | 17,7 | 406 / 500 |
| h_v4 | 84,8 km² | 22,1 | 28,9 | 413 / 500 |
| h_v7 | 82,5 km² | 20,3 | 29,4 | 425 / 500 |
| Mezcla | 114,2 km² | 30,6 | 8,1 | 424 / 500 |

## san_juan_v18 2000

500 labelled points. **Labels say 31,9 km² built** (most likely between 12,8 and 51,0 km²), in a SPOT frame of 4.900,8 km².

| Layer | Map says | Wrongly built | Missed | Points right |
|---|---|---|---|---|
| GISD30 | 45,5 km² | 27,0 | 13,4 | 246 / 500 |
| WSF (crudo) | 55,9 km² | 30,5 | 6,4 | 385 / 500 |
| H | 44,1 km² | 22,0 | 9,8 | 378 / 500 |
| h_v4 | 34,9 km² | 12,3 | 9,3 | 405 / 500 |
| h_v7 | 34,2 km² | 11,4 | 9,1 | 419 / 500 |
| Mezcla | 58,0 km² | 24,6 | -1,5 | 403 / 500 |

## santa_rosa_v18 1990

500 labelled points. **Labels say 53,8 km² built** (most likely between 1,2 and 106,4 km²), in a SPOT frame of 1.753,0 km².

| Layer | Map says | Wrongly built | Missed | Points right |
|---|---|---|---|---|
| GISD30 | 16,6 km² | 4,9 | 42,2 | 257 / 500 |
| WSF (crudo) | 24,6 km² | 6,0 | 35,2 | 377 / 500 |
| H | 18,9 km² | 5,1 | 40,0 | 395 / 500 |
| h_v4 | 17,0 km² | 3,7 | 40,5 | 398 / 500 |
| h_v7 | 16,9 km² | 3,7 | 40,6 | 395 / 500 |
| Mezcla | 25,3 km² | 3,6 | 32,1 | 403 / 500 |

## santa_rosa_v18 2000

185 labelled points. **Labels say 39,2 km² built** (most likely between 20,5 and 57,8 km²), in a SPOT frame of 1.750,0 km².

| Layer | Map says | Wrongly built | Missed | Points right |
|---|---|---|---|---|
| GISD30 | 22,8 km² | 1,0 | 17,4 | 86 / 185 |
| WSF (crudo) | 31,3 km² | 0,1 | 8,0 | 176 / 185 |
| H | 25,5 km² | 0,1 | 13,7 | 179 / 185 |
| h_v4 | 22,7 km² | 0,1 | 16,5 | 177 / 185 |
| h_v7 | 22,6 km² | 0,1 | 16,6 | 176 / 185 |
| Mezcla | 33,9 km² | 0,1 | 5,3 | 180 / 185 |

## tucuman_v21 1990

600 labelled points. **Labels say 130,3 km² built** (most likely between 99,9 and 160,8 km²), in a SPOT frame of 3.607,0 km².

| Layer | Map says | Wrongly built | Missed | Points right |
|---|---|---|---|---|
| GISD30 | 102,1 km² | 12,5 | 40,7 | 341 / 600 |
| WSF (crudo) | 157,1 km² | 17,3 | -9,4 | 458 / 600 |
| H | 142,6 km² | 27,8 | 15,5 | 481 / 600 |
| h_v4 | 121,9 km² | 17,0 | 25,5 | 498 / 600 |
| h_v7 | 117,6 km² | 14,4 | 27,1 | 506 / 600 |
| Mezcla | 152,4 km² | 20,1 | -1,9 | 508 / 600 |

